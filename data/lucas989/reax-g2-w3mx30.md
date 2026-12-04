# Lucas989/reax-g2-w3mx30

## Resumen

Reax-g2-w3mx30 es un modelo de lenguaje publicado por el usuario Lucas989 en Hugging Face bajo el identificador `Lucas989/reax-g2-w3mx30`. Por los tags del repositorio (`gemma4`, `reax`) y el recuento real de parámetros en safetensors, se trata de un modelo de aproximadamente 31.270 millones de parámetros (31,27 B) derivado o construido sobre la familia Gemma 4 de Google. El repositorio no incluye model card con información técnica, de entrenamiento ni de evaluación, por lo que la mayor parte de los datos de esta ficha no está disponible y se limita a lo que puede inferirse del recuento de pesos, el tamaño del repo y los metadatos.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión de 16 bits para un modelo de ~31 B de parámetros (unos 62,5 GB en bf16/fp16), lo que confirma que no se distribuyen cuantizaciones en el propio repo.

Su relevancia es limitada por ahora: cero descargas, cero likes y ausencia total de documentación. Cualquier uso en producción debería ir precedido de una validación empírica propia, ya que no hay benchmarks, ni descripción del dataset, ni confirmación del proceso de alineación (RLHF/DPO) aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags sugieren familia Gemma 4; probable transformer decoder-only, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; pesos en safetensors (probablemente bf16/fp16 por el tamaño del repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (SFT, RLHF o DPO). El tag `gemma4` sugiere que el modelo parte de la familia Gemma 4 de Google, y el tag `reax` parece indicar un linaje o proyecto propio del autor, pero no se aporta ninguna descripción que lo confirme.

El recuento de parámetros (31,27 B) y el tamaño del repositorio (62,6 GB) son compatibles con un transformer decoder-only de ~31 B en bf16, pero no se puede verificar si incorpora innovaciones como atención lineal, decodificación especulativa o mezcla de expertos. Tampoco se documenta si se trata de un fine-tuning, una fusión de pesos o un modelo entrenado desde cero.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de ~31 B, pero no documentada ni verificada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Etiquetas think: la model card no las menciona.

## Casos de uso

Dado que no hay documentación ni evaluaciones publicadas, los casos de uso son hipotéticos y requieren validación previa por parte del equipo que lo adopte:

- Investigación sobre la familia Gemma 4: serviría para estudiar variantes o derivados de la arquitectura Gemma 4 con ~31 B de parámetros, comparando comportamiento frente al modelo base oficial.
- Fine-tuning experimental: al ser un modelo de tamaño medio-grande con licencia Apache 2.0, puede emplearse como base para ajuste supervisado en dominios concretos (legal, médico, técnico), siempre que se valide primero su calidad base.
- Evaluación comparativa interna: útil como punto de comparación en pipelines de evaluación propios frente a otros modelos de ~30 B, dado que no hay benchmarks públicos.
- Generación de texto asistida en entornos controlados: con acceso gated y sin garantías de calidad, solo tendría sentido en prototipos internos donde el equipo pueda medir alucinaciones y sesgos.
- Destilación o compresión: un modelo de 31 B en safetensors puede servir como profesor para destilar modelos más pequeños si su calidad base resulta suficiente tras la validación.
- Despliegue en infraestructura propia con vLLM o TGI: al estar en safetensors, es compatible con servidores de inferencia estándar, lo que facilita pruebas de latencia y throughput en hardware propio antes de decidir su adopción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-65 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se necesitan 80 GB o más por GPU para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 32-35 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantización de 4 bits: en torno a 18-22 GB, viable en una RTX 4090 (24 GB) con contexto limitado; requeriría generar las cuantizaciones GGUF/AWQ/GPTQ por no incluirlas el repo.
- GPU recomendadas: A100 80 GB, H100 80 GB para bf16; A100 40 GB o 2x RTX 4090 para 8 bits; RTX 4090 única para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) solo con cuantización de 4 bits y contexto reducido; en GPUs de 16 GB no es viable sin cuantizaciones agresivas.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras conversión), transformers con accelerate para sharding multi-GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reax-g2-w3mx30 | ~31,27 B | no disponible | Apache 2.0 | Gated en HF | Sin model card ni benchmarks |
| Gemma 2 27B (referencia de familia) | ~27 B | 8K (estándar) | Gemma license | Público en HF | Benchmarks publicados por Google |
| Qwen2.5 32B | ~32,5 B | 128K | Apache 2.0 | Público en HF | Benchmarks y cuantizaciones oficiales |
| Mistral Small 24B | ~24 B | 128K | Apache 2.0 | Público en HF | Benchmarks publicados |

La comparación es orientativa: no hay datos de rendimiento del modelo evaluado, y la referencia a Gemma 4 se basa únicamente en el tag del repositorio, no en documentación oficial.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, sesgos, idiomas ni proceso de alineación.
- Riesgo elevado de alucinación no cuantificado: sin benchmarks ni evaluaciones, no se puede estimar su fiabilidad.
- Sesgos desconocidos: al no especificarse la composición del dataset, no es posible anticipar sesgos de género, raza, idioma o dominio.
- Idiomas no declarados: el campo de idiomas está vacío, por lo que el soporte multilingüe es incierto.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede retrasar la adopción y complica la reproducibilidad.
- Licencia Apache 2.0 declarada, pero conviene verificar que los pesos derivados de Gemma 4 (si es el caso) respeten las condiciones de la licencia original de Google, que puede imponer restricciones adicionales.
- Sin cuantizaciones oficiales: el repo solo contiene safetensors, por lo que el despliegue en hardware de consumo exige generar GGUF/AWQ/GPTQ por cuenta propia.
- Cero adopción comunitaria (0 descargas, 0 likes): no hay evidencia externa de calidad ni de estabilidad.
- No apto para producción sin una evaluación interna exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucas989/reax-g2-w3mx30
- Repositorio de Gemma (familia referenciada por el tag): https://huggingface.co/google
- No se han encontrado papers, blogs, repos ni demos adicionales en la información proporcionada.
