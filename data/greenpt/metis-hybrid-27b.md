# GreenPT/metis-hybrid-27b

## Resumen

Metis Hybrid 27B es un adaptador LoRA (rango 16) más una cabeza de decisión de tipo pointer sobre el modelo congelado Qwen/Qwen3.8-27B, desarrollado por GreenPT. No es un modelo de lenguaje entrenado desde cero, sino un sistema híbrido que combina el backbone de Qwen3.8-27B con un mecanismo de decisión calibrado capaz de responder peticiones estructuradas del formato TypeSafe Jev `/v1/systemone` devolviendo probabilidades calibradas, y que además puede seguir funcionando como un modelo de chat convencional. El llamante elige por petición qué parte del sistema se ejecuta.

El problema que resuelve es el de obtener decisiones con confianza calibrada (probabilidades que reflejan la precisión real) en tareas de elección, verdadero/falso y puntuación, manteniendo a la vez la capacidad generativa del modelo base. La contribución técnica es la cabeza pointer, que compara el estado oculto en un token especial `<decide>` con el estado oculto al final de cada opción, de modo que el número de opciones es arbitrario y su orden no afecta al resultado. Sobre ella se aplica un calibrador por entrada que ajusta la temperatura del softmax.

El repositorio ocupa 0,3 GB y contiene el adaptador LoRA, tres filas de tokens especiales entrenados, la cabeza de decisión (83,7M parámetros entrenables en total), el calibrador (`calibrator.pt`), el código de carga (`integrated_decisions_v2/`) y un script de servidor. Se entrenó con la misma receta que GreenPT/metis-hybrid-4b (ronda 2), mismos datos e hiperparámetros, salvo que las respuestas de chat-replay las escribió el propio Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B congelado) + adaptador LoRA rango 16 + cabeza de decisión pointer |
| Parametros totales | 27B (backbone) + 83,7M entrenables (LoRA + cabeza + tokens especiales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 82k tokens verificados en inferencia (23 s, 71 GB pico en H200); límite nativo del backbone no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-see-card (licencia mixta, ver model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), `calibrator.pt` |

## Arquitectura y entrenamiento

El sistema usa un único tronco con dos cabezas. El prompt se renderiza con la plantilla de chat de Qwen con el modo thinking desactivado, y el turno del asistente comienza con un token `<decide>`. La cabeza pointer compara el estado oculto en `<decide>` con el estado oculto al final de cada línea de opción, lo que permite cualquier número de opciones y hace el resultado invariante al orden. La capa de salida del backbone está desacoplada (LM head separado): los tres tokens añadidos reciben filas de salida a cero y se suprimen en generación, de modo que el modelo nunca los emite.

El entrenamiento sigue exactamente la receta de GreenPT/metis-hybrid-4b (ronda 2): mismos datos e hiperparámetros, con la diferencia de que las respuestas de chat-replay fueron generadas por Qwen3.8-27B. El número de tokens de entrenamiento y la composición del dataset no están disponibles en la información proporcionada. La calibración se ajusta por entrada mediante `log T(x) = w·φ(x) + b`, donde φ(x) incluye entropía, margen, número de opciones, longitud del prompt, tipo de pregunta y 32 componentes del estado oculto en `<decide>`; se ajustó sobre tareas académicas held-out e in-domain que el tronco no vio durante el entrenamiento, nunca sobre JevBench. El argmax de la respuesta nunca cambia por la calibración. Existe además un suelo de verdadero/falso: una respuesta `noul` calibrada que se inclina hacia un lado se desplaza a 0,8 o 0,2 para cumplir la regla v1.6 de JevBench.

## Capacidades

- Decisión estructurada en tres tipos de pregunta del formato Jev: `choice` (elección entre etiquetas), `noul` (probabilidad de verdadero) y `score` (puntuación esperada sobre niveles ordenados).
- Devolución de probabilidades calibradas por etiqueta que suman 1 dentro de 1e-3, con confianza asociada.
- Explicación de la decisión bajo demanda en modo `both`: el registro `<decision> refund (p=0.99) </decision>` se inserta tras `<decide>` y la generación continúa desde la misma caché KV.
- Modo `text` que ejecuta solo el modelo de lenguaje y devuelve `{"type", "text"}` por pregunta.
- Chat convencional mediante `/v1/chat`; con `use_adapter=false` se ejecuta el backbone sin tocar.
- Soporte de múltiples preguntas que comparten un mismo `state` (texto o un objeto JSON).
- Manejo de prompts largos: hasta 82k tokens verificados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Enrutamiento de decisiones con umbral de confianza: el modo `decision` devuelve probabilidades calibradas en unos 122 ms, lo que permite derivar automáticamente los casos de baja confianza a revisión humana sin coste de generación.
- Moderación y clasificación de contenido: las preguntas de tipo `choice` con etiquetas descriptivas permiten clasificar entradas en categorías fijas y obtener la distribución de probabilidad completa para auditar el comportamiento del sistema.
- Verificación de afirmaciones: el tipo `noul` con criterios `{"true": ..., "false": ...}` devuelve P(verdadero) calibrada, útil en pipelines de fact-checking donde importa el umbral de 0,8/0,2.
- Evaluación automática de respuestas: el tipo `score` con niveles ordenados produce una puntuación esperada y su distribución, adecuado para rúbricas de calidad en evaluación de modelos o de agentes.
- Asistentes conversacionales con trazabilidad: el modo `both` ofrece la decisión junto con una explicación en lenguaje natural generada desde la misma caché KV, lo que sirve para justificar decisiones ante el usuario final.
- Políticas largas y documentos extensos: con prompts de hasta 82k tokens puede aplicar reglas de negocio o políticas sobre documentos completos en una sola pasada.
- Chat general de respaldo: el modo `text` y `/v1/chat` permiten reutilizar el mismo despliegue para conversación ordinaria sin mantener dos servicios.

## Benchmarks y rendimiento

Datos publicados en la model card, comparados con GreenPT/metis-hybrid-4b (ronda 2). JevBench y el dev set generado no se usaron en entrenamiento; in-domain y held-out son validación cruzada de 5 pliegues porque el calibrador se ajustó sobre esos conjuntos.

| Conjunto de evaluacion | Items | Precision 4B | Precision (este) | ECE 4B | ECE (este) |
|---|---|---|---|---|---|
| JevBench hard (publico) | 111 | 70,3% | 78,4% | 0,099 | 0,093 |
| JevBench original | 72 | 95,8% | 97,2% | 0,051 | 0,004 |
| JevBench easy | 48 | 100,0% | 100,0% | 0,007 | 0,001 |
| Generated dev (code-built) | 900 | 81,6% | 88,9% | 0,146 | 0,143 |
| In-domain (13 tareas publicas) | 4.000 | 88,6% | 91,4% | 0,004 | 0,008 |
| Held-out: PIQA, ANLI, WinoGrande | 3.000 | 72,1% | 82,9% | 0,036 | 0,023 |

En JevBench public (231 items), el modelo acierta 205 frente a 195 del 4B; por dificultad, 87/70/48 frente a 78/69/48 en hard/original/easy. Item a item, este modelo acierta en solitario 17 y el 4B en solitario 7 (McNemar exacto p = 0,064). Desglose del nivel hard por familia: adversarial 6/6, ambiguous 7/7, probability 10/10, routing_hard 5/5, trap 8/8, tradeoff 5/6, long_policy 15/19, multi_hop 13/18, judge_hard 12/17, temporal_numeric 6/15. En el tablero antiguo JevBench v1.4.2.2, su 88,7% lo situaría en el puesto 9 de 96 sistemas, por encima del mejor sistema Qwen3.8-27B de ese tablero (87,0%). En el tablero actual v1.6.1 los items sellados no se pueden ejecutar aquí, por lo que su Intelligence es una estimación entre 46,1 y 69,9 (punto medio 58,0).

Latencia mediana en H200: 122 ms por pregunta en modo `decision` (300 filas de evaluación, en serie), frente a 61 ms del 4B; aproximadamente 7,7 s por petición en modo `both` y 7,3 s en modo `text` (seis peticiones de demostración, hasta 200 tokens nuevos por respuesta).

## Requisitos de hardware

- El backbone es de 27B parámetros; el adaptador y la cabeza añaden solo 83,7M parámetros entrenables, por lo que el requisito dominante es el del modelo base.
- VRAM estimada: no disponible en la información proporcionada. Como referencia, la model card reporta un pico de 71 GB en una H200 con prompts de 82k tokens.
- GPU recomendadas: H200 para los escenarios de contexto largo documentados; A100 80 GB es el mínimo razonable para el backbone sin cuantizar. Para GPUs de consumo (RTX 4090, 24 GB) sería necesaria cuantización del backbone, y no se documenta compatibilidad del adaptador ni de la cabeza con pesos cuantizados.
- Opciones de despliegue: el repositorio incluye el código de carga `integrated_decisions_v2/` y un script de servidor propio que expone `/v1/systemone` y `/v1/chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 122 ms medianos por pregunta en modo `decision`; aproximadamente 7,3-7,7 s por petición en modos generativos; 23 s para un prompt de 82k tokens. El throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench public (231) | Held-out (3.000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GreenPT/metis-hybrid-27b | 27B + 83,7M entrenables | 82k verificado | 205/231 (88,7%) | 82,9% | other / mixed-see-card | Hugging Face (46 descargas) |
| GreenPT/metis-hybrid-4b | 4B | no disponible | 195/231 | 72,1% | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (backbone sin adaptar) | 27B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa con otros sistemas de decisión calibrada no está disponible en la información proporcionada; el único dato externo es el puesto 9 de 96 en el tablero JevBench v1.4.2.2.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar el backbone Qwen/Qwen3.8-27B y el código de `integrated_decisions_v2/` para funcionar.
- La licencia es `other` con nombre `mixed-see-card`; las condiciones exactas para uso comercial están en la model card y no se detallan en la información disponible. Verificar antes de producción.
- El suelo de verdadero/falso altera la probabilidad reportada en respuestas `noul` que se inclinan hacia un lado, desplazándola a 0,8 o 0,2; si se necesita la probabilidad calibrada sin ese ajuste hay que pasar una `temperature` explícita.
- El calibrador se ajustó sobre conjuntos in-domain y held-out, por lo que las métricas de esos conjuntos son de validación cruzada de 5 pliegues y no una evaluación completamente ciega.
- El ECE in-domain empeora ligeramente respecto al 4B (0,008 frente a 0,004) aunque la precisión mejora; el calibrador no es uniformemente mejor en todas las métricas.
- La familia `temporal_numeric` del nivel hard es claramente la más débil (6/15), seguida de `judge_hard` (12/17) y `multi_hop` (13/18).
- Los resultados en el tablero JevBench v1.6.1 son una estimación (rango 46,1-69,9) porque los items sellados no se pudieron ejecutar.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación en modo texto; el modo `text` recurre al comportamiento del backbone Qwen3.8-27B sin evaluación específica publicada.
- El uso en GPUs de consumo exige cuantizar el backbone, y no hay evidencia publicada de que la cabeza pointer y el calibrador mantengan su calibración en ese escenario.
- El repositorio tiene 46 descargas y 1 like, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de referencia de la receta: https://huggingface.co/GreenPT/metis-hybrid-4b
- Sitio de GreenPT: https://greenpt.com/
- Versión en francés del sitio: https://greenpt.com/fr
- Aplicaciones de GreenPT: https://apps.greenpt.ai/
- Buscador de GreenPT: https://search.greenpt.ai/fr
