# benjaminnigjeh/proteopilot-l01-s6

## Resumen

ProteoPilot L01-S6 es un modelo neuronal para la predicción de intensidades de fragmentos en espectrometría de masas en tándem (MS/MS), desarrollado por el usuario benjaminnigjeh en el marco de la campaña de benchmarking ProteoPilot. A partir de la secuencia de un péptido tríptico, su carga precursora, la energía de colisión y el método de fragmentación, el modelo estima las intensidades relativas de los 174 iones b e y, incluyendo residuos con modificaciones post-traduccionales codificadas en formato ProForma.

Se trata de un híbrido GRU–Transformer de 20.978.710 parámetros, entrenado sobre 19.738.881 espectros de péptidos (PSMs) del corpus Prosit-PTM. El modelo consume la misma codificación de Koina y emite el mismo vector de 174 elementos que el modelo Prosit-PTM publicado, por lo que funciona como una alternativa directa (drop-in) a ese modelo, sin cambios en la interfaz de entrada ni de salida.

Su relevancia práctica radica en que permite generar bibliotecas espectrales sintéticas para péptidos modificados sin disponer de espectros experimentales, algo útil en flujos de proteómica dirigida y en la validación de identificaciones. Conviene destacar que no es el checkpoint oficial de Prosit-PTM: los pesos se entrenaron de forma independiente y el corpus y las tablas de codificación pertenecen a los autores de Prosit-PTM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido GRU–Transformer |
| Parametros totales | 20.978.710 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija: secuencia de péptido de 7 a 30 residuos, carga precursora 1–6, energía de colisión, método de fragmentación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (metadatos del Hub); la entrada es una secuencia de péptidos, no texto natural |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería pytorch) |
| Salida | 174 flotantes por péptido (posición de corte 1–29 × serie y/b × carga de fragmento 1–3) |
| Métodos de fragmentación | CID y HCD |
| Tamaño del repositorio | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un híbrido de GRU y Transformer con 20.978.710 parámetros. Procesa la secuencia del péptido junto con la carga precursora, la energía de colisión normalizada (escala 0–100) y el método de fragmentación. La salida es un vector de 174 valores ordenado por posición de corte (1 a 29), serie (primero y, después b) y carga del fragmento (1, 2, 3), con índice `(position - 1) * 6 + series_index * 3 + charge_index`. La salida de la red no está acotada y puede ser negativa, lo que significa "sin pico"; la clase `Predictor` aplica recorte, máscara y normalización.

El entrenamiento se realizó sobre 19.738.881 PSMs del corpus Prosit-PTM. La partición de evaluación `ms2_holdout` contiene 789.047 PSMs de 42.983 péptidos distintos y no se utilizó ni en entrenamiento ni en selección de modelo. Las modificaciones se codifican con ProForma (`[UNIMOD:n]`) y las tablas de codificación de entrada son trabajo de los autores de Prosit-PTM. Las modificaciones fuera de las tablas curadas de recuento atómico se codifican zero-shot a partir de su composición elemental de Unimod, activando la marca `used_zero_shot_encoding=True` y una advertencia. Los valores de m/z de los fragmentos no son salidas del modelo: se calculan de forma determinista a partir de masas monoisotópicas de residuos y deltas de Unimod.

El checkpoint publicado corresponde a la época 4, seleccionada por la regla pre-registrada de máximo macro spectral angle en el conjunto de desarrollo (0,7852). La época 7 obtuvo una mediana marginalmente superior en el conjunto held-out (0,8660 frente a 0,8647), pero no se utilizó para no seleccionar sobre el conjunto de test.

## Capacidades

- Predicción de intensidades relativas de los 174 iones b e y de péptidos trípticos de 7 a 30 residuos.
- Soporte de modificaciones post-traduccionales mediante notación ProForma con identificadores `[UNIMOD:n]` (por ejemplo, oxidación `M[UNIMOD:35]`, fosforilación `S[UNIMOD:21]`, carbamidometilación `C[UNIMOD:4]`, TMT6plex `K[UNIMOD:737]`).
- Condicionamiento en carga precursora (1–6), energía de colisión normalizada (0–100) y método de fragmentación (CID, HCD).
- Codificación zero-shot de modificaciones ausentes en las tablas curadas, a partir de su composición elemental de Unimod.
- Máscara determinista de fragmentos imposibles calculada a partir de la carga precursora y la longitud del péptido, coherente con la regla usada para generar los objetivos de entrenamiento.
- Cálculo determinista de valores m/z de fragmentos a partir de masas monoisotópicas y deltas de Unimod.
- Normalización de intensidades a máximo 1,0 por espectro y uso de `-1` como centinela para fragmentos inexistentes.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo de regresión numérica específico del dominio de proteómica.

## Casos de uso

- Generación de bibliotecas espectrales sintéticas: el modelo predice intensidades de iones b e y para péptidos modificados sin espectros experimentales, lo que permite construir bibliotecas de referencia para búsquedas dirigidas en experimentos de proteómica.
- Análisis dirigido (PRM/DIA) de péptidos modificados: las intensidades predichas y los m/z deterministas se emplean para seleccionar transiciones y priorizar iones en métodos de adquisición dirigida.
- Reentrenamiento o ajuste de motores de búsqueda: al emitir el mismo vector de 174 valores que Prosit-PTM, puede sustituir a ese modelo como generador de características sin modificar el pipeline existente.
- Validación de identificaciones de péptidos: la comparación entre el espectro observado y el espectro sintetizado proporciona una señal de spectral angle para recalcular o filtrar identificaciones.
- Estudio de modificaciones post-traduccionales: permite explorar cómo influye una modificación concreta en el patrón de fragmentación, útil en investigación de señalización (por ejemplo, fosforilación) y en química de proteínas.
- Evaluación comparativa de modelos de predicción espectral: servir como línea base reproducible dentro de experimentos de benchmarking de proteómica, con métricas y particiones documentadas.
- Prototipado de herramientas de proteómica: la API `Predictor` con `predict()` y `peaks()` facilita integrar la predicción en scripts de análisis y en servicios internos de laboratorio.
- Simulación de experimentos con distintos parámetros de adquisición: al condicionar en energía de colisión y método de fragmentación, permite estimar el efecto de cambiar estos parámetros sobre el patrón de fragmentación antes de un experimento real.

## Benchmarks y rendimiento

| Modelo | Mediana SA | IC 95 % | Media | Espectros con SA ≥ 0,9 |
|---|---|---|---|---|
| L00 baseline | 0,8296 | 0,8245 – 0,8345 | 0,7874 | 20,6 % |
| L01 | 0,8490 | 0,8451 – 0,8530 | 0,8072 | 26,5 % |
| L02 | 0,8587 | 0,8548 – 0,8622 | 0,8162 | 29,3 % |
| L01-S5 | 0,8585 | 0,8544 – 0,8624 | 0,8159 | 30,3 % |
| L01-S6 (este modelo) | 0,8647 | 0,8607 – 0,8687 | 0,8198 | 33,1 % |

La métrica es spectral angle (1 − ángulo espectral normalizado; 1,0 es coincidencia perfecta), agregada como mediana sobre PSMs con un bootstrap a nivel de péptido de 500 réplicas. La evaluación se realizó sobre `ms2_holdout`: 789.047 PSMs de 42.983 péptidos distintos, nunca leídos durante entrenamiento ni selección de modelo.

La comparación primaria pre-registrada, L01-S6 frente a L00 baseline, arroja Δ mediana SA = +0,0351 con IC 95 % [+0,0334, +0,0373] y p = 0,002, con un 76,0 % de péptidos mejorados. El intervalo de confianza excluye el cero. En el conjunto de desarrollo, el macro spectral angle en la selección fue 0,7852 y la mediana a nivel de secuencia en validación fue 0,9149. La época 7 alcanzó una mediana de 0,8660 en held-out, dentro del intervalo de bootstrap de la época publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 20.978.710 parámetros, alrededor de 84 MB en pesos en fp32 y unos 42 MB en fp16/bf16, más las activaciones de la GRU y el Transformer, que dependen de la longitud de la secuencia (hasta 30 residuos).
- GPU recomendadas: el modelo cabe en cualquier GPU con más de 1 GB de memoria; no requiere A100 ni H100. Funciona en GPUs de consumo como RTX 4090, RTX 3090 o incluso tarjetas de gama baja con CUDA.
- Cabe en consumer GPU: sí. También es viable en CPU para volúmenes moderados, dado el reducido tamaño del modelo.
- Opciones de despliegue: el paquete propio `proteopilot_l01s6` (clase `Predictor.from_pretrained(...)` con `device="cuda"` opcional), PyTorch y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son servidores orientados a modelos de lenguaje y no aplican a esta arquitectura.
- Latencia y throughput estimados: no disponible. El modelo procesa péptidos individuales con entradas de hasta 30 residuos; el coste por péptido es bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (mediana SA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteoPilot L01-S6 | 20.978.710 | Péptido 7–30, carga 1–6, CE, CID/HCD | 0,8647 | CC-BY-4.0 | Hugging Face (benjaminnigjeh/proteopilot-l01-s6) |
| Prosit-PTM (modelo de referencia) | No disponible en la información | Misma codificación Koina, salida de 174 valores | No disponible en la información | No disponible en la información | Checkpoint de los autores de Prosit-PTM |
| ProteoPilot L01-S5 | No disponible | Mismo esquema | 0,8585 | No disponible en la información | Campaña ProteoPilot |
| ProteoPilot L01 | No disponible | Mismo esquema | 0,8490 | No disponible en la información | Campaña ProteoPilot |
| ProteoPilot L02 | No disponible | Mismo esquema | 0,8587 | No disponible en la información | Campaña ProteoPilot |
| ProteoPilot L00 baseline | No disponible | Mismo esquema | 0,8296 | No disponible en la información | Campaña ProteoPilot |

Dentro de la campaña ProteoPilot, L01-S6 supera a todos los modelos internos en mediana SA (0,8647 frente a 0,8587 de L02, 0,8585 de L01-S5, 0,8490 de L01 y 0,8296 de L00) y en la proporción de espectros con SA ≥ 0,9 (33,1 % frente a 30,3 % del siguiente mejor). No se dispone de cifras de rendimiento del modelo de referencia Prosit-PTM en la documentación disponible.

## Limitaciones y advertencias

- El modelo solo cubre péptidos trípticos de 7 a 30 residuos, carga precursora 1–6 y fragmentación CID/HCD. Fuera de ese rango sigue devolviendo valores, pero deben considerarse no soportados; `Predictor` emite una advertencia en lugar de rechazar la entrada.
- Las modificaciones fuera de las tablas curadas de recuento atómico se codifican zero-shot desde su composición elemental de Unimod. Es una capacidad real, pero de extrapolación: la precisión en química no vista es sustancialmente inferior a la de modificaciones presentes en entrenamiento, y las predicciones llevan la marca `used_zero_shot_encoding=True` con advertencia.
- Solo predice intensidades: no retención (RT), ni CCS, ni estado de carga.
- Las intensidades son relativas, no absolutas: cada espectro se normaliza a su fragmento más intenso, por lo que no son comparables en magnitud entre espectros.
- Sesgo de instrumento y protocolo: el corpus está dominado por datos Orbitrap HCD. Con otros instrumentos el rendimiento será probablemente peor, aunque esa degradación no se ha cuantificado.
- No modela pérdidas neutras, iones internos, iones inmónicos ni envolventes isotópicas.
- El centinela `-1` marca fragmentos inexistentes para esa carga y longitud; no es una predicción. `SpectrumPrediction.peaks()` los descarta automáticamente.
- No está validado clínicamente: es una herramienta de investigación.
- Licencia CC-BY-4.0: permite uso comercial y adaptación con atribución. El corpus y las tablas de codificación pertenecen a los autores de Prosit-PTM y deben atribuirse; este modelo no es el checkpoint oficial de Prosit-PTM.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es la extrapolación a química no vista y a regímenes fuera del intervalo de entrenamiento.
- Idiomas: la etiqueta del Hub es inglés, pero el modelo no procesa texto natural, sino secuencias de péptidos en notación ProForma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjaminnigjeh/proteopilot-l01-s6
- Prosit-PTM (modelo de referencia de los autores del corpus y de las tablas de codificación): no disponible
- Artículo o blog de la campaña ProteoPilot: no disponible
- Repositorio de código del paquete `proteopilot_l01s6`: no disponible
- Demo o Space asociado: no disponible
