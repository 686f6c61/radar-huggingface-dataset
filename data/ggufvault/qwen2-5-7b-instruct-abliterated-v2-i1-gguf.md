# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF

## Resumen

`ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF` es una cuantización en formato GGUF del modelo `huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2`, que a su vez deriva de `Qwen/Qwen2.5-7B-Instruct` de Alibaba Cloud. El modelo original ha sido sometido a una técnica de "abliteration" que elimina selectivamente las direcciones de activación asociadas al rechazo, de modo que el modelo responde a solicitudes que la versión instruct estándar rechazaría. Esta versión concreta la publica el usuario ggufvault y emplea cuantizaciones no lineales de tipo `IQ4_NL` e `IQ4_XS` generadas con llama.cpp e iMatrix.

Con 7.615.616.512 parámetros (7,62 B) y una ventana de contexto de 32 768 tokens, el modelo está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La cuantización IQ4 reduce el peso del repositorio a unos 9,5 GB totales, lo que permite ejecutarlo en GPUs de consumo con 8-12 GB de VRAM. Es relevante ahora porque combina un modelo instructivo de última generación de la familia Qwen2.5 con una variante sin filtros de rechazo y un formato de cuantización optimizado para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (con protección de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2.5 con 7,62 B de parámetros, entrenado originalmente por Alibaba Cloud sobre un corpus multilingüe que cubre ocho idiomas (chino, inglés, francés, español, portugués, alemán, italiano y ruso). La versión `Instruct` incorpora ajuste fino supervisado y optimización de preferencias (los detalles exactos de RLHF/DPO no están disponibles en la información proporcionada). Sobre esa base, huihui-ai aplicó abliteration: una modificación de pesos que reduce la probabilidad de respuestas de rechazo sin reentrenar el modelo completo.

La cuantización de ggufvault emplea el método iMatrix con cuantizaciones no lineales `IQ4_NL` e `IQ4_XS`, que preservan mejor la calidad que los K-quants estándar a igual tamaño. El corpus de calibración es `bartowski_v6` (mezcla híbrida de chat, tool calling, código y chain-of-thought) con 40 chunks de 512 tokens (aproximadamente 20 480 tokens de calibración). El perfil de cuantización incluye protección `sota_protect` sobre tensores críticos. La plantilla de chat es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y admite tool calling mediante etiquetas `<tool_call>`.

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas.
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K).
- Generación de código (el corpus incluye Python Code Instructions).
- Tool calling / function calling mediante el formato `<tool_call>` con JSON.
- Modo chat con plantilla ChatML y soporte de system prompt.
- Respuestas sin filtros de rechazo (abliterated), lo que permite abordar temas que el modelo instructivo original rechazaría.
- Capacidad de seguir instrucciones complejas y mantener contexto largo (32 768 tokens).
- No dispone de visión, audio ni modo thinking explícito según la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados, comparando sus respuestas con la versión instruct original para medir el efecto de la abliteration.
- Generación de código en local: con tool calling y 32 K de contexto, puede integrarse en asistentes de programación offline (por ejemplo, con Ollama) para autocompletar, explicar o refactorizar código sin enviar datos a la nube.
- Atención al cliente automatizada: la ventana de 32 768 tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de producto inyectada en el system prompt.
- Procesamiento de documentos multilingües: al cubrir ocho idiomas, es adecuado para resumir, traducir o extraer información de documentos en español, inglés, chino, francés, alemán, italiano, portugués y ruso.
- Agentes locales con function calling: el formato `<tool_call>` permite construir agentes que invocan APIs o herramientas externas en pipelines de automatización doméstica o de laboratorio.
- Análisis de datos y matemáticas: con el corpus de calibración que incluye GSM8K, puede resolver problemas aritméticos y de razonamiento paso a paso en cuadernos o scripts locales.
- Prototipado rápido en LM Studio o Jan: al ser GGUF IQ4, cualquier desarrollador con una GPU de 8-12 GB puede probar el modelo sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe el corpus de calibración (`bartowski_v6`, con mezcla de chat, tool calling, GSM8K y código Python) y los parámetros de calibración (`--chunks 40`, `--chunk 512`), pero no incluye métricas de evaluación del modelo cuantizado ni del modelo base abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-5 GB con IQ4_XS/IQ4_NL (el repo completo ocupa 9,5 GB, pero cada archivo de cuantización individual es menor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Cualquier GPU con 8 GB o más puede ejecutar las cuantizaciones IQ4.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En GPUs de 8 GB puede funcionar con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo está etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF | 7,62 B | 32 768 | apache-2.0 | GGUF (IQ4) | Variante abliterated cuantizada con iMatrix |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62 B | 32 768 | apache-2.0 | safetensors | Modelo base sin cuantizar; mismo origen abliterated |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32 768 | apache-2.0 | safetensors | Modelo original con filtros de rechazo intactos |
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF | 7,62 B | 32 768 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Misma base con K-quants estándar en lugar de IQ |

## Limitaciones y advertencias

- La abliteration elimina filtros de rechazo, lo que aumenta el riesgo de generar contenido sensible, ofensivo o potencialmente dañino. No es adecuado para despliegues públicos sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de 7 B, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- La cuantización IQ4 introduce pérdida de precisión respecto al modelo en safetensors; puede degradar ligeramente el rendimiento en tareas de código y matemáticas.
- La licencia apache-2.0 permite uso comercial, pero la naturaleza abliterated del modelo puede implicar responsabilidades legales o de contenido según la jurisdicción y el caso de uso.
- El modelo no dispone de visión, audio ni modo thinking explícito.
- La información disponible no incluye benchmarks del modelo cuantizado, por lo que el rendimiento real debe validarse en el caso de uso concreto.
- El repositorio tiene 0 likes y 2 756 descargas en el momento de la consulta; es un proyecto de cuantización de terceros, no oficial de Alibaba.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Versión con K-quants estándar: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
