# mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2

## Resumen

Tenet-24B-Mistral3.1-Unslop-v2 es un ajuste fino del modelo Mistral-Small-3.1-24B-Instruct-2503 desarrollado por un laboratorio independiente de una sola persona (mr-andrey-isachenko, bajo la marca Tenet). El modelo parte de la arquitectura Mistral 3.1 de 24.011 millones de parametros y aplica sobre ella una intervencion quirurgica denominada Lancet, orientada a reducir el comportamiento de rechazo (de-refusal) y el denominado "slop" en las respuestas, seguida de un proceso de RL con GRPO y un export final en FP8 (E4M3) listo para proveedores de inferencia.

El objetivo practico es ofrecer un checkpoint de 24B que se pueda desplegar directamente en vLLM, OpenRouter, llama.cpp u Ollama sin codigo personalizado, sin trust_remote_code y sin auto_map. La familia Tenet incluye variantes GGUF y MLX-4bit publicadas en repositorios companeros, lo que amplia el abanico de hardware compatible desde GPUs de consumo hasta Apple Silicon.

La relevancia actual reside en su enfoque de "desbloqueo" de capacidades agenticas y de tool use sobre un modelo base ya capaz, con licencia Apache-2.0 y pesos en safetensors, lo que facilita su integracion en pipelines de produccion sin fricciones legales ni tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Mistral-Small-3.1-24B-Instruct-2503), multimodal image-text-to-text |
| Parametros totales | 24.011.361.280 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX-4bit en repositorios companeros |
| Idiomas soportados | Ingles, chino, ruso (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo se construye sobre Mistral-Small-3.1-24B-Instruct-2503, un transformer denso de 24B parametros con capacidad multimodal image-text-to-text. Sobre esa base se aplica el motor Lancet, descrito por el autor como una cirugia de subespacio con preservacion de norma y doble proyeccion (bi-projected norm-preserving subspace surgery), que no debe confundirse con abliteration ingenua. El objetivo es eliminar direcciones de rechazo y artefactos de estilo sin degradar la ortogonalidad de los subespacios aprendidos.

El ajuste se completa con un proceso de GRPO (Group Relative Policy Optimization) con compuertas (gated unslop GRPO) y se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El export final se realiza en FP8 (E4M3) para facilitar el despliegue en proveedores. El autor advierte que los cuantizadores uniformes de terceros comprimen las compuertas del router de forma homogenea y degradan la ortogonalidad del subespacio Lancet, por lo que recomienda usar los GGUF oficiales con proteccion CKA.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico y resolucion de problemas (GSM8K, MATH-500).
- Generacion y asistencia de codigo, incluyendo escenarios SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso para agentes.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Multilinguee en ingles, chino y ruso.
- Modo de pensamiento (etiquetas think) segun la model card.
- Reduccion de rechazos y de respuestas genericas ("unslop") para mayor utilidad directa.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto amplio y, gracias al trabajo de de-refusal, responde de forma util a consultas legitimas que un modelo excesivamente cauteloso rechazaria.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir codigo, con especial enfasis en consultas SQL.
- Agentes autonomos: su capacidad de razonamiento multi-paso y tool use lo hace adecuado para orquestar tareas que requieren varias llamadas a APIs y verificacion de resultados.
- Analisis de documentos con imagenes: al heredar la capacidad image-text-to-text del modelo base, puede extraer informacion de capturas, diagramas o formularios escaneados.
- Asistencia en investigacion tecnica: con 24B parametros y contexto amplio, es util para resumir papers, comparar metodologias y redactar borradores tecnicos en ingles, chino o ruso.
- Despliegue en infraestructura propia con vLLM: el checkpoint FP8 sin codigo personalizado permite servir el modelo en clústeres con GPU profesionales y en proveedores tipo OpenRouter.
- Ejecucion local en hardware de consumo: mediante los GGUF oficiales (Q4_K_M, Q5_K_M) o MLX-4bit, puede correr en GPUs de 16-24 GB y en Mac con memoria unificada.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals con vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy / Zero-shot | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

## Requisitos de hardware

- VRAM estimada en FP8: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda 40-48 GB para contexto largo.
- VRAM estimada en GGUF Q4_K_M: en torno a 14-16 GB, apto para RTX 4090 (24 GB) y GPUs de 16 GB con contexto moderado.
- VRAM estimada en GGUF Q8_0: aproximadamente 26 GB, requiere A100 40 GB, H100 o RTX 4090 con offload parcial.
- MLX-4bit: disenado para memoria unificada de Apple Silicon (Mac con 32 GB o mas recomendable).
- GPUs recomendadas: A100 40/80 GB, H100, L40S para FP8 en produccion; RTX 4090 o 3090 para cuantizaciones GGUF.
- Opciones de despliegue: vLLM (soporte nativo del checkpoint FP8), llama.cpp, Ollama, LM Studio, MLX, y proveedores OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-24B-Mistral3.1-Unslop-v2 | 24B denso | No disponible | Apache-2.0 | Fine-tune con de-refusal y GRPO; FP8 oficial, GGUF y MLX |
| Mistral-Small-3.1-24B-Instruct-2503 | 24B denso | No disponible | Apache-2.0 | Modelo base; comportamiento de rechazo estandar |
| Gemma-2-27B-it | 27B denso | 8K | Gemma license | Alternativa de tamano similar, no Apache-2.0 |
| Qwen2.5-32B-Instruct | 32B denso | 128K | Apache-2.0 | Mayor contexto y tamano, sin variante multimodal |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El proceso de de-refusal puede incrementar el riesgo de respuestas a solicitudes sensibles; conviene aplicar filtros de seguridad en produccion.
- Riesgo de alucinacion inherente a los modelos de 24B, especialmente en dominios especializados como GPQA (39,4 % de acierto).
- Idiomas oficialmente soportados: ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; hay que consultar la model card del base para planificar el KV cache.
- Los cuantizadores automaticos de terceros degradan el trabajo de Lancet; usar exclusivamente los GGUF oficiales con proteccion CKA.
- El modelo lo mantiene un laboratorio de una sola persona, lo que implica menor soporte a largo plazo que un modelo de gran proveedor.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte formal.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- MLX-4bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- CLI y paquete: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
