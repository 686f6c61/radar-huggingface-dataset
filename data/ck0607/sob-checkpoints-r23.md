# CK0607/sob-checkpoints-r23

## Resumen

`CK0607/sob-checkpoints-r23` es un repositorio de checkpoints experimentales publicados en Hugging Face por el usuario CK0607, que agrupa varias exportaciones independientes de un modelo identificado en la model card como "Qwen3.5". El repositorio no contiene un modelo único, sino tres carpetas con pesos en formato `safetensors` que deben seleccionarse individualmente tras la descarga: `S4-R23-9b-compact-v2-step150-merged`, `S4-R23-9b-compact-v2` y `S4-R23-9b-fresh-q9b-step300-merged`.

El autor lo declara explícitamente como material de investigación, sin evaluación de rendimiento ni idoneidad para producción. El nombre de las carpetas sugiere variantes de aproximadamente 9.000 millones de parámetros ("9b"), con pasos de entrenamiento concretos (step150, step300) y al menos una versión fusionada ("merged"). El repositorio ocupa 54,7 GB y no cuenta con descargas ni likes en el momento de la consulta.

Su relevancia es limitada pero real para quien investigue checkpoints intermedios de la familia Qwen3.5 o quiera reproducir experimentos de fusión de pesos; no obstante, la ausencia de model card técnica, licencia declarada y benchmarks obliga a tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "Qwen3.5", sin detallar arquitectura) |
| Parametros totales | no disponible (los nombres de carpeta sugieren ~9B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un `model.safetensors` por carpeta, con `SHA256SUMS` para verificación) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. El único indicio es la referencia a "Experimental Qwen3.5 model checkpoints", lo que apunta a la familia Qwen3.5 de Alibaba, pero no se confirma si se trata de un transformer denso, un MoE o una variante híbrida. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

Los nombres de las carpetas aportan pistas sobre el proceso experimental: `S4-R23` parece identificar una ejecución o ronda concreta; `compact-v2` y `fresh-q9b` sugieren configuraciones distintas de inicialización o compactación; `step150` y `step300` indican checkpoints intermedios de entrenamiento; y el sufijo `merged` indica que los pesos de algún adaptador o rama se han fusionado en el modelo base. No hay información sobre método de fusión, hiperparámetros ni datos utilizados.

## Capacidades

- Generación de texto: asumible por tratarse de un modelo de la familia Qwen, aunque no está verificado en la model card.
- Razonamiento, código y matemáticas: no disponible; no hay evaluación publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación de checkpoints intermedios: comparar el comportamiento de `step150` frente a `step300` para estudiar dinámicas de entrenamiento o saturación de pérdida en modelos de ~9B.
- Estudio de fusión de pesos: analizar las diferencias entre las variantes `merged` y no fusionadas (`S4-R23-9b-compact-v2` frente a `S4-R23-9b-compact-v2-step150-merged`) para evaluar el efecto de la fusión sobre perplejidad y generación.
- Reproducibilidad de experimentos: el archivo `SHA256SUMS` permite verificar la integridad de los pesos en pipelines de investigación reproducibles.
- Punto de partida para fine-tuning experimental: usar una de las carpetas como base para ajuste supervisado en dominios concretos, siempre que se resuelva antes la licencia.
- Evaluación interna de calidad: ejecutar baterías propias (MMLU, HumanEval, GSM8K) sobre cada checkpoint para caracterizar su rendimiento antes de cualquier uso derivado.
- Docencia y formación: ilustrar en cursos o talleres cómo se estructura un repositorio multi-checkpoint con verificación de integridad, sin implicar uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (asumiendo ~9B parámetros y sin cuantización publicada): en FP16/BF16, en torno a 18-20 GB solo de pesos, más overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits (no publicadas, habría que generarlas) bajaría a ~9-10 GB y ~5-6 GB respectivamente.
- GPU recomendadas: para BF16 sin cuantizar, A100 40GB, H100 80GB o L40S 48GB; para cuantización 4/8 bits, RTX 4090 24GB o RTX 3090 24GB son suficientes.
- Cabe en consumer GPU: sí, en RTX 4090/3090 si se cuantiza a 8 o 4 bits; en BF16 completo requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama siempre que los pesos se conviertan a los formatos correspondientes (GGUF para llama.cpp/Ollama); el repositorio solo ofrece safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `CK0607/sob-checkpoints-r23` | ~9B (inferido del nombre) | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoints experimentales sin evaluar |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 (variantes abiertas) | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |
| Mistral 7B Instruct v0.3 | 7,2B | 32K | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |

La comparativa es aproximada: el repositorio no declara tamaño ni licencia, por lo que la categoría "~9B" es una inferencia del nombre de las carpetas. Frente a los modelos oficiales citados, este repositorio carece de documentación, benchmarks y licencia explícita.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, no se puede asumir permiso para uso comercial ni redistribución; en la práctica, la ausencia de licencia equivale a "todos los derechos reservados" por defecto.
- Estado experimental: el propio autor advierte de que son checkpoints de investigación y que no se ha evaluado su idoneidad para producción.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares; cualquier afirmación sobre calidad sería especulativa.
- Sin model card técnica: no se detallan arquitectura, datos de entrenamiento, contexto máximo ni idiomas.
- Riesgo de alucinación desconocido: al no haber evaluación, no se puede estimar.
- Sesgos desconocidos: sin información sobre el dataset de entrenamiento, no se pueden caracterizar sesgos.
- Ambigüedad de uso: el repositorio contiene tres carpetas con pesos distintos; es imprescindible seleccionar la correcta y no mezclar archivos entre ellas.
- Tamaño del repositorio (54,7 GB): la descarga completa es costosa; conviene descargar solo la carpeta deseada.
- Fecha de creación futura en los metadatos (2026-12-15): conviene verificar la autenticidad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CK0607/sob-checkpoints-r23
- Archivo de verificación de integridad: `SHA256SUMS` dentro del propio repositorio.
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
