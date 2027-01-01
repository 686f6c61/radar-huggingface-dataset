# benjaminnigjeh/proteopilot-l01-s6

## Resumen

ProteoPilot L01-S6 es un modelo de predicción de intensidades de fragmentos MS/MS para péptidos trípticos, incluidos péptidos con modificaciones postraduccionales (PTM). Lo desarrolla el autor de Hugging Face benjaminnigjeh en el marco de la campaña de benchmarking ProteoPilot, y predice los 174 iones b e y de un péptido a partir de su secuencia, la carga del precursor, la energía de colisión y el método de fragmentación (CID o HCD).

Se trata de un híbrido GRU-Transformer de 20.978.710 parámetros, entrenado sobre 19.738.881 PSMs del corpus Prosit-PTM. Su relevancia práctica es que consume exactamente la misma codificación de entrada que Koina y emite el mismo vector de 174 dimensiones que el modelo de intensidades Prosit-PTM publicado, por lo que funciona como sustituto directo (drop-in) sin cambios de interfaz.

No es el checkpoint oficial de Prosit-PTM: los pesos se entrenaron de forma independiente en esta campaña. En el conjunto de test independiente `ms2_test` (3.003.623 PSMs sobre 190.916 péptidos distintos) alcanza una similitud espectral (SA) mediana de 0,9109, frente a 0,8686 del baseline L00 reproducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido GRU-Transformer |
| Parametros totales | 20.978.710 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de secuencia de péptido de 7 a 30 residuos |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (metadato de la model card); la entrada es secuencia de péptido en formato ProForma |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería PyTorch) |

Otros datos relevantes de la ficha del Hub: pipeline `other`, 86 descargas, 2 likes, tamaño del repositorio 0,5 GB, creado el 2026-12-29 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

El modelo es un híbrido GRU-Transformer de 20.978.710 parámetros. Consume la misma codificación de entrada que Koina y el modelo Prosit-PTM, y produce un vector de 174 flotantes por péptido. El orden del vector es: posición de corte 1 a 29 × serie (y, b) × carga del fragmento (1, 2, 3), con índice `(position - 1) * 6 + series_index * 3 + charge_index`, con y antes que b. La salida cruda de la red no está acotada en ninguna dirección; un valor negativo significa "sin pico". El módulo `Predictor` aplica recorte, máscara y normalización máxima a 1,0 dentro de cada espectro. El valor `-1` actúa como centinela para fragmentos inexistentes según la carga del precursor y la longitud del péptido; la máscara se calcula con esa misma regla, de modo que la máscara servida y la usada en la puntuación coinciden por construcción. Los valores m/z de los fragmentos son un cálculo químico determinista a partir de masas monoisotópicas estándar y deltas de Unimod; no son salidas aprendidas.

El entrenamiento se realizó sobre 19.738.881 PSMs del corpus Prosit-PTM, con péptidos de 7 a 30 residuos, carga de precursor de 1 a 6 y fragmentación CID y HCD. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni la composición detallada del dataset. La campaña publica seis checkpoints congelados: L00 (3.627.644 parámetros, arquitectura baseline de Prosit-PTM reproducida desde inicialización aleatoria), L01 (13.444.886, híbrido GRU-Transformer), L02 (21.096.177, Fragment-Aware Transformer), L01_S5 (20.978.710, GRU-Transformer con hiperparámetros optimizados), L01_S6 (20.978.710, modelo de producción seleccionado, época 4, el predeterminado) y L01_S6_e7 (20.978.710, checkpoint final de producción, época 7). Todos se entrenaron en esta campaña; ninguno es el checkpoint depositado de Prosit-PTM.

## Capacidades

- Predicción de intensidades relativas de los 174 iones b e y de un péptido tríptico.
- Soporte de modificaciones postraduccionales mediante notación ProForma con deltas de Unimod: `M[UNIMOD:35]` (oxidación), `S[UNIMOD:21]` (fosforilación), `C[UNIMOD:4]` (carbamidometilación), `K[UNIMOD:737]` (TMT6plex), entre otras.
- Condicionamiento por carga del precursor (1 a 6), energía de colisión normalizada en escala 0 a 100 y método de fragmentación (CID, HCD).
- Manejo explícito de fragmentos imposibles mediante máscara calculada a partir de carga y longitud, con valor centinela `-1`.
- Cálculo determinista de m/z de fragmentos a partir de masas monoisotópicas y deltas de Unimod.
- Compatibilidad directa con la codificación de Koina y el vector de salida de Prosit-PTM, sin adaptador de interfaz.
- Paquete `proteopilot_l01s6` con `Predictor` y `ModelHub` para carga perezosa y en caché de los seis checkpoints.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso conversacional; el modelo es un regresor especializado, no un modelo de lenguaje generativo.

## Casos de uso

- Reidentificación y validación de espectros en proteómica basada en datos: generar el espectro teórico de un péptido candidato con sus modificaciones y compararlo con el espectro experimental mediante similitud espectral, lo que permite puntuar candidatos en motores de búsqueda tipo Andromeda o MSFragger.
- Búsqueda de péptidos modificados (open search): predecir espectros de péptidos con fosforilación, oxidación o marcaje TMT y refinar la asignación de PTM en experimentos de enriquecimiento.
- Predicción de bibliotecas espectrales para DIA: construir bibliotecas in silico para péptidos ausentes en bibliotecas experimentales, con energías de colisión ajustadas a las del método de adquisición (CID o HCD).
- Validación cruzada de motores de búsqueda: usar la SA mediana predicha frente a observada como criterio independiente para descartar identificaciones ambiguas con PSMs de baja puntuación.
- Análisis de reproducibilidad y control de calidad instrumental: comparar la similitud espectral de un lote de adquisición con los espectros teóricos del modelo para detectar deriva en el método de fragmentación o en la energía de colisión.
- Diseño y control de métodos LC-MS/MS: evaluar el efecto de la energía de colisión normalizada (0-100) sobre el patrón de fragmentación de péptidos diana antes de fijar el método en instrumentos de tipo Q-Exactive o Orbitrap.
- Investigación comparativa de arquitecturas: usar `ModelHub` para obtener y reproducir las métricas de L00, L01, L02, L01_S5, L01_S6 y L01_S6_e7 bajo la misma partición de test y el mismo protocolo de bootstrap.

## Benchmarks y rendimiento

Métrica principal: similitud espectral (1 − ángulo espectral normalizado; 1,0 es coincidencia perfecta), mediana sobre PSMs con bootstrap de 500 réplicas agrupado por péptido. Partición independiente `ms2_test`: 3.003.623 PSMs sobre 190.916 péptidos distintos, no leída durante entrenamiento ni selección. `ms2_holdout` (789.047 PSMs) es una partición distinta y no intercambiable con `ms2_test`.

| Modelo | Parametros | Mediana SA (ms2_test) | >= 0,9 | Delta vs L00 | Mediana SA (ms2_holdout) |
|---|---|---|---|---|---|
| L00 | 3.627.644 | 0,8686 [0,8679; 0,8696] | 34,1 % | — | 0,8296 |
| L01 | 13.444.886 | 0,8905 [0,8899; 0,8913] | 44,6 % | +0,0219 | 0,8490 |
| L02 | 21.096.177 | 0,8939 [0,8933; 0,8946] | 46,4 % | +0,0252 | 0,8587 |
| L01-S5 | 20.978.710 | 0,9033 [0,9027; 0,9040] | 51,9 % | +0,0346 | 0,8585 |
| L01-S6 | 20.978.710 | 0,9109 [0,9104; 0,9116] | 56,7 % | +0,0422 | 0,8647 |
| L01-S6 ep7 | 20.978.710 | 0,9150 [0,9145; 0,9156] | 59,0 % | +0,0464 | 0,8660 |

Comparación primaria preregistrada, L01-S6 frente al baseline L00 en `ms2_test`: delta de mediana SA = +0,0422, IC 95 % [+0,0419; +0,0426], p = 0,002, con mejora en el 83,7 % de los PSMs. En la comparación confirmatoria preregistrada sobre `ms2_holdout`, L01-S6 alcanza 0,8647 frente a 0,8296 del baseline (delta = +0,0351, IC 95 % [+0,0334; +0,0373], p = 0,002). No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 20.978.710 parámetros en FP32 son unos 84 MB de pesos; en FP16/BF16, unos 42 MB. El repositorio ocupa 0,5 GB porque aloja los seis checkpoints.
- GPU recomendadas: no se documentan GPU específicas. Por tamaño de modelo, la inferencia es viable en cualquier GPU con varios cientos de MB de VRAM libre, incluidas consumer como RTX 4090, RTX 3090, RTX 4080 o superiores; el `Predictor` admite `device="cuda"`.
- Cabe en GPU consumer: sí, por el tamaño de los pesos (del orden de decenas de MB); no se detalla el pico de memoria por lotes.
- Opciones de despliegue: PyTorch y safetensors con el paquete `proteopilot_l01s6` (`Predictor.from_pretrained` y `ModelHub`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, coherente con un modelo especializado no generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteoPilot L01-S6 | 20.978.710 | Péptido de 7-30 residuos; salida de 174 iones | SA mediana 0,9109 en `ms2_test` | CC BY 4.0 | Hugging Face, repositorio público |
| Prosit-PTM (checkpoint publicado) | No disponible | Codificación Koina; salida de 174 iones | No disponible en esta información | No disponible en esta información | Checkpoint de los autores originales |
| ProteoPilot L00 (baseline reproducido) | 3.627.644 | Péptido de 7-30 residuos; salida de 174 iones | SA mediana 0,8686 en `ms2_test` | CC BY 4.0 | Publicado en el mismo repositorio |
| ProteoPilot L01-S6 ep7 | 20.978.710 | Péptido de 7-30 residuos; salida de 174 iones | SA mediana 0,9150 en `ms2_test` | CC BY 4.0 | Publicado en el mismo repositorio |

El modelo es un sustituto directo del checkpoint publicado de Prosit-PTM, pero su rendimiento relativo frente a ese checkpoint oficial no se reporta en la información disponible; la única comparación publicada es frente al baseline L00 reproducido por el propio autor. Todos los modelos comparables son variantes de la misma campaña.

## Limitaciones y advertencias

- No es el checkpoint oficial de Prosit-PTM: los pesos se entrenaron de forma independiente. El corpus de entrenamiento y las tablas de codificación de entrada pertenecen a los autores de Prosit-PTM; para el modelo de referencia debe usarse el suyo.
- La salida cruda de la red no está acotada; si se llama a la red directamente sin `postprocess.build_mask` / `apply_mask` ni normalización, aparecerán valores negativos y sentinelas `-1` que no son predicciones de intensidad.
- El centinela `-1` se usa para fragmentos imposibles; debe filtrarse antes de calcular métricas (el método `peaks()` de `SpectrumPrediction` ya lo elimina).
- Las intensidades están normalizadas al máximo 1,0 dentro de cada espectro: no son intensidades absolutas comparables entre experimentos.
- Los m/z de los fragmentos son cálculos químicos deterministas, no predicciones; los errores de masa dependen de las masas monoisotópicas y de los deltas de Unimod empleados.
- Rango evaluado limitado: péptidos de 7 a 30 residuos y carga de precursor de 1 a 6; no hay evidencia de comportamiento fuera de ese rango.
- Métodos de fragmentación soportados: CID y HCD únicamente; no se documenta ETD, EThcD ni UVPD.
- Las particiones `ms2_test` y `ms2_holdout` no son intercambiables: un número de una no puede compararse con el de la otra.
- No hay datos de sesgos, tasas de alucinación ni comportamiento multilingüe; el modelo no es generativo y su riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir espectros poco realistas para péptidos o PTM fuera de la distribución del corpus Prosit-PTM.
- Licencia CC BY 4.0: permite uso comercial y modificación con atribución obligatoria y sin garantías. La atribución debe cubrir tanto al autor de este checkpoint como a los autores del corpus y las tablas de codificación de Prosit-PTM y Unimod.
- Metadato de idioma "en": la entrada es secuencia de péptido, no texto natural; no hay implicaciones multilingües documentadas.
- El modelo se publicó en diciembre de 2026 con 86 descargas y 2 likes; no consta validación independiente externa más allá de las particiones de la propia campaña.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjaminnigjeh/proteopilot-l01-s6
- Paper, blog, repositorio de código o demostraciones adicionales: no disponibles más allá de la model card enlazada.
