# geudrik/Qwen3.8-27B-EXL3-2.50bpw-fp8head

## Resumen

Qwen3.8-27B-EXL3-2.50bpw-fp8head es una cuantizacion de 2,5 bits por peso (bpw) del modelo Qwen/Qwen3.8-27B, publicada por el usuario geudrik en Hugging Face. El modelo base emplea una arquitectura hibrida que combina atencion clasica con capas Gated DeltaNet (lineal recurrente), y esta version comprime el tronco a un formato EXL3 de 2.5000 bpw con cabecera de salida en FP8 (float8_e4m3fn) por fila, embeddings de tokens en 4 bits con grupo simetrico de 64 y pesos de vision en 4 bits.

El objetivo de esta publicacion es reducir el peso en disco y en VRAM hasta 9,37 GiB para pesos de lenguaje y MTP (9,58 GiB en disco), manteniendo una divergencia KL baja frente al modelo profesor en BF16. Segun la model card, alcanza un KL medio de 0,18631 en el conjunto dev_oracle_v2 de 60.433 tokens, un 42,2 % inferior al de NariQ 2.5bpw (0,32254) y un 5,2 % inferior al de NariQ 3.0bpw (0,19662).

Es relevante para quienes necesitan ejecutar un modelo de ~27B en GPU de consumo o en una unica GPU con 16 GiB de VRAM, con decodificacion especulativa MTP y un plugin de vLLM (vllm-exl3-dense v0.3.4) que lo habilita. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (atencion lineal recurrente) y atencion clasica; modelo base Qwen3.8-27B |
| Parametros totales | 6.095.116.160 (pesos almacenados en safetensors de esta cuantizacion); el modelo base se denomina 27B |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 26.788 tokens verificados en vLLM con 13,69 GiB de VRAM; el suite de evaluacion cubre hasta 128k tokens |
| Tipos de cuantizacion | Tronco EXL3 2.5000 bpw (entero y medio entero, mul1, min_k = 2.0); lm_head float8_e4m3fn por fila; embeddings q4_g64_sym; pesos de vision en 4 bits; A_log en F32 |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (9,58 GiB en disco); requiere plugin vllm-exl3-dense para vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer hibrido que intercala atencion clasica con capas Gated DeltaNet, un mecanismo de atencion lineal recurrente. Esta cuantizacion conserva esa estructura y almacena los 48 tensores A_log de Gated DeltaNet en F32 exacto en disco, lo que evita perdida de precision en el estado recurrente. El tronco se convierte directamente desde pesos BF16 a EXL3 de 2.5000 bpw con 400 de 400 matrices del tronco segun la receta recipe_2.50bpw.yaml, sin pasar por un paso intermedio de cuantizacion.

La publicacion no describe el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica de esta ficha es la cuantizacion: cabecera lm_head en FP8 por fila con escala FP32, que segun la model card anade solo 0,00077 nats de KL frente a BF16 y es 3,35 veces mas rapida que un lm_head EXL3 de 8 bits en prefill con M=256. Tambien se documenta soporte de decodificacion especulativa MTP (multi-token prediction) con MTP=k3, que alcanza 112,33 tok/s en decodificacion pura.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: el suite de evaluacion incluye estratos s1_math_physics y s2_rare_facts_cjk.
- Codigo y uso de herramientas: el estrato s0_code_tools evalua codigo y tool calling; el modelo base Qwen3.8-27B esta disenado para function calling.
- Contexto largo: evaluado en el estrato s3_long_ctx hasta 128k tokens, con soporte de estado recurrente Gated DeltaNet a 131.072 tokens.
- Multimodalidad: la cuantizacion incluye pesos de vision en 4 bits y un estrato s4_multimodal en la evaluacion, lo que indica capacidad de entrada de imagen en el modelo base.
- Decodificacion especulativa MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en detalle; el estrato s2_rare_facts_cjk sugiere cobertura de chino, japones y coreano.
- Etiquetas think: la model card no las menciona explicitamente para esta cuantizacion.

## Casos de uso

- Despliegue en GPU de consumo con 16 GiB de VRAM: el modelo cabe en 13,69 GiB a 26.788 tokens de contexto, por lo que una RTX 4080/4090 o similar puede ejecutarlo con vLLM y el plugin vllm-exl3-dense.
- Asistente de codigo en local: el estrato s0_code_tools y el soporte de tool calling permiten integrarlo en editores o pipelines de CI/CD sin depender de API externa, con licencia Apache-2.0 para uso comercial.
- Atencion al cliente multi-turno: la ventana de contexto verificada de 26,8k tokens permite mantener historiales largos de conversacion en una sola GPU.
- Procesamiento de documentos largos: el soporte de contexto hasta 128k en la evaluacion y el estado Gated DeltaNet lo hacen adecuado para resumir o extraer informacion de contratos, informes o expedientes.
- Analisis de imagenes y texto combinados: los pesos de vision en 4 bits permiten tareas de descripcion de imagenes, extraccion de datos de capturas o moderacion de contenido visual.
- Razonamiento matematico y fisico asistido: util para tutoria o generacion de problemas resueltos, dado el estrato s1_math_physics del suite de evaluacion.
- Servicio de inferencia de bajo coste: con 112,33 tok/s en decodificacion pura y MTP=k3, es viable para prototipos o entornos de desarrollo con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

Los datos de la model card son de divergencia KL frente al profesor BF16, no de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Checkpoint | Tronco | KL all-6 | KL text-5 | s0 code/tools | s3 contexto 128k | Deriva GDN 128k |
|---|---|---|---|---|---|---|
| EXL3 3.00bpw fp8head (v2) | 3,00 bpw | 0,12220 | 0,12344 | 0,19411 | 0,08895 | 0,1567 |
| Este modelo (2.50bpw fp8head v2) | 2,50 bpw | 0,18631 | 0,18794 | 0,27407 | 0,15342 | 0,2117 |
| NariQ 3.0bpw (GGUF trellis) | 3,00 bpw | 0,19662 | 0,20097 | 0,25639 | 0,14691 | 0,2133 |
| Control EXL3 4-bit head (Wave 2) | 2,50 bpw | 0,20698 | 0,20867 | 0,30430 | 0,18811 | 0,2149 |
| Baseline PTQ 2.50bpw fp8head (Wave 2) | 2,50 bpw | 0,20811 | 0,21010 | 0,30858 | 0,18932 | 0,2141 |
| NariQ 2.5bpw (GGUF trellis) | 2,50 bpw | 0,32254 | 0,32538 | 0,39230 | 0,31093 | 0,2999 |
| SCP_2.20bpw | 2,20 bpw | 0,30500 | 0,30650 | 0,41200 | 0,24900 | 0,2840 |

Rendimiento de inferencia declarado: 112,33 tok/s en decodificacion pura con MTP=k3, 13,69 GiB de VRAM activa a 26.788 tokens de contexto dentro de un limite de 16,0 GiB. Latencia de lm_head FP8: 0,86 ms en M=1 y M=4, 1,43 ms en prefill M=256.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,69 GiB activos a 26.788 tokens de contexto; 9,37 GiB de pesos de lenguaje y MTP en VRAM.
- GPU recomendadas: NVIDIA Blackwell SM120 (la model card menciona explicitamente esta arquitectura para las pruebas de lm_head); el plugin vllm-exl3-dense v0.3.4 es requisito.
- Cabe en GPU de consumo: si, en tarjetas con 16 GiB o mas (RTX 4080, RTX 4090, RTX 5080/5090 segun disponibilidad de SM120).
- Opciones de despliegue: vLLM con el plugin vllm-exl3-dense v0.3.4 (Apache-2.0, incluido en el repo); no se mencionan llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: 112,33 tok/s en decodificacion pura con MTP=k3; prefill M=256 con lm_head FP8 en 1,43 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Tronco | Contexto verificado | KL all-6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (2.50bpw fp8head) | 6.095.116.160 en safetensors | 2,50 bpw EXL3 | 26.788 tokens en 16 GiB | 0,18631 | Apache-2.0 | Hugging Face, 56 descargas |
| Qwen3.8-27B-EXL3-3.00bpw-fp8head | no disponible | 3,00 bpw EXL3 | no disponible | 0,12220 | Apache-2.0 | Hugging Face (mismo autor) |
| NariQ 2.5bpw (GGUF trellis) | no disponible | 2,50 bpw GGUF | no disponible | 0,32254 | no disponible | Hugging Face |
| NariQ 3.0bpw (GGUF trellis) | no disponible | 3,00 bpw GGUF | no disponible | 0,19662 | no disponible | Hugging Face |

La comparativa se limita a divergencia KL y tamano, ya que la informacion disponible no incluye benchmarks academicos para ninguno de los modelos.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce perdida de calidad medible: el KL de 0,18631 es un 52 % superior al del companero de 3,00 bpw (0,12220), especialmente en el estrato de codigo y herramientas (0,27407 frente a 0,19411).
- El formato EXL3 requiere el plugin vllm-exl3-dense y no es compatible con llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- La model card menciona pruebas en NVIDIA Blackwell SM120; el comportamiento en arquitecturas anteriores (Ampere, Hopper) no esta documentado.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible; se heredan del Qwen3.8-27B original.
- Idiomas soportados no especificados; la cobertura multilingue solo se infiere del estrato CJK del suite de evaluacion.
- El modelo tiene 56 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente nula.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- El contexto maximo verificado en vLLM es de 26.788 tokens con 16 GiB de VRAM; contextos mayores requieren mas memoria y no estan validados en esta configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-2.50bpw-fp8head
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Companero de 3,00 bpw: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-3.00bpw-fp8head
- Receta de cuantizacion: recipe_2.50bpw.yaml (incluida en el repositorio del modelo)
- Plugin vllm-exl3-dense v0.3.4 (Apache-2.0, incluido en el repositorio del modelo)
