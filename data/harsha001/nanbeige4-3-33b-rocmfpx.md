# Harsha001/Nanbeige4.3-33B-ROCmFPX

## Resumen

Nanbeige4.3-33B-ROCmFPX es una cuantizacion GGUF del modelo denso Nanbeige/Nanbeige4.3-33B, realizada por el usuario Harsha001 con el formato ROCmFPX, un fork de llama.cpp orientado a tipos de peso de baja precision para GPUs AMD (Vulkan y HIP/ROCm). El modelo base es un transformer denso de 33.118.977.024 parametros desarrollado por Nanbeige, entrenado para tareas de razonamiento, generacion de codigo y uso como agente, con soporte de tool calling y un modo de razonamiento interno activado por defecto mediante etiquetas think.

La relevancia de esta ficha radica en que el repositorio ofrece cuatro cuantizaciones (8-bit, 6-bit y dos variantes de 4-bit) con metricas de calidad medidas frente al modelo BF16 de referencia (perplejidad 21.52 en WikiText-2), lo que permite elegir el compromiso entre tamano en disco y fidelidad de pesos. El archivo recomendado por el autor es el de 6 bits (27.3 GB, KLD 0.0220), pensado para equipos con 32 GB o mas de VRAM o para plataformas como Strix Halo. El modelo soporta contexto nativo de hasta 512K tokens y se distribuye bajo licencia Apache-2.0.

Es importante senalar que estas cuantizaciones requieren el fork HV3002/ROCmFPX y que, segun el propio autor, no han sido probadas todavia en hardware AMD. Ademas, el autor anuncio que los archivos del repositorio se eliminaran en un plazo de una o dos semanas, por lo que el repositorio debe considerarse documentacion mas que una fuente estable de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nanbeige4.3-33B) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 512K tokens segun el modelo base; ejemplo de ejecucion con 32768 |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_K_ROCMFPX (pesos Q6_0_ROCMFPX), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX / ROCmFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33B parametros desarrollado por Nanbeige, optimizado para razonamiento, codigo y flujos agenticos. El modelo base incorpora un modo de pensamiento interno activado por defecto mediante etiquetas think, que puede desactivarse con el parametro `enable_thinking=false` de la plantilla de chat. El autor recomienda temperatura 0.6 y top-p 0.95 para razonamiento y chat, y temperatura 1.0 con top-p 0.95 para uso agentico y tool calling. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion de esta ficha se documenta con detalle: primero se convirtio el modelo BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork; despues se genero una importance matrix sobre el texto de calibracion `calibration_datav3` en fragmentos de 512 tokens; y finalmente se ejecuto `llama-quantize --imatrix` una vez por tipo de cuantizacion. La variante `_O8` anade `--output-tensor-type q8_0_rocmfpx` para mantener la capa de salida en 8 bits. Las metricas de calidad se obtuvieron decodificando cada cuantizacion a F16 con el codigo CPU del fork y evaluandola en una GPU NVIDIA con kernels estandar, de modo que miden unicamente el efecto de los pesos; en GPU AMD los resultados pueden diferir ligeramente por el orden de las operaciones.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento interno (etiquetas think) activado por defecto y desactivable.
- Generacion de codigo y tareas de programacion, segun la orientacion del modelo base.
- Tool calling y function calling, con parametros de muestreo recomendados especificos (temperatura 1.0, top-p 0.95).
- Uso agentico y razonamiento multi-paso.
- Contexto largo de hasta 512K tokens en el modelo base.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en ingles y chino con un contexto de hasta 512K tokens, lo que permite cargar repositorios o ficheros extensos en una sola ventana y mantener coherencia entre modulos.
- Agente autonomo con tool calling: con temperatura 1.0 y top-p 0.95, el modelo puede orquestar llamadas a herramientas en pipelines multi-paso, por ejemplo para consultar APIs, ejecutar comandos o encadenar busquedas.
- Razonamiento tecnico con modo think: activando el bloque de pensamiento, el modelo resulta adecuado para depuracion de problemas complejos, analisis de causas raiz o resolucion de incidencias donde interesa exponer el razonamiento intermedio.
- Despliegue en estaciones de trabajo AMD con 32 GB de VRAM: la cuantizacion de 6 bits (27.3 GB, KLD 0.0220) permite ejecutar un modelo de 33B con fidelidad cercana a 8 bits en GPUs como Strix Halo o RX 7900 mediante el fork ROCmFPX con backend Vulkan o HIP.
- Servidor de chat con contexto largo: usando `llama-server` con `-c 32768` y `--jinja`, el modelo puede atender conversaciones multi-turno con historial extenso en ingles o chino.
- Evaluacion de cuantizaciones de baja precision: el repositorio incluye metricas KLD y coincidencia de top-1 frente a BF16, lo que lo convierte en material de referencia para estudiar el impacto de cuantizaciones de 4 y 6 bits en modelos densos de 33B.
- Prototipado en entornos con VRAM limitada: la variante Q4_0_ROCMFP4_FAST (17.6 GB) permite probar el modelo en GPUs de 24 GB, aceptando una perdida de fidelidad mayor (KLD 0.1822, coincidencia top-1 del 79.61%).

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion medidas sobre WikiText-2 (40 fragmentos de 512 tokens), comparando cada archivo con el modelo BF16 de referencia (perplejidad 21.52):

| Archivo | Tamano | PPL | KLD | Same top | Tipo |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX | 34.2 GB | 21.711 | 0.0192 | 94.91% | 8-bit |
| Q6_K_ROCMFPX | 27.3 GB | 21.848 | 0.0220 | 93.83% | 6-bit (recomendado) |
| Q4_0_ROCMFP4_STRIX_O8 | 18.6 GB | 21.397 | 0.1114 | 86.56% | 4-bit con salida 8-bit |
| Q4_0_ROCMFP4_FAST | 17.6 GB | 22.247 | 0.1822 | 79.61% | 4-bit rapido |
| Referencia: Q4_K_M estandar de llama.cpp | ~20 GB | no disponible | 0.0716 | 89.97% | 4-bit stock |

El autor reporta ademas mediciones no publicadas: Q4_0_ROCMFP4_STRIX plano (KLD 0.1744), FAST con salida en 8 bits (0.1169), STRIX con atencion y salida en 8 bits (~22 GB, KLD 0.0824) y Q3_0_ROCMFPX (KLD 0.2193). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun archivo: 34.2 GB (8-bit), 27.3 GB (6-bit, recomendado), 18.6 GB (4-bit STRIX_O8) y 17.6 GB (4-bit FAST).
- GPU recomendadas: Strix Halo (memoria unificada de 128 GB) o GPU AMD con 32 GB o mas de VRAM; el fork soporta Vulkan y HIP/ROCm con objetivos como gfx1151 (Strix Halo) y gfx1100 (RX 7900).
- Cabe en GPU de consumo: la variante 4-bit FAST (17.6 GB) entra en GPUs de 24 GB como la RX 7900 XTX; las variantes de 6 y 8 bits requieren 32 GB o mas.
- Opciones de despliegue: `llama-server` del fork HV3002/ROCmFPX con `-ngl 999 -fa on --jinja -c 32768`; no se garantiza compatibilidad con llama.cpp estandar, LM Studio, Ollama ni otras builds de ROCmFPX.
- Latencia y throughput: no disponibles. El autor advierte que los archivos no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-ROCmFPX (6-bit) | 33.1B | hasta 512K | GGUF ROCmFPX (27.3 GB) | Apache-2.0 | KLD 0.0220 frente a BF16; requiere fork HV3002/ROCmFPX |
| Nanbeige4.3-33B Q4_K_M estandar | 33.1B | hasta 512K | GGUF llama.cpp (~20 GB) | Apache-2.0 | KLD 0.0716; carga en cualquier build de llama.cpp |
| Nanbeige4.3-33B-ROCmFPX (4-bit FAST) | 33.1B | hasta 512K | GGUF ROCmFP4 (17.6 GB) | Apache-2.0 | KLD 0.1822; pensado para GPUs de 24 GB |
| Nanbeige/Nanbeige4.3-33B (BF16) | 33.1B | hasta 512K | safetensors | Apache-2.0 | Referencia de calidad (PPL 21.52); requiere ~66 GB en BF16 |

## Limitaciones y advertencias

- Las cuantizaciones ROCmFPX 4-bit (KLD 0.1114 y 0.1822) estan claramente mas lejos del BF16 que un Q4_K_M estandar de llama.cpp (KLD 0.0716); para uso en produccion se recomienda el archivo de 6 bits o un Q4_K_M stock.
- Los archivos requieren el fork HV3002/ROCmFPX; llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargarlos.
- El autor indica que los archivos no han sido probados en hardware AMD; las metricas de calidad se midieron con kernels CPU y GPU NVIDIA.
- El autor anuncio que los archivos del repositorio se eliminaran en una o dos semanas; el repositorio quedara como documentacion.
- El modelo base solo soporta ingles y chino; no hay cobertura documentada de otros idiomas.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de una cuantizacion no oficial de Nanbeige, la responsabilidad de validacion en produccion recae en el usuario.
- La perplejidad sobre texto crudo de Wikipedia es alta para este modelo ajustado para chat, por lo que las comparaciones deben hacerse por KLD y no por PPL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Nanbeige4.3-33B-ROCmFPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- Repositorio ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
