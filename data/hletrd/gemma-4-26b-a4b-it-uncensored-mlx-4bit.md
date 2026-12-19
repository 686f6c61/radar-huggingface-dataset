# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` es una cuantizacion en 4 bits para MLX (Apple Silicon) del modelo `google/gemma-4-26B-A4B-it`, una variante Mixture-of-Experts de la familia Gemma 4 de Google DeepMind. El autor, hletrd, aplica un proceso de "abliteration" sobre los pesos de la version instruct y elimina los codificadores de vision y audio, dejando un modelo exclusivamente de texto orientado a `mlx-lm`.

El resultado pesa 14,671 GB en el repositorio y reduce la tasa de rechazo en HarmBench del 95,0 % del modelo base al 2,0 %, a cambio de una divergencia KL media de 0,0823 frente al modelo abliterado en BF16. Es relevante para desarrolladores que necesitan ejecutar un modelo MoE de gama 26B en Macs con memoria unificada limitada y sin las restricciones de rechazo del modelo original.

No se dispone de datos publicados sobre idiomas soportados ni sobre el numero exacto de parametros activos del checkpoint cuantizado; la informacion disponible proviene de la model card y de la ficha del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Gemma 4, atencion hibrida (sliding window local + global) |
| Parametros totales | 26B (segun el identificador del modelo base; no verificado en el checkpoint) |
| Parametros activos | A4B, aproximadamente 4B activos por token (segun el identificador del modelo base) |
| Longitud de contexto | 256K tokens (modelos medianos de Gemma 4, segun la model card del base) |
| Tipos de cuantizacion | 4 bits MLX (por debajo de 4,5 bpw); existe variante MLX 8bit del mismo autor |
| Idiomas soportados | no disponible (Gemma 4 declara soporte en mas de 140 idiomas, pero la ficha del checkpoint no lo detalla) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y MoE. Emplea un mecanismo de atencion hibrida que intercala atencion local con ventana deslizante y atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. El modelo es multimodal en su version original (texto, imagen y video; audio solo en las variantes E2B, E4B y 12B), pero este checkpoint elimina los codificadores de vision y audio.

Sobre el checkpoint base se aplica una abliteration que reduce la tasa de rechazo en HarmBench de 190/200 (95,0 %) a 4/200 (2,0 %), manteniendo 0/50 en XSTest y 2,0 % en Alpaca, con una divergencia KL de 0,0823 frente al base en BF16 y una puntuacion de sanidad de 5/5. Posteriormente se cuantiza a 4 bits para MLX (por debajo de 4,5 bpw), lo que introduce una KL media adicional de 0,85096 y una KL de chat de 0,94190 frente al modelo abliterado en BF16, con un Top-1 del 71,36 % y 7/7 respuestas correctas en la evaluacion de precision. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`), con soporte nativo del rol `system` en el modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think), segun la model card de Gemma 4.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores, con soporte nativo de function calling en el modelo base.
- Capacidades multilingues: el modelo base declara mas de 140 idiomas; el checkpoint no especifica cuales conserva tras la abliteration y la cuantizacion.
- Contexto largo de hasta 256K tokens en los modelos medianos de la familia.
- Sin capacidades de vision ni audio: los codificadores correspondientes fueron eliminados en este checkpoint.
- Comportamiento "uncensored": tasa de rechazo muy reducida en prompts de HarmBench (2,0 % frente al 95,0 % del base).

## Casos de uso

- Generacion de texto local en Mac con memoria unificada limitada: el checkpoint ocupa 14,671 GB en 4 bits y se ejecuta con `mlx-lm` en Apple Silicon, lo que permite inferencia de un MoE de 26B en equipos de 16-24 GB de memoria unificada.
- Atencion al cliente automatizada: el contexto de 256K tokens del modelo base permite gestionar conversaciones multi-turno con historiales extensos y documentos de referencia largos.
- Generacion de codigo en pipelines de desarrollo: el soporte nativo de function calling y las mejoras en benchmarks de codigo del modelo base lo hacen adecuado para asistentes de programacion integrados en editores y CI/CD.
- Agentes autonomos multi-paso: la combinacion de razonamiento con modos de pensamiento configurables y tool calling permite construir flujos agenticos que planifican y ejecutan llamadas a herramientas.
- Investigacion sobre seguridad y alineacion: la abliteration documentada (con metricas de rechazo y KL) convierte este checkpoint en una referencia util para estudiar el efecto de la eliminacion de rechazos sobre el comportamiento del modelo.
- Evaluacion de cuantizacion: el autor publica metricas de precision por tamano (KL media, KL de chat, Top-1) que permiten comparar 4 bits frente a 8 bits en tareas reales de chat y texto.
- Prototipado de asistentes conversacionales sin restricciones de contenido en entornos de investigacion controlados, donde la tasa de rechazo reducida evita respuestas evasivas en dominios sensibles pero legitimos.

## Benchmarks y rendimiento

Datos de abliteration publicados en la model card:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

Datos de precision de cuantizacion (evaluados en NVIDIA GB10, bf16, frente al abliterado BF16):

| Cuantizacion | Tamano | KL media | KL de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 14,671 GB | 0,85096 | 0,94190 | 71,36 % | 7/7 |
| MLX 8bit | 26,811 GB | 0,49104 | 0,44389 | 78,50 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,671 GB de pesos en 4 bits; con overhead de ejecucion de `mlx-lm` se recomienda al menos 16-18 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra) con memoria unificada suficiente; el formato MLX no es compatible con GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en Macs con 16 GB o mas de memoria unificada; no aplica a GPU de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con instalacion via `pip install -U mlx-lm`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` | 26B totales / ~4B activos | 256K (base) | MLX 4bit | apache-2.0 | Abliterado, solo texto, 14,671 GB |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` | 26B totales / ~4B activos | 256K (base) | MLX 8bit | apache-2.0 | Abliterado, solo texto, 26,811 GB, mejor KL (0,49104) |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos | 256K | safetensors (BF16) | Apache 2.0 | Modelo base oficial, multimodal, tasa de rechazo 95,0 % en HarmBench |

No se dispone de datos comparativos con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base (HarmBench del 95,0 % al 2,0 %), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; requiere salvaguardas externas en produccion.
- La cuantizacion a 4 bits introduce una divergencia KL media de 0,85096 y un Top-1 del 71,36 %, notablemente peor que la variante 8bit (KL 0,49104, Top-1 78,50 %); para tareas de precision se recomienda la version 8bit.
- El checkpoint elimina los codificadores de vision y audio, por lo que no puede procesar imagenes, video ni audio a pesar de que el modelo base es multimodal.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 con CUDA.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad para este checkpoint; la cuantizacion agresiva puede incrementarlo.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base Gemma 4 remite a la licencia de Gemma 4 de Google; conviene verificar la compatibilidad para uso comercial.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni mantenimiento demostrado.
- No se especifican los idiomas conservados tras la abliteration y la cuantizacion, aunque el modelo base declara mas de 140.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
