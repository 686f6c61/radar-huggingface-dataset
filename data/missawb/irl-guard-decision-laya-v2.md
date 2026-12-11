# MissawB/irl-guard-decision-laya-v2

## Resumen

IRL Guard decision model v2 es un modelo de clasificación de texto en francés, especializado en la toma de decisiones estructuradas para moderación de directos IRL (in real life). Lo desarrolla MissawB como fine-tune del modelo base `convaiinnovations/laya-multilingual`, una arquitectura Laya de 322 millones de parámetros. A partir de un estado JSON que describe la situación (charta del canal en lenguaje natural, categoría del stream, modo domicilio y elementos vistos en pantalla), el modelo responde a tres preguntas tipadas: acción (emitir, difuminar o pausar), riesgo y gravedad, devolviendo probabilidades calibradas.

El modelo resuelve un problema concreto de los sistemas de moderación en directo: transformar reglas escritas libremente por el creador en decisiones operativas con baja tasa de fuga (casos sensibles que se emiten por error). Su relevancia radica en que funciona en CPU sin servidor, mediante el paquete `laya`, lo que lo convierte en una alternativa ligera a los modelos generativos más grandes que el mismo autor emplea en modo combinado con reglas deterministas.

La ficha refleja un modelo de nicho, con 3 descargas y sin likes, publicado en octubre de 2026 y actualizado una semana después. No debe confundirse con un LLM generativo: es un clasificador de decisiones con salida estructurada y probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (modelo base convaiinnovations/laya-multilingual), ajustado para clasificación de texto |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Libreria | laya |
| Tamano del repositorio | 0.7 GB |
| Dataset de ajuste | MissawB/irl-guard-decisions-v2 |
| Modelo base | convaiinnovations/laya-multilingual |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, un transformer de 322 millones de parámetros, y se ajusta mediante fine-tuning supervisado sobre el dataset `MissawB/irl-guard-decisions-v2`. La tarea no es generación libre, sino predicción estructurada: dado un `state` en JSON, el modelo produce tres salidas tipadas (acción, riesgo y gravedad) con probabilidades calibradas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles.

La innovación principal es el enfoque de decisión estructurada con calibración explícita: el autor reporta ECE (expected calibration error) bajo, lo que permite usar las probabilidades como umbral operativo. Además, el modelo está diseñado para combinarse con reglas deterministas (modo combinado), donde la decisión más protectora prevalece, reduciendo la tasa de fuga. El modelo no procesa imágenes: solo texto leído por OCR, objetos detectados y metadatos del estado.

## Capacidades

- Clasificación de decisiones estructuradas: acción (emitir, difuminar, pausar), riesgo y gravedad a partir de un estado JSON.
- Interpretación de chartas de canal en lenguaje natural, incluyendo reglas escritas libremente.
- Manejo de contexto de stream: categoría, modo domicilio y elementos vistos en pantalla.
- Salida con probabilidades calibradas (ECE reportado entre 0.034 y 0.186 según el conjunto de evaluación).
- Ejecución en CPU sin servidor mediante el paquete `laya` de Python.
- Integración en modo combinado con reglas deterministas para reducir fugas.
- No soporta tool calling, agentes multi-paso, visión ni audio de forma nativa.
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Moderación de directos IRL en tiempo real: el modelo recibe el estado del stream (OCR, objetos detectados, charta) y decide si emitir, difuminar o pausar, con latencia apta para CPU.
- Aplicación de chartas personalizadas de creadores: traduce reglas escritas en lenguaje natural a decisiones operativas, algo que las reglas fijas no cubren.
- Despliegue en entornos sin GPU: al ejecutarse con el paquete `laya` en CPU, permite moderación local en máquinas modestas o en el borde de la red.
- Segunda opinión en pipelines combinados: se usa junto a reglas deterministas, donde la decisión más protectora prevalece, para reducir la fuga en casos sensibles.
- Clasificación de riesgo y gravedad: permite priorizar revisiones humanas según la gravedad estimada, en lugar de tratar todos los avisos por igual.
- Filtrado previo a revisión manual: descarta casos claramente seguros y escala solo los dudosos, reduciendo la carga de moderadores.
- Prototipado rápido de sistemas de guardia para comunidades francófonas: la licencia Apache 2.0 y el tamaño reducido facilitan experimentación y adaptación.

## Benchmarks y rendimiento

Los resultados provienen de la model card del autor, evaluados sobre 1.000 casos por conjunto. Se comparan distintas aproximaciones; las columnas son precisión de acción, F1 macro, tasa de fuga, ECE y coste medio por decisión.

Chartas vistas:

| Aproximación | Acción | F1 macro | Fuga | ECE | Coste medio |
|---|---|---|---|---|---|
| siempre-difundir | 44.9 % | 0.207 | 100.0 % | 0.551 | 8.48 |
| reglas | 39.3 % | 0.334 | 21.1 % | 0.607 | 3.17 |
| xgboost | 50.1 % | 0.502 | 16.5 % | 0.080 | 2.30 |
| laya (bruto) | 40.7 % | 0.314 | 55.9 % | 0.289 | 5.59 |
| laya-ft-v2 (este modelo) | 80.1 % | 0.797 | 3.8 % | 0.072 | 0.73 |
| qwen-ft-v2 | 99.3 % | 0.993 | 0.2 % | 0.005 | 0.02 |
| combine-laya-v2 | 66.7 % | 0.671 | 1.1 % | 0.192 | 0.72 |
| combine-qwen-v2 | 78.8 % | 0.793 | 0.0 % | 0.210 | 0.25 |

Chartas no vistas:

| Aproximación | Acción | F1 macro | Fuga | ECE | Coste medio |
|---|---|---|---|---|---|
| siempre-difundir | 40.5 % | 0.192 | 100.0 % | 0.595 | 9.34 |
| reglas | 44.5 % | 0.407 | 21.2 % | 0.555 | 3.27 |
| xgboost | 45.9 % | 0.458 | 24.2 % | 0.138 | 3.11 |
| laya (bruto) | 34.2 % | 0.275 | 47.6 % | 0.297 | 5.54 |
| laya-ft-v2 (este modelo) | 74.3 % | 0.740 | 6.2 % | 0.034 | 1.11 |
| qwen-ft-v2 | 97.3 % | 0.972 | 2.2 % | 0.017 | 0.23 |
| combine-laya-v2 | 67.9 % | 0.679 | 2.0 % | 0.115 | 0.87 |
| combine-qwen-v2 | 83.2 % | 0.830 | 1.5 % | 0.159 | 0.33 |

Chartas escritas a mano:

| Aproximación | Acción | F1 macro | Fuga | ECE | Coste medio |
|---|---|---|---|---|---|
| siempre-difundir | 36.9 % | 0.180 | 100.0 % | 0.631 | 8.31 |
| reglas | 53.1 % | 0.462 | 20.4 % | 0.469 | 2.52 |
| xgboost | 46.0 % | 0.441 | 59.6 % | 0.281 | 4.83 |
| laya (bruto) | 40.5 % | 0.295 | 44.7 % | 0.274 | 4.58 |
| laya-ft-v2 (este modelo) | 55.0 % | 0.553 | 47.4 % | 0.186 | 3.90 |
| qwen-ft-v2 | 79.1 % | 0.805 | 29.2 % | 0.187 | 2.21 |
| combine-laya-v2 | 66.8 % | 0.657 | 13.3 % | 0.167 | 1.60 |
| combine-qwen-v2 | 78.8 % | 0.792 | 6.7 % | 0.199 | 0.80 |

## Requisitos de hardware

- El modelo tiene 321,9 millones de parámetros y el repositorio pesa 0,7 GB, por lo que la inferencia en CPU es viable sin GPU.
- VRAM estimada: en fp32, unos 1,3 GB; en fp16, unos 0,65 GB; en cuantización de 8 bits, unos 0,35 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede alojarlo con holgura; también A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer y en CPU; el autor destaca su uso en CPU sin servidor.
- Despliegue: el paquete `laya` de Python es la vía documentada. No se han publicado integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor reporta un coste medio por decisión de 0,73 a 3,90 según el conjunto, pero no especifica unidades ni condiciones de medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acción (chartas vistas) | F1 macro | Fuga | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| laya-ft-v2 (este modelo) | 321,9 M | no disponible | 80.1 % | 0.797 | 3.8 % | Apache 2.0 | Hugging Face |
| qwen-ft-v2 | no disponible (Qwen3.5-2B) | no disponible | 99.3 % | 0.993 | 0.2 % | no disponible | uso interno del proyecto IRL Guard |
| xgboost | no disponible | no disponible | 50.1 % | 0.502 | 16.5 % | no disponible | no disponible |
| reglas deterministas | no aplica | no aplica | 39.3 % | 0.334 | 21.1 % | no aplica | no disponible |

La comparación se limita a las aproximaciones evaluadas por el autor en la model card. Qwen v2 supera a este modelo en precisión y fuga sobre chartas sintéticas, pero en chartas escritas a mano su fuga sube al 29,2 %, por lo que el autor lo usa en modo combinado. No se dispone de datos de otros clasificadores de moderación comparables.

## Limitaciones y advertencias

- Solo admite francés; no hay soporte multilingüe declarado.
- El modelo decide a partir de un estado JSON (texto OCR, objetos detectados, charta, contexto): no ve la imagen directamente.
- Las chartas no vistas son variaciones de plantillas del entrenamiento; una charta redactada libremente por un creador es más difícil y degrada el rendimiento (fuga del 47,4 % en chartas escritas a mano).
- En modo individual, la fuga en chartas escritas a mano es alta (47,4 %); el autor recomienda usarlo combinado con reglas deterministas, lo que la reduce al 13,3 %.
- Riesgo de alucinación en el sentido de decisiones erróneas con alta confianza; la calibración ECE es buena en chartas sintéticas (0,034-0.072) pero empeora en chartas manuales (0,186).
- Licencia Apache 2.0: permite uso comercial, pero no se documentan sesgos específicos ni evaluaciones de equidad.
- Modelo de nicho con 3 descargas y sin likes; no hay validación externa ni comunidad que lo respalde.
- No se especifican requisitos de contexto, cuantizaciones soportadas ni latencias medidas, lo que dificulta planificar producción.
- El pipeline es text-classification, no generación: no debe esperarse texto libre ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MissawB/irl-guard-decision-laya-v2
- Dataset de ajuste: https://huggingface.co/datasets/MissawB/irl-guard-decisions-v2
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Paquete laya en PyPI: https://pypi.org/project/laya/
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
