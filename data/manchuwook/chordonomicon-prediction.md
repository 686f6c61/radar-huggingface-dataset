# manchuwook/chordonomicon-prediction

## Resumen

Chordonomicon — Next Chord Prediction es un modelo recurrente basado en LSTM entrenado para predecir el siguiente acorde en una progresion de acordes simbolica. Lo publica el usuario manchuwook en Hugging Face y se apoya en el dataset Chordonomicon (ailsntua/Chordonomicon), que contiene 666.000 progresiones de acordes extraidas de canciones. El modelo resuelve una tarea acotada de generacion simbolica: dada una secuencia de acordes, devuelve una distribucion de probabilidad sobre el siguiente acorde.

Se distribuye bajo licencia MIT como un unico fichero `chordonomicon.safetensors` con la configuracion del modelo embebida en los metadatos (clave `checkpoint`), acompanado de `vocabs.pkl` (tablas de correspondencia acorde-id) y `Helpers.py` (definicion del modelo y cargadores). Es relevante para desarrolladores que trabajan en musica simbolica, sistemas de recomendacion armonica o generacion asistida de progresiones, porque ofrece un checkpoint ligero, sin dependencias de frameworks pesados y con un formato seguro (safetensors, sin pickle en los pesos). No hay informacion publicada sobre numero de parametros, contexto o rendimiento en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM recurrente (definida en `Helpers.py`, funcion `build_model`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a los ultimos 50 acordes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo simbolico musical, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`chordonomicon.safetensors`) con configuracion JSON en metadatos |

## Arquitectura y entrenamiento

El modelo es una red recurrente LSTM que opera sobre secuencias de identificadores de acordes. Segun la model card, admite distintos modos de representacion (`chord`, `triad` y un modo de cuatro partes) que mapean cada acorde a identificadores de partes mediante tablas en `vocabs.pkl` (`chord_id_to_part_ids_3` y `chord_id_to_part_ids_4`). La salida es un vector de logits sobre el vocabulario de acordes, del que se obtiene la distribucion del siguiente acorde con softmax y top-k.

El entrenamiento se realizo sobre el dataset Chordonomicon, con 666.000 progresiones de acordes. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El codigo completo de entrenamiento, evaluacion y benchmarks esta en el repositorio de GitHub `manchuwook/chordonomicon`, rama `Chord_Prediction`. La notacion de acordes sigue la del dataset: sostenidos con `s` (`Cs`, `Fs`), menores con `min` (`Amin`, `Emin7`) y acordes con bajo invertido con barra (`C/E`).

## Capacidades

- Prediccion del siguiente acorde dada una secuencia de acordes simbolicos, con salida top-k y probabilidades.
- Soporte de tres modos de representacion de acordes: `chord`, `triad` y cuatro partes, seleccionables mediante la configuracion del checkpoint.
- Manejo de notacion especifica del dataset: sostenidos, acordes menores, septimas y acordes con bajo invertido.
- Carga autocontenida: la configuracion del modelo viaja en los metadatos del fichero safetensors.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Autocompletado armonico en herramientas de composicion: dado un fragmento de progresion, el modelo sugiere los siguientes acordes con sus probabilidades, util para DAWs o editores de partituras que asisten al compositor.
- Generacion de variaciones de progresiones: partiendo de una secuencia inicial, se muestrea iterativamente el siguiente acorde para producir alternativas armonicas de una seccion.
- Sistemas de recomendacion musical: usar la distribucion de probabilidad del siguiente acorde como senal para ordenar o filtrar candidatos en un motor de recomendacion basado en armonia.
- Analisis y etiquetado de corpus: detectar progresiones atipicas comparando la probabilidad asignada por el modelo a cada transicion real frente a la esperada.
- Educacion musical: mostrar al estudiante las transiciones de acordes mas probables tras una secuencia dada, con soporte cuantitativo (probabilidades top-k).
- Prototipado rapido en investigacion de musica simbolica: el checkpoint es ligero y se carga con PyTorch y safetensors, lo que facilita integrarlo como linea base en experimentos de prediccion armonica.
- Generacion de datasets sinteticos de progresiones: muestrear secuencias de acordes coherentes para aumentar corpus de entrenamiento de otros modelos musicales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 0,0 GB y el modelo es un LSTM, por lo que cabe con holgura en cualquier GPU consumer, aunque no se publica el numero de parametros.
- GPU recomendadas: no disponible; por la naturaleza del modelo (LSTM simbolico), no requiere GPU dedicada y puede ejecutarse en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no hay cifras publicadas.
- Opciones de despliegue: carga directa con PyTorch y safetensors segun el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un LSTM simbolico).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de prediccion de acordes simbolicos ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda la distribucion del dataset Chordonomicon, sin analisis de sesgo publicado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede predecir transiciones armonicas improbables o no validas musicalmente fuera de la distribucion del dataset.
- Limitaciones de contexto o idioma: no se documenta la longitud maxima de contexto; el ejemplo de uso trunca la secuencia a los ultimos 50 acordes. La notacion de acordes esta restringida al formato del dataset (`s` para sostenidos, `min` para menores, barra para inversiones).
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion y sin garantia.
- Caveat de produccion: `vocabs.pkl` es un pickle de Python y solo debe cargarse la copia del repositorio oficial; el resto de pesos usa safetensors, que no ejecuta codigo al cargar.
- El repositorio tiene 0 descargas y 0 likes, y el tamano del repo es de 0,0 GB, lo que sugiere un proyecto reciente o poco validado por la comunidad.
- No se documentan procesos de evaluacion independiente ni resultados de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/manchuwook/chordonomicon-prediction
- Dataset Chordonomicon: https://huggingface.co/datasets/ailsntua/Chordonomicon
- Repositorio de codigo (rama `Chord_Prediction`): https://github.com/manchuwook/chordonomicon
- Paper Chordonomicon (arXiv:2410.22046): https://arxiv.org/abs/2410.22046
