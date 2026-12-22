# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF en formato llama.cpp de Tenet-26B-A4B-Gemma4-Unslop-v2, un fine-tune del modelo google/gemma-4-26B-A4B-it realizado por mr-andrey-isachenko mediante su motor Lancet, orientado a reducir rechazos excesivos ("de-refusal") y eliminar relleno conversacional ("de-slop"). El modelo base es una arquitectura Mixture of Experts (MoE) de 25.233.142.046 parametros totales con aproximadamente 4B activos (segun la nomenclatura A4B), con soporte multimodal image-text-to-text y etiquetas think heredadas del base.

La cuantizacion se ha generado con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de llama-quantize, lo que segun el autor preserva mejor la estructura de representaciones del modelo original. El repositorio ocupa 103,2 GB e incluye multiples variantes de cuantizacion, con distribucion compatible con Ollama, LM Studio, Jan y llama.cpp. Cuenta con 20.256 descargas y licencia Apache-2.0.

Su relevancia practica radica en ofrecer una alternativa desplegable en hardware de consumo para tareas agenticas, tool-use y vision, con menos friccion conversacional que el modelo instruct original, aunque con un rendimiento muy desigual en benchmarks de razonamiento y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 25.233.142.046 |
| Parametros activos | No disponible de forma explicita (denominacion A4B sugiere ~4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (receta de precision mixta protegida por CKA; variantes Q4_K_M y otras) |
| Idiomas soportados | Ingles, chino, ruso (en, zh, ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-26B-A4B-it, un transformer MoE multimodal con capacidad image-text-to-text. Sobre esa base se aplica el pipeline Tenet Unslop v2 con el motor Lancet, descrito por el autor como un fine-tune quirurgico de de-refusal y de-slop. El repositorio referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere fases de contraste/alineamiento, evaluacion de estilo conversacional y refuerzo verificado por resultados (RLVR) sobre tareas SQL de incidentes.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se emplearon tecnicas concretas como RLHF, DPO o decodificacion especulativa. La innovacion destacada es la cuantizacion con proteccion CKA (Centered Kernel Alignment) frente a llama-quantize uniforme, orientada a mantener la fidelidad representacional en modelos MoE. El modelo conserva las etiquetas think del base y las capacidades de vision del original.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think.
- Razonamiento matematico y resolucion de problemas (resultados irregulares, ver seccion de benchmarks).
- Generacion y asistencia de codigo, incluyendo tareas SQL.
- Tool calling y function calling.
- Uso en flujos agenticos y razonamiento multi-paso.
- Capacidad multimodal image-text-to-text (vision).
- Multilinguee limitado a ingles, chino y ruso segun la model card.
- Compatible con endpoints y con los runners de llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con menos rechazos innecesarios que el instruct original, al haber sido ajustado para eliminar friccion conversacional ("de-slop").
- Asistente de codigo y SQL en produccion: el entrenamiento sobre Tenet-Incident-SQL-RLVR lo hace adecuado para resolver consultas y depuracion de incidentes de bases de datos con tool calling.
- Agentes autonomos con herramientas: las etiquetas agentic y tool-use permiten integrarlo en pipelines donde el modelo decide llamadas a APIs y encadena pasos.
- Analisis de imagenes en local: al ser un VLM image-text-to-text cuantizado en GGUF, puede desplegarse en estaciones de trabajo sin GPU de datacenter para tareas de extraccion de informacion de diagramas o capturas.
- Evaluacion de instrucciones estrictas: su buen resultado en IFEval (0,8799 prompt-level) lo hace util en generacion controlada con formatos y restricciones.
- Prototipado en hardware de consumo: con variantes Q4_K_M y soporte Ollama, sirve para pruebas rapidas en Mac o GPUs de 16-24 GB.
- Despliegue air-gapped: la licencia Apache-2.0 y el formato GGUF facilitan entornos sin conexion con llama.cpp.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 25,2B parametros totales y cuantizacion Q4_K_M el peso ronda los 14-16 GB, y variantes mayores pueden superar los 20 GB.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan A100 40/80 GB, H100, L40S y RTX 4090 24 GB para cuantizaciones bajas.
- Cabe en GPU de consumo en cuantizaciones Q4 y menores (RTX 4090, 3090, 4080 16 GB con offload parcial).
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF | 25,2B (MoE, ~4B activos) | No disponible | Apache-2.0 | GGUF en HF |
| google/gemma-4-26B-A4B-it | 26B (MoE) | No disponible | Gemma license (base) | Pesos originales en HF |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B (MoE) | No disponible | Apache-2.0 | GGUF en HF (~9,66 GiB) |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | E4B (Edge VLM) | No disponible | Apache-2.0 | GGUF en HF (~4,97 GiB) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados (`verified: false`) y provienen del propio autor.
- Rendimiento debil en GSM8K (0,46), GPQA Diamond (0,32) y MMLU-Pro (0,25), muy por debajo de lo esperado en un modelo de 26B; conviene validar antes de uso en razonamiento complejo.
- El ajuste "de-refusal" puede incrementar la probabilidad de respuestas a solicitudes sensibles; revisar politicas de seguridad antes de produccion.
- El ajuste "de-slop" puede alterar el estilo respecto al modelo base y afectar a tareas que requieran formato conservador.
- Idiomas limitados a en, zh, ru; no se declara soporte de castellano.
- Licencia Apache-2.0 en el repositorio, pero el modelo base google/gemma-4-26B-A4B-it tiene su propia licencia Gemma; verificar compatibilidad para uso comercial.
- Repositorio de 103,2 GB con multiples cuantizaciones; seleccionar cuidadosamente la variante para evitar descargas innecesarias.
- No se documentan longitud de contexto, datos de entrenamiento ni requisitos de hardware oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Tenet-26B-A4B-Gemma4-Unslop-v2: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion Tenet v2 en HF: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Foundry: https://foundry.tenet-lab.org
- Gemma-4-14B-A4B Compact v4: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Gemma-4-E4B v4: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
