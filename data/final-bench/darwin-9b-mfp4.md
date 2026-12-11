# FINAL-Bench/Darwin-9B-MFP4

## Resumen

Darwin-9B-MFP4 es una cuantización de precisión mixta en FP4 del modelo Darwin-9B-Opus, desarrollada por FINAL-Bench. El modelo base procede de un proceso de fusión evolutiva dentro de la familia Qwen3.5 de Alibaba y emplea la arquitectura híbrida Qwen3_5ForConditionalGeneration, que combina atención completa con bloques de atención lineal. Esta versión cuantizada aplica la estrategia MFP4 (Mixed FP4) mediante NVIDIA ModelOpt, comprimiendo únicamente las capas MLP a NVFP4 mientras preserva en BF16 la atención, las proyecciones de entrada y salida y las LayerNorms.

El modelo resuelve un problema concreto de despliegue: reducir el coste de memoria y aumentar el throughput sin degradar las rutas de coordinación del transformer, que son las más sensibles a la cuantización. Frente a una cuantización uniforme de 4 bits, MFP4 aísla el ruido numérico en las capas que lo toleran (las MLP) y mantiene la precisión completa en la atención, donde pequeñas perturbaciones se propagan a lo largo del contexto y fragmentan las cadenas de razonamiento.

Con 8.953.803.264 parámetros totales y un tamaño en disco de aproximadamente 11 GB (frente a los 19 GB del base en BF16), el modelo está pensado para servir en hardware NVIDIA Blackwell (B200, RTX 5090) con aceleración nativa de GEMM en NVFP4. Su licencia Apache 2.0 y su compatibilidad con vLLM lo hacen relevante para equipos que necesitan un modelo de razonamiento de ~9B con requisitos de VRAM reducidos. Los idiomas declarados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida (atención completa + atención lineal), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MFP4: MLP/FFN en NVFP4 (4 bits, grupos de 16 con escalas FP8); atención Q/K/V/O, bloques de atención lineal, LM head, embeddings y LayerNorms en BF16 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 11,0 GB) |

## Arquitectura y entrenamiento

El modelo base Darwin-9B-Opus se construye mediante fusión evolutiva (evolutionary merge) a través de la familia Qwen3.5, heredando la arquitectura híbrida de esta última: una combinación de capas de atención completa y bloques de atención lineal con estado recurrente. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta ficha es la estrategia de cuantización MFP4, implementada con NVIDIA ModelOpt. En lugar de aplicar un único ancho de bits a todos los pesos, se asigna precisión por región funcional: las capas MLP, que concentran la mayor parte de los parámetros y cuyo cómputo es local y paralelo, se comprimen a NVFP4; la atención, los bloques lineales, el LM head, los embeddings y las LayerNorms permanecen en BF16. NVFP4 es el formato de coma flotante de 4 bits con microbloques de 16 elementos y escalas en FP8 de NVIDIA, que ofrece mayor exactitud numérica que INT4 al mismo ancho de bits y aceleración nativa en tensor cores de segunda generación FP4 en Blackwell. El resultado es un ahorro de memoria de clase FP4 en el grueso del modelo con un comportamiento de atención equivalente a BF16.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos (etiquetas think según la model card).
- Razonamiento matemático y resolución de problemas, heredado del linaje Qwen3.5.
- Procesamiento de imagen y texto: la arquitectura base es de tipo image-text-to-text, aunque la información disponible no detalla el módulo de visión de esta variante cuantizada.
- Soporte multilingüe limitado a inglés y coreano según los metadatos declarados.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Integración con tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente autónomo: no confirmadas en la información disponible.

## Casos de uso

- Servicio de razonamiento en producción sobre Blackwell: desplegar el modelo con vLLM 0.19 o superior usando el backend `modelopt_fp4` para aprovechar los GEMM en NVFP4 en B200 o RTX 5090, obteniendo el throughput de FP4 en las capas MLP sin sacrificar la calidad de la atención.
- Asistente conversacional multilingüe inglés-coreano: el modelo cubre ambos idiomas declarados y puede gestionar diálogos multi-turno; conviene validar la longitud de contexto real antes de fijar políticas de truncado.
- Razonamiento con trazas explícitas: útil en pipelines que necesitan cadenas de razonamiento auditables (por ejemplo, verificación de respuestas o generación de explicaciones paso a paso) gracias a las etiquetas think.
- Reducción de costes de inferencia en clústeres con GPU de gama alta: al ocupar aproximadamente 11 GB en disco frente a los 19 GB del base en BF16, permite mayor densidad de instancias por GPU y menor huella de memoria en el servidor de inferencia.
- Evaluación comparativa de estrategias de cuantización: sirve como referencia para medir el impacto de MFP4 frente a cuantizaciones uniformes de 4 bits en tareas de razonamiento de contexto largo.
- Prototipado en estaciones de trabajo con RTX 5090: el modelo cabe con holgura en la VRAM de una GPU consumer de la generación Blackwell, lo que facilita ciclos de iteración locales antes de pasar a despliegue en B200.
- Fine-tuning o adaptación ligera sobre el modelo cuantizado: no recomendado de forma directa; para ajuste fino conviene partir del base Darwin-9B-Opus en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas de esta variante cuantizada frente al base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB de pesos en disco; en VRAM se requiere espacio adicional para caché KV y activaciones, por lo que conviene reservar entre 14 y 16 GB como mínimo orientativo (estimación, no dato del autor).
- GPU recomendadas: NVIDIA B200 y RTX 5090 para aceleración nativa NVFP4; el modelo puede ejecutarse en otras GPU compatibles con vLLM, pero sin las ventajas de throughput de los tensor cores FP4.
- GPU consumer: sí cabe en RTX 5090 (Blackwell). En generaciones anteriores (Ada, Ampere) la viabilidad depende del soporte del backend `modelopt_fp4` en vLLM y de la emulación del formato, con menor rendimiento.
- Opciones de despliegue: vLLM ≥ 0.19 con `--quantization modelopt_fp4`; TensorRT-LLM; el stack de inferencia de NVIDIA en general. No se menciona soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-9B-MFP4 | 8,95B | no disponible | MFP4 (MLP NVFP4, atención BF16) | Apache 2.0 | Hugging Face, vLLM |
| Darwin-9B-Opus (base) | 8,95B | no disponible | BF16 (~19 GB) | Apache 2.0 | Hugging Face |
| Cuantización uniforme de 4 bits del mismo base | 8,95B | no disponible | 4 bits en todas las capas | Apache 2.0 | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 requiere hardware Blackwell para aprovechar su aceleración; en GPU sin soporte nativo el rendimiento puede degradarse respecto al base en BF16.
- El backend `modelopt_fp4` exige vLLM ≥ 0.19; versiones anteriores no cargarán los pesos correctamente.
- Solo se declaran inglés y coreano como idiomas soportados; el rendimiento en castellano no está garantizado.
- No se ha publicado información sobre sesgos, tasa de alucinación ni evaluaciones de seguridad de esta variante.
- La longitud de contexto no está documentada, lo que impide planificar políticas de truncado o recuperación en tareas de contexto largo.
- El ajuste fino directo sobre pesos cuantizados en NVFP4 no es una ruta soportada por el autor; para entrenamiento debe usarse el base en BF16.
- Aunque la arquitectura base es image-text-to-text, no se confirma que esta variante conserve capacidades de visión funcionales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de los componentes del linaje Qwen3.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-9B-MFP4
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Paper referenciado: arxiv:2605.14386
- NVIDIA ModelOpt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Familia POCKET (Darwin-35B-ZTC-ColdWeight): https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET del 35B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Demo en CPU: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- POCKET-35B GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-KR MLX: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
