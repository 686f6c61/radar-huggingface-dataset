# mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-106B-A12B-GLM4.5-Unslop-v3, elaborado por el investigador independiente mr-andrey-isachenko sobre el modelo base zai-org/GLM-4.5-Air de Zhipu AI. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 110.468.824.832 parametros totales y aproximadamente 12B parametros activos por token, disenado para generacion de texto, razonamiento, codigo y uso agentico con tool calling.

El modelo aplica lo que el autor denomina motor Lancet, un proceso quirurgico de de-refusal (abliterated) y de-slop sobre el checkpoint original, con el objetivo de eliminar rechazos innecesarios y respuestas genericas de relleno sin degradar las capacidades de razonamiento ni la estructura JSON. La cuantizacion emplea una receta mixta protegida por CKA (Centered Kernel Alignment) en lugar de un pase uniforme de llama-quantize, con capas quirurgicas en Q6_K/Q8_0 y el router MoE congelado en F16.

Es relevante ahora porque ofrece una alternativa ejecutable en llama.cpp, Ollama, LM Studio y Jan para un MoE de 106B con licencia Apache 2.0, pesos GGUF listos para produccion y soporte de decodificacion especulativa (MTP). El repo acumula 10.184 descargas y 423,5 GB de pesos en seis niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP |
| Parametros totales | 110.468.824.832 (~110,5B) |
| Parametros activos | ~12B por token (A12B) |
| Longitud de contexto | no disponible (el ejemplo de llama-cli usa -c 16384) |
| Tipos de cuantizacion | IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama, LM Studio y Jan |

## Arquitectura y entrenamiento

El modelo base GLM-4.5-Air es un transformer MoE con 110,5B parametros totales y aproximadamente 12B activos por token, lo que permite un coste de inferencia muy inferior al de un denso equivalente. Incluye soporte de Multi-Token Prediction (MTP), utilizado para decodificacion especulativa, y el autor conserva los pesos del drafter intactos en la cuantizacion. El fine-tune Tenet aplica el motor Lancet para de-refusal y de-slop, calibrado con los datasets propios Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovacion tecnica principal de esta version GGUF es la receta CKA-protected: el router MoE (ffn_gate_inp) se mantiene en F16 para no comprimir los pesos de enrutamiento de expertos, las capas quirurgicas se preservan en Q6_K/Q8_0 para no re-filtrar rechazos a 4 bits, y la calibracion usa importance matrix (imatrix). El autor declara que la escala de cuantizacion mantiene las puntuaciones del checkpoint FP8 padre dentro del ruido de medicion. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo y tareas de programacion (tag `coding`).
- Uso agentico con tool calling / function calling (tags `agentic`, `tool-use`).
- Comportamiento de-refusal (abliterated/uncensored): reduce rechazos ante peticiones que el modelo base filtraria.
- De-slop: mitiga respuestas genericas de relleno y plantillas vacias.
- Decodificacion especulativa via MTP para acelerar la inferencia.
- Salida estructurada JSON preservada por la receta de cuantizacion.
- Compatible con endpoints estilo OpenAI (`endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el MoE activa solo ~12B parametros por token, lo que permite servir conversaciones multi-turno con coste contenido en GPUs de gama alta o servidores con llama.cpp.
- Generacion de codigo en produccion: el soporte de tool calling y la preservacion de JSON permiten integrarlo en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Agentes multi-paso: la capacidad agentica y el tool-use lo hacen apto para orquestadores que encadenan llamadas a APIs, busqueda y ejecucion de comandos.
- Procesamiento de datos sensibles sin censura excesiva: el fine-tune abliterated reduce rechazos en tareas de analisis de contenido, moderacion interna o redaccion tecnica que el modelo base bloquearia.
- Razonamiento matematico asistido: con 0,756 en MATH-500, sirve para tutoria, verificacion de calculos y generacion de problemas resueltos.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (63,5 GB) y Q4_K_M (74,45 GB) caben en configuraciones multi-GPU de consumo o en una sola GPU profesional de 80 GB con offload parcial.
- Evaluacion de instrucciones estrictas: con 0,824 en IFEval strict, es util para generar salidas que respeten formatos y restricciones de plantilla en pipelines automatizados.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals en vLLM, 3.566 prompts; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8244 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,7847 |
| GSM8K | Accuracy / Flexible Extract | 0,8878 |
| GPQA Diamond | Accuracy / Zero-shot | 0,4141 |
| MMLU-Pro | Accuracy | 0,4623 |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ2_XS 45,96 GB; IQ3_M 56,78 GB; IQ4_XS 63,50 GB; Q4_K_M 74,45 GB; Q5_K_M 84,30 GB; Q6_K 98,04 GB.
- GPU recomendadas: A100 80 GB o H100 para Q4_K_M y superiores sin offload; configuraciones multi-GPU (2x RTX 4090 de 24 GB o 2x RTX 3090) para IQ4_XS/IQ3_M con reparto de capas.
- No cabe en una unica GPU de consumo de 24 GB; requiere offload a RAM o reparto multi-GPU incluso en las cuantizaciones mas pequenas.
- Opciones de despliegue: llama.cpp (llama-cli con -ngl 99), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint FP8 padre.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo. El soporte MTP y la decodificacion especulativa estan pensados para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-GLM-4.5-Air-106B-A12B-Unslop-v3 | 110,5B | ~12B | no disponible | Apache 2.0 | GGUF |
| zai-org/GLM-4.5-Air (base) | 110,5B | ~12B | no disponible | Apache 2.0 | safetensors/FP8 |
| Tenet-106B-A12B-GLM4.5-Unslop-v3 (padre) | 110,5B | ~12B | no disponible | Apache 2.0 | FP8 |

La comparativa con modelos de otros fabricantes (por ejemplo, MoE de tamano y contexto similares) no esta disponible en la informacion proporcionada. Frente al GLM-4.5-Air original, la diferencia principal es el proceso abliterated/unslop y la cuantizacion CKA; frente al checkpoint FP8 padre, la diferencia es el formato GGUF y la perdida controlada de fidelidad por cuantizacion.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`); deben tomarse como orientativos.
- El proceso abliterated elimina salvaguardas de rechazo: puede generar contenido que el modelo base bloquearia, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el de-slop no garantiza veracidad factual.
- Cobertura idiomatica limitada oficialmente a en, zh y ru; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de llama-cli usa 16384 tokens, que puede no ser el maximo real.
- La cuantizacion a 4 bits puede degradar tareas de razonamiento profundo aunque el autor afirme que se mantiene dentro del ruido de medicion.
- Licencia Apache 2.0 permite uso comercial, pero el fine-tune no incluye garantias del autor.
- Modelo mantenido por un laboratorio unipersonal; no hay soporte empresarial ni roadmap publico.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
