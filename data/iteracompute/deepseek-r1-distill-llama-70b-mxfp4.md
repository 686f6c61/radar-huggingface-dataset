# IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4

## Resumen

IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4 es una cuantizacion en OCP MXFP4 (formato de punto flotante de 4 bits con escalas E8M0 por bloque de 32 pesos) del modelo denso deepseek-ai/DeepSeek-R1-Distill-Llama-70B, un transformer de 70.000 millones de parametros derivado de Llama-3.3-70B y destilado con datos de razonamiento de DeepSeek-R1. Lo publica IteraCompute, que se presenta como el primer build MXFP4 de este modelo compatible con `compressed-tensors` y con despliegue cruzado entre NVIDIA Blackwell, Hopper/Ampere mediante Marlin W4A16 y AMD ROCm.

El checkpoint reduce el peso de 131,42 GiB en BF16 a 37,78 GiB (-71,2 %), lo que permite ejecutarlo en una sola GPU de 48-80 GB (L40S, RTX 6000 Ada, A100, H100 o RTX PRO 6000 Blackwell) en lugar de requerir dos aceleradores de 80 GB. Se conservan en BF16 nativo `embed_tokens`, `lm_head` y las 161 RMSNorms, y las 560 matrices lineales densas se cuantizan con una busqueda MSE de tres candidatos de escala E8M0 por bloque, con un SQNR medio de 18,962 dB.

El modelo hereda la licencia MIT del modelo base y esta orientado a generacion de texto con razonamiento paso a paso, matematicas y codigo, en ingles y chino principalmente. Es relevante porque demuestra que un modelo de razonamiento de 70B puede desplegarse en hardware de gama profesional de 48 GB sin recurrir a cuantizaciones GGUF de menor fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama), 80 capas, hidden_size 8192, intermediate_size 28672 |
| Parametros totales | 70B (modelo base DeepSeek-R1-Distill-Llama-70B; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size 32, escalas E8M0 con busqueda MSE de 3 candidatos); pesos BF16 para embeddings, lm_head y RMSNorms |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 9 shards, 1283 tensores, 37,78 GiB |

## Arquitectura y entrenamiento

El modelo es una destilacion de razonamiento de DeepSeek-R1 sobre la arquitectura Llama-3.3-70B: 80 capas transformer densas con atencion por grupos y MLP SwiGLU, con `hidden_size=8192` e `intermediate_size=28672`. El entrenamiento original de DeepSeek-R1-Distill-Llama-70B consistio en ajuste fino supervisado sobre datos de razonamiento generados por DeepSeek-R1, lo que le ensena a emitir cadenas de pensamiento extensas antes de la respuesta final. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO en la destilacion.

La innovacion de este repositorio es la cuantizacion. Las 560 matrices lineales densas se almacenan en MXFP4 con bloques de 32 pesos y escalas E8M0; para cada bloque se evalua un conjunto de tres escalas candidatas (E_base - 1, E_base y E_base + 1) y se elige la que minimiza el error cuadratico medio. El resultado es un SQNR medio de 18,962 dB (minimo 17,71 dB, RMSE aproximado del 11,27 %). Los pesos cuantizados ocupan 33,87 GiB y los tensores preservados en BF16, 3,92 GiB. El formato es compatible con vLLM mediante kernels Marlin W4A16 en Ampere y Hopper, kernels nativos MXFP4 en Blackwell y ROCm en AMD.

## Capacidades

- Generacion de texto con modo de razonamiento extendido: el modelo emite cadenas de pensamiento antes de responder, usando etiquetas think heredadas del proceso de destilacion de DeepSeek-R1.
- Razonamiento matematico: resolucion de problemas de varios pasos con verificacion intermedia.
- Generacion y depuracion de codigo en lenguajes habituales, con explicacion del razonamiento.
- Razonamiento logico y respuesta a preguntas de dominio general.
- Capacidades multilingues, con enfasis en ingles y chino.
- Conversacion multi-turno en formato chat.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion o calculo tecnico mostrando el desarrollo paso a paso, util en herramientas educativas o de validacion de calculos donde se necesita auditar el razonamiento.
- Generacion de codigo en entornos con GPU de 48 GB: al caber en una L40S o RTX 6000 Ada, permite servir un modelo de 70B para autocompletado, revision de codigo y explicacion de errores sin infraestructura multi-GPU.
- Analisis de documentos tecnicos largos: la ventana de contexto del modelo base (no confirmada en este repo) permite resumir y extraer conclusiones de informes extensos con razonamiento previo.
- Tutoria conversacional multi-turno: el formato chat y la cadena de pensamiento permiten mantener sesiones donde el modelo explica su razonamiento al estudiante.
- Evaluacion de calidad de razonamiento en pipelines de investigacion: el checkpoint MXFP4 sirve para medir la degradacion introducida por la cuantizacion frente al BF16 en tareas de matemticas y logica.
- Despliegue en entornos ROCm: el soporte nativo en MI350X/MI355X permite servir el modelo en infraestructura AMD sin conversion adicional.
- Prototipado en estacion de trabajo con RTX PRO 6000 de 96 GB: permite ejecutar el modelo junto con un margen amplio de KV cache para contextos largos o lotes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la fidelidad de cuantizacion: SQNR medio de 18,962 dB, minimo de 17,71 dB y RMSE aproximado del 11,27 % sobre las matrices lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 37,78 GiB de pesos en MXFP4; con overhead de runtime y KV cache, el despliegue practico requiere una GPU de 48 GB o superior.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) y B200 con kernels MXFP4 nativos; H100 y A100 mediante Marlin W4A16; L40S y RTX 6000 Ada de 48 GB como minimo practico; AMD MI350X/MI355X con ROCm.
- Cabe en GPU consumer: no en tarjetas de 24 GB (RTX 4090); el modelo esta pensado para gama profesional de 48 GB o superior.
- Opciones de despliegue: vLLM con `compressed-tensors` y kernels Marlin/MXFP4; el repo esta etiquetado como libreria vllm. No se documentan otras opciones como llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia |
|---|---|---|---|---|
| IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4 | 70B denso | No disponible | MXFP4, 37,78 GiB (SQNR 18,962 dB) | MIT |
| deepseek-ai/DeepSeek-R1-Distill-Llama-70B (BF16) | 70B denso | No disponible | BF16, 131,42 GiB | MIT |
| IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4 | 70B denso | No disponible | NVFP4, 39,78 GiB (SQNR 20,633 dB) | MIT |

Frente al BF16 original, el build MXFP4 reduce el peso un 71,2 % a costa de una perdida de fidelidad medida en 18,962 dB de SQNR. Frente al build NVFP4 hermano, MXFP4 sacrifica 1,5 dB de SQNR a cambio de compatibilidad con Hopper, Ampere y ROCm, mientras que NVFP4 solo ofrece kernels nativos en Blackwell.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce un error de reconstruccion medible (SQNR medio 18,962 dB, RMSE aproximado del 11,27 %), que puede degradar tareas sensibles como razonamiento matematico de precision o generacion de codigo complejo frente al BF16.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados: las cadenas de pensamiento pueden contener pasos plausibles pero incorrectos.
- Sesgos no documentados en la informacion disponible; el modelo base hereda los sesgos de Llama-3.3 y de los datos de destilacion de DeepSeek-R1.
- Cobertura idiomatica principal en ingles y chino; el rendimiento en castellano no esta verificado.
- La longitud de contexto no se especifica en este repositorio; debe consultarse la del modelo base antes de planificar casos de uso con contextos largos.
- El soporte depende de vLLM y de kernels Marlin o MXFP4; no se garantiza funcionamiento en otros runtimes.
- El recuento de parametros no esta verificado en el repo y no debe inferirse de los tamanos de peso para calcular VRAM.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Build NVFP4 hermano: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
