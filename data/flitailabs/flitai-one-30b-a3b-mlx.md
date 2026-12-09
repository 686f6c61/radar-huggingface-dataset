# flitailabs/flitai-one-30b-a3b-mlx

## Resumen

Flitai One 30B-A3B (MLX Mixed-Precision) es un modelo de clasificación de texto y toma de decisiones de un solo paso (system-1) desarrollado por Flitai Labs, diseñado específicamente para ejecutarse en local sobre Apple Silicon mediante la librería MLX. Se construye sobre una arquitectura MoE dispersa de tipo `qwen3_moe` con 30.532.122.624 parámetros totales y aproximadamente 3.300 millones de parámetros activos por token, de los cuales todos los expertos MoE (128 expertos) permanecen congelados en cuantización de 4 bits mientras las 192 matrices de proyección de atención se fusionan en BF16 nativo.

El modelo resuelve un problema concreto de las pasarelas de IA y orquestadores de agentes: evaluar seguridad de contenido, enrutado de intención, dificultad de consulta y predicados de dominio en cada petición sin generar prosa ni JSON frágil. Frente a LLM de chat generalistas que consumen entre 500 ms y 2 s o más y cientos de tokens, Flitai One calcula probabilidades calibradas en un único forward pass sobre tokens de opción (A–Z, 0–9 o 是/否), eliminando la sobrecarga de cadena de pensamiento (chain-of-thought).

Es relevante ahora porque ofrece un motor de decisión bilingüe (chino e inglés) que cabe en 17,22 GiB de memoria unificada, con una latencia p50 de 94–146 ms en un Apple M4 Max y una licencia Apache 2.0 permisiva para uso comercial. La ventana de contexto declarada es de 256K tokens, lo que lo sitúa como una alternativa local viable a clasificadores en la nube para despliegues con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (`qwen3_moe`) con fusión de precisión mixta |
| Parametros totales | 30.532.122.624 |
| Parametros activos | ~3.3B (3.300 millones) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16 en atención (192 matrices de proyección) + 4-bit en 128 expertos MoE; repo MLX de precisión mixta |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repo ocupa 18,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) dispersa: 30,5B parámetros totales con unos 3,3B activos por token, distribuidos en 128 expertos MoE y 48 bloques de atención. La innovación técnica central es la "fusión de precisión mixta con deriva cero" (zero-drift mixed-precision fusion): se aplicó un ajuste fino con LoRA solo en atención (Attention-Only LoRA) sobre los 48 bloques de atención mientras los 128 expertos MoE permanecían congelados en 4 bits, y posteriormente se fusionaron las 192 matrices de proyección de atención en BF16 nativo para obtener inferencia bit-exacta con 0,00 pp de deriva de fusión.

El ajuste mantiene el conocimiento del mundo y la generalización zero-shot bilingüe al no modificar los expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada. La capacidad distintiva es el cálculo de probabilidades calibradas en un único forward pass sobre tokens de opción, lo que evita la generación autorregresiva y la sobrecarga de cadena de pensamiento.

## Capacidades

- Clasificación multietiqueta y binaria (`choice`): enrutado de intención, análisis de sentimiento, clasificación de tema y atribución de sesión.
- Guardia de seguridad de contenido (`predicate` / `noul`, modo seguridad): moderación de riesgo bilingüe con 98,3 % de recall y 0,0 % de FPR en pruebas benignas declaradas por el autor.
- Predicados de negocio generales (`predicate` / `noul`, modo general): evaluación sí/no zero-shot agnóstica al dominio.
- Puntuación de probabilidad calibrada en un solo token (1-token calibrated probability scoring) sobre opciones A–Z, 0–9 o 是/否.
- Comprensión bilingüe chino-inglés, incluyendo sarcasmo y generalización zero-shot.
- Razonamiento de conocimiento del mundo preservado gracias a los expertos MoE congelados.
- Sin modo de pensamiento (thinking mode): el diseño elimina explícitamente la cadena de pensamiento para minimizar latencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Moderación de contenido en pasarelas de IA: el modelo evalúa riesgo en cada petición con 98,3 % de recall y 0,0 % de FPR en pruebas benignas, integrándose como guardrail previo a un LLM generativo para bloquear contenido inseguro sin coste de generación.
- Enrutado de intención en orquestadores de agentes: clasifica la consulta entrante entre múltiples intenciones (`choice`) en un único forward pass de 94–146 ms, seleccionando el agente o herramienta adecuada sin latencia de cadena de pensamiento.
- Análisis de sentimiento en producción: clasificación zero-shot con 95 % de accuracy en SST-2 (subconjunto de 200 muestras) y ECE de 0,039, adecuada para paneles de opinión o triaje de tickets.
- Clasificación temática de noticias: 85 % de accuracy zero-shot en AG News, útil para agregadores de contenido o sistemas de recomendación que necesitan etiquetar artículos en tiempo real.
- Verificación de predicados de negocio: evaluación sí/no zero-shot (por ejemplo, "¿el usuario cumple la política X?") sin entrenamiento específico, útil en sistemas de cumplimiento y filtrado de leads.
- Clasificación de noticias en chino: 59 % de accuracy y 59,8 % de macro-F1 en TNews (15 clases), aplicable a pipelines de contenido en chino donde se requiere etiquetado rápido en local.
- Inferencia de lenguaje natural (NLI): 81,5 % de accuracy en MNLI, para detección de contradicciones en bases de conocimiento o verificación de hechos.
- Despliegue local con privacidad: al caber en 17,22 GiB de memoria unificada en un Mac, permite clasificar datos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificación de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | Accuracy | 95,0 % |
| Clasificación de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | ECE | 0,039 |
| Clasificación temática zero-shot | AG News (subconjunto de 200 muestras, test) | Accuracy | 85,0 % |
| Inferencia de lenguaje natural zero-shot | MNLI (subconjunto de 200 muestras, validation_matched) | Accuracy | 81,5 % |
| QA booleana zero-shot | BoolQ (subconjunto de 200 muestras, validation) | Accuracy | 89,5 % |
| Clasificación de noticias en chino (15 clases) | TNews (subconjunto de 300 muestras, validation) | Accuracy | 59,0 % |
| Clasificación de noticias en chino (15 clases) | TNews (subconjunto de 300 muestras, validation) | Macro-F1 | 59,8 % |

El autor declara además un 87,75 % de media zero-shot en el conjunto `universal4` y una latencia p50 de 94–146 ms en Apple M4 Max. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,22 GiB para el repo MLX de precisión mixta (BF16 en atención + 4-bit en MoE); el repo ocupa 18,6 GB en disco.
- GPU recomendadas: Apple Silicon (M-series) con MLX; el autor reporta Apple M4 Max como referencia de latencia (94–146 ms p50). Para la variante CUDA del mismo modelo existe `flitailabs/flitai-one-30b-a3b-fp8` (FP8, ~29,9 GiB) para vLLM/SGLang en NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente (17,22 GiB); no se especifican requisitos para GPU NVIDIA de consumo en esta variante MLX.
- Opciones de despliegue: MLX (librería nativa de este repo); para CUDA, vLLM o SGLang con la variante FP8; para CPU/Metal/CUDA portátil, la familia incluye variantes GGUF (`Q8_0` / `Q4_K_M`) mediante llama.cpp u Ollama, aunque para el modelo de 1.7B, no para el de 30B.
- Latencia y throughput: p50 de 94–146 ms en Apple M4 Max según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flitai One 30B-A3B MLX (este) | 30,5B totales / 3,3B activos | 256K | BF16 atención + 4-bit MoE | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| Flitai One 30B-A3B FP8 | 30,5B totales / 3,3B activos | 256K | FP8 E4M3 blockwise | Apache 2.0 | Hugging Face (vLLM/SGLang, CUDA) |
| Flitai One 1.7B Turbo MLX | 1,7B | 40K | 8-bit MLX | Apache 2.0 | Hugging Face (MLX) |
| Flitai One 1.7B Turbo GGUF | 1,7B | 40K | GGUF Q8_0 / Q4_K_M | Apache 2.0 | Hugging Face (llama.cpp/Ollama) |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada para establecer una comparación de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo bilingüe entrenado mayoritariamente en chino e inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: aunque el diseño de clasificación de un solo token reduce la generación libre, las probabilidades calibradas pueden estar mal calibradas fuera de las distribuciones de entrenamiento (ECE de 0,039 solo reportado en SST-2).
- Limitaciones de contexto o idioma: solo chino e inglés declarados; la ventana de 256K es la teórica del modelo base, no se aportan pruebas de rendimiento en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los benchmarks declarados no están verificados de forma independiente (`verified: false` en el model-index).
- Caveats para producción: los resultados de benchmarks se basan en subconjuntos pequeños (200–300 muestras), por lo que la varianza es alta; la latencia reportada es específica de Apple M4 Max y no se extrapola a otros chips; el modelo está orientado a clasificación y decisión, no a generación de texto libre.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta, lo que indica adopción temprana y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Variante CUDA FP8: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante 1.7B Turbo MLX: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Variante 1.7B Turbo FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Variante 1.7B Turbo GGUF: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
