# int-brain-lab/ea-decoder-channel-transformer

## Resumen

Ephys Atlas channel transformer 1.0.0 (Cosmos) es un modelo de clasificación de regiones cerebrales desarrollado por el International Brain Laboratory (IBL). Predice la región cerebral de cada canal de una grabación de Neuropixels a partir exclusivamente de características electrofisiológicas, sin necesidad de histología. Se distribuye a través del paquete `ephysatlas` y está entrenado sobre la release de características `2026_W50` del Ephys Atlas.

La innovación principal frente a clasificadores por canal es que se trata de un transformer que procesa la sonda completa de una vez: cada canal atiende a todos los demás y la profundidad física del canal (`axial_um`) actúa como señal posicional. De este modo, los canales vecinos se informan mutuamente y la predicción de cada canal se realiza en el contexto de la geometría real de la sonda, no de forma aislada.

El modelo es relevante para laboratorios de neurociencia que necesitan anotar automáticamente la localización anatómica de sus registros de Neuropixels, un paso habitualmente costoso y dependiente de histología. La release publicada es un ensemble de 5 modelos (uno por semilla aleatoria) y la licencia CC-BY-4.0 permite uso comercial con atribución. El repositorio ocupa 0,1 GB y los pesos están en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre canales de sonda (atención entre canales, profundidad como señal posicional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una sonda completa por registro; número de canales por sonda no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico; entrada numérica) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (carga vía `ephysatlas.load_pretrained`) |

## Arquitectura y entrenamiento

El modelo es un transformer que recibe como entrada una matriz de 51 características electrofisiológicas por canal más una columna `axial_um` con la profundidad del canal a lo largo de la sonda. La profundidad no se trata como una característica más, sino como la señal posicional que permite al mecanismo de atención razonar sobre la geometría de la sonda. Las filas se agrupan por `pid` y cada sonda se procesa como una unidad completa, de modo que la predicción de un canal depende del conjunto de canales de esa sonda.

El entrenamiento se realizó sobre la feature release `2026_W50` del Ephys Atlas, con particiones por inserción (`pid`), de forma que ningún canal de una inserción de test aparece en entrenamiento. La release 1.0.0 es un ensemble de 5 modelos entrenados con semillas aleatorias distintas sobre el mismo split; el ensemble mide la sensibilidad a la inicialización, no la generalización a datos no vistos. El modelo predice 13 regiones de la parcelación Cosmos. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Clasificación de región cerebral por canal de Neuropixels a partir de características electrofisiológicas, sin histología.
- Predicción contextual a nivel de sonda completa: cada canal atiende a todos los demás canales de la misma grabación.
- Salida por canal con `predicted_acronym`, `predicted_atlas_id`, `prediction_probability` promediada sobre semillas, `seed_agreement` (fracción de los 5 modelos que votan por la clase ganadora) y una columna `p_<acronym>` por clase.
- Modo ensemble (por defecto, media de 5 semillas) y modo `estimator="global"` (primera semilla, menor coste de inferencia, `seed_agreement` como NaN).
- Gestión de canales con características no finitas: se descartan, por lo que la salida puede tener menos filas que la entrada.
- Verificación de instalación mediante `model.selftest()`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; es un modelo especializado de clasificación tabular/geométrica.

## Casos de uso

- Anotación anatómica automática de registros de Neuropixels: dado un fichero de características agregadas y denoizadas calculadas con `ibleatools`, el modelo devuelve la región Cosmos predicha para cada canal, eliminando la dependencia de histología en pipelines de análisis rutinario.
- Control de calidad de experimentos: la columna `seed_agreement` actúa como señal de incertidumbre; canales con acuerdo bajo entre semillas pueden marcarse para revisión manual antes de publicar resultados.
- Priorización de cortes histológicos: usar las predicciones para seleccionar qué inserciones requieren verificación histológica y cuáles pueden aceptarse con la anotación automática.
- Análisis retrospectivo de datasets IBL existentes: reanotar registros históricos con la release fijada (`revision="1.0.0"`) para garantizar reproducibilidad en estudios comparativos entre laboratorios.
- Integración en pipelines de neurociencia computacional: el wrapper `load_pretrained` devuelve un objeto con `predict` que se puede encadenar con pandas, lo que facilita su inclusión en flujos de análisis ya existentes basados en DataFrames indexados por `(pid, channel)`.
- Detección de sondas mal posicionadas o truncadas: dado que el modelo asume la geometría NP1 y procesa la sonda completa, discrepancias sistemáticas entre predicciones y expectativas anatómicas pueden señalar problemas de inserción o de mapa de canales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las matrices de confusión, las tablas de predicción por semilla y las curvas de entrenamiento se escriben junto a cada ejecución de entrenamiento en lugar de citarse en la tarjeta, para evitar que la documentación se desvíe de las cifras reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,1 GB, lo que sugiere que los pesos individuales son pequeños, pero no se especifica el número de parámetros ni la VRAM necesaria.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio (0,1 GB) es plausible que quepa en GPUs de consumo, pero no hay dato oficial.
- Opciones de despliegue: paquete Python `ephysatlas` (PyTorch), con carga mediante `load_pretrained("int-brain-lab/ea-decoder-channel-transformer", revision="1.0.0")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El modo `estimator="global"` reduce el coste de inferencia a una fracción del ensemble completo, pero no se cuantifica.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ea-decoder-channel-transformer (este) | Transformer sobre sonda completa | 51 características + `axial_um` | 13 regiones Cosmos por canal | CC-BY-4.0 | Hugging Face, vía `ephysatlas` |
| Clasificador de región por canal (IBL, mencionado en la model card) | Clasificador por canal | Características por canal | Región por canal, sin contexto de sonda | no disponible | no disponible |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo menciona el clasificador por canal del propio IBL como referencia directa; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con grabaciones de Neuropixels 1.0 en ratón del IBL; la transferencia a NP2, otras especies u otros equipos no está probada.
- Asume profundidades de canal uniformes por índice (geometría NP1); sondas con un mapa de canales distinto quedan fuera de alcance.
- La cobertura sigue el targeting del mapa cerebral del IBL, por lo que las regiones raras están infrarrepresentadas.
- Cosmos es una parcelación gruesa; la resolución anatómica es limitada por diseño.
- Las predicciones dependen de la sonda completa: sondas truncadas o muy enmascaradas se puntúan en un contexto no visto durante el entrenamiento, y canales sueltos puntuados fuera de contexto darán resultados distintos.
- Los canales con características no finitas se descartan, de modo que la salida puede ser más corta que la entrada; hay que unir por índice y no asumir alineación de filas.
- El ensemble es sobre semillas, no sobre folds: mide sensibilidad a la inicialización, no generalización a datos no vistos.
- Es necesario fijar `revision="1.0.0"` para reproducibilidad; `main` cambiará cuando se publique una nueva vintage de características.
- Las características de entrada deben calcularse con `ibleatools` a partir de datos crudos de Neuropixels, lo que requiere acceso a IBL; sin él solo puede probarse el modelo con la muestra incluida en `example/`.
- Riesgo de alucinación y sesgos lingüísticos: no aplicables en el sentido habitual, pero sí existe riesgo de predicciones erróneas en regiones poco representadas o en sondas atípicas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; debe citarse el International Brain Laboratory Ephys Atlas, el id de modelo y la vintage de características.

## Enlaces

- Hugging Face: https://huggingface.co/int-brain-lab/ea-decoder-channel-transformer
- International Brain Laboratory: https://www.internationalbrainlab.com/
- Paquete `ephysatlas` (referenciado en la model card, sin URL explícita): no disponible
- Herramienta `ibleatools` (referenciada en la model card, sin URL explícita): no disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
