# GreenPT/metis-hybrid-9b

## Resumen

Metis Hybrid 9B es un adaptador LoRA (rango 16) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por GreenPT. No es un modelo de lenguaje convencional: es un modelo de decisión calibrado que responde a peticiones TypeSafe Jev `/v1/systemone` devolviendo probabilidades calibradas sobre un conjunto de opciones, y que además puede explicar sus decisiones y funcionar como chat normal. El llamante elige por petición qué parte del sistema se ejecuta.

El repositorio contiene el adaptador LoRA, tres filas de tokens especiales entrenados, una cabeza de decisión tipo pointer y un calibrador por entrada, sumando 32,3 millones de parámetros entrenables sobre el backbone congelado. Incluye el código de carga (`integrated_decisions_v2/`) y un script de servidor, por lo que es autocontenido.

Su relevancia radica en que unifica en un solo tronco dos modos de funcionamiento habitualmente separados: decisión rápida y determinista (un solo pase, sin generación de tokens) y explicación en lenguaje natural, manteniendo el modelo utilizable como chat estándar. El entrenamiento replica exactamente la receta de GreenPT/metis-hybrid-4b (ronda 2), con los mismos datos e hiperparámetros, salvo que las respuestas de chat-replay fueron escritas por el propio Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B congelado) + adaptador LoRA rango 16 + cabeza de decisión pointer + calibrador por entrada |
| Parametros totales | 32,3 M entrenables (adaptador, filas de tokens especiales, cabeza y calibrador); backbone Qwen3.5-9B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 82k tokens verificados en inferencia (14 s, 32 GB de pico en H200) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-see-card (ver model card) |
| Formato de pesos | safetensors (PEFT/LoRA), calibrador en `calibrator.pt` |

## Arquitectura y entrenamiento

El sistema emplea un único tronco con dos cabezas. El prompt se renderiza con la plantilla de chat propia de Qwen con el modo thinking desactivado, y el turno del asistente comienza con un token `<decide>`. Una cabeza pointer compara el estado oculto en `<decide>` con el estado oculto al final de cada línea de opción, de modo que admite cualquier número de opciones y el orden de estas no afecta al resultado. La capa de salida del LM está desacoplada: los tres tokens añadidos tienen filas de salida a cero y se suprimen en generación, por lo que el modelo nunca los emite.

El calibrador por entrada (`calibrator.pt`, cargado automáticamente) fija la temperatura del softmax por petición a partir de la propia salida de la cabeza (entropía, margen, número de opciones, longitud del prompt y tipo de pregunta) y de 32 componentes del estado oculto en `<decide>`, mediante `log T(x) = w·φ(x) + b`. Se ajustó sobre tareas académicas held-out e in-domain que el tronco no vio durante el entrenamiento, nunca sobre JevBench, y no altera el argmax de la respuesta. Existe además un suelo de verdadero/falso: según la regla v1.6 de JevBench, una respuesta `noul` solo cuenta si P(true) ≥ 0,8 o ≤ 0,2, por lo que una respuesta calibrada que se inclina hacia un lado se desplaza a 0,8 o 0,2. Pasar una `temperature` explícita omite el calibrador y el suelo. Los datos de entrenamiento concretos (número de tokens y composición) no están disponibles en la información proporcionada.

## Capacidades

- Respuesta a peticiones Jev `/v1/systemone` con probabilidades calibradas y suma 1 dentro de 1e-3, en los tipos `choice`, `noul` y `score`.
- Modo `decision` (por defecto): un solo pase sobre el prompt más la cabeza de decisión, con `output_tokens: 0` y forma de respuesta exacta de Jev.
- Modo `both`: la cabeza decide, la decisión se escribe en el contexto y el modelo la explica reutilizando la misma caché KV.
- Modo `text`: funcionamiento como modelo de lenguaje convencional, devolviendo `{"type", "text"}` por pregunta.
- Chat ordinario mediante `/v1/chat`; con `use_adapter=false` se ejecuta el backbone sin tocar.
- Explicaciones fundamentadas: en modo `both` se añade el registro `<decision> refund (p=0.99) </decision>` tras `<decide>` y la generación continúa desde la misma caché KV.
- Soporte de múltiples preguntas que comparten un mismo `state` (texto o un objeto JSON).
- Independencia del número y del orden de las opciones gracias a la cabeza pointer.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de decisiones con umbral de confianza: el modo `decision` devuelve probabilidades calibradas por opción en unos 61 ms, lo que permite derivar automáticamente a revisión humana las peticiones con confianza baja y resolver el resto sin intervención.
- Clasificación de tickets o consultas en atención al cliente: usando el tipo `choice` con un conjunto de etiquetas definido por el operador, el modelo asigna categoría y confianza, y el modo `both` permite además generar una explicación de la decisión para el agente.
- Evaluación de políticas largas: con contexto verificado de hasta 82k tokens, el modelo puede evaluar documentos extensos (políticas, contratos, normativa) y responder preguntas `noul` sobre su cumplimiento con probabilidad calibrada.
- Puntuación ordinal de calidad: el tipo `score` con una lista ordenada de niveles permite obtener la puntuación esperada y la distribución de probabilidad sobre los niveles, útil para ranking o control de calidad.
- Auditoría y trazabilidad de decisiones automatizadas: el modo `both` produce la decisión junto con su explicación en lenguaje natural en la misma petición y con la misma caché KV, lo que facilita el registro de la justificación en sistemas sujetos a requisitos de explicabilidad.
- Asistente conversacional con capacidad de decisión intercalada: mediante `/v1/chat` y el modo `text` el mismo despliegue sirve como chat general, evitando mantener dos servicios separados para conversación y decisión.
- Filtrado previo en pipelines de datos: la latencia de 61 ms por pregunta permite aplicar el modelo a grandes volúmenes de ítems para descartar o priorizar antes de un procesamiento más costoso.

## Benchmarks y rendimiento

Resultados tal como se sirven (calibrador y suelo de verdadero/falso), frente a metis-hybrid-4b ronda 2. JevBench y el conjunto dev generado no se usaron en entrenamiento; los números in-domain y held-out son de validación cruzada de 5 pliegues.

| Conjunto de evaluacion | Items | Precision 4B | Precision (este) | ECE 4B | ECE (este) |
|---|---|---|---|---|---|
| JevBench hard (publico) | 111 | 70,3% | 70,3% | 0,099 | 0,101 |
| JevBench original | 72 | 95,8% | 87,5% | 0,051 | 0,084 |
| JevBench easy | 48 | 100,0% | 100,0% | 0,007 | 0,013 |
| Dev generado (code-built) | 900 | 81,6% | 83,2% | 0,146 | 0,125 |
| In-domain (13 tareas publicas) | 4.000 | 88,6% | 90,7% | 0,004 | 0,013 |
| Held-out: PIQA, ANLI, WinoGrande | 3.000 | 72,1% | 76,4% | 0,036 | 0,030 |

| Metrica adicional | 4B | Este modelo |
|---|---|---|
| JevBench public, items correctos de 231 | 195 | 189 |
| JevBench hard 111 / original 72 / easy 48 | 78 / 69 / 48 | 78 / 63 / 48 |
| JevBench hard, respuestas true/false contadas como correctas (regla v1.6) | 0,71 | 0,74 |
| Latencia de decision, mediana (H200) | 61 ms | 61 ms |

JevBench hard por familia (aciertos sobre items): adversarial 6/6, routing_hard 5/5, trap 8/8, multi_hop 15/18, probability 8/10, ambiguous 5/7, tradeoff 4/6, long_policy 12/19, judge_hard 10/17, temporal_numeric 5/15. En el tablero antiguo JevBench v1.4.2.2, que puntuó todos los sistemas sobre exactamente estos 231 items públicos, el 81,8% de este modelo lo situaría en el puesto 32 de 96; el mejor sistema Qwen3.5-9B de ese tablero tiene 79,7%. En el tablero actual (v1.6.1) los items sellados no pueden ejecutarse aquí, por lo que su Intelligence es una estimación entre 38,7 y 56,9 (valor medio 47,8), lo que lo sitúa entre el puesto 1 y el 7 en Intelligence entre los 7 sistemas clasificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; se reporta un pico de 32 GB en H200 para prompts de 82k tokens.
- GPU recomendadas: H200 para los escenarios de contexto largo y las latencias reportadas (61 ms por decisión, 4,3 s en modo `both`, 3,7 s en modo `text`); no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repositorio incluye el código de carga (`integrated_decisions_v2/`) y un script de servidor propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decisión con mediana de 61 ms por pregunta (300 filas de evaluación, en serie); modo `both` en torno a 4,3 s y modo `text` en torno a 3,7 s por petición sobre las seis peticiones de demostración, con hasta 200 tokens nuevos por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench hard | Held-out PIQA/ANLI/WinoGrande | Licencia |
|---|---|---|---|---|---|
| GreenPT/metis-hybrid-9b | 32,3 M entrenables sobre Qwen3.5-9B | hasta 82k tokens verificados | 70,3% | 76,4% | other / mixed-see-card |
| GreenPT/metis-hybrid-4b (ronda 2) | no disponible sobre Qwen3.5-4B | no disponible | 70,3% | 72,1% | no disponible |
| Qwen/Qwen3.5-9B (backbone sin adaptador) | 9B | no disponible | no disponible | no disponible | no disponible |

Frente al 4B, este modelo mejora el held-out (76,4% frente a 72,1%), el dev generado (83,2% frente a 81,6%) y el in-domain (90,7% frente a 88,6%), empeora en JevBench original (87,5% frente a 95,8%) y en ECE de JevBench original (0,084 frente a 0,051), y empata en JevBench hard y easy. Item a item sobre los 231 items públicos, este modelo acierta en solitario 9 y el 4B en solitario 15 (McNemar exacto, p = 0,307).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado de forma específica; las explicaciones del modo `both` se generan con el LM y no están garantizadas como fieles a la decisión, aunque se condicionan al registro de la decisión.
- El calibrador se ajustó sobre conjuntos in-domain y held-out, por lo que las métricas de calibración en esos conjuntos son de validación cruzada de 5 pliegues y no una estimación limpia fuera de muestra.
- El suelo de verdadero/falso altera las probabilidades reportadas en respuestas `noul` (las desplaza a 0,8 o 0,2); para obtener la probabilidad calibrada sin ese ajuste hay que pasar una `temperature` explícita.
- El rendimiento en JevBench original es notablemente inferior al del 4B (87,5% frente a 95,8%), y el ECE en ese conjunto empeora (0,084 frente a 0,051).
- Los items sellados del tablero actual (v1.6.1) no se han podido ejecutar, por lo que la puntuación de Intelligence es una estimación con un rango amplio (38,7 a 56,9).
- Licencia `other` con nombre `mixed-see-card`: las condiciones exactas para uso comercial deben consultarse en la model card; no están detalladas en la información disponible.
- Idiomas soportados no declarados; el comportamiento multilingüe no está garantizado.
- El repositorio es un adaptador PEFT que requiere el backbone Qwen/Qwen3.5-9B y el código de carga incluido; no es un modelo autónomo en formato GGUF ni cuantizado.
- El tamaño del repositorio (0,1 GB) corresponde solo al adaptador, la cabeza y el calibrador, no al modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de referencia de la receta: https://huggingface.co/GreenPT/metis-hybrid-4b
- Sitio de GreenPT: https://greenpt.com/
- Sitio de GreenPT (francés): https://greenpt.com/fr
- Aplicaciones GreenPT: https://apps.greenpt.ai/
- Buscador GreenPT: https://search.greenpt.ai/fr
