# Flo976/malagasy-kenlm-4gram-v2

## Resumen
`Flo976/malagasy-kenlm-4gram-v2` es un modelo de lenguaje n-grama de nivel de palabra (KenLM, orden 4) para malgache, entrenado sobre 134 millones de palabras. Lo desarrolla el usuario de Hugging Face Flo976 y no es un modelo neuronal generativo: es un componente auxiliar pensado para el decodificado por búsqueda en haz (beam search) de sistemas de reconocimiento automático del habla con salida CTC, concretamente el modelo acústico `Flo976/w2v-bert-malagasy` mediante la librería `pyctcdecode`.

Su relevancia radica en que el malgache es un idioma de bajos recursos: los modelos acústicos CTC suelen producir transcripciones con errores ortográficos y de segmentación de palabras, y un LM de n-gramas bien entrenado reduce esos errores a un coste computacional muy bajo. Frente a la versión anterior (`malagasy-kenlm-4gram`, 17 millones de palabras), este v2 amplía el corpus casi ocho veces y reduce el WER en aproximadamente un error de cada veinte en el conjunto de prueba.

El repositorio ocupa 0,4 GB e incluye artefactos KenLM binarios, un fichero `unigrams.txt` y un `params.json` con hiperparámetros de decodificado (α, β) diferenciados para enunciados cortos (≤ 10 s) y largos. Existe una versión posterior, `malagasy-kenlm-4gram-v3`, orientada a la versión 4 del modelo acústico y con cobertura de habla leída y diez variedades regionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadístico n-grama (KenLM), orden 4, a nivel de palabra |
| Parametros totales | No aplica (no es un modelo neuronal); no disponible el número exacto de n-gramas almacenados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; un 4-grama condiciona cada palabra con las tres anteriores |
| Tipos de cuantizacion | No aplica; artefactos KenLM binarios, sin cuantización de pesos |
| Idiomas soportados | Malgache (`mg`) |
| Licencia | `other` / `mixed-sources` (ver `LICENSE_NOTES.md` en el repositorio) |
| Formato de pesos | Ficheros binarios KenLM + `unigrams.txt` + `params.json`; tamaño del repo 0,4 GB |
| Libreria | `kenlm` (consumido desde `pyctcdecode`) |
| Pipeline | `automatic-speech-recognition` |
| Corpus de entrenamiento | 134 millones de palabras |
| Fecha de creacion / actualizacion | 2026-10-19 / 2026-12-30 |
| Descargas / likes | 63 / 1 |

## Arquitectura y entrenamiento
El modelo es un KenLM de orden 4 entrenado a nivel de palabra sobre 134 millones de palabras de malgache, con un vocabulario cerrado expuesto mediante `unigrams.txt`. No emplea redes neuronales, atención ni representaciones densas: la probabilidad de una secuencia se factoriza como producto de probabilidades condicionales de cada palabra dadas las tres anteriores, con suavizado propio de KenLM (backoff/interpolación Kneser-Ney según la implementación estándar de la librería).

La composición exacta del dataset, el reparto de fuentes y el método de tokenización previo al entrenamiento no están detallados en la información disponible, más allá de la indicación de licencia `mixed-sources`. No hay fases de RLHF ni DPO, al no tratarse de un modelo generativo entrenado por preferencias. La innovación técnica relevante no está en la arquitectura, sino en la integración: el repositorio distribuye hiperparámetros de decodificado separados (`short` para ≤ 10 s y `long` en el resto) calibrados solo sobre validación, además de un parche documentado para el `pyctcdecode` 0.5.0 que evita descartar la última palabra correcta al final de una grabación (issue 120).

## Capacidades
- Puntuación de probabilidad de secuencias de palabras en malgache para corregir hipótesis de ASR.
- Decodificado por búsqueda en haz (beam search) acoplado a salidas CTC mediante `pyctcdecode`, con ancho de haz recomendado de 100.
- Reconstrucción de la ortografía del malgache: el ejemplo de uso aplica una re-gluado de apóstrofos (`"amin' ny"` → `"amin'ny"`).
- Corrección implícita de errores de segmentación de palabras y de formas léxicas improbables.
- Configuración adaptativa por duración del audio: parámetros α y β distintos para enunciados cortos y largos.
- No soporta generación de texto, razonamiento, código, tool calling, agentes, visión ni audio de forma directa: solo puntuación de lenguaje.
- No es multilingüe: cubre exclusivamente malgache (`mg`).

## Casos de uso
- Transcripción de audio en malgache para aplicaciones de voz: se combina el modelo acústico `w2v-bert-malagasy` con este LM en `pyctcdecode` para pasar de un 12,34 % a un 11,48 % de WER en enunciados de 2 a 8 s.
- Subtitulado y archivado de grabaciones largas: con la configuración `long` (α y β calibrados para clips de más de 10 s) se obtiene un 8,93 % de WER en clips completos, útil en archivos de radio o entrevistas.
- Sistemas de atención ciudadana en malgache (servicios públicos, sanidad): la re-gluado de apóstrofos produce texto conforme a la ortografía estándar, lo que reduce la limpieza posterior antes de indexar o presentar la transcripción.
- Integración en pipelines de ASR en producción con presupuesto de memoria ajustado: el artefacto completo ocupa 0,4 GB y el decodificador se carga en unos 12 s, por lo que puede cachearse una única instancia por proceso y reutilizarse entre peticiones.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible para medir la ganancia de nuevos modelos acústicos o de corpus adicionales, ya que el reparto de prueba (`badrex/malagasy-speech-full`, hablantes no vistos) y las métricas están documentados.
- Evaluación comparativa de decodificadores: permite aislar el efecto del LM frente a decodificado voraz (greedy) usando el mismo modelo acústico y las mismas referencias normalizadas.
- Prototipado en demos web: el autor publica un Space (`Flo976/malagasy-asr-demo`) que usa este tipo de LM para transcripción en navegador.

## Benchmarks y rendimiento
Evaluación sobre el split de prueba de `badrex/malagasy-speech-full` con hablantes nunca vistos en entrenamiento, modelo acústico `w2v-bert-malagasy` versión 3 (diciembre de 2026), haz de 100, re-gluado de apóstrofos y normalización común (minúsculas, acentos plegados, puntuación eliminada). Ajuste hecho solo en validación y medición única en test.

| Modelo de lenguaje | Enunciados cortos 2–8 s (11.603) | Clips completos (3.101) |
|---|---|---|
| Ninguno (greedy) | 12,34 % | 10,70 % |
| 4-grama anterior, 17 M palabras, ajustes publicados | 12,04 % | 9,34 % |
| **Este modelo (v2, 134 M palabras)** | **11,48 %** | **8,93 %** |
| Este modelo + parche del decodificador (30/12/2026) | 10,32 % | 8,96 % |

Ganancia estadística frente al 4-grama anterior con sus ajustes publicados, medida con la versión 2 del modelo acústico y bootstrap emparejado de 2.000 remuestreos: −0,67 puntos [−0,80, −0,54] en enunciados cortos y −0,39 [−0,49, −0,29] en clips completos. Con la versión 1 del modelo acústico y el LM anterior reajustado en validación (aislando el efecto del texto adicional): −0,24 [−0,35, −0,12] y −0,33 [−0,44, −0,23]. Ambas diferencias siguen siendo significativas al remuestrear hablantes completos.

Ajustes recomendados publicados parcialmente en la model card (la tabla aparece truncada en la información disponible):

| Ajuste | α | β | Beam |
|---|---|---|---|
| Enunciados cortos | no disponible (tabla truncada) | no disponible | 100 |

## Requisitos de hardware
- VRAM para inferencia: no aplica GPU de forma obligatoria; el artefacto ocupa 0,4 GB en disco y el KenLM se carga en memoria RAM/CPU. El consumo real depende del modelo acústico CTC acompañante, no de este LM.
- GPU recomendadas: cualquiera con capacidad para el modelo acústico `w2v-bert-malagasy`; el LM en sí funciona en CPU sin problemas.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, etc.) siempre que lo haga el modelo acústico; el LM no añade requisitos de VRAM apreciables.
- Opciones de despliegue: `pyctcdecode` (ruta oficial documentada), integración con `kenlm`, y cualquier pipeline ASR con decodificado CTC; no está pensado para vLLM, TGI ni Ollama.
- Tiempo de carga: aproximadamente 12 s por decodificador; el autor recomienda construir cada decodificador una sola vez y reutilizarlo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Corpus | WER cortos | WER completos | Licencia | Estado |
|---|---|---|---|---|---|---|
| `Flo976/malagasy-kenlm-4gram-v2` (este) | KenLM 4-grama | 134 M palabras | 11,48 % | 8,93 % | `other` / mixed-sources | Actual |
| `Flo976/malagasy-kenlm-4gram` | KenLM 4-grama | 17 M palabras | 12,04 % | 9,34 % | no disponible | Sustituido por v2 |
| `Flo976/malagasy-kenlm-4gram-v3` | KenLM 4-grama | no disponible | no disponible | no disponible | no disponible | Recomendado para `revision="v3"` del acústico v4; cubre habla leída y diez variedades regionales |
| Sin LM (greedy) | Decodificado voraz | no aplica | 12,34 % | 10,70 % | no aplica | Línea base |

## Limitaciones y advertencias
- Licencia `mixed-sources` (`other`): las condiciones exactas están en `LICENSE_NOTES.md`; antes de uso comercial hay que revisar las licencias de las fuentes del corpus, porque pueden imponer restricciones de atribución o de redistribución.
- Sesgos de dominio: el corpus no está descrito en detalle y puede estar desequilibrado hacia fuentes escritas (noticias, textos religiosos o administrativos), lo que penalizaría registro coloquial o dialectal.
- Cobertura lingüística limitada a malgache estándar según la información disponible; las variedades regionales solo se declaran cubiertas en la v3, no en esta v2.
- Riesgo de alucinación léxica: como LM estadístico, puede favorecer formulaciones frecuentes en el corpus en lugar de la transcripción fiel cuando el audio es ambiguo o ruidoso.
- Dependencia crítica de la versión del modelo acústico: la v2 está calibrada para `revision="v3"` de `w2v-bert-malagasy`; emparejarla con otras versiones puede degradar los resultados.
- Bug conocido de `pyctcdecode` 0.5.0 (issue 120): sin el parche documentado puede descartarse la última palabra correcta al final de la grabación.
- El decodificador debe recibir log-probabilidades (log-softmax), no logits brutos; pasar logits sin normalizar produce transcripciones incorrectas.
- Los parámetros α y β deben fijarse por duración del audio; usar la configuración de clips largos en enunciados cortos (o al revés) empeora el WER.
- El modelo no genera texto ni mantiene contexto conversacional: no debe usarse como sustituto de un modelo de lenguaje neuronal.
- Los números de la model card se midieron antes del parche del 30 de diciembre de 2026; las cifras con parche (10,32 % / 8,96 %) no son directamente comparables con la tabla principal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2
- Notas de licencia: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2/blob/main/LICENSE_NOTES.md
- Versión anterior: https://huggingface.co/Flo976/malagasy-kenlm-4gram
- Versión posterior (v3): https://huggingface.co/Flo976/malagasy-kenlm-4gram-v3
- Modelo acústico: https://huggingface.co/Flo976/w2v-bert-malagasy
- Dataset de evaluación: https://huggingface.co/datasets/badrex/malagasy-speech-full
- Demo en el navegador: https://huggingface.co/spaces/Flo976/malagasy-asr-demo
- Issue de `pyctcdecode` citado: https://github.com/kensho-technologies/pyctcdecode/issues/120
