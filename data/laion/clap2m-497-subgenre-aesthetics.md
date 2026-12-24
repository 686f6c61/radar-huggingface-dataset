# laion/clap2m-497-subgenre-aesthetics

## Resumen

LAION CLAP2-M 497 Subgenre-Conditional Music Aesthetics Ensemble es un conjunto de 497 predictores de estética musical condicionados por subgénero, construidos sobre el codificador de audio congelado o adaptado con LoRA `laion/clap2-medium-audioxl-s1B` (CLAP2-M). Lo desarrolla LAION y se publica bajo licencia CC-BY-4.0. El problema que resuelve es el sesgo de género y timbre de los modelos estéticos de audio generales, que puntúan sistemáticamente más alto la música suave, vocal y mainstream que géneros intensos o de nicho como metal extremo, punk, noise, phonk o chiptune, lo que provoca descartes erróneos al filtrar datasets y desvíos de género cuando se usan como modelos de recompensa en RLHF, DPO o RFT.

Cada cabeza MLP puntúa una pista de 0 a 5 desde la perspectiva de un aficionado al subgénero objetivo `g` de entre 497 posibles, y el conjunto completo se apila en un único tensor `bfloat16` de 375 MB que puntúa los 497 subgéneros simultáneamente en menos de 0,2 ms por clip en GPU. El repositorio pesa 0,5 GB e incluye además adaptadores LoRA de referencia de rango `r=64` y `r=128` para Heavy Metal, estadísticas de calibración Z-score globales y por dominio, código de inferencia autónomo y código de entrenamiento en dos etapas reproducible.

La relevancia actual reside en su uso como señal de recompensa y filtro de datos para pipelines de generación musical: separa calidad auténtica dentro de género frente a generaciones fuera de género o fallidas, donde los modelos estéticos generales suelen invertir el ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio CLAP2-M (`laion/clap2-medium-audioxl-s1B`) con backbone ViT congelado o adaptado con LoRA, más 497 cabezas MLP apiladas en un tensor único |
| Parametros totales | No disponible (el conjunto de cabezas MLP ocupa 375 MB en `bfloat16`; el backbone se carga dinámicamente vía `open_clip`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las muestras se procesan como representación espectral NaFlexMel a 32 kHz; dimensión de embedding de audio de 640) |
| Tipos de cuantizacion | No disponible (`bfloat16` para el tensor de cabezas) |
| Idiomas soportados | No disponible (modelo de audio, no textual) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Tensor `.pt` (`clap2m_all497_aesthetics_mlps_bf16.pt`), LoRA y estadísticas JSON; backbone vía `open_clip` |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de audio CLAP2-Medium (`clap2-medium-audioxl-s1B`), que produce embeddings de audio de 640 dimensiones a partir de mel-espectrogramas NaFlexMel de 32 kHz. Sobre ese embedding se entrenan dos etapas: primero adaptadores LoRA de rango 64 y 128 sobre el ViT para adaptación al dominio musical y, después, 497 cabezas MLP independientes, una por subgénero, que se apilan en un tensor `bfloat16` de 375 MB para inferencia conjunta. El repositorio acompaña el entrenamiento con `train.py`, implementando el pipeline de dos etapas de forma reproducible, y con `inference.py` para uso autónomo.

La innovación clave es la condicionalidad por subgénero: en lugar de un único escalar de agrado global, la puntuación se emite desde la perspectiva de un fan del subgénero `g`, de modo que una grabación auténtica de metal recibe puntuación alta en la cabeza `heavy_metal` aunque esté distorsionada, mientras que folk acústico suave puntúa cerca de 0 en `heavy_metal` y alto en `indie_folk`. El repositorio incluye estadísticas de calibración Z-score globales y por dominio (`subgenre_497_zscore_stats.json`) para normalizar puntuaciones entre subgéneros. No se documentan detalles sobre número de tokens de entrenamiento ni composición exacta del dataset en la información disponible.

## Capacidades

- Puntuación estética condicional por subgénero: 497 cabezas que devuelven puntuaciones de 0 a 5 simultáneamente para todos los subgéneros.
- Calibración con Z-scores globales y en dominio para comparar puntuaciones entre subgéneros.
- Embedding de estilo de 497 dimensiones derivado de las puntuaciones por cabeza.
- Actuación como modelo de recompensa para RLHF, DPO y RFT en generación musical.
- Filtrado de datasets musicales con criterio consciente de género.
- Clasificación de audio y coincidencia de subgénero (Top-1 Classifier Match reportado en ejemplos de escucha).
- Adaptadores LoRA de referencia para adaptación a subgéneros concretos (Heavy Metal con `r=64` y `r=128`).
- Inferencia conjunta rápida: menos de 0,2 ms por clip para los 497 subgéneros en GPU.
- Entrada de audio a 32 kHz mediante NaFlexMel; no soporta texto, visión ni tool calling.

## Casos de uso

- Filtrado de datasets musicales: el modelo puntúa cada pista con la cabeza de su subgénero etiquetado y descarta grabaciones de baja calidad dentro de género sin eliminar sistemáticamente géneros intensos o de nicho, algo que los modelos estéticos generales sí hacen.
- Modelo de recompensa para RLHF o DPO en generación musical: se usa la puntuación condicional del subgénero solicitado para evitar que el optimizador derive hacia pop suave y conserve distorsión, intensidad y timbre característicos.
- Curaduría y ordenación de catálogos por subgénero: se aplican las 497 cabezas en una sola pasada de menos de 0,2 ms por clip para ordenar pools de canciones por afinidad y calidad dentro de cada subgénero.
- Control de calidad en plataformas de generación musical: se detecta cuándo una generación etiquetada con un subgénero concreto se desvía (puntuación condicional baja con coincidencia de clasificador alta o baja) antes de publicarla.
- Selección de datos de entrenamiento para modelos de música: los Z-scores calibrados permiten fijar umbrales comparables entre subgéneros utilizando las estadísticas globales y por dominio incluidas.
- Extracción de embeddings de estilo de 497 dimensiones para motores de recomendación o búsqueda musical por similitud.
- Evaluación comparativa de modelos generativos de música: dado un subgénero objetivo, se rankea un conjunto de muestras con la cabeza correspondiente y se contrasta con métricas estéticas generales.
- Investigación sobre sesgos estéticos: el repositorio documenta mediante ejemplos de escucha cómo los modelos generales (AudioBox CE/PQ) ordenan pistas fuera de género por encima de pistas auténticas en subgéneros como Heavy Metal, Eurodance, Anime, Neue Deutsche Welle, Opera o Vocal Jazz.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Correlación mediana en validación (rho) | 0,700 |
| Subgéneros con rho >= 0,75 | 181 de 497 |
| ROC-AUC In vs. Out | 0,842 |
| Latencia de inferencia (497 cabezas, GPU) | < 0,2 ms por clip |
| Tamano del tensor de cabezas | 375 MB en `bfloat16` |

Los ejemplos de escucha publicados en la model card comparan, para ocho subgéneros y pools de 36 canciones sintéticas, la puntuación condicional frente a las métricas generales de AudioBox (CE/PQ). En Opera, la pista rank #1 obtiene 4,773 (+5,52 sigma), la mediana 3,828 (+4,05 sigma) y la peor 2,246 (+1,58 sigma); las métricas generales de AudioBox no separan tan claramente la pista #1 de las demás. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tensor de cabezas MLP apiladas ocupa 375 MB en `bfloat16` y el backbone CLAP2-Medium se carga adicionalmente vía `open_clip`, por lo que el consumo total depende del backbone y no está cuantificado en la información disponible.
- GPU recomendadas: no especificadas en la información disponible; el rendimiento de < 0,2 ms por clip se reporta para GPU sin concretar modelo.
- GPU de consumo: no se indica compatibilidad explícita; no disponible.
- Opciones de despliegue: `open_clip` (librería declarada) junto con `inference.py` autónomo del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: menos de 0,2 ms por clip para las 497 cabezas en GPU; el resto de cifras no está disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Resultado principal | Licencia |
|---|---|---|---|---|---|
| `laion/clap2m-497-subgenre-aesthetics` | Estética condicional por subgénero, 497 cabezas | Cabezas MLP de 375 MB `bf16`; backbone CLAP2-M | Audio 32 kHz, embedding de 640 D | rho mediano 0,700; In vs. Out ROC-AUC 0,842 | CC-BY-4.0 |
| `laion/clap2m-audiobox-aesthetics-distilled` | Estética técnica y general (PQ, CE, CU, PC) | 4 MLP por eje de 1,47 MB; MLP conjunto de 0,80 MB; LoRA `r=64` de 6,71 MB | Audio 32 kHz, embedding de 640 D | rho medio en validación de 0,9078; PQ rho 0,9005; PC rho 0,9427 | CC-BY-4.0 |
| `laion/clap2m-497-subgenre-classifier` | Clasificación en 497 subgéneros | MLP congelado de 2,8 MB; ViT LoRA `r=64` + MLP de 8,4 MB | Audio 32 kHz, embedding de 640 D | Top-1 46,37 %, Top-5 74,45 %, Top-10 80,92 % | CC-BY-4.0 |
| `laion/clap2m-music-emotion40-arousal-valence` | Emoción musical, arousal y valencia | MLP de 42 cabezas de 7,36 MB | Audio 32 kHz, embedding de 640 D | Arousal rho 0,852; Valencia rho 0,770; mediana de 40 emociones rho 0,547 | CC-BY-4.0 |

Frente a los modelos estéticos generales tipo AudioBox, la diferencia no es solo numérica: en los ejemplos publicados, las métricas generales ordenan pistas fuera de género por encima de pistas auténticas en varios subgéneros, mientras que el predictor condicional separa la calidad dentro de género. No se dispone de resultados de modelos externos a la suite para comparar directamente.

## Limitaciones y advertencias

- Sesgo de género mitigado pero no eliminado: la puntuación condicional refleja la perspectiva de un fan del subgénero, por lo que puede favorecer convenciones estilísticas de ese subgénero frente a propuestas transgresoras dentro del mismo.
- Riesgo de alucinación no aplica en sentido textual, pero las puntuaciones son aproximaciones estadísticas y no una medida objetiva de calidad musical.
- Cobertura lingüística y de idiomas no documentada; el modelo opera sobre audio, no sobre texto, y no hay información sobre sesgos culturales por región.
- Calidad desigual por subgénero: la correlación mediana en validación es de 0,700 y solo 181 de 497 subgéneros alcanzan rho >= 0,75, lo que implica que en una parte relevante de subgéneros la fiabilidad es menor.
- Uso comercial permitido bajo CC-BY-4.0 con atribución a LAION; es necesario cumplir las condiciones de atribución de la licencia.
- Para usar como modelo de recompensa en RLHF o DPO conviene calibrar con los Z-scores del repositorio y validar el comportamiento en el subgénero concreto antes de producción.
- El repositorio no documenta el dataset de entrenamiento ni el número de muestras, lo que dificulta auditar posibles sesgos de datos.
- No se especifican requisitos de hardware ni probabilidades calibradas para la salida de clasificación de subgénero, por lo que la integración en producción debe medirse en el entorno objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/laion/clap2m-497-subgenre-aesthetics
- Backbone CLAP2-Medium: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Clasificador de 497 subgéneros de la suite: https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Modelo de emociones musicales de la suite: https://huggingface.co/laion/clap2m-music-emotion40-arousal-valence
- Estética AudioBox destilada de la suite: https://huggingface.co/laion/clap2m-audiobox-aesthetics-distilled
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Muestras de audio de los ejemplos de escucha: https://huggingface.co/laion/clap2m-497-subgenre-aesthetics/resolve/main/samples/opera_rank01.mp3
