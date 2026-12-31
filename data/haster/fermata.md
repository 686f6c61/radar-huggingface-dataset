# haster/Fermata

## Resumen
Fermata es un modelo de generacion de musica simbolica desarrollado por el usuario haster y publicado en Hugging Face. Genera MIDI multipista desde cero o a partir de una grabacion de audio (`.mp3`, `.wav`, `.flac`), con control opcional de tempo, tonalidad, compas e instrumentacion. No es un modelo de lenguaje natural: utiliza un vocabulario propio de tokens musicales Bar-Major REMI con resolucion de 24 TPQN.

Con 736 millones de parametros en `bfloat16` (1,47 GB), combina un decodificador hibrido 3:1 de Gated DeltaNet y atencion completa de 16.384 tokens con un codificador de audio log-mel a 25 Hz y capas de cross-attention con puertas escalares inicializadas a cero. Su relevancia actual reside en que un modelo de este tamano puede ejecutarse en una GPU T4 de Colab, incluye un notebook de inicio rapido y presenta compatibilidad verificada con vLLM 0.11 parcheado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 20 capas (`GGGA` x 5, 15 de atencion lineal Gated DeltaNet + 5 de atencion completa), con cross-attention despues de las capas 3, 7, 11, 15 y 19; codificador de audio de 12 capas bidireccional |
| Parametros totales | 736,0 M (588,2 M backbone del decodificador, 25,2 M LM head, 87,2 M codificador de audio, 35,4 M cross-attention con puertas) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (prompt + generado) |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | No disponible (el modelo opera con tokens musicales, no con texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, `bfloat16`, 1,47 GB / 1,37 GiB) |

## Arquitectura y entrenamiento
El decodificador usa una disposicion `GGGA` repetida cinco veces: tres capas de atencion lineal Gated DeltaNet (4 cabezas de clave, 12 de valor, `head_dim=128`, `conv_kernel_dim=4`) seguidas de una capa de atencion completa con GQA (12 cabezas de consulta, 4 de clave-valor, `head_dim=128`, `attn_output_gate=true`). El tamano oculto es 1.536 y el FFN intermedio es 4.224 con SwiGLU. El codificador de audio procesa espectrogramas log-mel de 128 bins a 25 Hz, con rejilla de fase de compas y pulso de 4 dimensiones, y se acopla al decodificador mediante capas de cross-attention con puertas escalares inicializadas a cero.

El entrenamiento consta de 22.440 pasos sobre 11,53 mil millones de tokens, con secuencias de 16.384 tokens empaquetadas con fronteras por documento para GDN y FA2. Se uso Muon + AdamW con planificador WSD (20 % de decaimiento en raiz cuadrada). La perdida de validacion final fue 0,5987 (pitch 0,9665, drum 0,2217, time 0,1799, other 0,9210). El vocabulario de 16.384 tokens emplea Bar-Major REMI con BPE consciente de fronteras, que fusiona subsecuencias frecuentes de notas y acordes manteniendo `<BAR>` y `<PLAN_END>` como limites.

## Capacidades
- Generacion de MIDI multipista desde cero con control de genero, ensemble, tempo, tonalidad y compas.
- Arreglo y transcripcion de audio (`mp3`, `wav`, `flac`) a MIDI multipista mediante el codificador de audio integrado.
- Planificacion de pistas (`<PLAN> ... <PLAN_END>`) y esbozo estructural (`<SKETCH>`, funciones, secciones, acordes) antes de la generacion nota a nota.
- Control de reproduccion a 24 TPQN con desplazamientos `<MICRO>`, `<PEDAL>` y `<BEND>`.
- Etiquetas opcionales de subgenero y forma (`<SUBGENRE_*>`, ``).
- No es un modelo de texto natural: no se le puede pedir la tarea con prompts en lenguaje natural, sino con la gramatica de tokens Bar-Major REMI.
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o audio generativo mas alla de la transcripcion de audio a MIDI.

## Casos de uso
- Generacion automatica de acompañamiento multipista para compositores: el modelo crea pistas sincronizadas (bajo, bateria, teclados) a partir de un plan de pistas y una especificacion de genero y tempo.
- Transcripcion de audio a MIDI editable: permite convertir grabaciones `.wav`, `.mp3` o `.flac` en partituras multipista que luego se editan en DAW.
- Produccion de bibliotecas de MIDI bajo licencia Apache 2.0: util para herramientas musicales comerciales que necesitan material simbolico sin restricciones copyleft.
- Prototipado musical rapido en entornos con recursos modestos: con 1,47 GB en `bfloat16` se ejecuta en una T4 de Google Colab, como demuestra el notebook incluido.
- Educacion musical y analisis de arreglos: generar versiones con ajustes de tonalidad, compas o instrumentacion para estudiar arreglos.
- Investigacion en modelos hibricos de atencion lineal: sirve como referencia reproducible de Gated DeltaNet + atencion completa en un dominio simbolico no textual.
- Integracion en herramientas de acompanamiento automatico: la salida MIDI estandar puede renderizarse con sintetizadores como FluidSynth (los ejemplos del autor usan GeneralUser GS).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion final (0,5987), la concordancia top-1 del 99,22 % entre PyTorch y vLLM 0.11 parcheado y una perdida de pitch de 0,9665 que conviene interpretar con cautela.

## Requisitos de hardware
- Pesos en `bfloat16`: 1,47 GB (1,37 GiB); con estados de cache y overhead, aproximadamente 2-3 GB de VRAM segun cuantizacion.
- GPU de referencia: una T4 de Google Colab es suficiente para ejecutar el notebook de inicio rapido; en GPU de escritorio, cualquier RTX con 8 GB o mas es suficiente en `bfloat16` o inferior.
- Despliegue: compatible con `transformers` (`trust_remote_code=True`) y con vLLM 0.11 parcheado (concordancia top-1 del 99,22 %); las cuantizaciones GGUF y llama.cpp no estan documentadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fermata (haster) | 736 M | 16.384 tokens | Apache 2.0 | Hugging Face, vLLM 0.11 parcheado |
| Alternativas de generacion MIDI simbolica | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables dentro de la misma categoria (generacion MIDI multipista de tamano 700-800 M) para hacer una comparativa cuantitativa.

## Limitaciones y advertencias
- El modelo no entiende prompts de texto natural: requiere la gramatica de tokens Bar-Major REMI (`vocab.json`, `bpe.json`, `id_events.json`), por lo que el uso incorrecto del formato degrada o invalida la generacion.
- La etiqueta `pipeline_tag: text-generation` puede inducir a error a quienes lo integren como un LLM convencional.
- Los ejemplos de audio publicados se generaron con adaptadores LoRA de genero internos que no se incluyen en esta version base, de modo que el rendimiento con generos concretos puede ser inferior al de las muestras.
- La perdida de validacion de pitch (0,9665) es mas alta que la de tiempo (0,1799) y bateria (0,2217), lo que sugiere mas errores en la generacion de notas.
- Requiere `trust_remote_code=True` (codigo personalizado `FermataForCausalLM`), lo que implica revisar el codigo del repo por razones de seguridad.
- La compatibilidad con vLLM exige un parche sobre la version 0.11; no esta declarada la estabilidad en otras versiones.
- No hay informacion sobre sesgos estilisticos del dataset musical de entrenamiento ni sobre la distribucion de idiomas o generos entrenados.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivados de audio de terceros podrian estar sujetos a los derechos de las grabaciones de origen.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/haster/Fermata
- Pesos: https://huggingface.co/haster/Fermata/blob/main/model.safetensors
- Notebook de Colab: https://huggingface.co/haster/Fermata/blob/main/fermata_colab.ipynb
- Licencia: https://huggingface.co/haster/Fermata/blob/main/LICENSE
- Muestras de audio y MIDI: `samples/bossa_nova.mp3`, `samples/rnb_funk_soul.mp3`, `samples/classic_pop_rock.mp3` dentro del repositorio
- Vocabulario y BPE: `vocab.json`, `bpe.json`, `id_events.json` en el repositorio
- Resultado de busqueda web relacionado: https://www.decathlon.fr/brands/haster (no relacionado con el modelo, marca deportiva homonima; anotado solo por transparencia)
