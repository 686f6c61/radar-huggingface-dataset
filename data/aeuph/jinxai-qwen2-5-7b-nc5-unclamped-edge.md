# AEUPH/jinxai-qwen2.5-7b-nc5-unclamped-edge

## Resumen

`AEUPH/jinxai-qwen2.5-7b-nc5-unclamped-edge` es una cuantizacion experimental del modelo `Qwen/Qwen2.5-7B-Instruct` publicada por el usuario AEUPH bajo el nombre de JINXAI NEXUS NC5-UE. El modelo parte de los pesos originales de Qwen2.5-7B-Instruct (14,19 GB) y aplica una tecnica propia denominada Sparse Boundary Routing Architecture, que combina un "nucleo nulo" (`0/0/0/0/0`) que representa aproximadamente el 92 % del interior de cada fila como skip-ops implicitos, y unos bordes externos en FP16 sin recorte (8 % por fila) que preservan los pesos atipicos (outliers) y los picos de atencion.

El resultado es un manifold de 3,98 GB, unas 3,57 veces menor que el modelo original, con 196 capas lineales cuantizadas a 2,562 bits efectivos por peso. La propuesta se orienta a edge AI y a la transmision de deltas dispersos mediante un protocolo MCP propietario (JINXAI MCP 2.0). La relevancia actual es limitada: se trata de un experimento de cuantizacion extrema con metricas de fidelidad modestas (similitud coseno media de 0,642551 y RMSE de 0,012939), no de un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con cuantizacion NC5-UE de frontera dispersa |
| Parametros totales | 7B (heredados de Qwen2.5-7B-Instruct; no se indica recuento tras cuantizacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero la model card no lo confirma para esta variante) |
| Tipos de cuantizacion | NC5-UE: 2,562 bits efectivos por peso en 196 tensores lineales; bordes en FP16 sin recorte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 4,3 GB) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un proceso de reconstruccion y cuantizacion sobre `Qwen/Qwen2.5-7B-Instruct`. La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only con atencion completa y RoPE. Sobre esa base, el autor aplica la denominada NC5-UE Sparse Boundary Routing Architecture, que segun la model card consta de tres elementos: un nucleo nulo duro (`0/0/0/0/0`) que cubre el 92,0 % del interior de cada fila y se colapsa a skip-ops implicitos que no se transmiten por el payload MCP; unos bordes externos en FP16 sin recorte que cubren el 8 % por fila y preservan los super-pesos atipicos con una retencion maxima media de outliers de 1,0; y dos guardarrailes, un Edge-Density Governor por fila limitado al 10 % (sin divergencia de warp) y un techo suave de outliers solo por encima de |x| > 1e4 para evitar Inf/NaN.

El proceso se ejecuto, segun el autor, en una GPU Vultr NVIDIA A16. No se documentan datos de entrenamiento adicionales, fases de RLHF o DPO, ni el conjunto de calibracion utilizado para la cuantizacion. Las unicas metricas de fidelidad publicadas son la similitud coseno media (0,642551), el RMSE medio (0,012939) y la retencion de outliers (100,00 %). El autor incluye un SHA-256 del artefacto: `20a2b333e1d8459ac5e2d0c02ff0842f70dbc472f8f23e2464fd6e55c804ae70`.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del modelo base, aunque degradadas por la cuantizacion agresiva (similitud coseno media de 0,64 frente al original).
- Soporte de tool calling y function calling: presumiblemente heredado del modelo base, pero no verificado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado para esta variante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: cuantizacion de frontera dispersa con skip-ops implicitos y transmision de deltas por MCP 2.0 (72 herramientas en vivo segun el autor).

## Casos de uso

- Despliegue en dispositivos edge con memoria limitada: el manifold de 3,98 GB permite cargar una variante de 7B en GPUs consumer de 8 GB o en placas embebidas con 4-6 GB de VRAM, algo inviable con los 14,19 GB del modelo original en FP16. Es el caso de uso principal declarado por el autor.
- Offload de capas en ComfyUI: el autor publica un estimador de offload (`mcp.dubwarz.live/comfy-estimator`) para planificar que capas residen en GPU y cuales se transmiten por MCP, util en estaciones de trabajo con VRAM escasa.
- Prototipado de routing disperso en investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion a 2,562 bits efectivos con preservacion de outliers, comparando la similitud coseno y el RMSE frente al modelo base.
- Servicio de generacion de texto de bajo coste en entornos con restricciones de ancho de banda: al no transmitir el nucleo nulo (92 % de cada fila), el payload MCP se reduce de forma significativa, adecuado para enlaces lentos o intermitentes.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia negativa o positiva frente a metodos estandar (GPTQ, AWQ, GGUF Q4_K_M) al medir fidelidad frente al modelo original.
- Integracion en pipelines MCP 2.0: el autor ofrece un portal con 72 herramientas en vivo y un registro oficial (`io.github.aeuphoraex/jinxai-nexus-mcp`), pensado para orquestar agentes que consuman deltas dispersos del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de reconstruccion frente al modelo base:

| Metrica | Valor |
|---|---|
| Tamano original | 14,19 GB |
| Tamano NC5-UE | 3,98 GB (3,57x menor) |
| Capas lineales cuantizadas | 196 tensores a 2,562 bits efectivos |
| Retencion de outliers | 100,00 % |
| Similitud coseno media | 0,642551 |
| RMSE medio | 0,012939 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para el manifold de 3,98 GB en FP16 en los bordes, mas overhead de activaciones y KV cache; no se documenta el consumo real.
- GPU recomendadas: el autor uso una Vultr NVIDIA A16 para el proceso de reconstruccion; para inferencia no se especifican modelos recomendados.
- Cabe en GPU consumer: si, el tamano de 3,98 GB permite cargarlo en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) y potencialmente en GPUs de 6 GB con contexto corto.
- Opciones de despliegue: la model card no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El autor propone un flujo propietario basado en MCP 2.0 (`mcp.dubwarz.live`) y un estimador de offload para ComfyUI. Al ser safetensors con cuantizacion no estandar, la carga en frameworks convencionales no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AEUPH/jinxai-qwen2.5-7b-nc5-unclamped-edge` | 7B | No disponible | 3,98 GB (repo 4,3 GB) | Apache 2.0 | Hugging Face, 101 descargas |
| `Qwen/Qwen2.5-7B-Instruct` (base) | 7B | 131.072 tokens (segun documentacion de Qwen) | 14,19 GB en FP16 | Apache 2.0 | Hugging Face, ampliamente usado |
| `Qwen/Qwen2.5-7B-Instruct-GGUF` (Q4_K_M) | 7B | 131.072 tokens | Aproximadamente 4,7 GB | Apache 2.0 | Hugging Face, compatible con llama.cpp |
| `Qwen/Qwen2.5-7B-Instruct-AWQ` | 7B | 131.072 tokens | Aproximadamente 4,5 GB | Apache 2.0 | Hugging Face, compatible con vLLM |

Frente a las cuantizaciones estandar (GGUF Q4_K_M o AWQ), esta variante ocupa un tamano similar o ligeramente inferior (3,98 GB) pero con una fidelidad inferior (similitud coseno media de 0,64) y sin soporte documentado en los runners habituales. Su ventaja diferencial es el esquema de routing disperso por MCP, no la calidad del modelo.

## Limitaciones y advertencias

- Fidelidad reducida: la similitud coseno media de 0,642551 frente al modelo base indica una degradacion notable de la representacion; el RMSE medio de 0,012939 es bajo en terminos absolutos pero no garantiza calidad generativa.
- Riesgo de alucinacion: al ser una cuantizacion agresiva a 2,562 bits efectivos, es previsible un aumento de alucinaciones y errores en tareas de razonamiento y codigo, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados; al heredar el modelo base Qwen2.5-7B-Instruct, arrastra los sesgos de este, pero no se han analizado para esta variante.
- Limitaciones de contexto e idioma: la model card no especifica la longitud de contexto efectiva tras la cuantizacion ni los idiomas soportados. No se puede asumir que preserve los 131.072 tokens del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el flujo de despliegue propuesto por el autor depende de un portal MCP propietario (`mcp.dubwarz.live`) cuyas condiciones no se detallan.
- Caveat de produccion: la cuantizacion es no estandar y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El modelo tiene 101 descargas y 0 likes, sin validacion independiente conocida. El proceso se ejecuto en una unica GPU A16 y no se publica el conjunto de calibracion.
- Trazabilidad: el autor publica un SHA-256 del artefacto, pero no se ofrece informacion sobre la reproducibilidad del proceso de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen2.5-7b-nc5-unclamped-edge
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Portal MCP 2.0: https://mcp.dubwarz.live/
- Estimador de offload para ComfyUI: https://mcp.dubwarz.live/comfy-estimator
- Registro MCP oficial: `io.github.aeuphoraex/jinxai-nexus-mcp`
- Wiki tecnica: https://github.com/aeuphoraex/jinxai-nexus-mcp/wiki
- Comunidad oficial: https://www.reddit.com/r/dubwarz/
