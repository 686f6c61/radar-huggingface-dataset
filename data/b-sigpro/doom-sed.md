# b-sigpro/doom-sed

## Resumen

DOOM-SED (Downstream-Oriented Open-Vocabulary Model for Sound Event Detection) es un modelo de deteccion de eventos sonoros con vocabulario abierto, desarrollado por Shun Sakurai, Yudai Kandori, Yoshiaki Bando, Keisuke Imoto y Masaki Onishi, y publicado bajo el identificador `b-sigpro/doom-sed` en Hugging Face. Se presenta en el marco del workshop DCASE 2026 y esta disenado para detectar eventos acusticos definidos por el usuario en tiempo de inferencia mediante una lista de etiquetas en lenguaje natural, sin necesidad de reentrenamiento.

El modelo parte de LAION-CLAP (`laion/clap-htsat-fused`), un encoder audio-texto de arquitectura HTSAT, y se ajusta finamente para la tarea de sound event detection (SED). Segun la model card, la inferencia requiere ademas el checkpoint preentrenado de BEATs (`BEATs_iter3_plus_AS2M.pt`), que no se incluye en el repositorio y debe descargarse por separado. El repositorio ocupa 1,3 GB y se distribuye con licencia Apache 2.0.

Su relevancia radica en el enfoque de vocabulario abierto: en lugar de un clasificador cerrado con clases fijas, el modelo acepta un fichero JSON con etiquetas arbitrarias y devuelve puntuaciones de prediccion para cada una. Esto lo hace util para prototipado rapido de sistemas de monitorizacion acustica, analisis de entornos y busqueda semantica de audio, aunque su adopcion practica esta limitada por la dependencia del toolkit M3L y del checkpoint externo de BEATs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder audio-texto HTSAT (LAION-CLAP) ajustado para deteccion de eventos sonoros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada convertido a mono a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 1,3 GB; requiere checkpoint externo BEATs en .pt) |

## Arquitectura y entrenamiento

El modelo se construye sobre LAION-CLAP en su variante `clap-htsat-fused`, que combina un backbone HTSAT (Hierarchical Token-Semantic Audio Transformer) con un encoder de texto para alineamiento audio-texto. Sobre esta base, DOOM-SED realiza un ajuste fino orientado a la deteccion de eventos sonoros, lo que permite explotar el espacio de embeddings compartido entre audio y texto para clasificar eventos descritos mediante etiquetas en lenguaje natural.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables habitualmente en tareas de clasificacion acustica). La innovacion principal es el caracter de vocabulario abierto: el modelo no esta restringido a un conjunto cerrado de clases, sino que recibe las etiquetas de destino en tiempo de inferencia. El pipeline de inferencia depende del toolkit M3L (`m3l-toolkit`) y del checkpoint preentrenado de BEATs, que actua como componente auxiliar del sistema. El audio de entrada se convierte a mono a 16 kHz y la salida es un fichero pickle con las puntuaciones (`y_pred`) y los nombres de etiqueta (`label_names`).

## Capacidades

- Deteccion de eventos sonoros con vocabulario abierto: acepta una lista arbitraria de etiquetas en ingles definida por el usuario en un fichero `label_names.json`.
- Clasificacion audio-texto: aprovecha el alineamiento multimodal heredado de LAION-CLAP para puntuar la presencia de cada etiqueta en el audio.
- Procesamiento de audio mono a 16 kHz como formato de entrada estandar.
- Salida estructurada en pickle con puntuaciones de prediccion por etiqueta.
- Capacidad multilingue limitada: las etiquetas deben formularse en ingles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni comportamiento agentico.

## Casos de uso

- Monitorizacion acustica urbana: definir etiquetas como "Siren", "Car horn" o "Dog barking" y ejecutar el modelo sobre flujos de audio para detectar eventos de interes sin reentrenar.
- Prototipado rapido de sistemas SED: al aceptar etiquetas arbitrarias en JSON, permite validar hipotesis de clases antes de invertir en un dataset etiquetado y un entrenamiento supervisado.
- Analisis de entornos industriales: detectar eventos como "Machine hum", "Alarm" o "Metal impact" para tareas de mantenimiento predictivo y seguridad laboral.
- Indexacion y busqueda semantica de archivos de audio: puntuar grabaciones frente a un vocabulario de eventos para construir indices consultables por texto.
- Investigacion en DCASE: el modelo esta asociado a una publicacion del workshop DCASE 2026, por lo que sirve como baseline reproducible para experimentos de deteccion con vocabulario abierto.
- Vigilancia de espacios naturales: etiquetas como "Bird song", "Wind" o "Rain" permiten caracterizar paisajes sonoros y monitorizar biodiversidad.
- Anotacion asistida de datasets: usar las puntuaciones del modelo para preetiquetar audio y reducir el esfuerzo manual de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,3 GB y requiere ademas el checkpoint externo de BEATs, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. Al tratarse de un modelo basado en CLAP/HTSAT, es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: el unico metodo documentado es el pipeline de M3L (`python -m m3l.audiotext.ov_sed.pipelines.detect`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisito adicional: variable de entorno `BEATS_CKPT_PATH` apuntando al directorio que contiene `BEATs_iter3_plus_AS2M.pt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DOOM-SED | no disponible | no disponible | SED con vocabulario abierto | Apache 2.0 | Hugging Face (requiere M3L y BEATs) |
| LAION-CLAP (`clap-htsat-fused`) | no disponible | no disponible | Embeddings audio-texto | Apache 2.0 | Hugging Face |
| BEATs (`BEATs_iter3_plus_AS2M`) | no disponible | no disponible | Clasificacion acustica autocontrolada | MIT | GitHub (microsoft/unilm) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma restringido: las etiquetas deben formularse en ingles; no se documenta soporte para castellano u otros idiomas.
- Dependencia externa critica: la inferencia exige descargar el checkpoint `BEATs_iter3_plus_AS2M.pt` desde el repositorio oficial de BEATs y configurar `BEATS_CKPT_PATH`; sin el, el modelo no funciona.
- Dependencia del toolkit M3L: el uso esta ligado a la libreria `m3l-toolkit`, lo que limita la portabilidad a otros ecosistemas.
- Popularidad muy baja: cero descargas y un solo like en el momento de la consulta, lo que implica escasa validacion por parte de la comunidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinacion en las puntuaciones: al ser un modelo de vocabulario abierto, puede asignar puntuaciones espurias a etiquetas no presentes en el audio.
- Formato de salida en pickle: requiere precaucion al deserializar ficheros de origenes no confiables.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo queda sujeto tambien a las licencias de sus bases (LAION-CLAP, Apache 2.0; BEATs, MIT).
- Sin informacion sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez ante ruido o dominios acusticos distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b-sigpro/doom-sed
- Modelo base LAION-CLAP: https://huggingface.co/laion/clap-htsat-fused
- Toolkit M3L: https://github.com/b-sigpro/m3l
- Repositorio BEATs (checkpoint requerido): https://github.com/microsoft/unilm/tree/master/beats
- Licencia BEATs: https://github.com/microsoft/unilm/blob/master/beats
- Workshop DCASE: https://dcase.community/
