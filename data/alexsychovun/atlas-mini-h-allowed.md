# AlexSychovUN/atlas-mini-h-allowed

## Resumen

atlas-mini-h-allowed es un modelo de segmentación 3D especializado en la detección de la superficie recto de los papiros de Herculano a partir de tomografías computarizadas (CT). Lo desarrolla AlexSychovUN como una variante "permitida" del recetario atlas-mini-h, pensada para cumplir las restricciones del 3D Ink Detection Prize: se ha reentrenado únicamente con parches del conjunto ATLAS-15k situados fuera de las regiones reservadas del concurso, sin que ninguna ventana de entrenamiento o validación toque un corte reservado.

El modelo predice, para cada vóxel de un bloque CT de 128³, la banda de superficie recto y la normal de superficie. Combina un backbone DINOvol (checkpoint `scrollprize/g256_compassrope_qknorm_step_781000`) con un decodificador U-Net 3D pequeño, y suma 25,7 millones de parámetros en float32 (103 MB). El entrenamiento completo son 40 000 pasos, unas 4 horas en una AMD MI300X.

Es relevante porque aborda un problema de arqueología computacional de primer orden (la lectura virtual de papiros carbonizados) dentro de las reglas de un premio con zonas de datos vetadas, y porque publica código, pesos y comparación reproducible con la receta original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOvol (transformer visual) + decodificador U-Net 3D pequeño |
| Parametros totales | 25,7 M (pesos `atlas-mini-h.safetensors`); el backbone se descarga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de bloques CT de 128³ vóxeles |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no aplica (modelo de visión 3D, no lingüístico) |
| Licencia | MIT (pesos y código); datos CT subyacentes CC BY-NC; checkpoint DINOvol sin licencia declarada |
| Formato de pesos | safetensors (float32, 103 MB) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de dos etapas: un backbone DINOvol preentrenado (`scrollprize/g256_compassrope_qknorm_step_781000`, descargado por separado por el código) que extrae características volumétricas, y un decodificador U-Net 3D ligero que produce dos cabezas de salida por vóxel: la banda de superficie recto y la normal de superficie. El modelo opera sobre bloques CT de 128³ vóxeles y está pensado para inferencia por regiones sobre arrays Zarr de nivel 0.

El entrenamiento consta de 40 000 pasos: 24 000 con el backbone congelado y 16 000 adicionales descongelando sus últimos 4 bloques. Solo se usan parches de ATLAS-15k (revisión `fabd0c5`) fuera de las regiones reservadas por el 3D Ink Detection Prize, con la garantía de que ninguna ventana de entrenamiento o validación toca un corte reservado. El mejor dice de validación reportado es 0,876, y el entrenamiento completo llevó unas 4 horas en una AMD MI300X. No se documentan en la información disponible detalles sobre composición exacta del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Segmentación 3D densa: predicción por vóxel de la banda de superficie recto en bloques CT de 128³.
- Predicción de normales de superficie, útil para reconstrucción geométrica y trazado de la superficie del papiro.
- Detección de superficie ("found") con valor 0,985 en el conjunto de evaluación reportado.
- Inferencia sobre arrays Zarr de nivel 0 mediante CLI (`surface/run.sh infer`), con especificación de origen y tamaño del bloque.
- Diseño compatible con las restricciones del 3D Ink Detection Prize (entrenamiento sin cortes reservados).
- No soporta tool calling, agentes, texto, visión 2D genérica, audio ni capacidades multilingües: es un modelo especializado de visión volumétrica.

## Casos de uso

- Segmentación de superficie de papiros de Herculano: dado un array Zarr de tomografía de nivel 0, el modelo predice la banda recto por vóxel, lo que permite a los investigadores reconstruir la superficie enrollada del papiro antes de abordar la detección de tinta.
- Participación en el 3D Ink Detection Prize: al haberse entrenado solo con parches permitidos de ATLAS-15k y sin tocar cortes reservados, sirve como componente válido para pipelines que deban respetar las reglas del concurso.
- Reconstrucción geométrica y mallado: las normales de superficie predichas alimentan etapas posteriores de ajuste de superficie, parametrización y desenrollado virtual del papiro.
- Comparación metodológica reproducible: el repositorio incluye código de entrenamiento, inferencia y comparación, lo que permite reproducir la receta atlas-mini-h y medir el efecto de las restricciones de datos sobre el dice (0,846 frente a 0,841 de la receta original en 300 cubos reservados).
- Investigación en segmentación volumétrica con backbone preentrenado: sirve como caso de estudio de ajuste fino parcial (congelado y descongelado selectivo de bloques) sobre DINOvol con decodificador U-Net 3D pequeño.
- Procesado por regiones de tomografías grandes: la inferencia por bloques de 128³ con origen y tamaño configurables permite procesar volúmenes completos por teselas sin cargar toda la tomografía en memoria.

## Benchmarks y rendimiento

Resultados sobre 300 cubos reservados de 10 papiros (según la model card):

| Modelo | found | merge | split | air | dice |
|---|---|---|---|---|---|
| Este modelo, 40k pasos | 0,985 | 0,058 | 0,018 | 0,018 | 0,846 |
| Misma receta, 20k pasos | 0,985 | 0,070 | 0,019 | 0,020 | 0,841 |
| atlas-mini-h | 0,985 | 0,080 | 0,018 | 0,020 | 0,841 |

El autor advierte de que la referencia es ATLAS, lo que favorece a los modelos entrenados sobre ella, y de que no se calcularon intervalos de confianza. El mejor dice de validación durante el entrenamiento fue 0,876.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,7 M parámetros en float32 (103 MB) más el backbone descargado aparte, el peso de los pesos es reducido, pero el consumo real depende del tamaño del bloque (128³) y del framework.
- GPU recomendadas: el entrenamiento se realizó en una AMD MI300X; para inferencia no se especifican GPU concretas.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por tamaño de parámetros es plausible, pero no hay datos publicados.
- Opciones de despliegue: el repositorio proporciona un flujo propio basado en scripts (`surface/run.sh setup` e `infer`) sobre arrays Zarr; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Dice (300 cubos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-mini-h-allowed (este) | 25,7 M | bloques CT 128³ | 0,846 | MIT (pesos); datos CC BY-NC; backbone sin licencia | Hugging Face + GitHub |
| atlas-mini-h (receta original) | no disponible | bloques CT 128³ | 0,841 | no disponible | GitHub |
| Misma receta, 20k pasos | no disponible | bloques CT 128³ | 0,841 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo segmenta superficie recto en tomografías de papiros de Herculano; no es un modelo de propósito general ni admite otros dominios sin reentrenamiento.
- Evaluación limitada: 300 cubos de 10 papiros, sin intervalos de confianza, y con una referencia (ATLAS) que favorece a los modelos entrenados sobre ella.
- Sesgo de datos: entrenado solo con parches permitidos de ATLAS-15k, lo que puede reducir la cobertura frente a la receta original en regiones excluidas.
- Licencia de los datos: los CT subyacentes a ATLAS son CC BY-NC, lo que restringe el uso comercial de derivados; el checkpoint DINOvol no declara licencia upstream, lo que introduce incertidumbre legal para producción.
- Riesgo de error en zonas de baja calidad de imagen: los valores de merge (0,058) y split (0,018) indican fusiones y separaciones erróneas de superficie, no despreciables en reconstrucción fina.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar despliegues en producción.
- No aplica a tareas de texto, código, matemáticas ni agentes; cualquier uso fuera de la segmentación volumétrica de papiros queda fuera de su ámbito.

## Enlaces

- Hugging Face: https://huggingface.co/AlexSychovUN/atlas-mini-h-allowed
- Repositorio de código, entrenamiento e inferencia: https://github.com/AlexanderSychev2005/atlas-mini-h-allowed
- Receta original atlas-mini-h: https://github.com/Qualzz/atlas-mini-h
- Dataset ATLAS-15k: https://huggingface.co/datasets/Qualzz20/ATLAS-15k
- Backbone DINOvol: `scrollprize/g256_compassrope_qknorm_step_781000` (referenciado en la model card; no se proporciona URL directa)
