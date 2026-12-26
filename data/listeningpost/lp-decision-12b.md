# listeningpost/LP-Decision-12B

## Resumen

LP-Decision-12B es un modelo de decision tipificada (typed decision engine) desarrollado por Listening Post sobre el modelo base google/gemma-4-12B-it. Su propuesta es un sistema de dos vias: un modo "System 1" de inferencia rapida (Gemma 4 12B afinado, FP8, 128k de contexto) y un modo "System 2" que anade un delta de pesos en forma de LoRA de rango 64 con signo invertido, sumando 0,26B de parametros servidos hasta un total de 12,26B.

La innovacion principal es la reconstruccion exacta de pesos mediante "weight-space programming": el fichero lp12b_think_lora_r64.safetensors codifica el delta truncado por SVD entre el modelo base y el checkpoint sys1, con valores singulares plegados simetricamente en las matrices A y B. El enrutado entre System 1 y System 2 lo decide un router L47 de 0,001 ms sobre las representaciones h46 y h47, con umbrales tau_obj=0.995, tau_lp=0.60 y un maximo de 512 tokens de pensamiento.

Es relevante ahora porque propone un patron de despliegue en una sola GPU con vLLM en FP8 (TRITON_ATTN), una latencia mediana de 31,76 ms y un pico de 43,58 GiB de VRAM sobre una RTX PRO 6000 de 96 GB. El autor lo presenta como un modelo de pesos abiertos seguro para uso comercial con licencia mitnc-1.0, aunque no detalla su contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4) con bifurcacion System 1 / System 2 mediante LoRA de rango 64 en espacio de pesos |
| Parametros totales | 12,26B parametros servidos (System 1 12,0B + System 2 0,26B) |
| Parametros activos | no disponible (no es un MoE clasico; el System 2 se activa por un router L47) |
| Longitud de contexto | 128k |
| Tipos de cuantizacion | FP8 (despliegue de referencia en vLLM); no disponible el resto |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.0 (etiquetada como license: other en Hugging Face) |
| Formato de pesos | safetensors (repositorio de 24,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y aplica una modificacion de pesos en el espacio de parametros: un LoRA de rango 64 (lp12b_think_lora_r64.safetensors) que codifica el delta truncado por SVD entre el checkpoint base y el checkpoint sys1. Los valores singulares se pliegan simetricamente como B = U_r * sqrt(Sigma_r) y A = sqrt(Sigma_r) * V_r^T, de modo que la reconstruccion es W_think = (W_sys1.float() + (lora_B.float() @ lora_A.float())).to(bfloat16), con signo +1.0, escala 1.0 y sin alpha separado. El script scripts/build_think_vllm.py reproduce el directorio think_vllm de forma determinista.

El servido combina System 1 (Gemma 4 12B afinado para decision, FP8, ~32 ms de latencia mediana) y System 2 (+0,26B, delta LoRA de rango 64) co-alojados en una misma GPU mediante vLLM FP8 con backend TRITON_ATTN. Un router L47, que consuma las representaciones h46 y h47, decide si activar System 2 con los umbrales tau_obj=0.995, tau_lp=0.60, w_sys2=0.50 y max_think=512. No se informa del numero de tokens de entrenamiento, la composicion del dataset ni del uso de RLHF o DPO.

## Capacidades

- Decision tipificada: el modelo recibe un estado y preguntas estructuradas y devuelve una decision indexada (API engine.decide({"state": ..., "questions": {...}})).
- Razonamiento en dos modos: System 1 rapido (~32 ms) y System 2 con hasta 512 tokens de pensamiento activado por router.
- Cobertura declarada del 100,0% en el Public Decision Index con 0 errores, 0 no soportados y 0 truncamientos.
- Indice de decision publico reportado: 0,69 en la version 0.3 del indice, con raw 77,51 en modo speed-locked.
- Ventana de contexto de 128k para estados largos.
- Despliegue por vLLM en FP8 sobre una sola GPU.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutado de incidencias en un pipeline de atencion al cliente: el modelo recibe el estado y una bateria de preguntas estructuradas y devuelve una decision indexada; el modo System 1 con ~32 ms mediana es adecuado para volumen alto y el router deriva a System 2 los casos ambiguos.
- Sistemas de decision en produccion con SLA estricto: con una mediana de 31,76 ms, un p80 de 352,70 ms y un maximo de 512 tokens de pensamiento, encaja en pipelines online donde la cola p80 debe quedar por debajo de un segundo.
- Clasificacion de documentos o tickets largos: la ventana de 128k permite pasar el estado completo sin troceado previo, lo que reduce el sesgo de troceado y las decisiones inconsistentes entre fragmentos.
- Agentes de decision en un solo paso con verificacion: el System 2 se activa cuando el router detecta baja confianza del System 1, de modo que las decisiones sensibles reciben un razonamiento adicional antes de emitir la salida.
- Despliegue on-premise en una sola GPU: el pico de 43,58 GiB cabe en tarjetas de 48 GB configurando kv_cache_memory_bytes=4 * 1024**3 y comodamente en 80 GB, lo que permite mantener la inferencia dentro del perimetro de datos.
- Evaluacion reproducible de comportamiento de decision: el script build_think_vllm.py y el indice Public Decision Index 0.3 permiten reproducir la reconstruccion de pesos y medir el indice en entornos propios.
- Politicas de triaje o moderacion: la salida tipificada y el control de errores (0 errores y 0 no soportados reportados) resultan adecuados para sistemas que requieren una respuesta valida para cada entrada, sin casos sin tratar.

## Benchmarks y rendimiento

Datos de latencia y VRAM publicados por el autor en una RTX PRO 6000 (96 GB), batch size 1, 243 peticiones estratificadas:

| Metrica | Valor |
|---|---|
| Mediana (p50) | 31,76 ms (objetivo < 1.000 ms: PASS) |
| Media | 800,11 ms (objetivo < 1.000 ms: PASS) |
| Percentil 80 (p80) | 352,70 ms (objetivo < 1.000 ms: PASS) |
| Pico de VRAM | 43,58 GiB |
| Public Decision Index 0.3 | 70,69 (raw: 77,51, modo speed-locked) |
| Cobertura | 100,0% (0 errores, 0 no soportados, 0 truncamientos) |
| Latencia del router L47 | 0,001 ms |

No se han publicado resultados de benchmarks en la informacion disponible en cuanto a MMLU, HumanEval, GSM8K u otros estandares de evaluacion general.

## Requisitos de hardware

- VRAM estimada: 43,58 GiB de pico en FP8 segun la medicion del autor para el despliegue completo (System 1 + System 2).
- Tarjetas recomendadas: RTX PRO 6000 (96 GB) es la referencia medida; cabe tambien en tarjetas de 80 GB.
- Tarjetas de 48 GB: factible segun el autor ajustando kv_cache_memory_bytes=4 * 1024**3.
- GPU de consumo: no se proporcionan datos para tarjetas de consumo (RTX 4090 u otras); no disponible.
- Despliegue: vLLM FP8 con backend TRITON_ATTN es el unico entorno de ejecucion documentado. Entorno fijado: Python 3.12.16, CUDA 13.0, torch 2.14.0, vllm 0.34.1rc1.dev474+g6b013f577, transformers 5.24.1, safetensors 0.8.0.
- Latencia y throughput: p50 31,76 ms, media 800,11 ms y p80 352,70 ms con batch size 1; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LP-Decision-12B | 12,26B servidos (12,0B + 0,26B) | 128k | mitnc-1.0 (license: other) | Hugging Face, 0 descargas, 0 likes | Decision tipificada con router L47; latencia p50 31,76 ms en RTX PRO 6000 |
| google/gemma-4-12B-it | 12B | no disponible en la busqueda | licencia de Gemma | modelo base publico | Modelo base sobre el que se construye LP-Decision-12B |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia: el repositorio figura como license: other con licencia denominada mitnc-1.0. El autor la describe como "commercial-safe", pero el texto de la licencia no esta incluido en la informacion disponible; hay que revisar el fichero LICENSE antes de un uso comercial.
- No se proporciona informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Idiomas soportados no disponibles; el comportamiento multilingue es una incognita.
- El modelo esta orientado a decisiones tipificadas con una API concreta (engine.decide con estado y preguntas); no se documentan capacidades de generacion libre, codigo, matematicas o tool calling.
- Riesgo de alucinacion: no se documenta evaluacion especifica. El mecanismo de cobertura del 100,0% se refiere al indice de evaluacion del autor, no a una garantia general de correccion.
- El entorno de ejecucion esta fuertemente fijado (vLLM dev, CUDA 13.0, torch 2.14.0, commits concretos de karpo-decision y decision-index); desviarse de esas versiones no esta soportado.
- La reproducibilidad depende de ejecutar scripts/build_think_vllm.py; omitir la reconstruccion del directorio think_vllm impide el modo System 2.
- Las metricas de latencia provienen de una sola configuracion (RTX PRO 6000, batch size 1); el comportamiento en otras GPUs y con concurrencia no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que el ecosistema de usuarios y validacion independiente es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/LP-Decision-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio karpo-decision (commit fijado): https://github.com/machinepulse-ai/karpo-decision
- Repositorio decision-index (commit fijado): https://github.com/apolinario/decision-index
