# MrKingLollipop/NemoChonk-Nano-95B-A7B-MLX-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-MLX-MXFP4 es un port nativo a Apple Silicon (MLX) del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario MrKingLollipop. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token, disenado para generacion de texto, programacion y flujos agente.

El modelo destaca por su ventana de contexto de 1 millon de tokens, una arquitectura que combina atencion lineal Gated DeltaProduct (GDP) en mas del 75 % de las capas, atencion SparseMQA con indice DSA top-2048 y un cabezal de decodificacion especulativa MTP de profundidad 3. Esta version MLX preserva los expertos enrutados en MXFP4 de forma bit-identica y cuantiza el tronco compartido a 4 bits, con un checkpoint de 49,0 GiB.

Es relevante porque permite ejecutar un modelo MoE de 95B con contexto de 1M en Macs con Apple Silicon de 64 GB o 128 GB de memoria unificada, algo impensable con cuantizaciones tradicionales, gracias a un runner incluido con offloading de expertos a NVMe y un KV cache muy reducido (aproximadamente 0,25 GiB para 106 000 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaProduct (GDP), SparseMQA + DSA top-2048, WideResidual de 3 flujos y MistralLatentMoE (512 expertos, top-10) |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | 1 000 000 tokens |
| Tipos de cuantizacion | MXFP4 (E2M1 + escalas E8M0 de bloque 32) en expertos enrutados; 4 bits MLX (group_size=64) en tronco compartido; routers, gates, GDP y normas en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), checkpoint total de 49,0 GiB; repo de 52,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con innovaciones especificas de la familia Mistral 5: tres flujos residuales (WideResidual), atencion lineal recurrente Gated DeltaProduct con tres transformaciones de Householder en mas del 75 % de las capas, y atencion SparseMQA sin posiciones explicitas (NoPE) con un indice de rayos DSA top-2048 y un unico cabezal KV de dimension 256. El bloque MoE MistralLatentMoE tiene 512 expertos con top-10 activos por token. Incluye un cabezal de decodificacion especulativa MTP (Multi-Token Prediction) de profundidad 3 integrado en el modelo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Esta version concreta es un port de cuantizacion: los expertos MXFP4 se conservan sin re-cuantizacion (perdida cero) y el tronco BF16 se cuantiza a 4 bits, manteniendo en mayor precision los componentes sensibles (routers, gates de WideResidual, parametros recurrentes de GDP, normas e indice DSA).

## Capacidades

- Generacion de texto en contexto largo (hasta 1M de tokens) con KV cache de aproximadamente 0,25 GiB para 106 000 tokens.
- Programacion y generacion de codigo (el modelo esta etiquetado como `coding` y `agentic`).
- Razonamiento con esfuerzo configurable mediante el parametro `reasoning_effort` (`low`, `high`, `max`).
- Soporte para flujos agente y razonamiento multi-paso (etiqueta `agentic`).
- Decodificacion especulativa integrada (MTP depth=3) para acelerar la generacion.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de programacion en local para Mac: el modelo genera codigo en Rust, Python y otros lenguajes con el runner incluido en el repositorio, sin necesidad de GPU dedicada, aprovechando la memoria unificada del Apple Silicon.
- Analisis de repositorios completos: con 1M de tokens de contexto y un KV cache minimo, se puede cargar un repositorio entero (106 000+ tokens medidos) y responder preguntas sobre el codigo sin fragmentar en trozos.
- Agentes autonomos de larga duracion: el soporte `agentic` y la decodificacion especulativa MTP permiten mantener sesiones de agente multi-paso con latencia estable incluso en contexto largo (aproximadamente 70,5 tok/s a 106K tokens segun el autor).
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como servicio local en un Mac mini o Mac Studio para revision de codigo, generacion de tests o parches, evitando enviar codigo a APIs externas.
- Razonamiento con nivel de esfuerzo ajustable: para tareas de matematicas o logica se puede usar `reasoning_effort="max"`, y para tareas simples `"low"`, controlando coste y latencia.
- Prototipado de aplicaciones de IA en Apple Silicon: el runner de un solo archivo (`nemochonk_mlx_runner.py`) y la API compatible con `mlx-lm` permiten levantar un endpoint local de generacion de texto sin infraestructura adicional.
- Investigacion sobre arquitecturas de atencion lineal: al incluir GDP, SparseMQA y DSA, es util para experimentar con atencion eficiente en contexto largo en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta mediciones de rendimiento de inferencia en un M5 Max de 128 GB: aproximadamente 72-81 tok/s en contexto corto y aproximadamente 70,5 tok/s a 106 000 tokens con MTP depth=3. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 47,5 GiB para ejecutar el modelo completo en memoria unificada (checkpoint de 49,0 GiB); el autor indica un rango de 47-52 GiB con offloading de expertos a NVMe.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o 128 GB (medido en M5 Max de 128 GB). No esta disenado para GPUs NVIDIA/AMD: el formato es MLX y Metal.
- Cabe en consumer GPU: solo en Macs con Apple Silicon de 64 GB o mas; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: `mlx-lm` (API Python), el runner incluido `nemochonk_mlx_runner.py` con offloading NVMe (24 hilos, `os.preadv` zero-copy) y `SlotCache` de expertos. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 72-81 tok/s en contexto corto y aproximadamente 70,5 tok/s a 106K tokens (M5 Max 128 GB, MTP depth=3).
- Dependencias: `mlx-lm`, `transformers`, `mistral-common`, `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MLX-MXFP4 | 95,2 B totales / 6,7 B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, solo MLX/Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2 B totales / 6,7 B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato original |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU x86 sin conversion adicional.
- Requiere al menos 64 GB de memoria unificada para ejecucion completa en RAM; con menos memoria depende del offloading a NVMe, con la penalizacion de latencia correspondiente.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones especificas de uso; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Los idiomas soportados no estan documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es la organizacion Mistral; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- El recuento de parametros no esta verificado por la plataforma; el tamano de pesos y los requisitos de memoria se basan en las afirmaciones del autor.
- La cuantizacion del tronco compartido a 4 bits puede introducir degradacion en tareas sensibles a precision, aunque los expertos MXFP4 se conservan sin perdida.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Nano-95B-A7B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runner incluido: `nemochonk_mlx_runner.py` (en el repositorio de Hugging Face)
- Licencia: `LICENSE.md` (en el repositorio de Hugging Face)
