# Harsha001/LFM3-1.7B-ROCmFPX

## Resumen

LFM3-1.7B-ROCmFPX es una cuantizacion GGUF del modelo LiquidAI/LFM3-1.7B, publicado por el usuario Harsha001 y orientado a ejecucion en GPUs AMD mediante el fork ROCmFPX de llama.cpp. El modelo base es un transformer tri-hibrido de 1.728 millones de parametros disenado por Liquid AI para agentes locales, tool calling y salida estructurada, con una ventana de contexto de hasta 256K tokens.

La relevancia de esta ficha radica en que ofrece pesos en formatos de baja precision (8, 6 y 4 bits) con tipos de peso especificos para ROCmFPX, que funcionan sobre HIP/ROCm y Vulkan, incluyendo kernels FP4 para Strix Halo. El repositorio incluye mediciones de divergencia KL frente al modelo BF16, lo que permite evaluar el coste de calidad de cada cuantizacion. No obstante, el autor advierte de que los archivos se probaron en CPU y no en hardware AMD, y de que el repositorio tiene previsto eliminar los archivos en un plazo de una o dos semanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido: convoluciones cortas con compuerta, atencion de ventana deslizante y atencion global |
| Parametros totales | 1.728.801.742 (1,7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX), ROCmFPX 6-bit (Q6_0_ROCMFPX), ROCmFP4-FAST 4-bit para Strix Halo |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B utiliza una arquitectura tri-hibrida que combina convoluciones cortas con compuerta, atencion de ventana deslizante y atencion global, lo que le permite manejar contextos de hasta 256K tokens con un coste computacional reducido. Esta cuantizacion concreta se genero a partir de un GGUF BF16 del modelo original mediante el script `convert_hf_to_gguf.py` del fork ROCmFPX, seguido de la construccion de una importance matrix sobre el texto de calibracion `calibration_datav3` en fragmentos de 512 tokens y de la cuantizacion con `llama-quantize --imatrix`.

La variante de 6 bits se genero con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos y se aplica en tiempo de ejecucion sin configuracion adicional, y con `--token-embedding-type q6_K`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y salida estructurada.
- Tool calling y function calling, segun la descripcion del modelo base.
- Uso en agentes locales y razonamiento multi-paso.
- Contexto largo de hasta 256K tokens gracias a la atencion hibrida.
- Ajustes de muestreo recomendados por Liquid AI: temperatura 0,1, top-k 50 y repetition penalty 1,1 para chat, tool use y agentes; temperatura 1,0, top-p 0,95 y top-k 20 para matematicas.
- Capacidades multilingues: no disponibles.
- No se mencionan capacidades de vision ni audio en esta cuantizacion (LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp upstream).

## Casos de uso

- Agentes locales en equipos AMD: el modelo puede ejecutarse con llama-server del fork ROCmFPX sobre GPUs AMD (gfx1151 para Strix Halo, gfx1100 para RX 7900) con `-ngl 99` para descargar todas las capas en GPU, lo que permite agentes de escritorio sin depender de la nube.
- Atencion al cliente automatizada: la ventana de 256K tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de soporte inyectada en el contexto.
- Generacion de codigo con tool calling: el modelo base esta disenado para function calling y salida estructurada, por lo que puede integrarse en pipelines que invoquen herramientas externas y devuelvan JSON validado.
- Extraccion de informacion estructurada: con temperatura baja (0,1) y salida estructurada, es adecuado para convertir texto libre en registros JSON o formularios en procesos de ingestion de datos.
- Despliegue en Strix Halo con el archivo de 4 bits: el fichero ROCmFP4-FAST de 1,06 GB esta pensado para los kernels FP4 rapidos del fork, util en equipos con memoria limitada donde prima la velocidad sobre la fidelidad al BF16.
- Evaluacion de cuantizaciones en investigacion: las metricas de divergencia KL y coincidencia de token top incluidas en la model card permiten comparar el impacto de cada cuantizacion frente al BF16 en tareas de generacion.
- Razonamiento matematico en local: con los ajustes de muestreo recomendados para matematicas (temperatura 1,0, top-p 0,95, top-k 20), el modelo puede resolver problemas aritmeticos en entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de fidelidad de cuantizacion frente al BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU:

| Archivo | Tamano | Pesos | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| Q8_0_ROCMFPX | 1,80 GB | ROCmFPX 8-bit con escalas por tensor | 0,0044* | 96,8%* |
| Q6_K_ROCMFPX (recomendado) | 1,43 GB | ROCmFPX 6-bit con escalas por tensor | 0,0132 | 94,3% |
| Q4_0_ROCMFP4_STRIX_O8 | 1,06 GB | ROCmFP4-FAST 4-bit, atencion y salida en 8-bit | 0,159* | 80,5%* |
| Q8_0 stock (referencia) | 1,85 GB | llama.cpp Q8_0 | 0,0031 | 97,2% |
| Q4_K_M stock (referencia) | 1,10 GB | llama.cpp Q4_K_M | 0,0922 | 85,5% |
| Q6_K stock (referencia) | 1,43 GB | llama.cpp Q6_K | 0,0160 | 93,8% |

Los valores marcados con asterisco provienen de una ejecucion de octubre con recetas casi identicas, ya que los archivos de 8 y 4 bits se anadieron el 20 de noviembre de 2026. El archivo de 6 bits supera al Q6_K stock al mismo tamano (0,0132 frente a 0,0160 de divergencia KL). El archivo de 4 bits para Strix Halo se aleja mas del BF16 que el Q4_K_M stock (0,159 frente a 0,0922).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,06 GB (4 bits), 1,43 GB (6 bits) y 1,80 GB (8 bits) solo para pesos; hay que sumar la memoria del contexto KV, que crece con la ventana utilizada (hasta 256K tokens).
- GPU recomendadas: AMD Strix Halo (gfx1151) para el archivo ROCmFP4-FAST; RX 7900 (gfx1100) u otras AMD con soporte HIP/ROCm para los archivos de 6 y 8 bits; tambien compatible con Vulkan.
- Cabe en GPU consumer: si, cualquier GPU con al menos 2-4 GB de VRAM libre para los archivos de 6 y 8 bits, siempre que use el fork ROCmFPX.
- Opciones de despliegue: llama-server del fork HV3002/ROCmFPX (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`). llama.cpp stock, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput estimados: no disponibles; el autor indica que los archivos se comprobaron en CPU y no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-ROCmFPX (este) | 1,7B | 256K | ROCmFPX 8/6/4 bits | LFM Open License v1.0 | Requiere fork ROCmFPX; probado solo en CPU |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 256K | BF16 y cuantizaciones estandar | LFM Open License v1.0 | Modelo original de Liquid AI, sin cuantizacion especifica para AMD |
| LFM3-1.7B en Q6_K stock | 1,7B | 256K | Q6_K (llama.cpp stock) | LFM Open License v1.0 | Mismo tamano que el 6-bit ROCmFPX pero mayor divergencia KL (0,0160 frente a 0,0132) |
| LFM3-1.7B en Q4_K_M stock | 1,7B | 256K | Q4_K_M (llama.cpp stock) | LFM Open License v1.0 | Menor divergencia KL que el archivo 4-bit Strix (0,0922 frente a 0,159) |

## Limitaciones y advertencias

- Los archivos ROCmFPX (8, 6 y 4 bits) requieren el fork HV3002/ROCmFPX; llama.cpp stock, LM Studio, Ollama y otras builds pueden no cargarlos.
- El autor advierte de que los archivos se comprobaron en CPU y no se han probado en hardware AMD, por lo que el rendimiento real en GPU es desconocido.
- El repositorio tiene previsto eliminar los archivos en una o dos semanas desde el 13 de diciembre de 2026; el README permanecera como documentacion.
- El archivo de 4 bits para Strix Halo presenta una divergencia KL de 0,159 frente al BF16, mayor que el Q4_K_M stock (0,0922); para tareas donde la calidad importa mas que el tamano conviene usar el de 6 u 8 bits.
- Licencia LFM Open License v1.0: el uso comercial solo esta permitido para empresas con ingresos anuales inferiores a 10 millones de dolares; por encima no queda cubierto.
- No es una release oficial de Liquid AI; todo el credito del modelo corresponde a sus autores.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- Las metricas de los archivos de 8 y 4 bits provienen de una ejecucion previa con recetas casi identicas y estan pendientes de actualizacion.
- LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp upstream y no estan soportados por este fork.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
