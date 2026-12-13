# jacobkmcpherson/muriverse

## Resumen

MuriVerse es un modelo de regresión tabular publicado en Hugging Face por jacobkmcpherson que predice la semivida farmacocinética reportada de péptidos tras una dosis intravenosa en ratón o rata. No es un modelo de lenguaje ni una red neuronal profunda: es un ensamble de pesos iguales de tres regresores clásicos (regresión ridge, un SVR con kernel RBF y un XGBoost poco profundo) sobre 71 características derivadas del SMILES de la molécula completa, la especie animal y algunas condiciones del estudio.

El modelo aborda un problema concreto de descubrimiento de fármacos: estimar de forma aproximada cuánto tiempo circula un péptido en roedores, a partir únicamente de su estructura química y del contexto experimental. Su utilidad declarada es la priorización exploratoria por ranking dentro de la especie y la vía estudiadas, no la estimación de exposición ni la selección de dosis.

Se distribuyen dos versiones. `postaudit` es la versión por defecto y final, ajustada sobre 178 registros intravenosos confirmados mediante una auditoría de fuentes primarias. `shipped` es la versión pre-auditoría del artículo, ajustada sobre 213 registros etiquetados como intravenosos, de los cuales 37 resultaron discordantes con su fuente; se conserva sin cambios para reproducir los resultados previos. El modelo tiene un MAE en validación cruzada de 0,550 log10 h y no se ha establecido beneficio prospectivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamble de pesos iguales: regresión ridge + SVR con kernel RBF + XGBoost poco profundo sobre 71 características |
| Parámetros totales | no disponible (modelos clásicos de regresión; no se reporta recuento de parámetros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantización | no disponible (no aplica a modelos clásicos serializados con joblib) |
| Idiomas soportados | no disponible (no procesa texto libre; acepta SMILES y variables categóricas) |
| Licencia | MIT |
| Formato de pesos | joblib (según etiquetas del repositorio); el código de uso menciona también safetensors entre las dependencias |
| Pipeline | tabular-regression |
| Tamaño del repositorio | 0,0 GB |
| Entradas | SMILES de la molécula completa, especie (`mouse`/`rat`), vía (`iv`), y variables opcionales de condiciones del estudio |
| Variable objetivo | log10 de la semivida reportada en horas |
| Versiones | `postaudit` (por defecto) y `shipped` (pre-auditoría) |

## Arquitectura y entrenamiento

El modelo es un ensamble de tres regresores entrenados sobre 71 columnas de características. Estas incluyen descriptores fisicoquímicos calculados a partir del SMILES, anotaciones categóricas de contexto del estudio (método de ensayo, matriz de muestra, cepa, sexo, clase de formulación, clase de extremo N y C, topología, quiralidad, modificación de ingeniería) y la especie animal. La predicción final es la media de los tres miembros del ensamble. No emplea representaciones de secuencia ni embeddings de lenguaje: la model card indica que embeddings congelados de ESM-2 y PeptideCLM rindieron por debajo de estas 71 columnas con este tamaño de cohorte cuando se retuvieron familias homólogas, aunque no descarta mejoras con representaciones adaptadas a la tarea y entrenadas con más datos.

El conjunto de entrenamiento de la versión `shipped` son 213 registros etiquetados como intravenosos; la versión `postaudit` usa 178 registros tras una auditoría de fuentes primarias. La auditoría clasificó los 213 registros originales en 170 verificados en el texto completo de la fuente primaria, 3 verificados solo en el resumen, 3 con valor confirmado pero sin vía intravenosa declarada, 9 con valor de base de datos no respaldado por la fuente y 28 contradichos por la fuente; las dos últimas categorías suman los 37 registros discordantes (17 %). La etiqueta objetivo es la semivida reportada por la fuente, que en 180 de los 213 registros pre-auditoría no especifica la fase de semivida, por lo que no está garantizado que sea una semivida de eliminación terminal. No se menciona RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo tabular.

## Capacidades

- Predicción de semivida circulante reportada (horas) tras dosis intravenosa en ratón o rata a partir del SMILES de la molécula completa.
- Salida en escala log10 y en horas, con lista de advertencias asociadas a la predicción.
- Acepta variables de contexto del estudio: dosis en mg/kg, clase de ingeniería, topología, quiralidad, matriz de muestra, método de ensayo, cepa, sexo, clase de formulación y clases de extremo N y C.
- Validación de niveles categóricos: `allowed_values()` lista los niveles aceptados y un nivel no visto durante el entrenamiento provoca un error salvo que se pase `strict=False`.
- Soporte de dos versiones del modelo (`postaudit` y `shipped`) para reproducibilidad.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento; no es un modelo generativo y no emite etiquetas think.
- Capacidad de ranking débil entre moléculas bajo las mismas condiciones, limitada a través de descriptores, anotación y clases terminales.

## Casos de uso

- Priorización exploratoria de una librería de péptidos en fase temprana: dado un conjunto de SMILES y la especie de interés, el modelo ordena los candidatos por semivida predicha para decidir qué moléculas merecen un ensayo farmacocinético real, asumiendo que solo sirve como ranking grueso.
- Triaje previo a experimentación in vivo: antes de comprometer recursos en estudios intravenosos en ratón o rata, se filtran los péptidos con semivida predicha muy baja o muy alta para concentrar el esfuerzo en la franja de interés.
- Análisis de sensibilidad de condiciones de estudio: variando método de ensayo, matriz de muestra o clase de formulación se puede explorar cómo cambia la predicción, sabiendo que el método de ensayo es la característica individual de mayor influencia (aumento del MAE de 0,074 log10 h al permutarla, IC 95 % 0,046 a 0,101).
- Reproducción de resultados de investigación: la versión `shipped` permite replicar los números pre-auditoría del artículo, mientras que `postaudit` sirve para comparar el efecto de la auditoría de etiquetas sobre las predicciones.
- Documentación de curación de datos farmacocinéticos: el ledger de verificación de etiquetas y el modelo post-auditoría pueden usarse como referencia metodológica en proyectos que necesiten auditar datos de semivida extraídos de literatura.
- Detección de inconsistencias en bases de datos: comparar las predicciones del modelo con valores reportados en bases de datos puede señalar registros sospechosos, dado que la auditoría encontró un 17 % de registros discordantes con la fuente primaria.
- Exploración docente o de prototipado en quimioinformática: el modelo es ligero (repositorio de 0,0 GB, dependencias de RDKit y scikit-learn) y se puede ejecutar en portátil para demostrar pipelines de regresión tabular aplicados a farmacocinética.

## Benchmarks y rendimiento

La model card reporta un MAE en validación cruzada de 0,550 log10 h para el modelo final. También aporta resultados de importancia por permutación con validación cruzada: el método de ensayo es la característica individual más influyente (aumento del MAE de 0,074 log10 h, IC 95 % 0,046 a 0,101) y ningún descriptor fisicoquímico individual supera 0,011. El contexto de estudio por sí solo alcanza una Spearman ρ = 0,347 y, junto con los descriptores fisicoquímicos, ρ = 0,522.

| Métrica | Valor |
|---|---|
| MAE en validación cruzada (modelo final) | 0,550 log10 h |
| Importancia por permutación: método de ensayo | +0,074 MAE (IC 95 % 0,046 a 0,101) |
| Importancia por permutación: mejor descriptor fisicoquímico | ≤ 0,011 MAE |
| Spearman ρ, solo contexto de estudio | 0,347 |
| Spearman ρ, contexto + descriptores fisicoquímicos | 0,522 |
| Registros de entrenamiento (`shipped`) | 213 |
| Registros de entrenamiento (`postaudit`) | 178 |
| Registros discordantes en la auditoría | 37 de 213 (17 %) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo es un ensamble de regresores clásicos serializados con joblib y no requiere GPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. No se reportan aceleraciones con A100, H100 ni RTX 4090.
- Cabe en cualquier ordenador de consumo: el repositorio ocupa 0,0 GB y las dependencias principales son RDKit, scikit-learn, XGBoost, numpy y pandas.
- Opciones de despliegue: importación directa del módulo `muriverse_halflife` incluido en el repositorio, descarga con `snapshot_download` de `huggingface_hub`, o uso de la demo alojada en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de predicción de semivida de péptidos en roedores a partir de SMILES. La model card menciona como referencia embeddings congelados de ESM-2 y PeptideCLM, que obtuvieron peor rendimiento que las 71 columnas tabulares con este tamaño de cohorte y retención de familias homólogas, pero no se aportan cifras concretas de esos modelos ni de otras alternativas.

| Modelo | Tipo | Entrada | Licencia | Rendimiento reportado |
|---|---|---|---|---|
| MuriVerse (`postaudit`) | Ensamble ridge + SVR + XGBoost | SMILES + especie + condiciones | MIT | MAE 0,550 log10 h (CV) |
| MuriVerse (`shipped`) | Ensamble ridge + SVR + XGBoost | SMILES + especie + condiciones | MIT | no disponible de forma independiente en la información |
| ESM-2 (embedding congelado) | Representación de proteínas | Secuencia | no disponible | por debajo del modelo tabular en este cohorte |
| PeptideCLM (embedding congelado) | Representación de péptidos | Secuencia | no disponible | por debajo del modelo tabular en este cohorte |

## Limitaciones y advertencias

- El modelo es una ayuda de ranking grueso, no un estimador de exposición: una predicción individual no debe usarse para elegir dosis ni un calendario de muestreo.
- No se ha establecido beneficio prospectivo; el rendimiento se limita a validación cruzada sobre datos retrospectivos.
- La etiqueta objetivo es la semivida reportada por la fuente, que en 180 de 213 registros pre-auditoría no especifica la fase, por lo que no está garantizado que sea una semivida de eliminación terminal.
- El modelo se ajustó solo con registros intravenosos. Otras vías se aceptan pero se marcan con advertencia: tras una dosis extravascular la pendiente terminal puede reflejar absorción en lugar de eliminación (cinética flip-flop), y los valores subcutáneos están desplazados aproximadamente medio orden logarítmico y no son fiables.
- El ranking entre moléculas es débil: dos péptidos distintos bajo las mismas condiciones solo difieren por descriptores, anotación y clases terminales, por lo que no debe usarse para elegir entre análogos cercanos.
- El método de ensayo es la característica individual más influyente, lo que sugiere que parte de la señal predictiva procede del contexto del estudio y no solo de la estructura molecular.
- El 17 % de los registros originales resultaron discordantes con su fuente primaria; la versión `shipped` los incluye y solo debe usarse para reproducir resultados pre-auditoría.
- Un nivel categórico no visto durante el entrenamiento provoca un error salvo que se pase `strict=False`, en cuyo caso sus columnas quedan a cero y la predicción puede degradarse silenciosamente.
- Licencia MIT: permite uso comercial, pero la advertencia de uso previsto (no usar para dosis ni muestreo) sigue siendo aplicable en producción.
- No se reportan sesgos demográficos ni lingüísticos por no tratar texto ni datos personales; el sesgo relevante es de cobertura experimental (especies, cepas y condiciones representadas en el conjunto de entrenamiento).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de extrapolación no advertida fuera del dominio químico y experimental cubierto por los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacobkmcpherson/muriverse
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/jacobkmcpherson/muriverse
- Repositorio GitHub del proyecto: https://github.com/JacobKMcPherson/MuriVerse
- Commit de la revisión publicada: https://github.com/JacobKMcPherson/MuriVerse/commit/b0c1cf2fa35468001c353cf0326f17d33d795d81
- Artículo: manuscrito en preparación (ver sección Citation de la model card); no disponible enlace público en la información proporcionada.
