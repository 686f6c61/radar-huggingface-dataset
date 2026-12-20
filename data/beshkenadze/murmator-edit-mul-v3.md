# beshkenadze/Murmator-Edit-MUL-v3

## Resumen

Murmator Edit MUL v3 es un editor de texto offline para dictado multilingue desarrollado por beshkenadze. Su funcion es limpiar transcripciones automaticas: elimina hesitaciones y repeticiones seleccionadas, aplica sustituciones opcionales de vocabulario y, en ingles, acorta algunas autocorrecciones del hablante. No es un modelo generativo generalista, sino un componente especializado de postprocesado que se ejecuta en local sobre transcripciones ya producidas por un sistema ASR.

El modelo deriva de `google-bert/bert-base-multilingual-cased` y se distribuye como un paquete de investigacion de aproximadamente 7,9 MB en disco (sin contar librerias, caches ni memoria de ejecucion). Incluye un `model.safetensors` con una red PyTorch personalizada, un `Context.mlpackage` para Core ML en macOS 15+, una tabla lexica cuantizada a 7 bits por componente y un runtime propio en Python. Soporta siete idiomas: ingles, aleman, ruso, espanol, frances, italiano y portugues, con seleccion explicita del idioma por transcripcion.

Es relevante ahora porque propone un enfoque de edicion de dictado totalmente offline y ligero, apto para dispositivos de consumo, con licencia Apache 2.0 para pesos y MIT para el codigo. El autor lo etiqueta explicitamente como "research preview" y recomienda revisar las ediciones antes de aceptarlas, ademas de sugerir Murmator Edit EN v5 para ingles por su menor tasa de errores en dictado real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal personalizada derivada de BERT multilingue (rama compartida congelada + rama adicional en ingles en el mismo grafo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de 64 palabras con solapamiento de 5 palabras a cada lado (entrada `[1,64,96]` en Core ML) |
| Tipos de cuantizacion | Tabla lexica empaquetada a 7 bits por componente; pesos PyTorch en safetensors; Core ML Float32 |
| Idiomas soportados | en, de, ru, es, fr, it, pt |
| Licencia | Apache 2.0 (pesos y tokenizer, LICENSE-base); MIT (codigo, LICENSE-code) |
| Formato de pesos | safetensors (`model.safetensors`, `lexicon.safetensors`), Core ML (`Context.mlpackage`), `vocab.txt.gz`, `wordpiece.json`, `languages.json` |

## Arquitectura y entrenamiento

El modelo parte de la tabla lexica de `bert-base-multilingual-cased` (commit `3f076fdb1ab68d5b2880cb87a0886f315b8146f8`). La red original compartida permanece congelada y se anade una rama especifica de ingles que se ejecuta en el mismo grafo. La salida del componente Core ML `Context.mlpackage` son logits de dos canales: eliminacion y termino, sobre una ventana de 64 palabras con solapamiento de cinco palabras a cada lado. El host (runtime Python) se encarga de los limites de palabra, el enrutado por idioma y las reglas de seguridad. La tabla lexica contiene 119.547 filas de 64 componentes empaquetadas a 7 bits por componente.

El entrenamiento es sintetico: la red v2 se entreno con 37.241 ejemplos sinteticos y la rama inglesa v3 con 12.651 ejemplos sinteticos, con supervision a nivel de palabra y puntuaciones suaves de eliminacion y terminologia destiladas desde Murmator Edit EN v5. El profesor (EN v5) uso el dataset DisfluencySpeech y texto sintetico. No se incluyen transcripciones privadas de evaluacion, grabaciones ni pesos del profesor. El host final anade una salvaguarda de repeticion tras revisar errores en un conjunto de desarrollo de 120 casos. No se ha establecido un beneficio independiente del destilado ni la preparacion para produccion.

## Capacidades

- Eliminacion de hesitaciones y repeticiones seleccionadas en transcripciones de dictado.
- Sustituciones opcionales de vocabulario mediante un diccionario JSON que mapea frases habladas en minusculas a nombres alfabeticos.
- Modo `explicit` para ejecutar sustituciones despues de la limpieza.
- Filtro experimental `--context` (modo `context` en Python) que puntua alias mediante una puntuacion aprendida.
- Acortamiento de algunas autocorrecciones en ingles.
- Procesamiento por lineas UTF-8, una locucion por linea.
- Ejecucion offline tras la instalacion, con runtime PyTorch y soporte Core ML en macOS 15+.
- Enrutado por idioma explicito por transcripcion (no hay deteccion automatica de idioma).
- Salvaguarda de repeticion en el host.

## Casos de uso

- Limpieza de dictado en aplicaciones de notas de voz: el modelo elimina hesitaciones y repeticiones de transcripciones ASR antes de mostrarlas al usuario, con un paquete de 7,9 MB apto para ejecucion en local.
- Correccion de nombres tecnicos en dictado profesional: mediante un diccionario JSON de alias (por ejemplo "git hub" a "GitHub"), se normalizan terminos de dominio en espanol, ingles, aleman, ruso, frances, italiano o portugues.
- Postprocesado en pipelines ASR existentes: se integra como paso posterior a la transcripcion, leyendo una locucion UTF-8 por linea desde la CLI o invocando `MultilingualEditor.edit` en Python.
- Edicion en dispositivos Apple: mediante `Context.mlpackage` y Core ML en macOS 15+, con ejecucion en CPU, se puede desplegar en equipos de consumo sin GPU dedicada.
- Asistentes de dictado multilingues: la seleccion de perfil por idioma permite atender usuarios que dictan en varios idiomas, siempre que el idioma se indique explicitamente.
- Prototipado de investigacion en eliminacion de disfluencias: el paquete incluye `editor.py`, `student.py`, `compact.py` y `runtime.py`, utiles para reproducir el pipeline de ventanas y reglas de seguridad.
- Filtrado de vocabulario con el modo `context`: para reducir falsos positivos de sustituciones en dominios con alias ambiguos, aunque el autor advierte de que puede omitir terminos validos o alterar palabras comunes.

## Benchmarks y rendimiento

Comparativas locales emparejadas sobre entradas inglesas fijas. WER es menor cuando hay menos errores de palabra. Las coincidencias exactas incluyen mayusculas y puntuacion.

| Medida | MUL v2 | MUL v3 | EN v5 |
|---|---:|---:|---:|
| 48 locuciones nuevas redactadas, exactas | 31 | 35 | 39 |
| 12 autocorrecciones dentro de ese conjunto, exactas | 0 | 5 | 7 |
| 120 locuciones sinteticas previas, exactas | 79 | 84 | 90 |
| 151 transcripciones de VoiceArena, WER | 10,29 % | 10,34 % | 9,80 % |
| 100 prompts tecnicos, exactos con diccionario de estres | 79 | 77 | 86 |

En Omni Bench, tareas Quick de solo eliminacion, WER de 10,17 % en ingles y 12,50 % en ruso (12 elementos cada uno), ambos igualando a MUL v2. Los seis idiomas restantes reprodujeron las salidas de v2 en 456 casos redactados y 1.037 transcripciones ASR existentes en los tres modos (prueba de regresion, no de precision absoluta). PyTorch y Core ML en CPU coincidieron en 875 casos en los tres modos empaquetados sobre un M1 Max. El autor advierte de que los casos redactados son pequenos y cercanos al desarrollo, que un control de etiquetas duras independiente obtuvo mejores resultados en algunas tareas, y que no se evaluo la deteccion automatica de idioma ni el cambio de idioma dentro de una locucion.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete completo ocupa unos 7,9 MB en disco sin contar librerias, caches ni memoria de ejecucion.
- GPU recomendadas: no disponible; la ejecucion de referencia es en CPU, incluido el ejemplo Core ML en CPU.
- Ejecucion en GPU de consumo: no se documenta; el diseno apunta a ejecucion local en dispositivos, con Core ML en macOS 15+.
- Opciones de despliegue: runtime Python propio (`runtime.py`, clase `MultilingualEditor`) con Python 3.12 y `uv`; Core ML (`Context.mlpackage`) con `coremltools==9.0` en macOS 15+. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El runtime recomienda reutilizar una instancia de editor de forma serial; las llamadas concurrentes requieren instancias separadas o un lock porque la seleccion de idioma cambia el perfil activo.
- Verificacion de integridad: `shasum -a 256 -c SHA256SUMS` tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dictado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murmator Edit MUL v3 | no disponible | Ventana de 64 palabras | WER 10,34 % en VoiceArena (en); 35/48 exactas en locuciones nuevas | Apache 2.0 (pesos), MIT (codigo) | Hugging Face, runtime propio |
| Murmator Edit EN v5 | no disponible | no disponible | WER 9,80 % en VoiceArena (en); 39/48 exactas; 86/100 en prompts tecnicos | no disponible | Hugging Face (beshkenadze/Murmator-Edit-EN-v5) |
| Murmator Edit MUL v2 | no disponible | no disponible | WER 10,29 % en VoiceArena (en); 31/48 exactas | no disponible | Version previa del mismo autor |

El autor recomienda EN v5 para ingles por su menor tasa de errores en dictado real. No se proporcionan comparativas con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Etiquetado como "research preview": el autor recomienda revisar las ediciones antes de aceptarlas.
- Puede dejar frases incompletas cuando el hablante cambia de opinion, especialmente en ingles.
- El filtro experimental `context` puede omitir terminos validos o alterar palabras comunes.
- Se desaconseja el envio automatico de mensajes o comandos editados.
- No hay deteccion automatica de idioma ni cambio de idioma dentro de una locucion; el idioma debe indicarse explicitamente.
- Las llamadas concurrentes requieren instancias separadas o un lock por el cambio de perfil activo.
- Los pesos requieren el runtime personalizado; cargar la clase BERT original no ejecuta el editor.
- Las evaluaciones se basan en conjuntos pequenos y cercanos al desarrollo; no se ha establecido preparacion para produccion.
- No se ha establecido un beneficio independiente del destilado.
- Licencia: Apache 2.0 para pesos y tokenizer, MIT para codigo; consultar NOTICE para atribucion.
- El paquete no incluye transcripciones privadas de evaluacion, grabaciones ni pesos del profesor.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/beshkenadze/Murmator-Edit-MUL-v3
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased/tree/3f076fdb1ab68d5b2880cb87a0886f315b8146f8
- Murmator Edit EN v5: https://huggingface.co/beshkenadze/Murmator-Edit-EN-v5
- Revision de EN v5 citada: https://huggingface.co/beshkenadze/Murmator-Edit-EN-v5/tree/621530ab673833fa9cf273e09815fdf4d03bba82
- Dataset VoiceArena Dictation: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
