# FINAL-Bench/Darwin-Prediction-Weather

## Resumen

Darwin-Prediction-Weather es un sistema de predicción meteorológica desarrollado por VIDRAFT (publicado bajo la organización FINAL-Bench) que combina un motor de pronóstico numérico global con un núcleo de decisión basado en el modelo Darwin-27B. Los pesos alojados en este repositorio corresponden al núcleo de decisión: un modelo de lenguaje de 25.624.600.064 parámetros (aproximadamente 25,6 mil millones) que aplica una lectura calibrada ZTC sobre la arquitectura backbone Darwin-27B-RSI. Dado un estado meteorológico y una pregunta tipada, el modelo devuelve una probabilidad calibrada para cada opción en un único paso hacia delante.

El modelo se construye sobre los checkpoints FINAL-Bench/Darwin-27B-ZTC-v9 y FINAL-Bench/Darwin-27B-RSI, y se ha afinado sobre el conjunto de datos VIDraft/Darwin-Prediction-Weather-WB2, vinculado al protocolo determinista de WeatherBench 2 (2020). Su función dentro del sistema es convertir campos de pronóstico en decisiones calibradas: autorización o denegación de operaciones (go/no-go), superación de umbrales y probabilidades por categoría.

La relevancia actual del modelo radica en su integración en un sistema que, según la model card, registra el error más bajo en las 15 celdas evaluadas del protocolo determinista de WeatherBench 2 y encabeza una clasificación diaria verificada contra los modelos operativos de ECMWF, NOAA, JMA, ECCC y MET Norway en 24 ciudades. La licencia es cc-by-nc-4.0, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer denso, según tag del repositorio); backbone Darwin-27B-RSI con lectura calibrada ZTC |
| Parámetros totales | 25.624.600.064 (≈25,6 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (el repositorio contiene safetensors; existe una build GGUF de un modelo hermano de la familia, no de este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 51,3 GB |
| Modelo base | FINAL-Bench/Darwin-27B-ZTC-v9, FINAL-Bench/Darwin-27B-RSI |
| Dataset de ajuste | VIDraft/Darwin-Prediction-Weather-WB2 |
| Descargas / likes | 542 / 46 |
| Fecha de creación | 2026-11-13 |

## Arquitectura y entrenamiento

El repositorio se etiqueta con la arquitectura qwen3_5_text, lo que indica una familia de transformer denso de tipo Qwen 3.5 en su variante de texto. Sobre ese backbone, el sistema aplica el mecanismo ZTC (lectura calibrada) sobre el modelo Darwin-27B-RSI: en lugar de generar texto libre, el modelo produce una distribución de probabilidad calibrada sobre un conjunto finito de opciones tipadas en un solo paso hacia delante. Esta formulación convierte la predicción meteorológica en un problema de clasificación probabilística calibrada, adecuada para decisiones operativas con umbrales.

El ajuste se realiza sobre el dataset VIDraft/Darwin-Prediction-Weather-WB2, derivado del protocolo determinista de WeatherBench 2 (2020). La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. El sistema completo empareja este núcleo de decisión con un motor de pronóstico numérico global que genera los campos de entrada.

## Capacidades

- Predicción meteorológica probabilística: dado un estado y una pregunta tipada, devuelve una probabilidad calibrada por opción en un único paso hacia delante.
- Decisiones operativas calibradas: autorización/denegación (go/no-go), superación de umbrales y probabilidades por categoría a partir de campos de pronóstico.
- Pronóstico determinista dentro del sistema completo: la model card reporta el error más bajo en las 15 celdas evaluadas del protocolo WeatherBench 2 (2020).
- Integración con el motor de pronóstico global del sistema Darwin-Prediction-Weather.
- Evaluación continua: el sistema se puntúa a diario contra modelos operativos de ECMWF, NOAA, JMA, ECCC y MET Norway en 24 ciudades.
- Cobertura de cuatro elementos meteorológicos según la model card (temperatura máxima diaria, temperatura mínima diaria y otros dos elementos no detallados en el extracto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Predicción de temperatura máxima diaria: el modelo recibe los campos de pronóstico del motor global y devuelve la distribución calibrada de la temperatura máxima para una ciudad y horizonte dados, lo que permite generar avisos con probabilidad asociada en lugar de un valor puntual.
- Decisiones go/no-go en operaciones sensibles al clima: en logística, construcción o eventos al aire libre, el núcleo devuelve la probabilidad calibrada de superar un umbral (por ejemplo, viento o precipitación) y permite automatizar la autorización o cancelación de una operación.
- Gestión de umbrales de alerta meteorológica: dado un estado y una pregunta tipada sobre superación de umbral, el modelo produce la probabilidad de excedencia, adecuada para sistemas de alerta temprana que requieren calibración fiable.
- Planificación energética: la probabilidad calibrada de temperaturas extremas o de condiciones de viento permite ajustar la previsión de demanda y la programación de generación renovable con incertidumbre cuantificada.
- Agricultura de precisión: decisiones de riego, protección contra heladas o ventanas de cosecha a partir de probabilidades de superación de umbral por categoría, con horizontes de 1 a 7 días.
- Evaluación comparativa de sistemas meteorológicos: el modelo sirve como núcleo de decisión en pipelines de verificación diaria contra ERA5 y modelos operativos, tal como hace la clasificación pública del proyecto.
- Investigación en calibración probabilística: el mecanismo ZTC sobre un backbone de 25,6 mil millones de parámetros es un caso de estudio para convertir un LLM en un clasificador calibrado de dominio específico.

## Benchmarks y rendimiento

La model card reporta resultados del sistema completo (motor de pronóstico más núcleo de decisión), no del checkpoint aislado. Los datos corresponden a la clasificación diaria contra ERA5, 24 ciudades, año 2026 verificado hasta 2026-11-07, para temperatura máxima diaria a 7 días (4.848 pronósticos verificados):

| Puesto | Modelo | Proveedor | Tipo | RMSE [°C] |
|---|---|---|---|---|
| 1 | Darwin-Prediction-Weather | VIDRAFT | IA | 2,09 |
| 2 | ECMWF AIFS | ECMWF | IA | 2,41 |
| 3 | AIGFS | NOAA NCEP | IA | 2,81 |
| 4 | ECMWF IFS | ECMWF | Física (supercomputador) | 2,84 |
| 5 | MET Nordic / IFS | MET Norway | Física (supercomputador) | 2,95 |
| 6 | JMA GSM | JMA | Física (supercomputador) | 3,11 |
| 7 | GEM | ECCC | Física (supercomputador) | 3,20 |
| 8 | GFS | NOAA NCEP | Física (supercomputador) | 3,21 |

Error por horizonte para temperatura máxima diaria (RMSE frente a ERA5, 24 ciudades, 2026 hasta 2026-11-07; entre paréntesis, el siguiente modelo, ECMWF AIFS en todas las celdas):

| Elemento | 1 día | 3 días | 5 días | 7 días |
|---|---|---|---|---|
| Temperatura máxima diaria [°C] | 0,84 (1,35) | 1,17 (1,59) | 1,59 (1,90) | 2,09 (2,41) |

Según la model card, el sistema es número 1 en las 35 celdas de periodo y horizonte, en 141 de las 168 celdas de ciudad y horizonte para temperatura máxima, y en los cuatro elementos a todos los horizontes. No se han publicado resultados de benchmarks del checkpoint aislado (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,6 mil millones de parámetros en safetensors de precisión completa (51,3 GB de repositorio), la inferencia en FP16 requiere aproximadamente 51 GB de VRAM solo para pesos, más memoria para activaciones y KV cache.
- Cuantización: en 8 bits se estiman unos 26 GB de VRAM; en 4 bits, unos 13-14 GB. No se proporcionan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: para FP16, A100 80 GB, H100 80 GB o H200; para 8 bits, A100 40 GB o L40S 48 GB; para 4 bits, RTX 4090 24 GB o RTX 6000 Ada 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantización de 4 bits; en RTX 3090 (24 GB) en las mismas condiciones.
- Opciones de despliegue: al ser un transformer de la familia Qwen 3.5 en safetensors, es compatible con vLLM, TGI, llama.cpp y Ollama previa conversión a GGUF. No se confirma soporte oficial en la información disponible.
- Latencia y throughput: no disponibles. El diseño de lectura calibrada en un único paso hacia delante sugiere baja latencia por consulta, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-Prediction-Weather (núcleo de decisión) | 25,6 mil millones | no disponible | Transformer con lectura calibrada ZTC para decisiones meteorológicas | cc-by-nc-4.0 | Hugging Face |
| ECMWF AIFS | no disponible | no disponible | Modelo de IA para pronóstico meteorológico global | no disponible | Operativo en ECMWF |
| NOAA AIGFS | no disponible | no disponible | Modelo de IA para pronóstico meteorológico global | no disponible | Operativo en NOAA NCEP |
| ECMWF IFS | no disponible | no disponible | Modelo físico en supercomputador | no disponible | Operativo en ECMWF |

La comparación directa de parámetros y contexto no es posible porque los modelos meteorológicos operativos no publican esas especificaciones en la información disponible. La comparación relevante es de rendimiento: en la clasificación de la model card, Darwin-Prediction-Weather obtiene 2,09 °C de RMSE frente a 2,41 °C de ECMWF AIFS y 2,84 °C de ECMWF IFS en temperatura máxima diaria a 7 días.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohíbe el uso comercial. Cualquier despliegue en producción con fines lucrativos requiere licencia adicional del titular.
- El checkpoint es un núcleo de decisión, no un generador de pronósticos: necesita los campos de un motor de pronóstico numérico global para funcionar. Usarlo de forma aislada como modelo de lenguaje no es su propósito.
- Los benchmarks reportados corresponden al sistema completo, no al checkpoint aislado; no deben atribuirse solo a estos pesos.
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento fuera del dominio meteorológico.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.
- Longitud de contexto no disponible, lo que limita la planificación de despliegues con entradas largas.
- La verificación de la clasificación se basa en ERA5 y en datos de Open-Meteo; la cobertura se limita a 24 ciudades y a los elementos reportados.
- No se detallan los datos de entrenamiento (tokens, composición, RLHF/DPO), lo que dificulta evaluar la robustez fuera de la distribución del dataset WB2.
- El repositorio es grande (51,3 GB) y la inferencia en precisión completa exige hardware de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-Prediction-Weather
- Modelo base ZTC: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v9
- Modelo base RSI: https://huggingface.co/FINAL-Bench/Darwin-27B-RSI
- Dataset de ajuste: https://huggingface.co/datasets/VIDraft/Darwin-Prediction-Weather-WB2
- Clasificación global de modelos meteorológicos: https://huggingface.co/spaces/FINAL-Bench/Weather-Model-Leaderboard
- Modelo hermano con build GGUF (referencia de la familia): https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Modelo hermano Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Datos meteorológicos Open-Meteo: https://open-meteo.com/
- RainViewer (radar de lluvia): https://www.rainviewer.com/
