# mobilint/dla46_c_in1k

## Resumen

`dla46_c_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura DLA (Deep Layer Aggregation) de la familia `timm`, publicado por mobilint como artefacto compilado en formato MXQv7 para su plataforma de aceleracion Aries-RB. El modelo original procede de `pytorch-image-models` (timm) y fue entrenado sobre ImageNet-1k, con una precision top-1 de 0,64588 sobre las 50 000 imagenes de validacion.

La publicacion de mobilint no redistribuye los pesos en formato estandar (safetensors o PyTorch), sino un unico fichero MXQ de 2 205 329 bytes (aproximadamente 2,2 MB) generado por su release check 1.5.1 con el toolchain `2ce0bc8a4676`. El artefacto admite cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y conserva el 99,56 % de la precision top-1 respecto al modelo de referencia.

Su relevancia es acotada pero practica: sirve como pieza de inferencia de baja huella de memoria para clasificacion de imagenes en el runtime de mobilint, y como referencia reproducible de compilacion y evaluacion dentro del catalogo `mblt-model-arxiv`. No es un modelo de proposito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), variante `dla46_c` |
| Parametros totales | no disponible (el artefacto MXQ ocupa 2 205 329 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (artefacto compilado en MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | BSD-3-Clause (model card del checkpoint); el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (`aries-rb/`, 2 205 329 bytes); no se publican safetensors ni GGUF |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `4c12f7c909dd376a61e32c58e01ce0ff7ce738995967cd6ff940ff0a50773f48` |
| Release check | 1.5.1, run `20261205T111608Z-3c88b0b9`, toolchain `2ce0bc8a4676` |

## Arquitectura y entrenamiento

DLA (Deep Layer Aggregation) es una red convolucional que agrega caracteristicas de forma jerarquica mediante bloques de agregacion de arbol y de profundidad, combinando mapas de distintas resoluciones para mejorar la propagacion de gradiente y la representacion semantica. La variante `dla46_c` corresponde a la configuracion de 46 capas del catalogo de timm con el bloque `c` (canales y expansion estandar). El modelo original se entrena sobre ImageNet-1k, con 1000 clases y 50 000 imagenes de validacion segun el protocolo de evaluacion declarado.

El artefacto publicado por mobilint es el resultado de compilar ese checkpoint con su toolchain para el backend Aries-RB, con esquema de inferencia `all` y soporte de los modos `single`, `multi`, `global4` y `global8`. No se documentan en la informacion disponible detalles sobre aumento de datos, regularizacion, receta de optimizacion, ni sobre si hubo destilacion o ajuste posterior. Tampoco se especifica el esquema numerico exacto (por ejemplo, INT8 o mixto) empleado en la compilacion MXQv7.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con salida de probabilidades por clase.
- Inferencia optimizada para el runtime de mobilint sobre el backend Aries-RB, con cuatro modos de ejecucion seleccionables (`single`, `multi`, `global4`, `global8`).
- Ejecucion con huella de memoria muy reducida: el artefacto completo pesa 2,2 MB, adecuado para dispositivos con recursos limitados.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades conversacionales.
- No dispone de modo de vision generativo, audio, video ni capacidades multimodales mas alla de la clasificacion de imagen.
- No hay soporte multilingue: las etiquetas de salida son las clases de ImageNet-1k en ingles.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el modelo se ejecuta en el runtime de mobilint sobre Aries-RB con un artefacto de 2,2 MB, lo que permite etiquetar fotogramas o imagenes en dispositivos con memoria y computo restringidos sin depender de la nube.
- Filtrado previo en pipelines de vision: usar la salida top-1 como etapa de descarte rapido antes de un modelo mayor (deteccion, segmentacion o un VLM), reduciendo el coste computacional al procesar solo las imagenes relevantes.
- Indexado y organizacion de galerias de imagenes: clasificar lotes de imagenes en las 1000 categorias de ImageNet para etiquetado automatico, busqueda por categoria o generacion de metadatos en un catalogo.
- Control de calidad en lineas de produccion: verificar que la categoria predicha de un producto coincide con la esperada y marcar desviaciones, aprovechando la baja latencia esperada de un modelo convolucional pequeno.
- Monitorizacion de camaras en entornos industriales o agricolas: clasificar escenas o estados (por ejemplo, presencia de personas, vehiculos o animales) a partir de las clases de ImageNet como proxy, con inferencia local.
- Banco de pruebas de compilacion y evaluacion: emplear este artefacto como caso de referencia reproducible (release check 1.5.1, run y toolchain con hash publicados) para validar el toolchain de mobilint y comparar la retencion de precision entre versiones.
- Prototipado docente o de investigacion: disponer de un clasificador ImageNet-1k ya compilado y con metrica verificada (top-1 0,64588 sobre 50 000 muestras) para experimentos de despliegue en hardware especifico.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,64588 | ImageNet-1k (val) | 50 000 |
| Retencion top-1 respecto al modelo de referencia | 99,559 % | ImageNet-1k (val) | 50 000 |

Protocolo declarado: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`, con hashes de anotaciones y de lista de muestras publicados (`f80f13d594e35ebdd744f5102c447f8d01099c8ef7ae802be868935c3fb80673` y `3d4b3ee17da81102ed92f797cefcba6379ac9507419ca8048dab3c0dd8c990c6`). No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 2,2 MB, por lo que la huella de pesos es minima y el consumo dominante sera el de activaciones y buffers del runtime.
- GPU recomendadas: no disponible; el artefacto esta compilado para el backend Aries-RB de mobilint, no para GPU de proposito general.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; al publicarse solo en MXQv7 para Aries-RB, no se garantiza ejecucion en CUDA sin recompilar desde el checkpoint original de timm.
- Opciones de despliegue: runtime de mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este artefacto).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet-1k | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `mobilint/dla46_c_in1k` (este) | no disponible (MXQ de 2,2 MB) | no aplica | 0,64588 (medido en release check) | BSD-3-Clause (checkpoint); Apache-2.0 (codigo timm) | MXQv7 para Aries-RB |
| `timm/dla46_c.in1k` | no disponible en la informacion | no aplica | no disponible en la informacion | BSD-3-Clause segun model card del checkpoint | Pesos timm originales (upstream) |
| Otras variantes DLA de timm (`dla34`, `dla60`, `dla102`, etc.) | no disponible en la informacion | no aplica | no disponible en la informacion | BSD-3-Clause / Apache-2.0 segun variante | Pesos timm originales |

La comparativa se limita al linaje DLA de timm, ya que no se han proporcionado datos de modelos alternativos de la misma categoria (por ejemplo, ResNet o EfficientNet) en la informacion disponible. La diferencia clave frente al checkpoint original es el formato: MXQv7 compilado para Aries-RB en lugar de pesos PyTorch/safetensors.

## Limitaciones y advertencias

- El artefacto solo es ejecutable en el runtime de mobilint sobre el backend Aries-RB; no se garantiza su uso en CUDA, CPU u otros aceleradores sin recompilacion desde el checkpoint original.
- La licencia presenta una ambiguedad documentada: el codigo de timm es Apache-2.0 y la model card del checkpoint declara BSD-3-Clause; la publicacion de mobilint no concede derechos adicionales. Conviene revisar ambas licencias antes de uso comercial.
- No se registraron terminos de uso del dataset en el onboarding; el entrenamiento se declara sobre ImageNet-1k, cuyos terminos deben verificarse por separado para usos comerciales.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y de representacion de ese conjunto (clases desbalanceadas, predominio de categorias de objetos sobre escenas, sesgos geograficos y culturales en las imagenes).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre asigna una de las 1000 clases, incluso ante imagenes fuera de dominio, con posible alta confianza erronea.
- Limitaciones de alcance: solo reconoce las 1000 clases de ImageNet-1k; no detecta objetos multiple, no localiza (sin bounding boxes) y no genera descripciones.
- No hay informacion sobre calibracion de confianza, comportamiento con imagenes corruptas ni robustez ante distribuciones desplazadas.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada (2026-12-15) es posterior a la del release check (2026-12-05); conviene verificar la vigencia del artefacto antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dla46_c_in1k
- Repositorio del catalogo de modelos: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla46_c_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dla46_c.in1k/blob/1ebb49b9b11b8d1f75b73317328926ccd25efb7f/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
