# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits para MLX de NemoChonk-Nano-95B-A7B-Preview-Uncensored, un modelo de lenguaje multimodal derivado de Mistral 5 Nano Preview (familia NemoChonk), desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. El modelo original es un Mixture-of-Experts (MoE) con 95.2B parametros totales y 6.7B activos, ventana de contexto de 1M tokens y entrada de texto e imagen con salida de texto.

El repositorio, publicado por el usuario hletrd, aplica una cuantizacion mixta: los expertos enrutados del MoE usan cuantizacion afin de 3 bits con `group_size=64`, las proyecciones de texto no enrutadas se mantienen en 8 bits afin (mismo grupo) y los pesos de vision permanecen en BF16. Ademas, el modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos) en dos pasadas, lo que lo hace util para casos donde se requiere reducir los sesgos de negativa del modelo original.

La relevancia de esta version radica en que permite ejecutar un modelo de 95B parametros en Apple Silicon con MLX, reduciendo el peso del repositorio a 48.16 GB (3.85 bits por peso de media), manteniendo una calidad cercana al modelo original (KL medio de 0.07734 frente a la referencia nativa). Sin embargo, el soporte upstream de `mistral_large5` en `mlx-lm` aun esta pendiente, por lo que el repositorio incluye un cargador Metal independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, familia Mistral 5 / NemoChonk |
| Parametros totales | 95.2B (modelo base) |
| Parametros activos | 6.7B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | 3-bit affine (expertos enrutados, `group_size=64`), 8-bit affine (proyecciones de texto no enrutadas, `group_size=64`), BF16 (vision) |
| Idiomas soportados | aproximadamente 50 idiomas (modelo base); no se detalla la lista |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | MLX safetensors + `tekken.json`; cargador Metal independiente `mlx_mistral_large5.py` |
| Tamano del repositorio | 48.2 GB |
| Bits por peso (bpw) | 3.85 de media |
| Tokenizer | n4-v6, vocabulario de aproximadamente 262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de la familia Mistral 5 Nano Preview, el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. Emplea un tokenizer n4-v6 con un vocabulario de aproximadamente 262k tokens y soporta entrada de texto e imagen con salida de texto. El modelo original se distribuye en precision MXFP4 y esta disenado para ejecutarse en una sola GPU H100 o H200 en FP8.

La version aqui publicada es una cuantizacion MLX de 3 bits del modelo base `hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored` (commit `b53157c9e7`), que a su vez es una version de Mistral 5 Nano Preview sometida a un proceso de "abliteration" de rechazos en dos pasadas. La cuantizacion aplica 3 bits affine a los expertos enrutados del MoE, 8 bits affine a las proyecciones de texto no enrutadas y mantiene los pesos de vision en BF16. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (Low, High, Max) por peticion.
- Entrada multimodal: texto e imagen, con salida de texto.
- Generacion de codigo y tareas de programacion (evaluado en FrontierCode 2.0-AA y Terminal-Bench 4.1).
- Razonamiento matematico y cientifico (evaluado en Terminal-Bench-Science 0.1).
- Capacidades agenticas y multi-paso (evaluado en AutomationBench-AA).
- Procesamiento de documentos largos gracias a la ventana de 1M tokens (evaluado en GDP.pdf).
- Soporte multilingue de aproximadamente 50 idiomas.
- Soporte de tool calling / function calling segun las guias de uso del modelo base (se recomienda definir explicitamente las herramientas en flujos agenticos).
- Modo de razonamiento con etiquetas think, controlable mediante `reasoning_effort`.
- Capacidad de "uncensored" / abliterated: reduccion de rechazos respecto al modelo original.

## Casos de uso

- **Copilotos y chat de alta concurrencia**: con solo 6.7B parametros activos, el coste de inferencia por token es bajo, lo que permite servir volumenes altos de conversaciones multi-turno en produccion. El esfuerzo de razonamiento se puede fijar en Low para llamadas sensibles a la latencia.
- **Analisis de documentos largos**: la ventana de 1M tokens permite procesar contratos, informes o expedientes completos sin fragmentacion, con la opcion de activar Max reasoning para extraccion compleja.
- **Flujos agenticos multi-paso**: el modelo puede descomponer tareas y llamar a herramientas definidas explicitamente; su buen resultado en AutomationBench-AA (70.2) y Terminal-Bench 4.1 (32.8) lo hace adecuado para automatizacion de tareas de terminal y agentes.
- **Generacion de codigo en pipelines**: soporta tool calling y puede integrarse en herramientas de asistencia de codigo, revision o generacion de pruebas, con esfuerzo de razonamiento ajustable segun la complejidad del prompt.
- **Traduccion y resumen multilingue**: con aproximadamente 50 idiomas soportados, es util para resumen y traduccion de documentacion tecnica o atencion al cliente internacional.
- **Investigacion y ajuste fino local en Apple Silicon**: al estar cuantizado en MLX y ocupar 48.16 GB, permite ejecutar y experimentar con un modelo de 95B en equipos Mac con memoria unificada amplia, sin depender de GPUs NVIDIA.
- **Asistentes de vision para documentos**: la entrada de imagen permite extraer informacion de capturas, diagramas o PDF escaneados en flujos de oficina.
- **Prototipado de aplicaciones con contenido sensible a filtros**: la variante abliterated reduce rechazos en dominios creativos o de investigacion donde el modelo original podria negarse a responder.

## Benchmarks y rendimiento

Calidad de la cuantizacion frente a la referencia nativa `mistralai/NemoChonk-Nano-95B-A7B-Preview` (WikiText-2, Mistral v15 chat y texto reservado; 160x512 tokens, incluyendo el desplazamiento por abliteration):

| Variante | Tamano | bpw | KL medio | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48.16 GB | 3.85 | 0.07734 | 0.07160 | 0.06119 | 0.09922 | 89.11% | 7/7 |

Rendimiento del modelo base (Mistral 5 Nano Preview en modo Max) en Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Nano Preview (Max) 95.2B total, 6.7B activos | Inkling 2 Small 594B total, 17B activos | Qwen4 35B A3B (xhigh) 35B total, 3B activos | Qwen3.8-Flash-Next 125B total, 6B activos |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35.7 | 30.7 | 24.7 | 28.2 |
| AA-Briefcase v1.1 | 54.6 | 51.4 | 49.4 | 53.2 |
| AutomationBench-AA | 70.2 | 45.6 | 57.9 | 55.9 |
| GDP.pdf | 23.6 | 25.2 | 15.6 | 15.6 |
| FrontierCode 2.0-AA | 28.2 | 25.4 | 16.1 | 27.1 |
| Terminal-Bench 4.1 | 32.8 | 13.6 | 21.2 | 24.2 |
| Terminal-Bench-Science 0.1 | 18.1 | 5.7 | 5.2 | 7.1 |

Nota: los datos de la tabla de benchmarks del modelo base corresponden al modelo original sin cuantizar ni abliterar; el desglose completo por corpus de la version MLX-3bit se encuentra en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- **VRAM/memoria estimada para inferencia**: el repositorio ocupa 48.16 GB en disco; se necesita al menos esa cantidad de memoria unificada en Apple Silicon para cargar los pesos, mas margen para el contexto KV y activaciones (no se proporciona cifra exacta).
- **GPU recomendadas**: el modelo base esta pensado para 1x H100 o 1x H200 en FP8; esta version MLX esta orientada a Apple Silicon con Metal.
- **Cabe en consumer GPU**: no se indica compatibilidad con GPUs de consumo NVIDIA; la version MLX depende de Apple Silicon, por lo que el requisito practico es un Mac con memoria unificada amplia (superior a 48 GB).
- **Opciones de despliegue**: MLX con el cargador independiente `mlx_mistral_large5.py` incluido en el repositorio; el soporte upstream de `mistral_large5` en `mlx-lm` esta pendiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit (esta ficha) | 95.2B / 6.7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX 3-bit |
| Mistral 5 Nano Preview (original) | 95.2B / 6.7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, precision MXFP4, 1x H100/H200 |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | no disponible |

En el Intelligence Index v5.0.2, Mistral 5 Nano Preview (Max) obtiene 35.7 frente a 30.7 de Inkling 2 Small, 24.7 de Qwen4 35B A3B y 28.2 de Qwen3.8-Flash-Next, con ventajas claras en AutomationBench-AA, Terminal-Bench 4.1 y Terminal-Bench-Science 0.1, y una ligera desventaja en GDP.pdf frente a Inkling 2 Small (23.6 frente a 25.2).

## Limitaciones y advertencias

- **Sesgos y alucinacion**: al ser una variante "abliterated" (eliminacion de rechazos en dos pasadas), el modelo puede generar contenido que el modelo original rechazaria; se debe revisar su salida en produccion y aplicar filtros propios si el caso de uso lo requiere.
- **Perdida de calidad por cuantizacion**: la cuantizacion a 3 bits introduce una divergencia medible frente a la referencia (KL medio 0.07734, Top-1 89.11%), mayor en texto reservado (Held KL 0.09922).
- **Soporte de herramientas limitado**: el soporte upstream de `mistral_large5` en `mlx-lm` esta pendiente, por lo que la integracion depende del cargador `mlx_mistral_large5.py` incluido en el repositorio.
- **Restricciones de licencia**: la licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) puede imponer condiciones adicionales al uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- **Contexto e idiomas**: aunque el modelo base declara 1M tokens de contexto y aproximadamente 50 idiomas, no se detalla la lista de idiomas ni se han verificado estas capacidades en la version cuantizada.
- **Uso no recomendado**: el modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- **Hardware**: la version MLX esta restringida a Apple Silicon; no se proporcionan datos de latencia ni throughput.
- **Datos incompletos**: no se dispone de informacion sobre datos de entrenamiento, composicion del dataset, RLHF/DPO ni benchmarks especificos de la version cuantizada mas alla de la tabla de calidad KL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base (uncensored): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Benchmarks de la cuantizacion: BENCHMARKS.md (incluido en el repositorio)
- Licencia: LICENSE.md (incluido en el repositorio)
- Cargador MLX independiente: mlx_mistral_large5.py (incluido en el repositorio)
