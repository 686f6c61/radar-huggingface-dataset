# mmalicki/mc-polish-espeak-mfa

## Resumen

`mc-polish-espeak-mfa` es un recurso de fonemización para polaco publicado por el usuario `mmalicki` en Hugging Face. No es un modelo generativo en el sentido habitual: es un traductor/mapeador de símbolos producidos por eSpeak NG 1.50 (en modo `--ipa=1`) a etiquetas de fonemas del formato MFA (Montreal Forced Aligner), junto con tablas de reglas contextuales y excepciones aprendidas sobre el corpus MC Speech. Su pipeline declarado es `text-to-speech`, con etiquetas de fonemización y TTS.

El objetivo practico es alimentar un *learner* TTS en polaco de tan solo diez minutos de audio (`SzumPhonemes.zip`, `SzumFonemy.html`), de modo que las etiquetas de fonemas usadas para entrenar y sintetizar sean coherentes con las anotaciones MFA del corpus. El repositorio incluye además auditoría del corpus (199.694 ocurrencias de palabra, 36.995 tipos normalizados, 50 símbolos fuente y 50 fonemas destino), un fichero sidecar `mc-phones.parquet`, validación cruzada agrupada de cinco particiones y scripts de reproducción completos.

Es relevante ahora como ejemplo reproducible de ingeniería de datos para TTS de bajos recursos: demuestra que ajustar la fonemización (reglas contextuales y excepciones) reduce la tasa de error de fonemas desde el 4,531 % base hasta el 0,148 %, y que existe un compromiso medible entre calidad fonética y consumo de audio en el entrenamiento. El tamaño del repositorio es de 0,0 GB y no hay pesos de red neuronal publicados en el mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; mapeador determinista de fonemas eSpeak NG 1.50 (`--ipa=1`) a etiquetas MFA, con tablas de reglas contextuales y excepciones aprendidas |
| Parametros totales | No disponible (recurso basado en tablas, no en parametros de red) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica como ventana de atencion; el traductor opera palabra a palabra sobre palabras normalizadas y listas IPA separadas por palabra |
| Tipos de cuantizacion | No disponible (no hay pesos) |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | No disponible en la metadata; el material derivado se declara bajo CC BY 4.0 |
| Formato de pesos | No disponible; el paquete incluye scripts Python y JavaScript (`SzumPhonemes.zip`, `SzumFonemy.html`), ficheros JSON (`inventory.json`, `cv.json`, `summary.json`), sidecar `mc-phones.parquet` y `verify.log` |

## Arquitectura y entrenamiento

El sistema es un traductor de etiquetas de fonemas: toma la salida IPA de eSpeak NG 1.50 para polaco (con `--ipa=1`, invocando `stdin` terminado en nueva línea) y la convierte en la secuencia de etiquetas MFA esperada por el alineador. Trabaja sobre palabras normalizadas y sobre arrays de tokens IPA separados por palabra; si encuentra un token IPA no visto, la búsqueda en tiempo de ejecución lanza una excepción. Existe una versión JavaScript que reproduce el resultado de Python en las 24.018 filas de MC.

La validación se realizó con cinco particiones agrupadas, asignando cada oración normalizada a una sola partición mediante SHA-256, y reajustando reglas contextuales y excepciones para cada partición de entrenamiento. Sobre 971.016 fonemas de referencia, la tasa de error de fonemas (per-word Levenshtein sumado) fue del 4,531 % para la base, 0,374 % con reglas contextuales y 0,148 % con reglas más excepciones; en este último caso la precisión por palabra alcanzó el 99,395 %. Las tablas fijas de exportación usan solo la partición de alineador (23.094 grabaciones) y excluyen todos los streams TTS y los prompts de prueba. La auditoría del corpus original (24.018 grabaciones) cubre 199.694 ocurrencias de palabra, 36.995 tipos normalizados, los 50 símbolos fuente observados con mapeo, ninguna pronunciación vacía y los 50 fonemas destino presentes en las predicciones; hay 24.017 referencias MFA utilizables (una contiene `spn` en lugar de una secuencia de fonemas y se excluye de las métricas). Además se publica `mc-phones.parquet`, un sidecar unido por `id` con IPA corregida por oración, IPA por palabra, `translated_ids` (incluidos BOS/WB/EOS), flags y recuentos de edición intra-palabra.

El entrenamiento se evalúa con un alineador destilado (`mmalicki/mc-tiny-mfa-aligner`), tokenizador, voz de estudiante y texto de referencia comunes, cambiando únicamente la fuente de fonemas (MFA, IPA por sustitución, reglas contextuales y reglas más excepciones) y partiendo desde cero con tres semillas, diez minutos de audio por ejecución, 500 actualizaciones y 15 muestras con reemplazo. No se usa transcripción ASR para el entrenamiento; TinyASR puntúa 80 prompts reservados por semilla como proxy de inteligibilidad. Las diferencias observadas: CER 20,76 %/WER 34,92 % con etiquetas MFA; 24,94 %/40,16 % con IPA por sustitución; 22,50 %/37,67 % con reglas contextuales; 20,24 %/35,45 % con reglas más excepciones (y 22, 26, 31 y 25 salidas vacías sobre 240).

## Capacidades

- Fonemización de texto polaco normalizado a etiquetas MFA a partir de IPA de eSpeak NG 1.50.
- Traducción a nivel de palabra y de secuencia de oración, con marcadores BOS/WB/EOS incluidos en `translated_ids`.
- Uso de reglas contextuales y excepciones aprendidas para reducir errores de fonemas (hasta el 0,148 % de PER).
- Producción de IPA corregida por oración y por palabra, con flags y recuentos de edición intra-palabra.
- Reproducción bit a bit mediante scripts Python y JavaScript (`verify.log` documenta la comparación).
- Vista HTML offline (`SzumFonemy.html`) para comparar voz sintética sin conexión.
- Auditoría integrada de cobertura de símbolos y pronunciaciones (`inventory.json`).
- No dispone de tool calling, generación de texto libre, visión, audio ni capacidades de razonamiento; el modelo no es un modelo de lenguaje generativo.

## Casos de uso

- Entrenamiento de un TTS en polaco con pocos datos: generar las etiquetas de fonemas necesarias para entrenar un *learner* de diez minutos a partir de texto e IPA de eSpeak NG, evitando discrepancias entre las etiquetas y las anotaciones MFA del corpus.
- Alineación forzada: preparar transcripciones de fonemas compatibles con MFA sobre grabaciones polacas normalizadas, con la garantía de que las 50 clases de fonemas observadas están cubiertas.
- Comparación de fuentes de fonemas: reproducir el experimento cambiando la fuente (MFA, IPA por sustitución, reglas, reglas más excepciones) y medir CER/WER con TinyASR sobre los 80 prompts reservados por semilla.
- Evaluación reproducible: ejecutar los scripts de `phinit.sh` a `phreport.py` en un entorno Linux con Python 3.11, PyTorch 2.8 y CUDA para regenerar `verify.log`, `summary.json` y las tablas derivadas.
- Integración en herramientas JS: la versión JavaScript reproduce el comportamiento de Python en transmisiones del lado cliente, útil para demos o editores de fonemas en navegador.
- Auditoría de datasets TTS: usar `inventory.json` y la validación cruzada agrupada por SHA-256 para detectar pronunciaciones vacías, símbolos sin mapeo o palabras repetidas entre particiones.
- Depuración de diccionarios de pronunciación: identificar las 316 filas en las que el IPA de oración completa y el IPA terminado en nueva línea diferían tras quitar marcas de acento y longitud, para corregir el sidecar `mc-phones.parquet`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de propósito general (MMLU, HumanEval, GSM8K); los resultados proporcionados son métricas internas de fonemización y de inteligibilidad del TTS de estudiante.

**Validación cruzada agrupada de fonemización (971.016 fonemas de referencia)**

| Configuracion | PER | Precision por palabra |
|---|---:|---:|
| Base | 4,531 % | No disponible |
| Reglas contextuales | 0,374 % | No disponible |
| Reglas contextuales y excepciones | 0,148 % | 99,395 % |

**Replay del TTS de diez minutos (TinyASR, 80 prompts reservados por semilla)**

| Fuente de fonemas | CER | WER | Vacios sobre 240 |
|---|---:|---:|---:|
| Q · cadenas de fonemas MFA | 20,76 % | 34,92 % | 22 |
| L · sustitucion IPA | 24,94 % | 40,16 % | 26 |
| N · reglas contextuales | 22,50 % | 37,67 % | 31 |
| K · reglas mas excepciones | 20,24 % | 35,45 % | 25 |

Todos los ejecuciones usan las mismas tres semillas, 500 actualizaciones, clip mas reciente mas 15 muestras con reemplazo y comienzan desde cero; `summary.json` contiene intervalos bootstrap emparejados por oración y puntuaciones por semilla.

## Requisitos de hardware

- No hay pesos de red neuronal en el repositorio (tamaño de 0,0 GB), por lo que no se requiere VRAM para el traductor de fonemas; se ejecuta en CPU.
- Para generar el IPA de entrada es necesario instalar eSpeak NG 1.50 con soporte polaco, invocado con `--ipa=1` y `stdin` terminado en nueva línea.
- La reproducción completa requiere Linux, Python 3.11, PyTorch 2.8 con CUDA, herramientas de compilación y acceso al decoder congelado; la GPU concreta no está especificada, por lo que se indica "no disponible".
- La ejecución en navegador es posible mediante JavaScript; `SzumFonemy.html` permite comparar voz sintética offline.
- No hay estimaciones de latencia ni throughput publicadas.
- Opciones de despliegue: scripts Python/JS del propio repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican al tratarse de un recurso basado en tablas.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen otros modelos comparables de fonemización polaca a MFA. Como referencias internas del propio autor se citan el alineador destilado `mmalicki/mc-tiny-mfa-aligner` y el corpus MC Speech de Mateusz Czyżnikiewicz (`czyzi0/the-mc-speech-dataset`), pero no se proporcionan métricas equivalentes para elaborar una tabla comparativa.

## Limitaciones y advertencias

- El traductor solo soporta polaco y depende de la salida exacta de eSpeak NG 1.50 con `--ipa=1`; homólogos o versiones distintas pueden producir tokens fuera del inventario.
- La búsqueda en tiempo de ejecución lanza una excepción ante IPA no visto; no existe mecanismo de respaldo.
- Requiere `stdin` terminado en nueva línea: una palabra pasada sin nueva línea puede truncarse.
- Las métricas de validación agrupan por oración pero las palabras pueden repetirse entre particiones, por lo que la precisión puede verse optimista en palabras recurrentes.
- Las propias tablas de exportación se calcularon sobre la partición de entrenamiento del alineador (23.094 grabaciones) e incluyen filas de entrenamiento; para estimaciones honestas debe usarse `cv.json`.
- Una referencia MFA de las 24.018 contiene `spn` en lugar de una secuencia de fonemas y queda excluida de las métricas.
- Los resultados del TTS de estudiante son un proxy basado en TinyASR sobre un solo hablante; no garantizan inteligibilidad en hablantes o dominios distintos.
- La licencia del artefacto del modelo no está indicada en la metadata; el material derivado se declara bajo CC BY 4.0, pero el audio original y el software eSpeak son objetos separados con sus propias condiciones.
- El repositorio no contiene pesos neuronales ni modelos de generación; no debe evaluarse como modelo de lenguaje ni usarse para tareas fuera de la fonemización polaca.

## Enlaces

- https://huggingface.co/mmalicki/mc-polish-espeak-mfa
- https://huggingface.co/mmalicki/mc-tiny-mfa-aligner
- https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- https://huggingface.co/datasets/mmalicki/mc-speech-kanade
- https://creativecommons.org/licenses/by/4.0/
