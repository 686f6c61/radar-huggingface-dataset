# Arko007/Zenyx-100M-Base

## Resumen

Zenyx-100M-Base es un modelo de lenguaje decoder-only de 151 millones de parámetros entrenado desde cero por el autor independiente Arko007. A pesar de su nombre comercial, la model card especifica 151,0M de parámetros (152,2M con la memoria de segmentos), y se distribuye como modelo base: no ha recibido ajuste supervisado, alineamiento de preferencias ni entrenamiento de seguridad. Su interés radica en que, desde el 24 de octubre de 2026, la mezcla de preentrenamiento incluye texto de chat, razonamiento paso a paso y uso de herramientas en formato ChatML tratado como texto ordinario, lo que permite que el checkpoint responda en formato conversacional y emita llamadas a herramientas sin fine-tuning posterior.

El entrenamiento sigue en curso: todas las cifras publicadas corresponden al paso 45.600, equivalente a 24,82B de los 80B de tokens previstos. El modelo emplea 18 capas, dimensión 768, atención con query agrupadas (12 cabezas de consulta y 4 de clave-valor), SwiGLU de 2.048, RoPE, RMSNorm, QK-norm y embeddings atados. Su ventana de contexto es de 2.048 tokens, ampliable experimentalmente a 32.768 mediante memoria de segmentos en los bloques 8 y 12.

Es relevante como caso de estudio de entrenamiento desde cero a pequeña escala: se entrenó en 2 Tesla T4 en fp16 con optimizadores Muon y AdamW, y publica benchmarks honestos que sitúan al modelo en el nivel de azar en razonamiento (MMLU 25,6%) mientras muestra competencia inesperada en aritmética básica y en la generación de llamadas a herramientas válidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención de query agrupadas (GQA), SwiGLU, RoPE, RMSNorm y QK-norm |
| Parámetros totales | 151,0M (152,2M con memoria de segmentos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens; 32.768 tokens con memoria de segmentos experimental (bloques 8 y 12) |
| Tipos de cuantización | No disponible (el loader usa fp16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch; el loader `zenyx_interactive.py` embebe el código del modelo (~600 MB por checkpoint) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 18 capas con d_model 768, 12 cabezas de consulta y 4 de clave-valor (GQA), FFN SwiGLU de 2.048, RoPE, RMSNorm, QK-norm y embeddings atados. El tokenizador es un BPE a nivel de byte de 49.105 tokens, con una media de 4,56 bytes por token sobre el texto de entrenamiento. Incorpora un mecanismo experimental de memoria de segmentos en los bloques 8 y 12 que extiende la ventana efectiva de 2.048 a 32.768 tokens.

El entrenamiento se realiza desde cero en 2 Tesla T4 en fp16, con una combinación de optimizadores Muon y AdamW y 524.288 tokens por paso. En el paso 45.600 se han consumido 24,82B de los 80B de tokens previstos. La mezcla de preentrenamiento incluye, desde el 24 de octubre de 2026, texto de chat, razonamiento paso a paso y uso de herramientas en formato ChatML, tratado como texto ordinario en lugar de mediante fine-tuning. No se documentan fases de RLHF ni DPO. El formato de llamada a herramientas es `<tool_call>[{"name": ..., "arguments": {...}}]</tool_call>`, con un rol `tool` para devolver resultados.

## Capacidades

- Generación de texto conversacional en inglés con respuestas cortas y fluidas.
- Formato de chat ChatML con soporte de etiquetas think para razonamiento breve.
- Aritmética fiable de suma y resta hasta cinco dígitos en ítems fuera del conjunto de entrenamiento.
- Generación de llamadas a herramientas válidas en JSON y uso de los resultados devueltos.
- Razonamiento paso a paso dentro de la respuesta (derivaciones aritméticas correctas observadas).
- Capacidad multilingüe: no disponible (solo inglés).
- Visión, audio y otras modalidades: no disponibles.
- Seguimiento de persona e instrucciones de sistema: débil según la propia model card.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como banco de pruebas reproducible de recetas de preentrenamiento a pequeña escala (Muon + AdamW, fp16 en T4), con checkpoints intermedios y métricas por paso publicadas.
- Estudio de formatos de tool calling sin fine-tuning: permite analizar cómo el texto de herramientas en la mezcla de preentrenamiento induce la emisión de llamadas JSON válidas, con la limitación de que el modelo rara vez decide buscar por sí mismo (5 de 60 preguntas).
- Evaluación de aritmética básica: útil para probar pipelines de verificación de suma y resta de hasta cinco dígitos, con decodificación greedy, en entornos educativos o de test.
- Prototipado de asistentes conversacionales mínimos: con 600 MB por checkpoint y ejecución en una T4, sirve para validar la integración de ChatML y el bucle multi-turno con memoria de conversación antes de escalar a modelos mayores.
- Docencia y divulgación: sus benchmarks cercanos al azar en MMLU (25,6%) y ARC-Challenge (24,7%) lo convierten en un ejemplo didáctico de qué miden realmente las evaluaciones de likelihood y por qué un modelo pequeño no razona.
- Pruebas de arneses de herramientas: con un harness que dispara la búsqueda, la precisión factual sube del 40% al 79% en un conjunto de 150 preguntas, lo que permite validar orquestadores de agentes con un coste computacional mínimo.
- No recomendado para generación de código en producción: solo 2 de 24 funciones generadas pasan las pruebas unitarias a temperatura 0,2.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor, comparando el paso 45.600 con el paso 29.510. El error estándar aproximado es de 1,4 puntos en conjuntos de 1.000 ítems.

| Benchmark | Paso 45.600 | Paso 29.510 |
|---|---|---|
| Fact1000 (sin ítems aritméticos) | 77,3% (75,1%) | 66,5% (70,6%) |
| SciQ (acc / norm) | 70,8 / 63,5 | 79,4 / 74,0 |
| ARC-Easy | 48,9 / 44,9 | 47,2 / 43,3 |
| ARC-Challenge | 24,7 / 25,5 | 21,3 / 25,1 |
| LAMBADA (accuracy; perplexity) | 40,4; 7,84 | 36,0; 9,8 |
| Pile bits per byte (22 dominios) | 1,041; 1,191 | 1,056; 1,211 |
| WikiText bits per byte | 1,045 | 1,060 |
| HellaSwag (acc / norm) | 29,2 / 31,8 | 29,1 / 31,6 |
| PIQA | 60,9 / 61,5 | 61,0 / 61,2 |
| WinoGrande | 51,2 | 53,0 |
| OpenBookQA | 18,6 / 24,6 | 16,8 / 24,4 |
| BoolQ | 62,0 / 62,1 | 57,9 / 61,7 |
| COPA (100 ítems) | 60 | 63,0 |
| MMLU, 5-shot (14.042 preguntas) | 25,6 ± 0,7 | 25,3 ± 0,7 |

La model card advierte de que SciQ bajó respecto al paso 29.510 y que las puntuaciones de verosimilitud varían varios puntos entre checkpoints vecinos, por lo que lecturas individuales no deben sobreinterpretarse. HellaSwag, PIQA, WinoGrande, COPA y MMLU están en el nivel de azar, como corresponde a esta escala.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 600 MB por checkpoint en fp16, según la model card.
- GPU recomendadas: una Tesla T4 es suficiente para ejecutar el modelo; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint; no se especifican modelos concretos de consumo.
- Opciones de despliegue: el autor proporciona un loader propio (`zenyx_interactive.py`) que embebe el código del modelo y depende de `torch`, `tokenizers` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel de categoría, se trata de un modelo base de ~150M de parámetros con contexto de 2.048 tokens y licencia Apache-2.0; los modelos de ese rango de tamaño habituales en el ecosistema abierto no aparecen referenciados en la model card ni se han evaluado con los mismos conjuntos (Fact1000 es propio del autor), lo que impide una comparación rigurosa.

## Limitaciones y advertencias

- Es un modelo base sin ajuste supervisado, sin alineamiento de preferencias y sin entrenamiento de seguridad; puede generar contenido inapropiado o incorrecto.
- Frecuentes errores factuales en conversación; el propio autor documenta invenciones, como atribuir su entrenamiento a una persona llamada Nini.
- Razonamiento y conocimiento almacenado en el nivel de azar: MMLU 25,6%, ARC-Challenge 24,7%, HellaSwag 29,2%.
- Multiplicación y división de varios dígitos no fiables (1,8% y 13,2% en una suite limpia); el ejemplo de la model card muestra `17 x 23 = 391`, que es incorrecto.
- Generación de código no fiable: 2 de 24 funciones pasan las pruebas unitarias a temperatura 0,2; edición de ficheros existentes también falla.
- Rara vez decide usar herramientas por sí mismo (5 de 60 preguntas con todas las herramientas cargadas); requiere un harness externo que dispare la búsqueda.
- Seguimiento débil de persona e instrucciones de sistema.
- Solo inglés; sin capacidades multilingües.
- Contexto base de 2.048 tokens; la extensión a 32.768 mediante memoria de segmentos es experimental.
- Preentrenamiento en curso: las cifras corresponden al paso 45.600 de 80B de tokens y los checkpoints posteriores diferirán; la causa de la caída en SciQ no se ha aislado.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de alineamiento de seguridad traslada al desplegador la responsabilidad del filtrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-100M-Base
- Loader de inferencia: `zenyx_interactive.py`, disponible en el repositorio del modelo en Hugging Face
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada
