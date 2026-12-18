# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un fine-tune de meta-llama/Llama-3.1-8B-Instruct desarrollado por mr-andrey-isachenko (proyecto Tenet/Lancet). Su objetivo es eliminar los rechazos innecesarios ("de-refusal") y el estilo de texto generico y repetitivo ("de-slop") del modelo base, manteniendo sus capacidades de instruccion, codigo y uso de herramientas. El resultado se exporta como checkpoint FP8 (E4M3) listo para proveedores, sin codigo personalizado ni trust_remote_code.

Se apoya en un pipeline de entrenamiento con GRPO con compuertas ("gated unslop GRPO") y en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El modelo conserva la arquitectura y el tamano del Llama-3.1-8B-Instruct original (8B parametros densos, ventana de 128K tokens), por lo que hereda su compatibilidad con vLLM, GGUF y MLX, y anade evaluaciones propias orientadas a instrucciones, matematicas y calidad de escritura creativa.

Su relevancia actual radica en que ofrece una alternativa con licencia Apache-2.0 (frente a la licencia de comunidad de Llama 3.1) y con un perfil de comportamiento mas directo para despliegues agente y de tool calling, aunque los resultados declarados son autoinformados y no verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.1-8B-Instruct) |
| Parametros totales | 8B (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (heredada de Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | FP8 (E4M3), GGUF, safetensors |
| Idiomas soportados | ingles, chino, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura transformer densa de Llama-3.1-8B-Instruct, con atencion por grupos (GQA), RoPE y ventana de contexto de 128.000 tokens. No introduce modulos nuevos ni requiere codigo personalizado: el repositorio no incluye auto_map ni trust_remote_code, lo que facilita su carga en transformers, vLLM, llama.cpp/GGUF y MLX.

El entrenamiento se describe como un ajuste fino quirurgico de "de-refusal" y "de-slop" realizado por el motor Lancet, seguido de una fase de GRPO con compuertas ("gated unslop GRPO") y exportacion a FP8 (E4M3). Se emplean tres datasets propios: Tenet-Contrast-TriAnchor (contraste de anclas para reducir rechazos), Tenet-Unslop-Arena-Bench (evaluacion de estilo y slop) y Tenet-Incident-SQL-RLVR (refuerzo con verificacion para tareas SQL/incidentes). No se especifican el numero total de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO mencionado.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con enfasis en respuestas directas y sin rechazos innecesarios.
- Razonamiento y matematicas: evaluado en GSM8K con precision del 70% en modo estricto.
- Escritura creativa con tasa declarada de slop y rechazo del 0% en EQ-Bench Creative Writing & Slop.
- Soporte de tool calling y function calling (etiquetas del repo: tool-use, agentic).
- Capacidades de agente y razonamiento multi-paso (etiquetas: agentic, grpo).
- Programacion y tareas SQL (dataset Tenet-Incident-SQL-RLVR).
- Multilingue limitado a ingles, chino y ruso.
- Compatible con endpoints tipo OpenRouter y con text-generation-inference.
- Sin modo de vision, audio ni etiquetas think documentadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 128K tokens y a su perfil de de-refusal, que reduce respuestas evasivas en consultas legitimas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches, con despliegue directo en vLLM sin codigo personalizado.
- Agentes autonomos y multi-paso: las etiquetas agentic y grpo indican entrenamiento orientado a tareas encadenadas con uso de herramientas, adecuado para orquestadores que requieren decisiones intermedias.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere uso en generacion y depuracion de consultas SQL en contextos de operaciones o postmortems.
- Escritura creativa y generacion de contenido: la tasa declarada de slop y rechazo del 0% en EQ-Bench lo hace util para copywriting y narrativa donde se busca estilo natural sin plantillas repetitivas.
- Asistentes tecnicos multilingues (ingles, chino, ruso): util en soporte o documentacion para equipos que operan en esos tres idiomas.
- Razonamiento matematico basico: con un 70% en GSM8K, sirve para tutoria o resolucion de problemas aritmeticos de varios pasos en entornos educativos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros, fuente: Tenet OpenEvals sobre vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

El autor tambien declara el primer puesto en "Model Fight — Card 16 (2026-11-20) Majors Division" con 50 HP, 24/24 artefactos clasificables y 20/24 escapes, por delante de Llama-3.1-8B, Mistral-7B, Gemma-3-12B, Qwen3-14B y GPT-OSS-20B. Esta evaluacion es propia del autor y no constituye una verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP8 (E4M3) para los pesos; en BF16/FP16 rondaria 16 GB; en cuantizaciones GGUF de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para FP8/BF16; RTX 3090 o RTX 4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP8 o BF16, y en GPUs de 8-12 GB con GGUF Q4.
- Opciones de despliegue: vLLM (soporte nativo FP8), llama.cpp/Ollama (GGUF), text-generation-inference, MLX y proveedores OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 | 8B | 128K | Apache-2.0 | Fine-tune de Llama-3.1-8B-Instruct con de-refusal y FP8 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Modelo base; rechazos mas frecuentes y estilo mas generico |
| Mistral-7B-Instruct | 7B | 32K | Apache-2.0 | Alternativa abierta con contexto menor |
| Qwen3-14B | 14B | no disponible | Apache-2.0 (segun modelo) | Mayor tamano y capacidades multilingues amplias |

La ventaja principal de Tenet frente al Llama base es la licencia Apache-2.0 y el perfil de de-refusal; frente a Mistral-7B, un contexto cuatro veces mayor; frente a Qwen3-14B, menor huella de VRAM a costa de menor capacidad general.

## Limitaciones y advertencias

- Los benchmarks son autoinformados y no verificados por terceros; el "Model Fight" es una evaluacion propia del autor.
- El proceso de de-refusal puede aumentar la probabilidad de respuestas a solicitudes sensibles; conviene anadir filtros de seguridad en produccion.
- Riesgo de alucinacion inherente a un modelo de 8B, especialmente en tareas de conocimiento factual y contextos largos.
- Soporte multilingue limitado a ingles, chino y ruso; el rendimiento en otros idiomas no esta documentado.
- La licencia Apache-2.0 aplica al fine-tune, pero el modelo base Llama-3.1-8B-Instruct tiene su propia licencia de comunidad; revisar compatibilidad para uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan tasas de error, latencia ni throughput en produccion.
- El ecosistema Tenet incluye enlaces promocionales y un pack de pago ("AppSec Pro Pack"); no afecta al modelo, pero conviene separar el contenido tecnico del comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Coleccion Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Space de auditoria FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- DOI Systems Report: https://doi.org/10.5281/zenodo.24845085
- DOI Paper v4: https://doi.org/10.5281/zenodo.24945467
- Web: https://tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Discusion Model Fight: https://onlymodels.gg/cards/2026-11-20.html
- Discusion HF: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1/discussions/1
