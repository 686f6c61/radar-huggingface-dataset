# cansik/nevo

## Resumen

Nevo es un repositorio de modelos ONNX publicados por el usuario cansik que da soporte al proyecto Nevo, una herramienta que reconstruye una malla humana texturizada a partir de una unica fotografia. El repositorio no contiene un modelo de lenguaje ni un modelo generativo de proposito general, sino un conjunto de redes de vision 3D especializadas: PIFuHD para geometria de alta resolucion, PIFu para geometria con colores de vertice opcionales y un modelo CUT de 512 para generar la textura de la espalda del sujeto.

El paquete ocupa aproximadamente 2,5 GB en el repositorio y se distribuye exclusivamente en formato ONNX, lo que permite ejecutarlo en tiempos de ejecucion multiplataforma (ONNX Runtime, integracion web y movil) sin depender de PyTorch. Es relevante para desarrolladores que necesitan reconstruccion 3D de cuerpo completo en pipelines de vision por computador, ya que los modelos vienen preconvertidos y listos para inferencia, aunque la licencia personalizada (nevo-model-terms) exige revisar los terminos por componente antes de un uso comercial.

El modelo se publico el 30 de diciembre de 2026, no registra descargas ni likes en el momento de redactar esta ficha y no incluye informacion sobre parametros, contexto, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de reconstruccion 3D basadas en PIFu/PIFuHD y un modelo de textura CUT; arquitecturas exactas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos exportados en ONNX (precision exacta no indicada) |
| Idiomas soportados | no disponible (entrada de imagen) |
| Licencia | nevo-model-terms (licencia personalizada, con terminos por componente) |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~2,5 GB |
| Componentes | PIFuHD, PIFu, CUT (human-back-texture-CUT-512.onnx) |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El repositorio agrupa tres componentes con propositos distintos. `pifuhd/` implementa PIFuHD, un esquema de reconstruccion de humanos basado en aprendizaje implicito de superficies (implicit functions) que combina una pasada de baja resolucion con una pasada de refinamiento a alta resolucion sobre la imagen de entrada. `pifu/` corresponde a PIFu, la variante base que tambien puede producir colores de vertice opcionales ademas de la geometria. `human-back-texture-CUT-512.onnx` es un modelo CUT (Contrastive Unpaired Translation) a resolucion 512 cuya funcion es sintetizar la textura de la espalda, region que una fotografia frontal o parcial no cubre.

No se dispone de datos sobre el numero de parametros de cada red, el volumen de datos de entrenamiento, la composicion de los datasets empleados, ni si se aplicaron etapas de ajuste fino o perdidas adicionales mas alla de las propias de PIFu, PIFuHD y CUT. Tampoco se documenta la precision numerica de los ficheros ONNX ni si existen versiones cuantizadas. La unica informacion tecnica verificable es la tabla de componentes de la model card y el formato de exportacion.

## Capacidades

- Reconstruccion de geometria humana 3D de alta resolucion a partir de una sola imagen mediante PIFuHD.
- Reconstruccion de geometria con colores de vertice opcionales mediante PIFu.
- Generacion de textura de la espalda a resolucion 512 mediante un modelo CUT, para completar regiones no visibles en la foto de entrada.
- Inferencia en ONNX Runtime, lo que facilita el despliegue en entornos sin PyTorch.
- Integracion con el proyecto Nevo, que orquesta los tres componentes para producir una malla texturizada.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Digitalizacion de avatares corporales para comercio electronico: a partir de una foto del cliente, ejecutar PIFuHD para la geometria y el modelo CUT para la textura trasera, obteniendo una malla util para probadores virtuales.
- Aplicaciones de prueba virtual de ropa: la malla reconstruida con colores de vertice de PIFu permite superponer prendas y estimar como caen sobre el cuerpo, reduciendo las devoluciones en tiendas online.
- Investigacion en vision por computador: uso de los ONNX preconvertidos como linea base reproducible para comparar metodos de reconstruccion monocular de cuerpo humano.
- Prototipado de efectos de realidad aumentada: generacion de avatares 3D en el navegador con ONNX Runtime Web a partir de una selfie, sin subir la imagen a un servidor.
- Pipelines de animacion y videojuegos: crear un rig base rapido a partir de una fotografia para prototipos de personajes antes de un modelado manual.
- Telemedicina y seguimiento antropometrico: estimacion de medidas corporales a partir de fotografias para seguimiento de composicion corporal, siempre que la licencia lo permita y con las limitaciones de precision de la reconstruccion monocular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa unos 2,5 GB en ONNX, por lo que un despliegue en GPU requiere al menos el almacenamiento de los pesos cargados y memoria adicional para tensores intermedios de PIFuHD a alta resolucion, que puede ser elevada y no se documenta.
- GPU recomendadas: no disponible. Para inferencia ONNX se puede usar CPU con ONNX Runtime, NVIDIA con CUDA o DirectML en Windows, pero no hay cifras de latencia publicadas.
- Encaje en GPU de consumo: probablemente si en GPUs con varios GB de VRAM, aunque sin datos oficiales no se puede confirmar ni indicar modelos concretos.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web, movil), integracion con el proyecto Nevo en GitHub; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision 3D.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Observaciones |
|---|---|---|---|---|
| Nevo (cansik/nevo) | Reconstruccion 3D humana (PIFuHD, PIFu, CUT) | ONNX | nevo-model-terms | Paquete listo para inferencia; sin benchmarks publicados |
| PIFuHD original (facebookresearch/pifuhd) | Reconstruccion 3D humana | PyTorch | Investigacion (uso no comercial) | Referencia academica; Nevo deriva de este esquema |
| PIFu original (shunsukesaito/PIFu) | Reconstruccion 3D humana con textura | PyTorch | Investigacion | Base de la variante PIFu incluida en Nevo |
| CUT (taesungp/contrastive-unpaired-translation) | Traduccion imagen a imagen sin pares | PyTorch | Investigacion | Nevo incluye una exportacion ONNX para textura de espalda |

La comparativa detallada de parametros, contexto y rendimiento no esta disponible porque el repositorio no publica metricas ni cifras de arquitectura.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al depender de una sola imagen, la reconstruccion puede fallar con poses extremas, oclusiones o prendas holgadas.
- Riesgo de artefactos: la textura de la espalda se sintetiza mediante CUT, por lo que puede no corresponder fielmente con la apariencia real del sujeto.
- Limitaciones de entrada: el modelo esta disenado para imagenes de personas; no se documenta el rango de resolucion de entrada ni el manejo de multiples personas.
- Licencia: `nevo-model-terms` es una licencia personalizada con terminos por componente; es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- Caveat de produccion: el repositorio no incluye benchmarks, parametros ni guia de precision; la validacion de calidad debe hacerse con datos propios.
- No es un modelo de lenguaje: no admite prompts de texto ni generacion conversacional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cansik/nevo
- Licencia: https://huggingface.co/cansik/nevo/blob/main/LICENSE.md
- Proyecto Nevo en GitHub: https://github.com/cansik/nevo
