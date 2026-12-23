# AEUPH/jinxai-wan21-i2v-idlock-nc5-ue-v4

## Resumen

jinxai-wan21-i2v-idlock-nc5-ue-v4 es un adaptador (LoRA/adapter) de bajo rango para Wan2.1 orientado a generacion de video imagen-a-video (I2V) con bloqueo de consistencia de identidad de personaje desde el frame 0. Lo publica el usuario AEUPH bajo el paraguas del proyecto "jinxai" y la variante "HyperManifold-NC5-UE-v4". El modelo se presenta como un complemento especializado, no como un modelo base: el repositorio apenas ocupa 4,03 MB en safetensors FP16, lo que confirma que se trata de pesos adaptadores que deben aplicarse sobre un modelo Wan2.1 subyacente.

El problema que aborda es la deriva de identidad en generacion de video: cuando se anima una imagen fija mediante I2V, los rasgos faciales del personaje tienden a degradarse a lo largo de los fotogramas. Este adaptador introduce un mecanismo de "Character-ID Consistency Lock" en el frame 0 combinado con lo que el autor denomina "Op1b Phase-Quantum Fidelity", entrenado durante 2.400 pasos con rango 128 y EMA de 8 bloques. Su relevancia practica esta acotada a pipelines de generacion de video con Wan2.1 donde la consistencia facial entre el primer fotograma y el resto de la secuencia sea critica.

La informacion publicada es muy limitada: no hay model card extendida, no se documentan parametros del modelo base, contexto, idiomas ni resultados de benchmarks estandar. Todo lo disponible procede de la metadata de Hugging Face y de las metricas de validacion declaradas por el autor en el README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bajo rango (LoRA/adapter) sobre Wan2.1 I2V; rango 128, EMA de 8 bloques |
| Parametros totales | No disponible (el repo pesa 4,03 MB; no se declara numero de parametros del adaptador ni del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de rango 128 con EMA de 8 bloques entrenado sobre Wan2.1 Image-to-Video. El autor indica 2.400 pasos de entrenamiento y describe dos componentes tecnicos: un "Frame-0 Character-ID Consistency Lock" que ancla la identidad del personaje en el primer fotograma, y un termino de fidelidad denominado "Op1b Phase-Quantum Fidelity". No se especifican la composicion del dataset, el numero de tokens o frames de entrenamiento, ni si hubo tecnicas de alineacion como RLHF o DPO; en el caso de un adaptador de video, esos conceptos no aplican de forma directa.

Las unicas metricas de entrenamiento publicadas son las de validacion declaradas por el autor sobre telemetria de NVIDIA A16: reduccion de val loss del 94,47% (de 0,002413 a 0,000134), val PSNR de 38,74 dB, val cosine de 0,99978 y "Op1a Phase-Quantum Fidelity" de 0,99971. No se detalla la metodologia de evaluacion, el conjunto de validacion ni la comparacion frente a un baseline sin adaptador, por lo que estas cifras deben interpretarse con cautela. El SHA-256 del fichero de pesos comienza por fe0012122d17b257.

## Capacidades

- Generacion de video imagen-a-video (I2V) sobre el modelo base Wan2.1.
- Bloqueo de consistencia de identidad de personaje desde el frame 0, orientado a preservar rasgos faciales a lo largo de la secuencia.
- Fidelidad de fase declarada ("Op1b Phase-Quantum Fidelity") como termino de regularizacion del adaptador.
- Integracion via gateway MCP 2.0 publicado por el autor (https://mcp.dubwarz.live/MCP).
- Uso a traves de una demo en Hugging Face Spaces ("jinxai-wan-nc5-ue-pro-video-studio").
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision analitica, audio ni multilingueismo; son capacidades ajenas al proposito de un adaptador de video.

## Casos de uso

- Animacion de retratos o personajes con identidad estable: aplicar el adaptador sobre Wan2.1 I2V para generar clips donde el rostro del personaje en el frame 0 se mantenga reconocible en los fotogramas posteriores, reduciendo la deriva facial tipica de los modelos I2V.
- Produccion de contenido con personajes recurrentes: en series o piezas cortas donde un mismo personaje aparece en multiples planos, el bloqueo de ID permite reutilizar la misma imagen de referencia sin reentrenar el modelo base.
- Prototipado de avatares para marketing o redes sociales: generar videos cortos a partir de una foto fija con consistencia facial aceptable para publicacion en canales digitales.
- Integracion en pipelines automatizados via MCP: el gateway MCP 2.0 publicado por el autor permite invocar la generacion desde agentes o herramientas que hablen ese protocolo, util en flujos de creacion de contenido por lotes.
- Evaluacion comparativa de adaptadores I2V: investigadores que estudien tecnicas de consistencia de identidad pueden usar este adaptador como referencia frente a otros locks o metodos de regularizacion.
- Experimentacion en el Space de demostracion: probar el efecto del adaptador sobre imagenes de entrada concretas antes de integrarlo en un pipeline propio, usando la demo publica como banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench u otros) en la informacion disponible. El autor solo reporta metricas internas de validacion del adaptador:

| Metrica | Valor |
|---|---|
| Reduccion de val loss | -94,47% (0,002413 a 0,000134) |
| Val PSNR | 38,74 dB |
| Val cosine | 0,99978 |
| Op1a Phase-Quantum Fidelity | 0,99971 |
| Pasos de entrenamiento | 2.400 |
| Hardware de entrenamiento | NVIDIA A16 |

No se proporciona comparacion con el modelo base sin adaptador ni con otros adaptadores, por lo que no es posible cuantificar la mejora real en calidad de video generado.

## Requisitos de hardware

- VRAM para el adaptador: el fichero pesa 4,03 MB en FP16, por lo que su huella en memoria es despreciable; el requisito real viene determinado por el modelo base Wan2.1 I2V sobre el que se aplica.
- VRAM para el modelo base: no disponible en la informacion proporcionada; depende de la variante de Wan2.1 (1.3B o 14B) y del pipeline de difusion de video utilizado.
- GPU recomendadas: no disponible; el autor solo menciona NVIDIA A16 para el entrenamiento del adaptador. Para inferencia de Wan2.1 se requiere habitualmente una GPU con suficiente VRAM para el modelo base, pero no se documenta en esta ficha.
- Cabe en GPU consumer: no se puede confirmar sin conocer la variante del modelo base; el adaptador en si no es un factor limitante.
- Opciones de despliegue: no disponible; se menciona un gateway MCP 2.0 y un Space de Hugging Face como vias de uso, pero no se detallan frameworks de inferencia (vLLM, llama.cpp, TGI, Diffusers, ComfyUI, etc.).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables (otros adaptadores de consistencia de identidad para Wan2.1, alternativas I2V como Kling, Runway o modelos open source como CogVideoX-I2V), ni metricas estandar que permitan una comparacion rigurosa. La unica referencia es el propio modelo base Wan2.1, sin cifras publicadas en esta ficha.

## Limitaciones y advertencias

- Informacion muy escasa: no hay model card extendida, ni descripcion de dataset, ni metodologia de evaluacion detallada; las metricas declaradas por el autor no son verificables de forma independiente.
- El adaptador no es un modelo autonomo: requiere el modelo base Wan2.1 I2V y un pipeline de difusion de video compatible; sin esa integracion no es utilizable.
- Las metricas "Op1a Phase-Quantum Fidelity" y "Op1b Phase-Quantum Fidelity" no corresponden a estandares reconocidos de la literatura; su interpretacion es responsabilidad del autor y no son comparables con metricas publicadas como FVD, CLIP score o VBench.
- Riesgo de sobreajuste al conjunto de validacion del autor: una val loss de 0,000134 y un PSNR de 38,74 dB en validacion no garantizan generalizacion a imagenes de entrada arbitrarias.
- Sin datos sobre sesgos: no se documenta el comportamiento del adaptador ante distintos grupos demograficos, etnias o generos, lo que es relevante en una tecnologia de bloqueo de identidad facial.
- Licencia apache-2.0 declarada en el repositorio, pero la licencia del modelo base Wan2.1 debe verificarse por separado antes de uso comercial, ya que el adaptador hereda restricciones del modelo sobre el que se aplica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni issues que permitan evaluar su fiabilidad en produccion.
- Fecha de creacion y actualizacion en 2026-12-23, lo que sugiere un artefacto muy reciente o con fechas no convencionales; conviene verificar la integridad del fichero mediante el SHA-256 publicado.
- No se documentan limitaciones de contexto, idioma ni resolucion de video; cualquier uso en produccion deberia acompanarse de pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEUPH/jinxai-wan21-i2v-idlock-nc5-ue-v4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
- Modelo base Wan2.1: no se proporciona enlace en la informacion disponible
