# kammakamma/KammaTrack

## Resumen

KammaTrack (`KAMMA-AST-02`) es un clasificador tabular basado en árboles impulsados (boosted trees) desarrollado por kammakamma, especializado en astronomía, que distingue asteroides reales y débiles de falsos positivos casuales en búsquedas de múltiples imágenes. Su propósito es funcionar como paso de filtrado en pipelines de detección de asteroides, clasificando candidatos ya encontrados por el motor de búsqueda a partir de 22 características por candidato. El modelo no utiliza el movimiento como característica.

Ha sido entrenado con 135 quadrantes-noche de Zwicky Transient Facility (ZTF) procedentes de 6 noches de marzo y abril de 2021, con 514 asteroides conocidos y 121.383 falsos positivos generados mediante auto-pruebas con imágenes desplazadas. La evaluación se realizó siempre sobre noches no usadas en entrenamiento, consiguiendo una tasa de retención del 94,0 % de candidatos reales al 5 % de falsas alarmas por cada 100 campos, frente al 51,6 % de una regla fija.

Es relevante porque reduce drásticamente el coste de revisión de candidatos astronómicos en estudios de fenómenos transitorios, aunque su alcance se limita a candidatos ya detectados y a un conjunto reducido de noches de una única temporada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Árboles impulsados (boosted trees) sobre características tabulares; 22 características por candidato |
| Parámetros totales | no disponible (no es una red neuronal; el tamaño del repositorio es 0.0 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo tabular de clasificación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (para el material y la documentación) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | no disponible; se carga mediante `kamma_models.load("KAMMA-AST-02")`, sin ficheros pickle, y requiere `numpy` y `huggingface_hub` |

## Arquitectura y entrenamiento

KammaTrack emplea boosted trees sobre 22 características tabulares extraídas por candidato: estadístico de búsqueda (`score`), número de imágenes con medición (`n_bilder`), número de épocas separadas (`n_gruppen`), estadísticos de relación señal-ruido (`snr_min/med/max/sum`), similitud de PSF con una imagen estelar (`psf_min/med`), residuo negativo más profundo (`neg_min`), elongación máxima (`elong_max`), tamaño relativo a la imagen estelar (`groesse_med`), consistencia del flujo (`fluss_chi2`), desviación estándar y máxima de posición (`pos_rms`, `pos_max`), detecciones estelares en otras épocas en la misma posición (`statisch_med/max`), distancia y magnitud de la estrella brillante más cercana (`hell_abstand`, `hell_mag`), proporción detectada en el catálogo de la imagen (`im_katalog`), seeing y densidad estelar (`dichte`).

El entrenamiento utilizó 135 quadrantes-noche de 6 noches de marzo y abril de 2021 procedentes de ZTF, con 514 asteroides conocidos y 121.383 falsos positivos provenientes de auto-pruebas con imágenes desplazadas. La evaluación se realizó siempre sobre noches no incluidas en el entrenamiento. No se dispone de información sobre uso de RLHF o DPO, ni sobre procesos de ajuste más allá del entrenamiento supervisado con etiquetas binarias.

## Capacidades

- Clasificación binaria de candidatos astronómicos: distingue asteroides reales y débiles de coincidencias casuales.
- Extracción de señal a partir de 22 características tabulares por candidato.
- Funciona sin usar el movimiento como característica, por lo que no depende de modelos de órbita.
- Ejecución en CPU: no requiere GPU ni aceleradores.
- Inferencia sencilla mediante API de Python: `m.predict([...])`, con umbrales definidos en `config.json`.
- Integración directa en pipelines de búsqueda de asteroides ya existentes.
- No incluye capacidades de generación de texto, visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Revisión de candidatos en estudios de fenómenos transitorios: filtrar los candidatos ya encontrados por el motor de búsqueda antes de la inspección humana, reduciendo las falsas alarmas al 5 % por cada 100 campos con una retención del 94,0 %.
- Pipelines de detección de asteroides en ZTF: insertar el clasificador como paso posterior al detector para priorizar candidatos brillantes, donde la retención alcanza el 100 % por encima de V 19,5.
- Automatización de alertas astronómicas: aplicar umbrales configurados en `config.json` para decidir qué candidatos se envían a seguimiento, manteniendo la tasa de falsas alarmas bajo control.
- Selección de objetivos para telescopios de seguimiento: priorizar candidatos entre V 19,5 y 20,5, franja con un 97 % de retención al 5 % de falsas alarmas.
- Investigación de objetos débiles: emplear la curva de rendimiento por brillo (86 % entre V 20,5 y 21,0) para estimar la completitud del catálogo resultante antes de publicar hallazgos.
- Validación experimental de detectores: usar el modelo como línea base reproducible en pruebas con imágenes desplazadas para comparar con nuevas técnicas de detección.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con solo `numpy` y `huggingface_hub`, es adecuado para servidores o portátiles sin GPU en campañas de análisis retrospectivo.

## Benchmarks y rendimiento

El autor publica tasas de retención de candidatos reales frente a falsas alarmas, evaluadas siempre en noches no usadas en entrenamiento:

| Falsas alarmas por 100 campos | KammaTrack (retención) | Regla fija (retención) |
|---|---|---|
| 5 | 94,0 % | 51,6 % |
| 1 | 91,4 % | 38,9 % |

Rendimiento por brillo al 5 % de falsas alarmas por 100 campos:

| Rango de brillo | Retención |
|---|---|
| Más brillante que V 19,5 | 100 % |
| Entre V 19,5 y 20,5 | 97 % |
| Entre V 20,5 y 21,0 | 86 % |
| Más débil que V 21,0 | 59 % |

No se han publicado resultados de benchmarks sobre tareas generales (MMLU, HumanEval, GSM8K, etc.), ya que no proceden para este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no se requiere ninguna; el autor indica explícitamente que funciona en CPU.
- ¿Cabe en GPU de consumo? No aplica: no hay dependencia de GPU. El repositorio ocupa 0.0 GB.
- Opciones de despliegue: carga con `kamma_models.load("KAMMA-AST-02", folder=folder)` tras `snapshot_download` de `huggingface_hub`; dependencias `numpy` y `huggingface_hub`. No usa ficheros pickle.
- Latencia y throughput estimados: no disponible; no se indican mediciones de tiempo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación tabular para detección de asteroides en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaTrack (KAMMA-AST-02) | no disponible (boosted trees) | no aplica | 94,0 % de retención al 5 % de falsas alarmas por 100 campos | CC BY 4.0 (pesos y textos), MIT (código) | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explícita, pero el entrenamiento se limita a 6 noches de marzo y abril de 2021 de una única temporada de ZTF, por lo que puede no generalizar a otras épocas del año, condiciones de seeing o niveles de densidad estelar.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivale a falsos positivos y falsos negativos en la clasificación, cifrados en las tasas publicadas.
- Las tasas publicadas se refieren únicamente a candidatos que la búsqueda ya había encontrado. Se pierden anticipadamente muchos asteroides débiles: de 277 objetos conocidos entre V 20,5 y 21,0, solo 73 fueron encontrados en total.
- La retención cae al 86 % entre V 20,5 y 21,0 y al 59 % por debajo de V 21,0, por lo que no es adecuado para priorizar objetos muy débiles.
- Los umbrales de decisión residen en `config.json` y deben revisarse según la tasa de falsas alarmas que se tolere en cada campaña.
- Licencia: pesos y textos bajo CC BY 4.0, que exige atribución; el código es MIT. Se recomienda mantener el crédito sugerido por el autor en publicaciones y productos.
- El modelo se desarrolló con ayuda de IA (Claude), según declara el autor.
- No hay información sobre versiones posteriores, mantenimiento ni hoja de ruta.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/kammakamma/KammaTrack)
- [Repositorio GitHub kamma-models](https://github.com/KammaKamma/kamma-models)
- [Zwicky Transient Facility](https://www.ztf.caltech.edu/)
- SkyBoT, IMCCE: mencionado como fuente en la model card (sin URL proporcionada)
