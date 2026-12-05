# expedient-ai/CTRL-35B-A3B-NPU-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, obtenido mediante post-entrenamiento de Qwen4-35B-A3B para responder preguntas sobre historia documentada a partir del registro fechado. Cuenta con 35B parámetros totales, 3B activos por token y una ventana de contexto de 1M tokens, lo que lo sitúa en la categoría de modelos de largo contexto con capacidad multimodal de entrada imagen-texto.

La ficha que nos ocupa corresponde a la variante **NPU-Preview**, una cuantización GGUF empaquetada específicamente para la NPU Qualcomm Hexagon de los sistemas Snapdragon X. Se trata de un preview de época 1 (epoch 1) conservado como referencia; la versión de release se publicará bajo el identificador `expedient-ai/CTRL-35B-A3B`. El archivo principal es `CTRL-35B-A3B-Q4_0.gguf` (36,2 GB) acompañado de un proyector multimodal `mmproj-CTRL-35B-A3B-F16.gguf` para entrada de imagen.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un MoE de 35B parámetros con contexto largo y entrada visual sobre hardware de consumo ARM con NPU dedicada, empleando el backend `ggml-hexagon` de llama.cpp y una mezcla de cuantizaciones Q4_0/Q8_0 optimizada para los kernels HTP. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con capacidad vision-language; incluye tabla de n-gramas ("engram") de 20B parámetros |
| Parametros totales | 56.376.690.560 (según safetensors); denominación comercial 35B-A3B |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (1M); el quickstart usa 32.768 |
| Tipos de cuantizacion | GGUF: Q4_0 (mayoría de pesos) + Q8_0 (tensores sensibles: atención, expertos compartidos); engram en IQ4_NL; proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo principal `CTRL-35B-A3B-Q4_0.gguf`, 36,2 GB) + `mmproj-CTRL-35B-A3B-F16.gguf` |

## Arquitectura y entrenamiento

CTRL-35B-A3B es un modelo de mezcla de expertos derivado de Qwen4-35B-A3B mediante post-entrenamiento. La arquitectura combina un transformer MoE con 35B parámetros totales y 3B activos por token, e incorpora una tabla de n-gramas de 20B parámetros (denominada "engram") que funciona como búsqueda de tabla, no como multiplicación de matrices, y por ello se ejecuta en CPU independientemente del backend. El modelo es multimodal de entrada imagen-texto gracias a un proyector `mmproj` separado.

El post-entrenamiento se orienta a responder preguntas sobre historia documentada a partir del registro fechado. La model card cita como fuentes de datos y evaluación Arete data y Propaganda_Eval de Nous Research, aunque no se detalla el número de tokens de entrenamiento ni la composición completa del dataset. La cuantización NPU se construyó midiendo primero un archivo íntegramente Q4_0, que resultó demasiado lossy (divergencia KL de 0,40 frente a BF16 en texto mixto sobre el modelo base), por lo que se adoptó un layout mixto: Q4_0 para el grueso de los pesos y Q8_0 para todo tensor que el layout Q4_K_XL de Unsloth mantiene a 6 bits o más. La fidelidad del archivo frente a los pesos BF16 del modelo se midió con 16 secuencias de 2.048 tokens: divergencia KL de 0,095 en texto mixto y 0,013 en WikiText; el siguiente token más probable coincide con BF16 el 95,0% y el 94,9% de las veces respectivamente.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas sobre historia documentada a partir del registro fechado.
- Entrada multimodal imagen-texto mediante el proyector `mmproj-CTRL-35B-A3B-F16.gguf`.
- Razonamiento de múltiples pasos y conversaciones multi-turno gracias a la ventana de contexto de hasta 1M tokens (el quickstart configura 32.768).
- Mezcla de expertos con 3B parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.
- Ejecución sobre NPU Qualcomm Hexagon (HTP) con fallback automático a CPU para las operaciones no implementadas por el backend.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Consulta histórica asistida: el modelo puede responder preguntas sobre hechos documentados y fechados, usando su contexto de 1M tokens para incorporar cronologías o corpus extensos como material de referencia en una sola pasada.
- Análisis de documentos históricos con imágenes: gracias al proyector multimodal, puede procesar facsímiles, mapas o fotografías de archivo junto con texto para extraer y contrastar información.
- Asistente conversacional de largo aliento: la ventana de 1M tokens permite mantener sesiones prolongadas con memoria de contexto amplia sin truncar el historial.
- Procesamiento de corpus extensos en local: con 36,2 GB de pesos y ejecución en Snapdragon X con 48 GB o más de memoria, permite desplegar un MoE de 35B en un portátil ARM sin GPU dedicada.
- Investigación sobre inferencia en NPU: sirve como banco de pruebas para el backend `ggml-hexagon` de llama.cpp y para evaluar el rendimiento de kernels HTP en modelos MoE multimodales.
- Verificación y contraste de fuentes: su orientación a historia documentada lo hace adecuado para tareas de extracción y resumen de registros fechados, siempre con revisión humana por el riesgo de alucinación.
- Despliegue edge con requisitos de privacidad: al ejecutarse íntegramente en un sistema Snapdragon X local, permite procesar datos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de fidelidad de la cuantización frente a BF16:

| Metrica | Texto mixto | WikiText |
|---|---|---|
| Divergencia KL frente a BF16 | 0,095 | 0,013 |
| Coincidencia del siguiente token con BF16 | 95,0% | 94,9% |

Además, se indica que un archivo íntegramente Q4_0 presentó una divergencia KL de 0,40 frente a BF16 en texto mixto sobre el modelo base, motivo por el que se descartó. La model card señala que este build aún no se ha ejecutado sobre hardware Snapdragon, por lo que las cifras de velocidad y consumo se añadirán más adelante.

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 36,2 GB, por lo que requiere un sistema Snapdragon X con 48 GB de memoria o más; 64 GB deja margen para contexto largo.
- GPU recomendadas: no aplica de forma nativa; el destino es la NPU Qualcomm Hexagon (HTP) de Snapdragon X. No se documentan requisitos para A100, H100 o RTX 4090.
- GPU de consumo: no se indica compatibilidad con GPU de consumo; el despliegue previsto es en NPU ARM.
- Opciones de despliegue: llama.cpp con el backend `ggml-hexagon` (comando de ejemplo en la model card con `--device HTP0 -ngl 99 -ot per_layer_token_embd=CPU`). El engram debe mantenerse en memoria de sistema (`-ot per_layer_token_embd=CPU`) y el resto se descarga a la NPU. Las operaciones no implementadas por el backend caen automáticamente a CPU.
- Latencia y throughput: no disponible; la model card indica que este build aún no se ha ejecutado en hardware Snapdragon y que las cifras se publicarán después.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CTRL-35B-A3B (esta ficha, NPU Q4_0) | 56,4B / 3B | 1M | Apache-2.0 | GGUF para NPU Hexagon |
| Qwen4-35B-A3B (modelo base) | 35B / 3B (denominación) | 1M (según model card) | no disponible en esta ficha | Pesos BF16 y otros formatos |
| CTRL-35B-A3B-Preview (BF16) | 56,4B / 3B | 1M | Apache-2.0 | Pesos BF16 completos |
| CTRL-35B-A3B-GGUF-Preview | 56,4B / 3B | 1M | Apache-2.0 | GGUF de BF16 a 1-bit |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un preview de época 1 (epoch 1) conservado como referencia; no es la versión de release y puede presentar calidad inferior a la publicación final.
- La model card advierte explícitamente de que este build aún no se ha ejecutado sobre hardware Snapdragon; el rendimiento y el consumo reales no están verificados.
- Riesgo de alucinación relevante en tareas históricas: aunque el modelo se orienta a historia documentada, no se garantiza la veracidad de las respuestas y se recomienda verificación humana de las fuentes.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Aunque la ventana nominal es de 1M tokens, el quickstart configura 32.768 tokens; el uso real de contextos muy largos depende de la memoria disponible (64 GB recomendados).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Dependencia de un backend específico (`ggml-hexagon`): las operaciones no implementadas caen a CPU, lo que puede degradar el rendimiento de forma impredecible.
- El engram (20B parámetros en IQ4_NL) debe residir en CPU, lo que condiciona el reparto de memoria y el rendimiento global.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Pesos BF16 completos: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- GGUF de BF16 a 1-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- MLX 4-bit mix: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección CTRL de expedient-ai: https://huggingface.co/expedient-ai
- Backend `ggml-hexagon` de llama.cpp: no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponible
