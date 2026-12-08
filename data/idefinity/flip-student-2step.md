# idefinity/flip-student-2step

## Resumen

flip-student-2step es un estudiante destilado del modelo de difusion TripoSplat de VAST-AI, especializado en la generacion de representaciones 3D mediante gaussian splatting a partir de una imagen de entrada. Lo desarrolla el usuario idefinity dentro del proyecto flip, y su proposito es reducir drasticamente el coste computacional de la inferencia: sustituye el muestreo de 20 pasos Euler con classifier-free guidance del modelo profesor por un muestreo de solo 2 pasos sin CFG, manteniendo la misma tarea de prediccion de latentes y camara.

El modelo no es una pipeline completa, sino un unico componente: reemplaza el fichero de pesos del modelo de difusion (DiT) dentro del pipeline de TripoSplat. La codificacion de imagen (DINOv3 y VAE Flux2), el recorte de fondo (BiRefNet) y el decodificador de gaussianas (octree + Gaussian decoder) siguen siendo los del modelo original. Con 197.113.141 parametros y cuantizacion int4, el peso se reduce de 1,48 GB a 209 MB, y el tiempo de generacion en una GPU T4 pasa de 91-95 segundos a 4,6-5,0 segundos, una mejora de aproximadamente 19x.

Su relevancia actual radica en la viabilidad de ejecutar generacion 3D por difusion en entornos con recursos limitados, incluyendo navegador mediante WebGPU, gracias a la exportacion ONNX con operadores MatMulNBits y a kernels WGSL propios para las operaciones de atencion. El modelo se publica bajo licencia "other" con restriccion a uso exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, base VAST-AI/TripoSplat |
| Parametros totales | 197.113.141 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de 8192 tokens latentes) |
| Tipos de cuantizacion | int4 (4,50 bits/peso efectivos), fp16 para normas, sesgos y embeddings; pesos originales del profesor en fp16 |
| Idiomas soportados | no disponible (modelo multimodal imagen a 3D, sin interfaz de texto) |
| Licencia | other (solo investigacion, no comercial); codigo GPL-3.0 |
| Formato de pesos | safetensors (763 tensores), ONNX (dit.int4.onnx, 294 MB), quantize.json, config.json |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer que opera sobre latentes de 8192 tokens de dimension 16 y un vector de camara de dimension 5, condicionado por caracteristicas visuales de dos codificadores: DINOv3 (4101 tokens de dimension 1280) y el VAE de Flux2 (4096 tokens de dimension 128). La salida son latentes y parametros de camara que alimentan el decodificador de gaussianas del pipeline original. El ONNX contiene 6265 nodos y 259 operaciones MatMul, de las cuales 203 se convierten a MatMulNBits int4; las 56 restantes corresponden a las QK^T y PV de 28 capas de atencion, que no tienen pesos y por tanto no se cuantizan.

El entrenamiento es una destilacion del profesor TripoSplat oficial (20 pasos Euler, guidance 3) hacia un estudiante de 2 pasos con una malla de tiempos [0, 15, 20] distribuida uniformemente en sigma (cada segmento con delta sigma de 0,5), no uniformemente en numero de pasos. El objetivo es la velocidad media por segmento, v* = (x_{k+n} - x_k) / sum(dt). Se uso un dataset reducido de 32 imagenes de DownFlow/fuliji mas las imagenes de ejemplo del repositorio original, con 16 epocas de entrenamiento con Adam y una perdida final de 0,0787 (0,0213 en camara y 0,0776 en latente). La cuantizacion int4 es simetrica, con un scale fp16 por cada 32 pesos, zero point de 8 y empaquetado en pares U8 a lo largo de la dimension K.

## Capacidades

- Generacion de representaciones 3D como gaussian splatting a partir de una imagen de entrada, en solo 2 pasos de muestreo sin classifier-free guidance.
- Prediccion conjunta de latentes de forma 3D y parametros de camara (out_latent de forma [1, 8192, 16] y out_camera de [1, 1, 5]).
- Inferencia cuantizada en int4 con precision aceptable: cosine de 0,992 en latentes y 0,999 en camara frente a fp32.
- Exportacion ONNX con operadores MatMulNBits para ejecucion en WebGPU mediante ORT-web.
- Aceleracion mediante kernels WGSL propios para atencion, con rendimiento superior al de ORT en esa operacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente imagen a 3D.
- No dispone de modo thinking, vision general ni audio; la vision se limita al codificador DINOv3 externo del pipeline original.

## Casos de uso

- Generacion 3D interactiva en navegador: el modelo puede ejecutarse en WebGPU mediante el ONNX int4, permitiendo previsualizaciones 3D en tiempo casi real (objetivo por debajo de 60 segundos) sin infraestructura de servidor GPU.
- Prototipado rapido de assets 3D para videojuegos: con 4,6-5,0 segundos por objeto en una T4, un artista puede iterar sobre decenas de variaciones de un modelo a partir de bocetos o fotos en una sola sesion.
- Investigacion sobre destilacion de modelos de difusion: sirve como caso de estudio reproducible de destilacion de 20 a 2 pasos con cuantizacion int4 y evaluacion numerica detallada (cosine, rel-l2, densidad de bits).
- Evaluacion comparativa de runtimes: el repositorio incluye sondas de rendimiento (onnx-probe.html) que permiten comparar ORT WebGPU frente a kernels WGSL propios en operaciones de matriz, atencion y convolucion.
- Generacion de assets 3D en entornos con GPU de gama baja: al reducir el peso a 209 MB y el coste a 2 pasos, cabe en GPUs consumer con poca VRAM, a diferencia del profesor de 1,48 GB y 20 pasos.
- Docencia y demostraciones de gaussian splatting: el modelo permite mostrar el pipeline completo imagen a 3D en hardware modesto, con tiempos de espera compatibles con una clase o demo en vivo.
- Integracion en pipelines de TripoSplat existentes: sustituyendo un unico fichero de pesos (triposplat_fp16.safetensors) se obtiene una aceleracion de 19x sin cambiar el resto del codigo.

## Benchmarks y rendimiento

Rendimiento de operaciones en ORT-web 1.31.1 sobre Apple Metal-3 (GFLOP/s):

| Operacion | ORT WebGPU | WGSL propio |
|---|---|---|
| MatMul int4 1024 a 3072, lote 12294 | 789 | 1591-1796 |
| Atencion, 1 cabeza, L=12294 (materializada) | 406 | 1789 |
| com.microsoft::Attention, 16 cabezas | 1023 | 1789 |
| Convolucion 3x3 128 a 128, 128x128 | 711 | 443 |

Calidad de cuantizacion (int4 frente a fp32, mismos estados de muestreo):

| Metrica | Valor |
|---|---|
| Cosine de latente | 0,992 |
| Rel-l2 de latente | 0,123 |
| Cosine de camara | 0,999 |
| Densidad | 4,50 bits/peso |
| Volumen | 209.328.746 bytes |

Destilacion (misma semilla, 3 imagenes fuliji, frente al profesor de 20 pasos):

| Metrica | Estudiante 2 pasos | Profesor 20 pasos |
|---|---|---|
| Tiempo de generacion en T4 | 4,6-5,0 s | 91-95 s |
| Opacidad media | 0,48-0,50 | 0,88-0,94 |
| Cosine de latente frente al profesor | 0,49 / 0,67 / 0,68 | no aplica |
| Cosine de camara frente al profesor | 0,98 | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no realiza tareas de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso int4 ocupa 209 MB y el ONNX 294 MB, por lo que el grueso de la memoria corresponde a las activaciones del pipeline (DINOv3, VAE Flux2 y decodificador de gaussianas), no incluidos en este repositorio.
- GPU recomendadas: T4 validada con tiempos de 4,6-5,0 segundos; Apple Silicon con Metal-3 validada para las sondas de rendimiento en WebGPU.
- Cabe en GPU consumer: si, dado el reducido tamano del peso; no se especifican modelos concretos de consumer GPU probados.
- Opciones de despliegue: ONNX Runtime (ORT-web 1.31.1 con WebGPU), kernels WGSL propios para atencion, integracion en el pipeline Python de VAST-AI/TripoSplat mediante safetensors y desquantizacion manual.
- Latencia y throughput: 4,6-5,0 segundos por generacion en T4 frente a 91-95 segundos del profesor; en CPU no se ha ejecutado de extremo a extremo (una pasada tarda unos 5 minutos).
- Nota: el ONNX no es la ruta mas rapida sino la mas interoperable; para alcanzar el objetivo de menos de 60 segundos en navegador se recomienda usar los kernels WGSL propios para atencion y ORT para el resto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flip-student-2step | 197 M (int4) | 8192 latentes + 4101 tokens DINOv3 | 2 pasos, 4,6-5,0 s en T4 | other, solo investigacion | Hugging Face |
| VAST-AI/TripoSplat (profesor) | no disponible (peso fp16 de 1,48 GB) | misma entrada | 20 pasos, 91-95 s en T4 | ver repositorio original | Hugging Face |
| TripoSplat con 4 pasos | no disponible | misma entrada | 4 pasos, calidad inferior segun el autor | ver repositorio original | Hugging Face |

No se dispone de datos de otros modelos comparables de imagen a 3D en la informacion proporcionada.

## Limitaciones y advertencias

- La opacidad media cae a aproximadamente la mitad que la del profesor (0,48-0,50 frente a 0,88-0,94) y la escala resulta mayor (0,0057 frente a 0,0030), lo que produce bordes algo difusos aunque la forma y el patron se conservan.
- El cosine de latente frente al profesor es bajo (0,49-0,68); el autor advierte que no es una metrica de calidad fiable, ya que el propio profesor a 4 pasos obtiene distancias mayores con peor resultado visual.
- No es una pipeline completa: requiere los codificadores DINOv3 y VAE Flux2, el recorte BiRefNet y el decodificador de gaussianas del repositorio original de TripoSplat.
- Los parametros de muestreo del profesor (steps=50, shift=3, guidance=7) no son aplicables; usar el estudiante con ellos produce resultados borrosos. Debe usarse steps=2, shift=1.0 y guidance=1.0.
- El ONNX no se ha validado de extremo a extremo en CPU; la evidencia de correccion int4 es a nivel de multiplicacion de matrices.
- Dataset de entrenamiento muy reducido (32 imagenes mas ejemplos), lo que limita la generalizacion a dominios alejados de las imagenes de entrenamiento.
- Licencia restrictiva: los pesos son solo para investigacion y no pueden usarse comercialmente; el codigo se distribuye bajo GPL-3.0, lo que impone obligaciones de copyleft en integraciones.
- Riesgo de sesgos y alucinacion visual no evaluado en la informacion disponible; al ser un modelo 3D, el fallo se manifiesta como geometria o textura incorrectas, no como texto inventado.
- No soporta entrada de texto ni instrucciones en lenguaje natural; la unica entrada es una imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idefinity/flip-student-2step
- Modelo base TripoSplat: https://huggingface.co/VAST-AI/TripoSplat
- Dataset de entrenamiento: https://huggingface.co/datasets/DownFlow/fuliji
- Sonda de rendimiento WebGPU: webgpu/onnx-probe.html (incluida en el repositorio del autor)
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Cita del autor: @software{flip_student_2step, title = {flip: a distilled, int4 TripoSplat for WebGPU}, year = {2026}}
