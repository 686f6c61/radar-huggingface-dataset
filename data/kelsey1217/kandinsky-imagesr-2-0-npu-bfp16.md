# Kelsey1217/Kandinsky-ImageSR-2.0-NPU-BFP16

## Resumen

Kandinsky-ImageSR-2.0-NPU-BFP16 es un paquete de pesos convertidos del modelo de superresolucion de imagenes Kandinsky ImageSR 2.0, desarrollado originalmente por Kandinsky Lab y redistribuido por el usuario Kelsey1217 en formato BFP16 para su ejecucion en la NPU (unidad de procesamiento neuronal) de los procesadores AMD Ryzen AI mediante el runtime VigenFlow. El modelo realiza tareas de mejora y escalado de imagen (upscaling) con factores de 1x, 2x y 4x.

El repositorio no contiene un modelo de lenguaje, sino un conjunto de pesos para un pipeline de difusion orientado a superresolucion: incluye los pesos del transformer, los pesos del encoder y decoder VAE adaptados a NPU, y un VAE en BF16. El archivo safetensors emplea el formato propietario `vgf-npu-weights-1` y se instala mediante la herramienta `prepare_base.exe` de VigenFlow.

Su relevancia radica en que permite ejecutar un modelo de restauracion y escalado de imagen de alta calidad sobre hardware consumer con NPU integrada (AMD Ryzen AI) en lugar de requerir GPU dedicada, lo que abre la superresolucion local a equipos portatiles y de escritorio con dichos procesadores. El tamano del repositorio es de 5,3 GB y la licencia del transformer es MIT, mientras que el VAE proviene de FLUX.1-schnell bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con VAE (pipeline de superresolucion de imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | BFP16 (formato NPU), BF16 para el VAE |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT (transformer); Apache 2.0 (VAE, procedente de FLUX.1-schnell) |
| Formato de pesos | safetensors con formato `vgf-npu-weights-1` |

## Arquitectura y entrenamiento

El modelo base Kandinsky ImageSR 2.0 es un sistema de superresolucion de imagen basado en un transformer de difusion acoplado a un VAE. El paquete redistribuido incluye tres componentes: los pesos del transformer, los pesos del encoder y decoder VAE adaptados para ejecucion en NPU y un VAE en BF16. Los pesos se han convertido desde el checkpoint original de kandinskylab (revision `124c46dec91d01085e2f13cb791bb8ca04ff5722`) a los layouts BFP16 que consume el modulo de mejora y escalado de imagen de VigenFlow.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, ya que la model card del paquete convertido no detalla el proceso de entrenamiento del modelo original. La innovacion tecnica destacable de esta distribucion es la conversion de pesos a un formato especifico para NPU (BFP16) que permite la inferencia sobre Ryzen AI, junto con la separacion de los pesos VAE en BF16 y la inclusion de un worker compilado para NPU distribuido por separado.

## Capacidades

- Superresolucion de imagen con factores de escalado de 1x, 2x y 4x.
- Mejora de imagen (image enhancement) integrada en el pipeline de upscaling.
- Ejecucion en NPU de AMD Ryzen AI mediante el runtime VigenFlow.
- Procesamiento local de imagenes sin dependencia de GPU dedicada.
- No es un modelo de texto: no soporta generacion de lenguaje, codigo, matematicas ni tool calling.
- No se ha documentado soporte multilingue ni capacidades de agentes.
- No se ha documentado modo de razonamiento ni capacidades de audio.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo aplica upscaling 2x o 4x sobre imagenes de entrada, recuperando detalle en fotos escaneadas o comprimidas, aprovechando la ejecucion en NPU para procesar lotes en equipos sin GPU.
- Escalado de assets graficos en flujos de diseno: un pipeline pode procesar imagenes de baja resolucion y generar versiones 2x/4x para impresion o pantallas de alta densidad, integrándose en el worker de VigenFlow con la carpeta `kandinsky_image_sr`.
- Mejora de miniaturas y previews en aplicaciones de escritorio: al ejecutarse en la NPU de Ryzen AI, permite mejorar imagenes en tiempo de ejecucion dentro de aplicaciones locales sin consumir la GPU ni la CPU principal.
- Preprocesado para vision por computador: antes de pasar imagenes a un modelo de deteccion o segmentacion, el upscaling 2x/4x mejora la resolucion efectiva y puede aumentar la precision en objetos pequenos.
- Procesamiento por lotes en servidores de borde con Ryzen AI: el paquete de pesos y el worker compilado permiten desplegar el escalado en equipos con NPU integrada, reduciendo coste frente a soluciones con GPU.
- Restauracion de contenido para archivo digital: digitalizacion de documentos o material grafico con escalado controlado (1x, 2x, 4x) para preservar detalle en repositorios de archivo.
- Integracion en herramientas de edicion de imagen: el formato de pesos y la CLI de VigenFlow (`prepare_base.exe --only kandinsky_image_sr`) facilitan la instalacion y el uso desde herramientas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 5,3 GB; la inferencia requiere cargar los pesos del transformer, el VAE encoder/decoder y el VAE BF16, por lo que se estima un consumo de memoria en el rango de varios GB, aunque no se especifica una cifra exacta.
- Hardware objetivo: NPU de procesadores AMD Ryzen AI (requisito explicito del paquete, formato BFP16 y worker NPU compilado).
- GPU dedicada: no es el objetivo de esta distribucion; no se documenta soporte para A100, H100 ni RTX 4090 en este paquete.
- Cabe en consumer: si, en equipos con Ryzen AI, al ejecutarse sobre la NPU integrada.
- Opciones de despliegue: VigenFlow (instalacion con `prepare_base.exe --only kandinsky_image_sr --weights_root /path/to/all_model_weights` y ejecucion del worker con `-w` apuntando a la carpeta `kandinsky_image_sr`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo base Kandinsky ImageSR 2.0 de kandinskylab es la alternativa directa (pesos originales, sin conversion a NPU), pero no se dispone de sus metricas para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-NPU-BFP16 | no disponible | no aplica | no disponible | MIT (transformer) / Apache 2.0 (VAE) | Hugging Face, paquete NPU para VigenFlow |
| Kandinsky ImageSR 2.0 (base) | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face (kandinskylab) |
| Otras alternativas de superresolucion | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta disenado exclusivamente para la NPU de AMD Ryzen AI mediante VigenFlow; no es portable a GPU NVIDIA ni a otros runtimes sin reconversion.
- El worker y su bundle de programa NPU compilado se distribuyen por separado, por lo que el repositorio no es autosuficiente para la inferencia.
- El formato de pesos `vgf-npu-weights-1` es propietario de VigenFlow y no es compatible con cargadores estandar de safetensors.
- La licencia MIT cubre el transformer, pero el VAE procede de FLUX.1-schnell bajo Apache 2.0; es necesario respetar ambas licencias y las atribuciones del archivo Notice.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa texto; los riesgos se limitan a artefactos propios de la superresolucion (halos, texturas inventadas, perdida de fidelidad en zonas de bajo detalle).
- No hay informacion sobre el rendimiento cuantitativo del modelo ni sobre su comportamiento en dominios especificos (rostros, texto en imagen, ilustracion).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica de su funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kelsey1217/Kandinsky-ImageSR-2.0-NPU-BFP16
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Revision del checkpoint original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0/tree/124c46dec91d01085e2f13cb791bb8ca04ff5722
- Runtime VigenFlow: https://github.com/jia1217/vigenflow
