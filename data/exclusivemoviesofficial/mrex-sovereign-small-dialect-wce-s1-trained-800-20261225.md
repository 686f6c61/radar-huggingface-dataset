# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-trained-800-20261225

## Resumen

mrex sovereign-small dialect head wce-s1 trained 800 es un cabezal de clasificación de dialectos árabes en cinco clases (msa, egypt, gulf, levant, magreb) construido sobre el preset small de `SovereignArabicLLM`, un transformer pequeño de 6.638.481 parámetros. Lo desarrolla ExclusiveMoviesOfficial y supone una continuación del checkpoint `mrex-sovereign-small-dialect-wce-s1` (paso 1412), entrenado 800 pasos adicionales sobre el conjunto ArSarcasm-v2 con pérdida cross-entropy balanceada por clase.

El modelo no supera la línea base mayoritaria en exactitud: obtiene 0,4543 frente a 0,7743 del baseline trivial que predice `msa` siempre. Sí supera el baseline en macro-F1 (0,2312 frente a 0,174563) y en macro-F1 de cuatro clases (0,2890 frente a 0,218204), lo que indica que detecta algo de señal en las clases minoritarias aunque con precisión muy baja.

Es relevante como registro de un experimento negativo documentado con rigor: los 800 pasos adicionales mejoraron la exactitud global pero degradaron el recall de gulf de 0,3385 a 0,1584, es decir, movieron el modelo hacia las clases mayoritarias a costa de la minoritaria que sí estaba capturando. El modelo está bajo licencia propietaria de Exclusive Movies Ltd. y no es apto para uso en producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer `SovereignArabicLLM` (preset small) con cabezal de clasificación de 5 clases |
| Parámetros totales | 6.638.481 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de secuencia máxima en entrenamiento |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (dialectos msa, egypt, gulf, levant, magreb) |
| Licencia | propietaria, Exclusive Movies Ltd. (`LICENSE`) |
| Formato de pesos | PyTorch (`state_dict`), tamaño de repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de 6,6 millones de parámetros en el preset small de `SovereignArabicLLM`, con un cabezal de clasificación de texto de cinco clases. El entrenamiento se realizó sobre ArSarcasm-v2 con cross-entropy balanceada por clase para msa, egypt, gulf y levant, y peso 1,0 para magreb (solo 2 filas de test y 4 de dev, no medible). Se usó AdamW con tasa de aprendizaje 3e-4, planificador OneCycle de 800 pasos, batch de 32, secuencias de hasta 64 tokens y semilla 13.

La pérdida del primer batch fue 1,257533, la del último 1,193809 y la media de los últimos 20 batches 0,727268; la propia model card advierte que la diferencia entre el último batch y esa media refleja volatilidad, no convergencia. El autor documenta una prueba de carga con `load_state_dict(..., strict=True)` sin claves faltantes ni inesperadas, y un autotest de reanudación con tensores idénticos tras guardar y recargar.

## Capacidades

- Clasificación de texto en cinco variedades de árabe: msa, egypt, gulf, levant y magreb.
- Salida de probabilidades por clase mediante pipeline de `text-classification`.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Entrada limitada a secuencias cortas (<= 64 tokens en entrenamiento).
- Multilingüismo limitado al árabe y sus dialectos.

## Casos de uso

- Filtrado de corpus dialectales en investigación: el modelo sirve para preetiquetar grandes volúmenes de tuits árabes y priorizar manualmente las instancias con mayor probabilidad de ser dialectales. Su macro-F1 de 0,2312 lo hace útil solo como triaje auxiliar.
- Estudio de sesgo hacia la variedad mayoritaria: permite reproducir el efecto de un entrenamiento prolongado (800 pasos) sobre el recall de clases minoritarias, con métricas antes y después documentadas.
- Evaluación comparativa de cabezales de clasificación: sirve como referencia negativa frente a cabezales más grandes o entrenamientos con muestreo estratificado.
- Detección de gulf con umbral bajo: con precisión de 0,2417 y recall de 0,1584, se puede usar combinado con reglas léxicas en un sistema híbrido donde el falso positivo se revise manualmente.
- Análisis de dialecto en publicaciones de redes sociales con marcado de incertidumbre: para análisis exploratorios donde el coste del error no es crítico.
- Validación de pipelines de data cleaning: el modelo confunde elaborada y sistemáticamente dialectos no-msa con msa, lo que ayuda a decidir si un filtro «solo msa» está eliminando datos útiles.
- Banco de pruebas de regresión: comprobar si futuros checkpoints del mismo preset reproducen las métricas aquí publicadas con seed 13.

## Benchmarks y rendimiento

Datos publicados en la model card sobre ArSarcasm-v2:

| Split | Exactitud (antes → después) | Exactitud mayoritaria | Macro-F1 5 clases (antes → después) | Macro-F1 5 mayoritaria | Macro-F1 4 clases (antes → después) | Macro-F1 4 mayoritaria |
|---|---|---|---|---|---|---|
| dev 1253 | 0,6089 → 0,6656 | 0,6832 | 0,3748 → 0,4189 | 0,162352 | 0,4685 → 0,5236 | 0,202940 |
| test 3000 | 0,3850 → 0,4543 | 0,7743 | 0,2176 → 0,2312 | 0,174563 | 0,2720 → 0,2890 | 0,218204 |

Rendimiento por clase en test (recall y precisión, antes → después):

| Variedad | Ejemplos test | Recall | Precisión |
|---|---|---|---|
| msa | 2323 | 0,3590 → 0,4757 | 0,9368 → 0,8500 |
| egypt | 306 | 0,6732 → 0,6405 | 0,4790 → 0,2121 |
| gulf | 322 | 0,3385 → 0,1584 | 0,2324 → 0,2417 |
| levant | 47 | 0,1277 → 0,2340 | 0,0155 → 0,0195 |
| magreb | 2 | 0 → 0 | no medible |

Con 47 filas de test, la clase levant genera 564 predicciones para acertar 11 (precisión 0,0195), por lo que el autor la reporta como no medible de forma fiable en ambos sentidos. No hay benchmarks de referencia externos (MMLU, HumanEval, GSM8K) al ser un modelo de clasificación.

## Requisitos de hardware

- VRAM: al tratarse de un modelo de ~6,6 M de parámetros, la inferencia cabe holgadamente en CPU y en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: no se especifican; por tamaño funciona en GPU consumer como RTX 3060, RTX 4060 o RTX 4090, e incluso en iGPU con 4 GB.
- Uso en CPU: viable para clasificar lotes moderados con fines exploratorios.
- Opciones de despliegue: PyTorch nativo o el pipeline `text-classification` de Transformers; no se reporta soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; con 6,6 M de parámetros y contexto de 64 tokens debe ser inferior a milisegundos por ejemplo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clases | Métrica destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mrex sovereign-small dialect head wce-s1 (800 pasos) | 6,6 M | <= 64 | 5 (msa, egypt, gulf, levant, magreb) | test acc 0,4543, macro-F1 0,2312 | propietaria Exclusive Movies Ltd. | Hugging Face, privado/limitado |
| mrex sovereign-small dialect head (checkpoint 1412) | 6,6 M | <= 64 | 5 | test acc 0,3850, macro-F1 0,2176 | propietaria Exclusive Movies Ltd. | no disponible como modelo público |
| Baselines mayoritarios | 0 | - | - | test acc 0,7743, macro-F1 0,174563 | - | - |
| Modelos dialectales árabes de terceros (p. ej. MARBERT, CAMeL-BERT) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas numéricas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- **No supera la línea base mayoritaria en exactitud** (0,4543 frente a 0,7743): en la práctica, predecir siempre `msa` gana la métrica global.
- Degrada el recall de gulf (0,3385 → 0,1584) respecto al checkpoint de partida, con precisión apenas mejorada (0,2324 → 0,2417).
- La clase levant es estadísticamente irrelevante: 47 ejemplos de test, precisión 0,0195, 564 predicciones para 11 aciertos.
- La clase magreb no es medible (solo 2 filas de test).
- El modelo no está convergido: la pérdida del último batch (1,193809) frente a la media de los últimos 20 (0,727268) indica volatilidad.
- Riesgo alto de predicción errónea en textos cortos o dialectalmente ambiguos; sin calibración de umbrales.
- Sesgo hacia la clase mayoritaria por el balance de ArSarcasm-v2 (2323 filas msa de 3000 en test).
- Licencia propietaria de Exclusive Movies Ltd.: cualquier uso comercial requiere consultar `LICENSE`; no se menciona permiso de redifusión ni de uso en productos de terceros.
- No hay datos de idiomas idiomáticamente mezclados (árabe-inglés, árabe-francés) ni de código.
- No es apto como componente autónomo de producción sin umbrales de abstención y revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-trained-800-20261225
- Licencia (referenciada en la model card, sin URL pública disponible): fichero `LICENSE` del repositorio
- Paper y repositorio adicionales: no disponibles en la información proporcionada
