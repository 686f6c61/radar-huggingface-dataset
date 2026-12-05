# aaaalex111/DFlux-Qwen3-4B

## Resumen

DFlux-Qwen3-4B es un modelo borrador (draft model) de decodificación especulativa publicado por el usuario aaaalex111, diseñado específicamente para acelerar la inferencia de Qwen/Qwen3-4B. No es un modelo de lenguaje autónomo: requiere el modelo objetivo Qwen3-4B para compartir embeddings, cabeza de salida y verificación durante el rechazo de muestras. Su función es proponer bloques de tokens candidatos que el modelo objetivo valida en paralelo, reduciendo el número de pasos de decodificación secuencial.

La arquitectura DFlux combina un backbone híbrido SWA-GQA (5 capas de atención de ventana deslizante seguidas de 1 capa de atención completa GQA) con convolución local por bloques, un módulo Residual Corrector que aplica correcciones residuales predecesor-sucesor sobre los 16 candidatos principales y supervisión jerárquica que combina KL forward para cobertura de candidatos con pérdida D-PAL para optimizar la longitud de aceptación a nivel de bloque. Fue entrenado con el framework LEGOSpec sobre 1,4 millones de muestras regeneradas por Qwen3-4B a temperatura 1.

El checkpoint pesa 2,5 GB y contiene 632.360.192 parámetros en safetensors, coherente con un modelo borrador de tamaño reducido frente a los 4B del objetivo. Su relevancia radica en las longitudes medias de aceptación reportadas (hasta 6,47 en GSM8K con bloque de 8), que se traducen directamente en aceleración de la generación sin alterar la distribución del modelo objetivo gracias al muestreo por rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone híbrido SWA-GQA (5 capas sliding-window attention + 1 capa GQA full-attention) con convolución local por bloques, más Residual Corrector sobre top-16 candidatos |
| Parametros totales | 632.360.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlux es un modelo borrador para decodificación especulativa, no un modelo generativo independiente. Su backbone híbrido alterna cinco capas de atención de ventana deslizante (SWA) con una capa de atención completa con GQA, y cada capa incorpora una convolución agrupada local por bloques que preserva dependencias dentro del bloque tanto en contextos cortos como largos, acotando el crecimiento del KV cache histórico. Sobre la salida del backbone, el Residual Corrector (R-Corrector) calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos principales, manteniendo los logits base de vocabulario completo para preservar exactamente la distribución del modelo objetivo bajo muestreo por rechazo.

El entrenamiento usó 1,4 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2 y 200K de WildChat. Los prompts se conservaron y las respuestas se regeneraron con Qwen/Qwen3-4B a temperatura 1. Se entrenó durante 6 épocas en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01). La supervisión es jerárquica: KL forward sobre el backbone para cobertura de candidatos y pérdida D-PAL sobre la salida final para optimizar directamente la longitud de aceptación a nivel de bloque. El framework de entrenamiento es LEGOSpec, descrito en el artículo arXiv 2611.33004.

## Capacidades

- Generación especulativa de tokens candidatos para Qwen/Qwen3-4B mediante bloques de tamaño 8.
- Aceleración de decodificación con preservación exacta de la distribución del modelo objetivo gracias al muestreo por rechazo.
- Manejo de contextos largos: evaluado con entradas de 32K-64K tokens en LongBench-v2 (MD-QA, L-ICL, SD-QA) y SWE-bench.
- Rendimiento destacado en dominios de código (MBPP, LiveCodeBench, SWE-bench) y matemáticas (GSM8K, MATH-500).
- Integración con SGLang para servir y con scripts de evaluación del repositorio LEGOSpec.
- No soporta tool calling, agentes ni capacidades multimodales por sí mismo; hereda las del modelo objetivo Qwen3-4B.

## Casos de uso

- Aceleración de inferencia en producción de Qwen3-4B: desplegar DFlux como borrador junto al objetivo en SGLang para reducir la latencia de generación aprovechando longitudes de aceptación de 4-6 tokens por paso en tareas de chat y matemáticas.
- Servicio de generación de código de baja latencia: con aceptación media de 5,74 en MBPP y 4,95 en LiveCodeBench, es adecuado para asistentes de autocompletado donde el coste por token generado es crítico.
- Razonamiento matemático interactivo: la aceptación de 6,47 en GSM8K y 6,35 en MATH-500 lo hace idóneo para entornos de tutoría o resolución de problemas con Qwen3-4B como motor.
- Procesamiento de documentos largos: soporta entradas de 32K-64K tokens en las evaluaciones, útil para pipelines de resumen o QA sobre contratos, informes o código fuente extenso.
- Evaluación de agentes sobre repositorios: su rendimiento en SWE-bench (4,08 de aceptación) permite acelerar bucles agénticos de edición de código que consumen muchos tokens.
- Atención al cliente automatizada: al acelerar las respuestas de Qwen3-4B en conversaciones multi-turno, reduce el coste computacional por sesión manteniendo la calidad del modelo objetivo.
- Investigación en decodificación especulativa: sirve como referencia reproducible del framework LEGOSpec para comparar estrategias de draft (DFlash, DSpark, DLite) con métricas de aceptación estandarizadas.

## Benchmarks y rendimiento

Longitud media de aceptación (τ) a T = 1, bloque de 8 (DFlash2 mantiene bloque nativo de 9), longitud máxima de generación de 1.024 tokens, muestreo por rechazo, media de 5 semillas aleatorias.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,23 | 3,75 | 5,63 | 5,32 | 4,77 | 3,97 | 2,14 | 2,52 | 2,50 | 1,58 |
| DFlash2 | 3,25 | 3,88 | 5,87 | 5,64 | 4,83 | 3,89 | 3,12 | 3,45 | 3,17 | 2,96 |
| DSpark | 3,57 | 3,89 | 6,04 | 5,61 | 5,12 | 4,30 | 2,42 | 2,75 | 2,67 | 2,24 |
| DLite | 3,56 | 3,88 | 6,12 | 5,98 | 5,14 | 4,04 | 2,74 | 3,11 | 2,98 | 3,03 |
| DFlux (este modelo) | 4,03 | 4,39 | 6,47 | 6,35 | 5,74 | 4,95 | 3,60 | 3,81 | 3,63 | 4,08 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo en la información disponible; las métricas anteriores miden exclusivamente eficiencia de aceptación del borrador.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,5 GB en safetensors; en bfloat16 requiere aproximadamente 1,3 GB solo para pesos del borrador, más el modelo objetivo Qwen3-4B (unos 8 GB en bf16) y el KV cache compartido.
- GPU recomendadas: el entrenamiento se realizó en 16 NVIDIA H800; para inferencia basta una GPU con al menos 10-12 GB de VRAM combinando objetivo y borrador en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) ejecutando Qwen3-4B en bf16 o cuantizado.
- Opciones de despliegue: SGLang (soporte oficial vía LEGOSpec), scripts de evaluación del repositorio LEGOSpec y el ejemplo con `transformers` + `legospec` de la model card. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles de forma absoluta; la aceleración esperada es proporcional a la longitud de aceptación (τ de 4-6 tokens por paso en la mayoría de tareas), lo que en la práctica puede traducirse en un factor de 2-4x sobre la decodificación autoregresiva, aunque el dato exacto depende del hardware y del tamaño de bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | τ medio (GSM8K/MBPP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlux-Qwen3-4B | 632M | no disponible (evaluado a 32K-64K) | 6,47 / 5,74 | apache-2.0 | Hugging Face, 142 descargas |
| DLite | no disponible | no disponible | 6,12 / 5,14 | no disponible | referencia en el paper LEGOSpec |
| DSpark | no disponible | no disponible | 6,04 / 5,12 | no disponible | referencia en el paper LEGOSpec |
| DFlash2 | no disponible | no disponible | 5,87 / 4,83 | no disponible | referencia en el paper LEGOSpec |

DFlux supera a las tres alternativas del framework LEGOSpec en todas las tareas evaluadas, con la mayor ventaja en SWE-bench (4,08 frente a 3,03 de DLite) y en los benchmarks de contexto largo MD-QA, L-ICL y SD-QA.

## Limitaciones y advertencias

- No es un modelo autónomo: sin Qwen/Qwen3-4B no puede generar texto; requiere compartir embeddings, cabeza de salida y verificación.
- Dependencia del framework LEGOSpec y de SGLang para el despliegue; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Los benchmarks publicados miden longitud de aceptación, no calidad de generación; la calidad final es la de Qwen3-4B y sus sesgos y alucinaciones se heredan íntegramente.
- No se documentan idiomas soportados ni comportamientos específicos por idioma; el rendimiento multilingüe dependerá del modelo objetivo.
- El repositorio tiene 142 descargas y 0 likes, con autoría individual (aaaalex111) y no verificación por parte del equipo de Qwen; conviene validar el checkpoint antes de usarlo en producción.
- La licencia apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-4B.
- El artículo referenciado (arXiv 2611.33004) y el repositorio LEGOSpec son la fuente de las métricas; no se han publicado evaluaciones independientes del checkpoint.
- No se especifican tipos de cuantización soportados; la cuantización del borrador podría degradar la tasa de aceptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaalex111/DFlux-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Artículo LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Checkpoint de referencia citado en la model card: https://huggingface.co/SJTU-DAI-Sys/Qwen3-4B-DFlux
