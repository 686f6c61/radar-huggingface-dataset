# mumumedia/stable-audio-3-small-mlx-int8

## Resumen

Stable Audio 3 Small MLX INT8 es un empaquetado del modelo de generacion de audio y musica Stable Audio 3 Small de Stability AI, adaptado para ejecucion en dispositivo (on-device) sobre silicio de Apple mediante el framework MLX. Lo publica Mu Mu Media Ltd, un tercero no afiliado a Stability AI, para su aplicacion de musica local en Mac, iPhone e iPad. La innovacion del paquete no esta en el modelo base, sino en la cuantizacion: el bloque DiT-Small se ha cuantizado a 8 bits en sus capas lineales, reduciendo su huella a 494 MB, mientras que el resto de componentes (autoencoder SAME-S y codificador de texto T5Gemma) se mantienen en FP32 y FP16 respectivamente.

El modelo resuelve el problema de ejecutar generacion texto-a-audio de calidad en hardware de consumo sin GPU dedicada, aprovechando la memoria unificada y los kernels Metal de Apple. El repositorio completo ocupa 1,5 GB, lo que lo hace viable en portatiles y dispositivos moviles con RAM moderada. La arquitectura combina un transformer de difusion (DiT) para la sintesis de audio, un autoencoder SAME-S para la compresion y reconstruccion de la senal, y un codificador de texto T5Gemma para el condicionamiento semantico.

Es relevante ahora porque demuestra una via practica de despliegue local de modelos generativos de audio con licencia comunitaria permisiva para pequenos desarrolladores (ingresos inferiores a 1 millon de dolares), y porque la cuantizacion a 8 bits del DiT mantiene la fidelidad perceptual segun las pruebas del autor. No obstante, la informacion publica es escasa: no se detallan parametros totales, longitud de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT-Small) + autoencoder SAME-S + codificador de texto T5Gemma |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion afin MLX, group size 64) en capas lineales del DiT; FP16 y FP32 en el resto |
| Idiomas soportados | no disponible (condicionamiento de texto via T5Gemma, presumiblemente multilingue; sin confirmar) |
| Licencia | Stability AI Community License (modelo base); Gemma Terms of Use (T5Gemma) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 1,5 GB |
| Componentes | DiT-Small 494 MB (INT8), decoder SAME-S 218 MB (FP32), encoder SAME-S 215 MB (FP32), T5Gemma 567 MB (FP16) |
| Framework | MLX (Apple silicon) |
| Pipeline | text-to-audio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Stable Audio 3, que combina tres piezas: un transformer de difusion (DiT-Small) que genera representaciones latentes de audio a partir de ruido y condicionamiento textual; un autoencoder SAME-S que comprime la forma de onda en un espacio latente y la reconstruye; y un codificador de texto T5Gemma que transforma el prompt en embeddings. El paquete de Mu Mu Media no reentrena el modelo: parte de la release oficial MLX de Stability AI (revision 08c64b96b1e59942aade69759f60fb88c58c90c4) y aplica cuantizacion afin de 8 bits con group size 64 a las capas lineales del DiT cuya anchura de entrada es multiplo de 64. El resto de pesos se conserva sin cambios, convirtiendo los ficheros `.npz` originales a `.safetensors` con los mismos nombres de tensor y dtypes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card del paquete no los detalla y no se ha proporcionado la del modelo base. La innovacion tecnica destacable es la propia cuantizacion: el autor reporta una similitud coseno igual o superior a 0,99999 en la velocidad de paso (step velocity) respecto a la cuantizacion de referencia `nn.quantize` de MLX, y una comparacion ciega en la que los oyentes no distinguieron entre bucles de 8 bits y FP16.

## Capacidades

- Generacion de audio y musica a partir de descripciones textuales (text-to-audio).
- Sintesis de bucles musicales (loops) de calidad perceptual similar al modelo en FP16, segun pruebas del autor.
- Condicionamiento semantico mediante T5Gemma, lo que permite prompts en lenguaje natural.
- Ejecucion on-device en Apple silicon (Mac, iPhone, iPad) mediante MLX.
- Inferencia en 8 bits del DiT con fidelidad numerica verificada (coseno >= 0,99999).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio de entrada.
- No se documenta soporte multilingue explicito ni modo de razonamiento.

## Casos de uso

- Aplicaciones moviles de musica generativa: el paquete esta disenado para integrarse en apps de iOS/iPadOS que generan loops musicales en el propio dispositivo sin conexion, aprovechando los 494 MB del DiT cuantizado y la memoria unificada de Apple silicon.
- Prototipado rapido en Mac: desarrolladores que quieran experimentar con generacion texto-a-audio en un MacBook sin GPU NVIDIA pueden cargar el repositorio completo (1,5 GB) y ejecutar inferencia local con MLX.
- Generacion de bandas sonoras para videojuegos indie: produccion de bucles musicales de fondo generados bajo demanda en el dispositivo del jugador, evitando enviar prompts a servidores externos.
- Herramientas creativas offline: apps de edicion de audio que ofrezcan al usuario generar variaciones musicales localmente, con privacidad total al no salir los prompts del dispositivo.
- Investigacion en eficiencia de modelos generativos de audio: el paquete sirve como referencia reproducible de cuantizacion INT8 sobre DiT con evaluacion de fidelidad numerica y perceptual.
- Educacion y demos: dado su tamano moderado y su licencia permisiva para pequenos desarrolladores, es adecuado para talleres y demostraciones de generacion de audio en hardware de consumo.
- Evaluacion comparativa de pipelines MLX: util para medir latencia y throughput de text-to-audio en distintos chips de Apple (M1, M2, M3, A17 Pro) frente a alternativas FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta dos metricas internas de fidelidad de la cuantizacion: similitud coseno >= 0,99999 en la velocidad de paso frente a la cuantizacion de referencia de MLX, y una prueba ciega en la que los oyentes no distinguieron entre bucles de 8 bits y FP16. No hay datos de MMLU, HumanEval, GSM8K ni metricas de calidad de audio (FAD, CLAP score) en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa 1,5 GB en disco; la memoria en tiempo de ejecucion depende del backend MLX y del tamano de los tensores intermedios, pero no se especifica en la informacion disponible.
- Hardware objetivo: Apple silicon (Mac con chips M1/M2/M3/M4, iPhone e iPad con chips A-series recientes). No compatible de forma nativa con GPU NVIDIA o AMD al usar MLX.
- Cabe en GPU de consumo: si, siempre que sea Apple silicon con memoria unificada suficiente; no se detalla el minimo exacto de RAM.
- Opciones de despliegue: MLX (libreria oficial de Apple). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que estos no ejecutan modelos MLX de audio de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: 1,5 GB para el repositorio completo, con ficheros `config.json` y `manifest.json` que incluyen SHA-256 de cada archivo para verificacion de integridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| mumumedia/stable-audio-3-small-mlx-int8 | no disponible | no disponible | safetensors (MLX, INT8/FP16/FP32) | Stability AI Community License | Apple silicon |
| stabilityai/stable-audio-3-optimized (MLX) | no disponible | no disponible | npz/safetensors (FP16/FP32) | Stability AI Community License | Apple silicon |
| Stable Audio 3 Small (original, PyTorch) | no disponible | no disponible | safetensors (PyTorch) | Stability AI Community License | GPU NVIDIA/AMD, CPU |
| Otros text-to-audio open source (p. ej. MusicGen, AudioLDM) | no disponible en esta ficha | no disponible | varios | varias | varios |

La comparativa cuantitativa no esta disponible: la informacion proporcionada no incluye parametros totales, contexto ni benchmarks del modelo base ni de las alternativas, por lo que no es posible establecer diferencias de rendimiento numericas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de musica generativa, puede reflejar sesgos de los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: en generacion de audio, se traduce en salidas que no corresponden fielmente al prompt; no se cuantifica en la model card.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni lista de idiomas soportados; el condicionamiento depende de T5Gemma, cuyas capacidades multilingues no se detallan aqui.
- Restricciones de licencia: la Stability AI Community License permite uso gratuito para investigacion, uso no comercial y uso comercial por individuos u organizaciones con ingresos anuales inferiores a 1 millon de dolares; el uso comercial requiere registro ante Stability AI. Ademas, T5Gemma se rige por los Gemma Terms of Use y la Gemma Prohibited Use Policy, que imponen restricciones adicionales.
- Dependencia de hardware: solo funciona en Apple silicon mediante MLX; no es desplegable en infraestructura NVIDIA sin conversion previa.
- Modelo de terceros: publicado por Mu Mu Media Ltd, no afiliado ni respaldado por Stability AI ni Google; la calidad y el mantenimiento dependen del autor.
- Verificacion de integridad: se recomienda comprobar los SHA-256 del `manifest.json` antes de usar los pesos.
- Falta de benchmarks publicos: no hay metricas estandar de calidad de audio que permitan comparar objetivamente con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mumumedia/stable-audio-3-small-mlx-int8
- Modelo base (release oficial MLX): https://huggingface.co/stabilityai/stable-audio-3-optimized
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- Licencia Stability AI Community License: https://huggingface.co/mumumedia/stable-audio-3-small-mlx-int8/blob/main/LICENSE.md
- Acceptable Use Policy de Stability AI: https://stability.ai/use-policy
- Gemma Terms of Use: https://huggingface.co/mumumedia/stable-audio-3-small-mlx-int8/blob/main/LICENSE-Gemma.md
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- NOTICE con atribuciones: https://huggingface.co/mumumedia/stable-audio-3-small-mlx-int8/blob/main/NOTICE
