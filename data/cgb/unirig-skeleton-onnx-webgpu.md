# cgb/unirig-skeleton-onnx-webgpu

## Resumen

`cgb/unirig-skeleton-onnx-webgpu` es una version cuantizada a int8 del modelo UniRig (VAST-AI-Research, SIGGRAPH 2025), un sistema de auto-rigging que predice un esqueleto completo a partir de la geometria cruda de una malla 3D, sin plantillas ni marcadores. El modelo original se ha convertido a ONNX y se ha optimizado para ejecutarse integramente en un navegador web sobre WebGPU mediante `onnxruntime-web`.

El repositorio incluye tres grafos: un encoder que proyecta la nube de puntos y normales de la malla a un espacio latente de 1024x1024, un modulo de embeddings para el vocabulario de tokens del esqueleto y un decoder autorregresivo de 24 capas que emite los huesos token a token. La cuantizacion reduce el peso de 1,44 GB a 455 MB manteniendo 111 de 112 tokens identicos respecto al modelo de referencia.

Su relevancia radica en que permite rigging 3D en el cliente sin subir la malla a un servidor, con licencia MIT y uso comercial permitido, lo que facilita integrar auto-rigging en herramientas web de modelado o pipelines de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder autorregresivo con espacio latente (derivado de UniRig) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el decoder mantiene una cache KV de 24 capas con 16 cabezas de dimension 64 |
| Tipos de cuantizacion | int8 weight-only con bloques de 32 (encoder) y bloques de 16 (decoder); proyeccion de salida en float32; embed en float32 |
| Idiomas soportados | No disponible (modelo 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_q8.onnx` + `.data`, `decoder_q8.onnx` + `.data`, `embed.onnx`) |

Tamano de los ficheros:

| Fichero | Precision | Tamano |
|---|---|---|
| `encoder_q8.onnx` + `.data` | int8 weight-only, bloque 32 | 61 MB |
| `decoder_q8.onnx` + `.data` | int8 weight-only, bloque 16 | 393 MB |
| `embed.onnx` | float32 | 1,1 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de UniRig: un encoder que recibe la nube de puntos de la superficie (`vertices [1,N,3]` y `normals [1,N,3]`, con N hasta 65536, centrada y escalada a la caja -1..1 con +Y hacia arriba) y produce un latente `[1,1024,1024]`. Ese latente se concatena con embeddings de tokens especiales (bos=257, cls=266) y se pasa a un decoder autorregresivo de 24 capas con cache KV (`past.{0..23}.{key,value}` de forma `[1,16,P,64]`) que emite `logits [1,S,267]`. Los huesos se representan como `[branch?, parent xyz, joint xyz]`, con 256 bins de coordenadas sobre [-1,1] y un vocabulario de 267 tokens.

El modelo base fue entrenado por VAST-AI-Research sobre Articulation-XL2.0 (CC-BY-4.0). Esta version no reentrena: aplica cuantizacion post-entrenamiento. Las decisiones tecnicas documentadas incluyen reescribir nodos `Gemm` a `MatMul + Add` antes de cuantizar (dos tercios del peso del decoder estaban en `Gemm`, que `MatMulNBitsQuantizer` no toca), mantener la proyeccion de salida en float32 (cuantizarla provocaba divergencia en el token 81 de 167 y convertia un rig de 27 huesos en uno de 29), usar int8 en lugar de int4 por la naturaleza autorregresiva del decode, y usar bloque 16 en el decoder y 32 en el encoder (el decoder con bloque 32 diverge en el primer token).

## Capacidades

- Prediccion de esqueletos (auto-rigging) a partir de geometria de malla cruda, sin plantillas ni marcadores.
- Generacion autorregresiva de jerarquias de huesos con hasta 256 bins de coordenadas por eje.
- Ejecucion integra en navegador sobre WebGPU mediante `onnxruntime-web`, sin envio de datos a servidor.
- Decodificacion restringida por gramatica: el argmax se aplica solo sobre tokens legales segun la gramatica de huesos (`eos` y `branch` solo en fronteras de seis coordenadas).
- Soporte de mallas de hasta 65536 vertices muestreados en superficie.
- No dispone de capacidades linguisticas, de vision, de tool calling ni de agentes; es un modelo especifico de 3D.

## Casos de uso

- Auto-rigging en herramientas web de modelado 3D: el modelo se ejecuta en el navegador del usuario sobre WebGPU, de modo que una aplicacion de edicion de mallas puede ofrecer rigging automatico sin subir la geometria a un servidor, reduciendo costes de infraestructura y mejorando la privacidad.
- Integracion en pipelines de videojuegos indie: para prototipado rapido de personajes, el modelo genera un esqueleto desde una malla generada por IA (por ejemplo, TripoSR o TripoSG) y lo entrega listo para animar, con 455 MB de peso descargable una sola vez.
- Herramientas de captura y reconstruccion 3D: al aceptar nubes de puntos de hasta 65536 vertices centradas en la caja -1..1, encaja en flujos de fotogrametria o escaneo donde la malla llega sin jerarquia.
- Extensiones de software 3D en el navegador (editores tipo QtMeshEditor en version web): el modelo puede invocarse desde JavaScript con `onnxruntime-web` y WebGPU, usando la cache KV del decoder para generar el esqueleto en una sola sesion.
- Demostraciones y evaluaciones sin instalacion: al no requerir descarga ni backend, permite que un usuario pruebe rigging sobre una malla propia directamente en una pagina web.
- Procesado por lotes en el cliente para estudios de animacion: un artista puede riggear varias mallas en local sin cuotas de API ni coste por uso, siempre que su GPU soporte WebGPU.
- Educacion y formacion en rigging: el modelo sirve como referencia de como se representa un esqueleto como secuencia de tokens y como se aplica una mascara de gramatica en decodificacion restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica verificacion documentada es cualitativa y cuantitativa sobre una reconstruccion real: el pack cuantizado reproduce 111 de 112 tokens identicos al modelo original, divergiendo solo en el ultimo; produce los mismos 18 huesos, la jerarquia identica y articulaciones dentro de 1,00 bins de cuantizacion (un bin es la distancia mas fina expresable por el modelo). El script `scripts/unirig-verify.py` realiza esta comprobacion y falla el build si la jerarquia difiere o si las articulaciones se mueven mas de un bin y medio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso total del pack es de 455 MB, por lo que la huella en memoria del modelo ronda ese orden de magnitud, mas la cache KV del decoder (24 capas, 16 cabezas, dimension 64).
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 455 MB en int8 disenado para ejecutarse en navegador sobre WebGPU.
- Opciones de despliegue: `onnxruntime-web` con backend WebGPU en navegador; los ficheros ONNX tambien pueden ejecutarse con `onnxruntime` en otros entornos, aunque la informacion proporcionada solo documenta el despliegue web.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cgb/unirig-skeleton-onnx-webgpu` | No disponible (455 MB en int8) | No aplica (3D) | Auto-rigging ONNX para navegador | MIT | Hugging Face |
| UniRig (VAST-AI/UniRig) | No disponible | No aplica (3D) | Auto-rigging original (PyTorch) | MIT (segun la model card) | Hugging Face |
| Export ONNX de fernandotonon (`QtMeshEditor-models`) | No disponible | No aplica (3D) | Export ONNX para QtMeshEditor | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de parametros exactos de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- La caja de normalizacion debe ser exactamente -1 a 1 con +Y hacia arriba; con -0.5 a 0.5 el decode nunca emite el token de fin y produce cientos de huesos en linea.
- La mascara de gramatica es imprescindible: sin ella, el argmax sin restricciones en el primer paso cae en el token 260, un slot no usado del vocabulario, y el decode greedy produce basura de inmediato.
- El token de clase (cls=266) es obligatorio y facil de omitir; sin el, el decode no es correcto.
- Al emparejar un padre con una articulacion anterior debe buscarse la articulacion mas cercana, no el bin exacto, porque los decodes reales suelen fallar el bin donde se escribio el padre.
- La cuantizacion int8 introduce divergencia en el ultimo token (111 de 112 identicos), por lo que el resultado no es bit-exacto respecto al modelo original.
- El modelo es especifico de rigging 3D: no genera texto, no procesa lenguaje natural ni imagenes, y no dispone de capacidades de agentes o tool calling.
- No se han publicado benchmarks estandar ni datos de sesgos; al ser un modelo geometrico, los sesgos relevantes serian los del dataset de entrenamiento (Articulation-XL2.0), no documentados aqui.
- La licencia MIT permite uso comercial, pero el dataset de entrenamiento Articulation-XL2.0 es CC-BY-4.0 y requiere atribucion a VAST-AI-Research.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validacion externa es limitada.
- La model card advierte de que el repositorio standalone `QtMeshEditor-unirig-onnx` refleja actualmente un export generico con `input_ids` que no puede condicionarse a una malla; debe usarse `fernandotonon/QtMeshEditor-models` bajo `unirig/` para los grafos que cumplen el contrato documentado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cgb/unirig-skeleton-onnx-webgpu
- Modelo base UniRig: https://huggingface.co/VAST-AI/UniRig
- Demo en navegador (FreeGen Shape): https://freegen.ai/shape
- FreeGen: https://freegen.ai
- Export ONNX de referencia (fernandotonon): https://huggingface.co/fernandotonon
- Repositorio QtMeshEditor: https://github.com/fernandotonon/QtMeshEditor
- Repositorio de modelos de QtMeshEditor: https://huggingface.co/fernandotonon/QtMeshEditor-models
