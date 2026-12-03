# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.1-8B-Instruct desarrollado por el investigador independiente mr-andrey-isachenko. El modelo aplica una tecnica propia denominada Lancet, descrita como cirugia de subespacio bi-proyectada que preserva la norma, orientada a eliminar la direccion de rechazo (refusal direction) tanto en la proyeccion de entrada (residual stream) como en la de salida (unembedding). El objetivo declarado es reducir los rechazos falsos positivos ante peticiones benignas y eliminar el estilo de prosa artificial ("slop") sin degradar las capacidades de razonamiento y codigo del modelo base.

Sobre esa cirugia se aplica un pase de GRPO (Group Relative Policy Optimization) con compuertas de recompensa ("gated unslop GRPO") que penaliza patrones de slop solo en las regiones donde la cirugia debilito el circuito de rechazo, y se exporta un checkpoint en FP8 (E4M3) listo para proveedores. El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030.261.248 parametros totales, y se distribuye sin codigo personalizado ni trust_remote_code.

Es relevante ahora porque ofrece una alternativa de 8B con licencia Apache 2.0, pesos en safetensors y GGUF, y compatibilidad directa con vLLM, TGI, OpenRouter, llama.cpp y MLX, orientada a despliegues de agentes y tool-use donde los rechazos innecesarios y el estilo verboso degradan la experiencia de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, sin confirmar en la ficha) |
| Tipos de cuantizacion | FP8 (E4M3) como checkpoint principal; GGUF (escala CKA-GGUF citada por el autor); safetensors |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, FP8 (E4M3) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8B parametros. Sobre el se aplica el motor Lancet, que segun el autor realiza una cirugia de subespacio bi-proyectada que preserva la norma: identifica la direccion de rechazo en las proyecciones de entrada (residual stream) y de salida (unembedding), elimina el componente en ambas direcciones y restaura exactamente la norma residual, de modo que las magnitudes de activacion y las distribuciones de tokens posteriores permanecen en la variedad (on-manifold). El autor lo contrasta explicitamente con la ablacion ingenua ("naive abliteration").

Tras la cirugia se ejecuta un pase de GRPO con compuertas de recompensa ("gated unslop GRPO") que penaliza patrones de slop (prosa recargada, vocabulario tipo "tapestry", preambulos moralizantes) unicamente donde la cirugia debilito el circuito de rechazo, con el fin de reforzar razonamiento y codigo en lugar de danarlos. El pipeline de publicacion cita las etapas H9 (cirugia bi-proyectada), H10 (GRPO con compuertas), H11 (cuantizacion FP8 E4M3) y H12 (fusion TIES segura en subespacio). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO citado. Los datasets declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

## Capacidades

- Generacion de texto conversacional y de asistente alineado.
- Razonamiento estructurado y respuesta a instrucciones con formato (IFEval evaluado).
- Razonamiento matematico con cadena de pensamiento (GSM8K evaluado).
- Generacion de codigo y consultas SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling / function calling y uso en entornos agenticos (tags "agentic", "tool-use").
- Reduccion de rechazos falsos positivos ante peticiones benignas (de-refusal quirurgico).
- Reduccion de estilo "slop" y de preambulos moralizantes (tag "unslop").
- Capacidades multilingues en ingles, chino y ruso.
- Compatibilidad con vLLM, TGI, OpenRouter, GGUF y MLX sin trust_remote_code.
- Escritura creativa (evaluado en EQ-Bench Creative Writing & Slop).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno sin rechazar peticiones benignas que un modelo alineado de forma agresiva bloquearia, lo que reduce friccion en soporte de primer nivel.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletado, refactorizacion y generacion de tests, con pesos FP8 compatibles con vLLM.
- Agentes multi-paso con herramientas: los tags agentic y tool-use y la ausencia de trust_remote_code facilitan su despliegue como backend de agentes que encadenan llamadas a APIs y funciones.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para generar y depurar consultas SQL en contextos de diagnostico operativo.
- Escritura creativa y marketing: el objetivo "unslop" reduce prosa generica y preambulos moralizantes, adecuado para redaccion de contenido con voz mas natural.
- Asistente multilingue en ingles, chino y ruso: util para equipos o productos con base de usuarios en esos tres idiomas.
- Despliegue en infraestructura propia con cuantizacion: los pesos GGUF y FP8 permiten servir el modelo en GPUs de consumo o en proveedores de inferencia sin reentrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente; fuente: Tenet OpenEvals sobre vLLM).

| Dataset | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,600 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,700 |
| GSM8K | Accuracy | 0,700 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,000 |

El autor cita ademas una evaluacion de terceros ("Model Fight Card 16", 2026-11-20) en la que el modelo habria quedado primero de su categoria con 50 HP, 24/24 artefactos clasificables y 7/7 "clean hits" en Peer Eval. Estos resultados proceden de una fuente no academica y no verificada de forma independiente; deben tomarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos mas overhead de contexto y KV cache.
- VRAM estimada en FP8 (E4M3): aproximadamente 8-9 GB de pesos mas KV cache.
- VRAM estimada en GGUF Q4: aproximadamente 5-6 GB, apto para GPUs de consumo.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para FP16/FP8 en una sola tarjeta; RTX 3090/4080 (16-24 GB) para FP8 o GGUF.
- Cabe en GPU de consumo: si, en RTX 4090 con FP8/FP16 y en GPUs de 8-12 GB con GGUF Q4.
- Opciones de despliegue: vLLM, TGI (text-generation-inference), llama.cpp, Ollama (via GGUF), MLX, OpenRouter como proveedor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 | 8,03B | no disponible | Apache 2.0 | safetensors, GGUF, FP8 | Fine-tune con de-refusal y unslop |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K (heredado del base, no confirmado en esta ficha) | Llama 3.1 Community License | safetensors | Modelo base, alineacion estandar |
| Mistral-7B-Instruct | ~7,2B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamano similar |
| Qwen3-14B | ~14B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa mayor con capacidades agenticas |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada; el autor cita comparaciones en su "Model Fight Card" pero no se aportan cifras detalladas por modelo.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El proceso de de-refusal (abliteracion quirurgica) puede reducir la robustez del modelo ante peticiones que requieran rechazo legitimo; el autor declara que no esta destinado a operaciones ofensivas, malware ni contenido ilicito.
- Riesgo de alucinacion inherente a los modelos de 8B; no se han publicado tasas de alucinacion.
- Cobertura idiomatica limitada declarada a en, zh y ru; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se confirma en la ficha; se asume la del base Llama 3.1, pero debe verificarse antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria que puede imponer condiciones adicionales; conviene revisar ambas.
- Un solo autor y un solo "like" en Hugging Face: soporte comunitario y mantenimiento limitados.
- El checkpoint principal es FP8 (E4M3); la calidad en cuantizaciones mas agresivas (GGUF Q4 y menores) puede degradarse y no esta documentada con benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteracion: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Discusion con Peer Eval: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1/discussions/1
- Model Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- Artefactos de la House Series: https://onlymodels.gg/data/card-2026-11-20.json
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
