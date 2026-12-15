# mobilint/mambaout_small_rw_sw_e450_in1k

## Resumen

`mobilint/mambaout_small_rw_sw_e450_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint, derivado del checkpoint `timm/mambaout_small_rw.sw_e450_in1k` del repositorio `pytorch-image-models` (timm). No se trata de un modelo de lenguaje, sino de un clasificador visual de la familia MambaOut, entrenado sobre ImageNet-1k y redistribuido en un formato propietario de cuantizacion denominado MXQ (MXQv7) para su despliegue en el runtime `aries-rb` de Mobilint.

El modelo resuelve la tarea estandar de clasificacion de imagenes en 1.000 clases de ImageNet. Su relevancia practica reside en que Mobilint ha empaquetado un backbone de la familia MambaOut con un formato de pesos optimizado para inferencia en hardware de borde, junto con una verificacion de exactitud reproducible: 84,47 % de top-1 sobre las 50.000 muestras de validacion de ImageNet, con una retencion del 99,85 % respecto al checkpoint original.

El repositorio ocupa aproximadamente 0,1 GB y el fichero de pesos MXQ tiene un tamano de 54.532.623 bytes (unos 54,5 MB). La licencia declarada es Apache-2.0, heredada del codigo de timm y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (variante small, configuracion `rw.sw`, entrenada 450 epocas sobre ImageNet-1k) |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos de ejecucion soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7); tamano del fichero 54.532.623 bytes; SHA-256 `4678d1bdd1c70955176a5f99ca29b611961d5215725e8821fc1aa0d0edb020de` |

## Arquitectura y entrenamiento

MambaOut es una arquitectura de vision disenada para evaluar hasta que punto los bloques de espacio de estados (SSM) tipo Mamba son necesarios en tareas de reconocimiento visual. El modelo combina bloques de atencion con bloques de tipo SSM/gating en una red de clasificacion de imagenes. La variante `small_rw_sw` corresponde a una configuracion concreta de anchos y profundidades de la familia MambaOut, y el sufijo `e450_in1k` indica un entrenamiento de 450 epocas sobre ImageNet-1k.

El checkpoint original procede de `timm/mambaout_small_rw.sw_e450_in1k` en el repositorio `pytorch-image-models`. Mobilint no ha reentrenado el modelo: ha convertido los pesos al formato MXQv7 y ha ejecutado una verificacion de release (release 1.5.1, run `20261205T111608Z-cf8d46bf`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validacion de ImageNet, obteniendo un top-1 de 0,8447. La retencion de exactitud respecto al checkpoint de referencia es del 99,851 %.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento (no aplica, al ser vision), la composicion detallada del dataset mas alla de ImageNet-1k, ni sobre el uso de tecnicas de ajuste fino como RLHF o DPO, que no son relevantes en un clasificador de imagenes.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada mediante el runtime `aries-rb` de Mobilint, con cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Extraccion de caracteristicas visuales intermedias (comportamiento estandar de los backbones de timm, aunque no se documenta explicitamente en la informacion proporcionada).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de pensamiento (thinking), vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de borde: el modelo se despliega con el runtime `aries-rb` en formato MXQv7, lo que permite ejecutar inferencia de clasificacion en dispositivos con recursos limitados sin necesidad de un stack de PyTorch completo.
- Filtrado y moderacion de contenido visual: al clasificar imagenes en 1.000 categorias con un 84,47 % de top-1, puede usarse como primera etapa para descartar o etiquetar contenido antes de un modelo mas costoso.
- Etiquetado automatico de datasets: el modelo puede pre-anotar imagenes de un corpus propio con categorias ImageNet, acelerando la construccion de conjuntos de datos y dejando la revision manual solo para los casos de baja confianza.
- Sistemas de recuperacion visual: las representaciones del backbone pueden emplearse como extractor de caracteristicas para indexar y buscar imagenes por similitud en un catalogo.
- Control de calidad en linea de produccion: clasificacion de piezas o productos en categorias predefinidas en cadenas de montaje, aprovechando la baja huella del modelo (54,5 MB) para ejecucion local.
- Clasificacion previa en pipelines de vision por computador: uso como etapa de enrutamiento que decide que modelo especializado (deteccion, segmentacion, OCR) debe procesar cada imagen segun su categoria.
- Benchmarking de hardware de inferencia: la verificacion de release con exactitud reproducible (top-1 0,8447 sobre 50.000 muestras) permite comparar el rendimiento de distintas plataformas de ejecucion con una referencia fija.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|---|
| ImageNet | top-1 accuracy | 0,8447 | `imagenet/val/all-50000` (50.000 muestras) |
| ImageNet | retencion de top-1 respecto al checkpoint original | 99,851 % | `imagenet/val/all-50000` |

Los datos proceden de la verificacion de release 1.5.1 (run `20261205T111608Z-cf8d46bf`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de otros benchmarks ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos MXQ ocupa 54,5 MB, por lo que la huella en memoria es reducida y compatible con dispositivos de borde.
- GPU recomendadas: no se especifican en la informacion proporcionada. El modelo esta orientado al runtime `aries-rb` de Mobilint, disenado para aceleradores de borde.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un formato MXQv7 propietario, la ejecucion no se realiza mediante stacks estandar como PyTorch o llama.cpp.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes en formato MXQ.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mambaout_small_rw_sw_e450_in1k` | no disponible | no aplica (vision) | top-1 0,8447 en ImageNet (50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/mambaout_small_rw.sw_e450_in1k` | no disponible | no aplica (vision) | checkpoint de referencia del que deriva el anterior | Apache-2.0 | Hugging Face, pesos timm |
| Otras variantes MambaOut de timm (p. ej. `mambaout_tiny`, `mambaout_base`) | no disponible | no aplica (vision) | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, pesos timm |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo solo clasifica imagenes en las 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese conjunto sin reentrenamiento o ajuste fino.
- La exactitud top-1 del 84,47 % implica un 15,53 % de errores en validacion, por lo que no es adecuado para tareas que requieran precision critica sin una etapa de verificacion posterior.
- El formato de pesos es MXQv7, propietario de Mobilint, y requiere el runtime `aries-rb`; no es directamente cargable en PyTorch, ONNX Runtime estandar ni otras herramientas habituales.
- La licencia Apache-2.0 cubre el codigo de timm y el checkpoint original; no se registraron terminos especificos del dataset ImageNet-1k en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet antes de un despliegue comercial.
- No se documentan sesgos conocidos del modelo en la informacion proporcionada, aunque al estar entrenado sobre ImageNet hereda los sesgos de dicho dataset en cuanto a representacion de clases y dominios visuales.
- No se dispone de informacion sobre latencia, throughput ni requisitos de hardware especificos, lo que impide garantizar un rendimiento concreto en produccion sin una evaluacion previa.
- El modelo no tiene capacidades linguisticas ni de generacion; cualquier caso de uso que requiera texto, razonamiento o interaccion multimodal queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/mambaout_small_rw_sw_e450_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mambaout_small_rw.sw_e450_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_small_rw_sw_e450_in1k
