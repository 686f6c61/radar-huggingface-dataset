# doth4580/DeepSeek-V4.1-Flash-1214-VeloQ1-2.50bpw

## Resumen

DeepSeek-V4.1-Flash-1214-VeloQ1-2.50bpw es una cuantizacion de tasa variable del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario doth4580. Se trata de un modelo de arquitectura MoE (mixture of experts) con vision, cuantizado mediante la herramienta `velo_quant` en el perfil `VeloQ1` (`Asym-TFQ5` / `TFP5 v5` + `PWV5-2048`), que combina `RTAQ`, `CMPQ`, Viterbi exacto de dos pasadas con `L=16`, `JointQ`, `GHA` y `FragCal-DC`.

El objetivo de esta publicacion es reducir el peso del modelo a un promedio de 2,5133 bits por peso (bpw) en las capas MoE enrutadas, manteniendo la columna vertebral no-MoE y la parte de vision en su formato nativo (FP8 UE8M0, BF16 y F32). El paquete completo ocupa 174,48 GiB excluyendo las tablas Engram externas, lo que permite distribuirlo en configuraciones de tensor parallelism de 2 a 8 GPUs.

Es relevante porque demuestra una estrategia de cuantizacion asimetrica y de tasa variable aplicada a un modelo MoE de gran escala, con verificacion de integridad (`XXH64` al 100 %) y metricas de relacion senal-ruido (SNR) tanto de pesos como de Hessiana, lo que facilita evaluar la fidelidad de la cuantizacion antes de desplegar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con columna vertebral no-MoE y modulo de vision; capas DSpark en el rango L40-L42 |
| Parametros totales | 9.420.122.834 segun metadatos del Hub (nota: el repo ocupa 187,3 GB y el pack declara 174,48 GiB excluyendo tablas Engram, por lo que el dato de parametros del Hub no es coherente con el tamano del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VeloQ1 (`Asym-TFQ5` / `TFP5 v5` + `PWV5-2048`); perfil `dsv41-veloq1-2.50`; capas MoE enrutadas a 2,5133 bpw de media; capas frontera L00, L01, L39 y DSpark L40-L42 a 3,0078 bpw; interior L02-L38 a 2,459-2,461 bpw; columna no-MoE y vision preservadas en FP8 `[32,32]` UE8M0 / BF16 / F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards `.tffp5` para capas MoE y shards nativos para columna no-MoE y vision) |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura MoE con 43 capas enrutadas: 40 capas de tronco con 384 expertos cada una y 3 capas DSpark (L40-L42) con 128 expertos cada una. La columna vertebral no-MoE y el modulo de vision se conservan sin cuantizar en su formato nativo (FP8 con bloques `[32,32]` UE8M0, BF16 y F32), sumando 11 shards y 1.617 tensores.

La cuantizacion se realizo con `velo_quant` bajo el perfil `dsv41-veloq1-2.50`, con los parametros `cmpq_lambda=0.05`, `rtaq_tau=0.80`, `two_pass_scale=true`, `jointq=true` y `gha=true`. El proceso incluye Viterbi exacto de dos pasadas con `L=16`, calibracion `FragCal-DC` y una aceptacion de escalas acopladas `JointQ` del 100 % (43/43 capas). No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la informacion disponible.
- Vision: el modulo de vision se preserva en formato nativo, por lo que el modelo mantiene capacidades multimodales de imagen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.
- Integridad verificada: 100 % de los tensores MoE verificados con `XXH64`.

## Casos de uso

- Despliegue de un MoE de gran escala en infraestructura limitada: el pack de 174,48 GiB excluyendo tablas Engram permite ejecutar el modelo con tensor parallelism de 2 a 8 GPUs (aproximadamente 88 GiB por rango con TP=2, 59 GiB con TP=3, 44 GiB con TP=4 y 22 GiB con TP=8), lo que reduce el coste de servir el modelo frente al checkpoint base en FP8.
- Investigacion en cuantizacion de modelos MoE: las metricas de SNR de pesos (media 13,33 dB, minimo global 9,46 dB sobre 47.232 matrices) y de Hessiana (media 20,32 dB, minimo 18,42 dB, maximo 29,17 dB) permiten estudiar el impacto de la cuantizacion asimetrica de tasa variable en la calidad del modelo.
- Inferencia multimodal con vision: al preservar el modulo de vision en FP8/BF16/F32 nativo, el modelo puede usarse en tareas de comprension de imagen y texto combinados, aunque el detalle de las capacidades depende del modelo base.
- Evaluacion comparativa de perfiles de cuantizacion: el perfil `dsv41-veloq1-2.50` con capas frontera a 3,0078 bpw y capas interiores a 2,459-2,461 bpw sirve como referencia para comparar estrategias de asignacion de bits por capa.
- Servido con `veloGB10`: el autor indica que el pack se usa con la herramienta `veloGB10`, apuntando a las tablas Engram externas mediante un enlace simbolico `engram_source` o el parametro `--dsv41-engram-dir`.
- Reproduccion de pipelines de cuantizacion: los parametros del perfil (`cmpq_lambda`, `rtaq_tau`, `two_pass_scale`, `jointq`, `gha`) y la verificacion `XXH64` permiten reproducir y auditar el proceso de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 174,48 GiB excluyendo las tablas Engram externas (dos tablas FP8 de aproximadamente 203 GiB cada una, no duplicadas en este repo). Con TP=2 se requieren aproximadamente 88 GiB por rango; con TP=3, unos 59 GiB; con TP=4, unos 44 GiB; con TP=8, unos 22 GiB por rango.
- GPU recomendadas: no se especifican en la informacion disponible; por el reparto de memoria, configuraciones de 2 a 8 GPUs de alta capacidad (por ejemplo, H100 o A100 de 80 GB) son las que encajan con los rangos declarados.
- Compatibilidad con GPU de consumo: no disponible. El tamano por rango (22 GiB minimo con TP=8) y las tablas Engram externas de ~203 GiB cada una hacen inviable un despliegue en una unica GPU de consumo.
- Opciones de despliegue: `veloGB10` (herramienta indicada por el autor), con enlace simbolico `engram_source` o parametro `--dsv41-engram-dir` para las tablas Engram. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-VeloQ1-2.50bpw | 9.420.122.834 segun metadatos del Hub (no coherente con el tamano del checkpoint) | no disponible | sin benchmarks publicados; SNR de pesos 13,33 dB de media y SNR de Hessiana 20,32 dB de media | MIT | Hugging Face (doth4580) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (deepseek-ai) |
| Otras cuantizaciones VeloQ1 de DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- La cuantizacion a 2,5133 bpw introduce perdida de fidelidad; el SNR minimo de pesos es de 9,46 dB, lo que indica que algunas matrices pueden degradarse de forma notable.
- Las tablas Engram (dos tablas FP8 de ~203 GiB cada una) no estan incluidas en el repo; sin ellas el modelo no es funcional y hay que enlazarlas manualmente desde el checkpoint base.
- El dato de parametros totales del Hub (9.420.122.834) no es coherente con el tamano del checkpoint base ni con el pack de 174,48 GiB; conviene verificar la configuracion real antes de planificar el despliegue.
- No hay informacion sobre idiomas soportados, longitud de contexto, tool calling, agentes ni benchmarks, por lo que no se puede garantizar su comportamiento en produccion sin evaluacion propia.
- La licencia MIT del pack no implica necesariamente que el modelo base tenga la misma licencia; hay que revisar los terminos de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026; se trata de una publicacion reciente y sin validacion comunitaria.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada, pero heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/DeepSeek-V4.1-Flash-1214-VeloQ1-2.50bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
