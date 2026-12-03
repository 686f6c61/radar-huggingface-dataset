# mahmud71/muaalem-streaming

## Resumen

Muaalem streaming es una adaptacion en modo streaming del modelo Quran Muaalem mini, un sistema de reconocimiento automatico de fonemas de recitacion coranica basado en Wav2Vec2-BERT con 116 millones de parametros y una cabeza CTC sobre 43 letras foneticas coranicas. Lo desarrolla el usuario mahmud71 y parte del modelo base sysofwan/hifzguide-muaalem-mini, cuyo linaje se remonta a obadx/muaalem-model-v3_2 y a facebook/w2v-bert-2.0. Resuelve un problema concreto del modelo original: este recodificaba los ultimos 10 segundos de audio en cada paso, lo que impedia el uso en tiempo real.

La version streaming procesa el audio en bloques de 0,64 segundos (32 tramas a 50 fps) y mantiene un estado pequeno entre bloques, de modo que el audio en vivo nunca se recodifica. El modelo se distribuye como un unico archivo ONNX INT8 de 121 MB que se ejecuta en la CPU de un telefono, con unos 25 ms por bloque en un portatil con 2 hilos. Esta pensado para aplicaciones de seguimiento de recitacion, correccion en vivo y herramientas educativas del Coran.

La relevancia actual reside en que demuestra que un modelo de reconocimiento fonetico de dominio especifico puede convertirse en streaming con perdida limitada de fidelidad (95,4% de coincidencia con el profesor de contexto completo en recitacion limpia), manteniendo el despliegue en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT con 24 capas conformer y cabeza CTC |
| Parametros totales | 116 M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tramas por bloque (0,64 s) mas 384 tramas de historial (7,68 s) |
| Tipos de cuantizacion | INT8 (ONNX); exportacion float32 de referencia |
| Idiomas soportados | arabe (recitacion coranica) |
| Licencia | AGPL-3.0 (pesos y codigo); datos de entrenamiento CC BY-NC 4.0 |
| Formato de pesos | ONNX (INT8), codigo PyTorch de referencia |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Muaalem mini: un codificador Wav2Vec2-BERT con 24 capas conformer y una cabeza CTC que emite 43 letras foneticas coranicas (el indice 0 es el blank de CTC). La modificacion clave es la atencion: tanto en las 24 capas conformer como en el adaptador, solo ve el bloque actual (32 tramas a 50 fps, es decir, 0,64 s) y las 384 tramas previas (7,68 s). Las convoluciones ya eran causales en el modelo original. La normalizacion de caracteristicas usa una media y varianza moviles sobre los ultimos 10 s, mezcladas con estadisticas globales del entrenamiento (norm_stats.json) valoradas en 1 s, de modo que no necesita el clip completo.

El estado por paso incluye la entrada de atencion y la entrada de convolucion cacheadas de cada capa, la cache del adaptador y un contador de tramas, en total unos 20 MB en float32. El entrenamiento es una destilacion del modelo de contexto completo: se usan las letras CTC codiciosas del profesor como etiquetas y se aplica perdida CTC sobre aproximadamente 175 horas del dataset Tadabur, con tamanos de bloque aleatorios. Una segunda pasada anadio aumentacion de tipo "reel" al 80% de los fragmentos: eco de mezquita, ruido de multitud, siseo y zumbido, compresion de aplicaciones sociales y cambios de sonoridad.

## Capacidades

- Reconocimiento de fonemas de recitacion coranica en arabe, con salida de 43 letras foneticas.
- Decodificacion en streaming por bloques de 0,64 s con estado persistente entre bloques.
- Normalizacion en linea que evita depender del clip completo.
- Ejecucion en CPU de telefono mediante ONNX Runtime, con un unico archivo INT8.
- Inferencia por lotes de bloques mediante la API `step` del modelo PyTorch de referencia.
- Capacidad de mantener un decodificador CTC codicioso que arrastra el ultimo id emitido entre bloques para no duplicar letras en los limites.
- No soporta tool calling, agentes, vision ni audio mas alla del reconocimiento fonetico.
- No es un modelo multilingue: solo arabe coranico.

## Casos de uso

- Seguimiento de recitacion en vivo: la aplicacion captura audio del microfono, lo trocea en bloques de 0,64 s y alimenta el estado del modelo para mostrar las letras foneticas reconocidas en tiempo real; el coste de 25 ms por bloque en CPU de portatil permite margen sobrado.
- Correccion de tajwid en aplicaciones moviles: el modelo se ejecuta en la CPU del telefono con el archivo ONNX INT8 de 121 MB, sin necesidad de GPU ni de conexion, lo que habilita la retroalimentacion offline.
- Herramientas educativas de memorizacion del Coran: la salida fonetica por bloques permite comparar la recitacion del estudiante con una referencia y senalar discrepancias letra a letra.
- Transcripcion fonetica de archivos de recitacion: el script `infer.py` decodifica un WAV de 16 kHz mono bloque a bloque, util para generar corpus foneticos anotados.
- Investigacion en reconocimiento de habla arabe: el codigo incluye `features.py`, `streaming_model.py` y scripts de evaluacion que permiten reproducir y extender el pipeline con otras etiquetas foneticas.
- Despliegue en dispositivos embebidos o navegador: al ser un unico ONNX INT8 con estado de tamano fijo, puede integrarse en entornos con restricciones de memoria y sin acelerador dedicado.
- Filtrado y monitorizacion de emisiones de recitacion: el modelo puede procesar flujos continuos y marcar segmentos con ruido o recitacion incorrecta en funcion de la confianza CTC.

## Benchmarks y rendimiento

La model card solo publica la coincidencia de letras foneticas con el modelo profesor de contexto completo, sobre recitadores no vistos en entrenamiento, con bloques de 0,64 s:

| Audio | Letras iguales al modelo de contexto completo |
|---|---|
| Recitacion limpia | 95,4% |
| Tipo reel (eco, multitud, siseo, compresion) | 92,8% |

La cuantizacion INT8 conserva el 99,3% de las letras del export float32. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre corpus publicos) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el despliegue principal; el modelo corre en CPU. En float32 el estado ocupa unos 20 MB y el modelo 116 M de parametros, por lo que una GPU con 1-2 GB seria suficiente si se desea acelerar.
- GPU recomendadas: no disponibles en la informacion; el diseno apunta a CPU. Cualquier GPU moderna (RTX 4090, A100, H100) ejecutaria el modelo holgadamente, pero no se han publicado cifras.
- Consumer GPU: cabe en cualquier GPU de consumo, aunque el objetivo declarado es la CPU de telefono.
- Opciones de despliegue: ONNX Runtime (principal, con el archivo INT8), PyTorch para el modelo de referencia (`streaming_model.py`), y los scripts `infer.py`, `eval_onnx.py` y `export_streaming.py` incluidos en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 25 ms por bloque de 0,64 s en un portatil con 2 hilos, lo que equivale a un factor de tiempo real de aproximadamente 25 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muaalem streaming (este) | 116 M | 0,64 s por bloque + 7,68 s de historial | Wav2Vec2-BERT + CTC, streaming | AGPL-3.0 | ONNX INT8 en HF |
| hifzguide-muaalem-mini (base) | 116 M | clip completo (~10 s recodificados) | Wav2Vec2-BERT + CTC, contexto completo | AGPL-3.0 (heredada) | HF |
| obadx/muaalem-model-v3_2 | no disponible | no disponible | Wav2Vec2-BERT + CTC | no disponible en la informacion | HF |
| facebook/w2v-bert-2.0 | no disponible | no disponible | Wav2Vec2-BERT multilingue | no disponible en la informacion | HF |

La comparacion con modelos genericos de ASR no es directa porque este modelo no transcribe texto, sino fonemas coranicos. No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce fonemas de recitacion coranica en arabe; no transcribe texto libre ni otros idiomas.
- La evaluacion se limita a la coincidencia con el modelo profesor, no a una referencia humana independiente; no se han publicado tasas de error fonetico absolutas.
- La licencia AGPL-3.0 obliga a ofrecer el codigo fuente correspondiente si se ejecuta una version modificada como servicio en red.
- Los datos de entrenamiento (Tadabur) estan bajo CC BY-NC 4.0, lo que restringe el uso comercial de los derivados; conviene revisar NOTICE.md antes de un despliegue comercial.
- El estado se inicializa a ceros; los primeros bloques pueden ser menos precisos hasta que se llena la ventana de normalizacion.
- La decodificacion CTC codiciosa puede duplicar letras en los limites de bloque si no se arrastra el ultimo id emitido.
- Riesgo de alucinacion fonetica en audio ruidoso o no coranico: el modelo siempre emite letras del vocabulario de 43 clases, aunque la entrada no sea recitacion.
- No hay datos publicados sobre sesgos de genero, dialecto o acento mas alla de la aumentacion descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmud71/muaalem-streaming
- Modelo base: https://huggingface.co/sysofwan/hifzguide-muaalem-mini
- Modelo de linaje: https://huggingface.co/obadx/muaalem-model-v3_2
- Modelo Wav2Vec2-BERT original: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset Tadabur: https://huggingface.co/datasets/FaisaI/tadabur
- Paper de muaalem-model-v3_2: https://arxiv.org/abs/2509.00094
- Paper de Tadabur: https://arxiv.org/abs/2604.18932
