# DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2

## Resumen

EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2 es un detector binario de voz sintetica (speech deepfake detection) desarrollado por DeepFense. Combina un encoder auto-supervisado XLS-R-300M de fairseq como frontend con un backend AASIST, y se ha fine-tuneado sobre el conjunto de datos EmoFake para clasificar audio de 16 kHz como bonafide (real) o spoof (falso). La particularidad de esta variante es que el frontend SSL se entrena de forma completa (unfrozen), a diferencia del modelo congelado de referencia, partiendo del mismo inicializador preentrenado XLS-R-300M.

El modelo se publica como una ejecucion independiente de la semilla 2 dentro de un estudio de tres semillas (2, 42 y 240), no como un ensemble. El repositorio ocupa 3,8 GB e incluye el checkpoint `best_model.pth`, las configuraciones de entrenamiento, el historial de validacion y los manifiestos de procedencia e integridad. Es relevante ahora porque los detectores de deepfakes de voz se han convertido en una pieza critica para sistemas de verificacion biomedica y antifraude, y este modelo ofrece resultados medibles en varios conjuntos de test held-out (EmoFake, InTheWild y ASV19).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend XLS-R-300M (wav2vec2, fairseq) + backend AASIST |
| Parametros totales | no disponible (XLS-R-300M ronda los 300M en el frontend; el total exacto no se indica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 64.600 muestras a 16 kHz, aprox. 4 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en el repo; los datos de entrenamiento EmoFake son CC BY-NC-ND 4.0; el codigo DeepFense es Apache-2.0 |
| Formato de pesos | PyTorch (`.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un frontend XLS-R-300M (wav2vec2 de fairseq, preentrenado de forma auto-supervisada) que extrae representaciones del audio de 16 kHz, y un backend AASIST que realiza la clasificacion binaria. En esta variante el frontend esta completamente descongelado (`model.frontend.args.freeze: false`), por lo que tanto frontend como backend se entrenan de extremo a extremo. El inicializador es el checkpoint preentrenado `xlsr2_300m.pt`, no el detector congelado.

El entrenamiento usa las particiones oficiales de train y validacion de EmoFake, seleccionando el checkpoint por mejor EER de validacion. Se procesan las primeras 64.600 muestras de cada audio (los clips mas cortos se rellenan por repeticion, sin recorte aleatorio), sin aumentacion de datos, con batch size 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, maximo de 10 epocas y paciencia de early stopping de 3. La perdida es cross-entropy con pesos [1,0, 1,0] y etiquetas 0=spoof, 1=bonafide. El entorno es PyTorch 2.4.1+cu121 sobre CUDA 12.1.

## Capacidades

- Clasificacion binaria de audio como bonafide o spoof (deteccion de deepfake de voz).
- Puntuacion continua mediante logits: `logit_bonafide - logit_spoof` (logit difference) y `logit_bonafide` (project score).
- Entrada de audio a 16 kHz con ventana fija de 64.600 muestras (evaluaciones de 4 segundos, no de uttancia completa).
- No soporta tool calling ni function calling.
- No es un modelo generativo ni de agentes; no tiene modo thinking.
- No dispone de capacidades multilingues declaradas ni de vision o audio generativo.

## Casos de uso

- Verificacion antifraude en llamadas: el modelo puede puntuar segmentos de 4 segundos de una llamada para detectar voz sintetica antes de autorizar operaciones sensibles, aprovechando su EER de 0,3125% en el dominio EmoFake.
- Auditoria de contenido en plataformas: integrado en un pipeline de moderacion que procesa audio subido por usuarios y marca clips sospechosos para revision humana.
- Deteccion de spoofing en sistemas de autenticacion por voz: como capa adicional frente a ataques de presentacion y replay en sistemas ASV, aunque el EER de 61,6% en ASV19 limita su uso directo en ese dominio.
- Investigacion en deteccion de deepfakes: base reproducible (checkpoint, configs, manifiestos SHA-256, historial de validacion) para estudios comparativos de frontends congelados frente a descongelados.
- Generacion de datos etiquetados en pipelines de evaluacion: uso del score de logit difference para construir curvas DET y umbrales operativos en conjuntos propios.
- Filtrado previo en datasets de voz: descartar muestras sinteticas antes de entrenar modelos de reconocimiento de habla o de hablante.

## Benchmarks y rendimiento

Resultados held-out de la semilla 2 (EER, menor es mejor):

| Conjunto de test | Enunciados | EER logit difference (%) | EER project score (%) |
|---|---:|---:|---:|
| EmoFake | 35.000 | 0,3125 | 0,3125 |
| InTheWild | 31.779 | 14,4971 | 14,4971 |
| ASV19 | 71.237 | 61,6011 | 61,5774 |

Mejor EER de validacion (project score): 0,0000% en la epoca 1, paso 3413. Las evaluaciones emplean ventanas fijas de 64.600 muestras, no uttancia completa. El `study_summary.json` recoge medias y desviaciones tipicas muestrales entre semillas, sin agrupar resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el frontend XLS-R-300M mas AASIST sugiere del orden de 2-4 GB en fp32 para batch pequeno, pero no se publica cifra.
- GPU recomendadas: no disponibles; el entrenamiento uso CUDA 12.1 y un entorno Slurm con `hg-ssl-sdd.sqsh`.
- Cabe en GPU consumer: previsiblemente si (el modelo ronda los cientos de millones de parametros), pero no se confirma en la informacion.
- Opciones de despliegue: el checkpoint requiere el framework DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) y dependencias de fairseq; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER EmoFake | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2 | no disponible (frontend 300M) | 64.600 muestras | 0,3125% | no disponible (datos CC BY-NC-ND 4.0) | Hugging Face |
| EmoFake_Wav2Vec2_AASIST_NoAug_Seed2 (version congelada) | no disponible | 64.600 muestras | no disponible | no disponible | Hugging Face |
| Otros detectores AASIST/wav2vec2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa identificada en la informacion es la variante congelada del mismo estudio; no se dispone de datos de benchmarks de terceros para comparar.

## Limitaciones y advertencias

- El EER en ASV19 es del 61,6%, lo que indica un rendimiento muy pobre fuera del dominio de entrenamiento; no debe usarse como detector generico sin validacion previa.
- El EER en InTheWild (14,5%) muestra degradacion significativa respecto a EmoFake (0,31%).
- Las evaluaciones son sobre ventanas fijas de 64.600 muestras, no sobre uttancia completa; el rendimiento en audios largos no esta caracterizado.
- La licencia de los pesos no se declara explicitamente; los datos de entrenamiento EmoFake son CC BY-NC-ND 4.0 (no comercial, sin derivados), lo que restringe el uso comercial.
- El modelo es una ejecucion de una sola semilla (seed 2); no es un ensemble y no se deben agrupar resultados entre semillas.
- El uso de `test.py` no se reejecuto tras la subida; las evaluaciones reportadas se hicieron con `evaluation_reference.py` y requieren la estructura de directorios original del estudio.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; al ser un clasificador binario, el riesgo se manifiesta como falsos positivos/negativos en dominios no vistos.
- No se declaran idiomas soportados; el comportamiento multilingue no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2
- Variante congelada: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Seed2
- Dataset EmoFake: https://huggingface.co/datasets/DeepFense/EmoFake
- Codigo DeepFense: https://github.com/Yaselley/deepfense-framework (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`)
