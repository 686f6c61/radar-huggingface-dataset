# Harsha001/LFM3-1.7B-ROCmFPX

## Resumen
LFM3-1.7B-ROCmFPX es una cuantizacion GGUF de LFM3-1.7B, el modelo de texto de 1.700 millones de parametros de Liquid AI disenado para agentes locales, tool calling y salida estructurada. La version original emplea una arquitectura tri-hibrida que combina convoluciones cortas con compuerta, atencion de ventana deslizante y atencion global, con una ventana de contexto de hasta 256.000 tokens.

Esta ficha corresponde a la publicacion no oficial de Harsha001, que convierte los pesos BF16 a formatos de baja precision especificos del fork ROCmFPX de llama.cpp (tipos de peso de 8, 6 y 4 bits orientados a GPUs AMD, Vulkan y HIP/ROCm). El objetivo es reducir el tamano del modelo (de 1,80 GB en 8 bits a 1,06 GB en 4 bits) manteniendo una divergencia KL baja frente al BF16.

Es relevante porque permite ejecutar un modelo de 1,7B con contexto muy largo en hardware de borde, en particular AMD Strix Halo, aunque los archivos solo se han verificado en CPU y requieren el fork ROCmFPX en lugar de llama.cpp estandar, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido: convoluciones cortas con compuerta + atencion de ventana deslizante + atencion global |
| Parametros totales | 1.728.801.742 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256.000 tokens |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX), ROCmFPX 6-bit (Q6_0_ROCMFPX), ROCmFP4-FAST 4-bit (Strix Halo) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", nombre lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base LFM3-1.7B de Liquid AI usa una arquitectura tri-hibrida que mezcla convoluciones cortas con compuerta (gated short convolutions) con capas de atencion de ventana deslizante y de atencion global. Esta combinacion busca reducir el coste computacional de la atencion clasica manteniendo el modelado de dependencias de largo alcance, lo que permite sostener una ventana de contexto de hasta 256.000 tokens en un modelo de solo 1,7B de parametros.

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion ROCmFPX se genero convirtiendo el BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork, calculando una importance matrix sobre el texto de calibracion `calibration_datav3` en fragmentos de 512 tokens y ejecutando `llama-quantize --imatrix`. El archivo de 6 bits usa `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y `--token-embedding-type q6_K`.

## Capacidades
- Generacion de texto conversacional y de proposito general.
- Tool calling y function calling, segun la model card del modelo base.
- Soporte para agentes y razonamiento multi-paso.
- Salida estructurada (structured output).
- Razonamiento matematico, con parametros de muestreo recomendados distintos (temperatura 1.0, top-p 0.95, top-k 20).
- Contexto largo de hasta 256.000 tokens, util para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se indica soporte de vision, audio ni modo thinking en esta variante de texto.

## Casos de uso
- Agentes locales en hardware de borde: el modelo puede ejecutar bucles de razonamiento multi-paso y tool calling en un equipo con GPU AMD o incluso en CPU, gracias a su tamano de 1,7B y a las cuantizaciones de 1,06-1,80 GB.
- Asistentes de codigo integrados en el escritorio del desarrollador: con tool calling y salida estructurada, puede invocar funciones de edicion de archivos o ejecucion de comandos en un flujo local sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 256.000 tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto persistente y respuestas estructuradas para extraer intenciones o generar tickets.
- Automatizacion de tareas de oficina: generacion de resumenes, clasificacion de correos o rellenado de formularios mediante salida JSON estructurada.
- Prototipado en Strix Halo: el archivo de 4 bits ROCmFP4-FAST esta pensado para las GPU integradas AMD Strix Halo, permitiendo inferencia local rapida en un mini-PC o portatil.
- Evaluacion de cuantizaciones: util para investigadores que comparan la divergencia KL de formatos ROCmFPX frente a Q8_0 y Q6_K estandar en un modelo pequeno de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas de fidelidad de cuantizacion medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) frente al BF16 GGUF en CPU:

| Archivo | Tamano | Pesos | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| Q8_0_ROCMFPX | 1,80 GB | ROCmFPX 8-bit | 0,0044* | 96,8%* |
| Q6_K_ROCMFPX (recomendado) | 1,43 GB | ROCmFPX 6-bit | 0,0132 | 94,3% |
| Q4_0_ROCMFP4_STRIX_O8 | 1,06 GB | ROCmFP4-FAST 4-bit | 0,159* | 80,5%* |
| Q8_0 estandar (referencia) | 1,85 GB | llama.cpp Q8_0 | 0,0031 | 97,2% |
| Q4_K_M estandar (referencia) | 1,10 GB | llama.cpp Q4_K_M | 0,0922 | 85,5% |
| Q6_K estandar (referencia) | 1,43 GB | llama.cpp Q6_K | 0,0160 | 93,8% |

El archivo ROCmFPX de 6 bits supera en fidelidad al Q6_K estandar al mismo tamano (KL 0,0132 frente a 0,0160). Las cifras marcadas con asterisco provienen de una ejecucion de octubre con recetas casi identicas y no del archivo final. El archivo de 4 bits para Strix Halo se aleja mas del BF16 que el Q4_K_M estandar (0,159 frente a 0,0922).

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,1 GB y 1,9 GB para los pesos, mas la memoria de contexto KV, que crece con la ventana utilizada (hasta 256K tokens).
- GPU recomendadas: AMD Strix Halo (gfx1151) para el archivo ROCmFP4-FAST de 4 bits; RX 7900 (gfx1100) y otras GPU AMD con HIP/ROCm; tambien funciona sobre Vulkan.
- Cabe en GPU de consumo: si, cualquier GPU con 2-4 GB de VRAM libre puede cargar los pesos; el contexto largo exige mas memoria.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o gfx1100). llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar los archivos. Se puede ejecutar `llama-server -m LFM3-1.7B-Q6_K_ROCMFPX.gguf -ngl 99 --jinja -c 32768`.
- Latencia y throughput: no disponibles. Los archivos solo se han comprobado en CPU y no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-ROCmFPX (esta ficha) | 1,7B | 256K | LFM Open License v1.0 | GGUF en HF, requiere fork ROCmFPX | Cuantizaciones ROCmFPX 8/6/4 bits |
| LFM3-1.7B (base) | 1,7B | 256K | LFM Open License v1.0 | Pesos BF16 en HF | Modelo original de Liquid AI |
| Qwen3-1.7B | 1,7B | 32K (ampliable) | Apache 2.0 | GGUF, safetensors | Alternativa generalista de tamano similar; datos de contexto y benchmarks no verificados en esta ficha |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | GGUF, safetensors | Alternativa de tamano similar; datos no verificados en esta ficha |

Las comparativas con Qwen3-1.7B y Llama 3.2 1B son orientativas: no se dispone de resultados de benchmarks del modelo en la informacion proporcionada para comparar rendimiento real.

## Limitaciones y advertencias
- Los archivos ROCmFPX (8, 6 y 4 bits) requieren el fork HV3002/ROCmFPX; llama.cpp estandar, LM Studio, Ollama y otras builds pueden no cargarlos.
- Los archivos se han comprobado en CPU y no se han probado en hardware AMD; el rendimiento real en ROCm/Vulkan no esta verificado.
- El archivo de 4 bits para Strix Halo presenta mayor deriva respecto al BF16 (KL 0,159) que el Q4_K_M estandar (0,0922); para tareas sensibles a la calidad se recomienda el de 6 u 8 bits.
- Aviso del autor: los archivos del repositorio seran eliminados en una o dos semanas (aviso del 13 de diciembre de 2026); el repositorio y el README permaneceran como documentacion.
- Restriccion de licencia: LFM Open License v1.0 permite uso comercial solo a empresas con ingresos anuales inferiores a 10 millones de dolares; por encima no esta cubierto. Leer el archivo LICENSE antes de usar.
- No es una publicacion oficial de Liquid AI; todo el credito del modelo corresponde a sus autores.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son inherentes a un modelo de 1,7B.
- Idiomas soportados no disponibles; no asumir cobertura multilingue sin verificar.
- LFM3-Omni y LFM3-Audio no estan soportados por el fork en el momento de la publicacion.

## Enlaces
- Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
- Repositorio relacionado citado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
