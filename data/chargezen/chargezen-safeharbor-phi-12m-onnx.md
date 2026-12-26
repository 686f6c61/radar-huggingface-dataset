# Chargezen/Chargezen-SafeHarbor-PHI-12M-ONNX

## Resumen

Chargezen-SafeHarbor-PHI-12M-ONNX es un clasificador de texto en ingles desarrollado por Chargezen para detectar fugas de informacion de salud protegida (PHI) segun las 18 categorias del estandar HIPAA Safe Harbor (45 CFR §164.514(b)(2)) y para marcar umbrales de protocolo y analiticas ausentes en notas de derivacion de ensayos clinicos. Se distribuye como grafo ONNX con cuantizacion dinamica INT8 de 18,06 MB, disenado para ejecutarse en una pestana de navegador via onnxruntime-web (WebAssembly) o en estaciones de trabajo aisladas sin salida a red.

El modelo combina un encoder de arquitectura hibrida convolucional y Transformer (11.545.765 parametros totales, 9.911.461 activos sin contar embeddings) con un hook determinista de 8 caracteristicas calculadas (BMI, pack_years, eGFR, HbA1c, ANC, LVEF, washout_days y el escaneo de los 18 identificadores estatutarios). La calibracion se realiza mediante prediccion conforme por division (split-conformal) con alfa = 0,02, lo que ofrece una garantia de tasa de falsos positivos de muestra finita.

Su relevancia actual radica en que permite filtrar PHI y comprobar criterios de elegibilidad localmente en milisegundos, sin enviar las notas a una API externa, antes de entregar el texto desidentificado a un modelo mayor como TrialMatch-HIPAA-4B. Todo el entrenamiento y la evaluacion se hicieron con marcadores sinteticos, sin PHI real de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido: ramas Conv1D dilatadas (dilatacion 1, 2, 4) + 5 capas Transformer Pre-Norm (d_model = 384, 6 cabezas) + proyeccion de vector de 8 caracteristicas calculadas |
| Parametros totales | 11.545.765 |
| Parametros activos | 9.911.461 (no es MoE; dato indicado como parametros activos no-embedding) |
| Longitud de contexto | 160 tokens (entrada [1, 160] int64) |
| Tipos de cuantizacion | Dynamic INT8 (ONNX); tambien FP32 (44,09 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, encoder FP32), con onnx/manifest.json de verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo procesa secuencias de hasta 160 tokens mediante un tokenizador propietario `DomainWordHashTokenizer` de vocabulario 4.096 con 512 cubos de hash FNV-1a de 32 bits, calculado de forma bit-identica en Python y JavaScript (entrenado solo sobre el conjunto de entrenamiento). Sobre las representaciones de token se aplican tres ramas paralelas de Conv1D dilatadas (dilatacion 1, 2 y 4) y cinco capas de self-attention Pre-Norm con d_model = 384 y 6 cabezas. La salida emite pesos normalizados de `token_saliency` para resaltar en la interfaz los tokens sospechosos, ademas de clasificar la nota.

El componente diferencial es el hook determinista de hechos calculados (8 flotantes) que escanea los 18 identificadores de 45 CFR §164.514(b)(2) y calcula BMI, pack_years, eGFR, HbA1c, ANC, LVEF y washout_days, proyectados y fusionados con las representaciones del encoder. Esta fusion resuelve el problema de los clasificadores lexicos (bolsa de palabras, TF-IDF, etc.) que no capturan comparaciones aritmeticas paciente-protocolo.

El entrenamiento y la evaluacion se realizaron en el dataset `Chargezen/TrialMatchSafeHarborBench-2027`; no se especifica el numero de tokens de entrenamiento ni detalles de RLHF/DPO. La calibracion split-conformal se ajusto exclusivamente sobre puntuaciones benignas de validacion (alfa = 0,02, q_hat = 0,0163), logrando de forma empirica una tasa de falsos positivos del 0,00 % en test y una sensibilidad TPR del 99,56 %.

## Capacidades

- Clasificacion multi-clase de notas clinicas con respecto a fuga de PHI (18 categorias HIPAA Safe Harbor) y umbrales de protocolo / analiticas ausentes.
- Escaneo determinista de los 18 identificadores estatutarios de 45 CFR §164.514(b)(2).
- Calculo de hechos clinicos derivados: BMI, pack_years, eGFR, HbA1c, ANC, LVEF, washout_days.
- Salida de pesos de `token_saliency` para resaltado visual en interfaz de usuario.
- Prediccion con calibracion conforme (control de falsos positivos con garantia de muestra finita).
- Ejecucion local en navegador via WebAssembly (onnxruntime-web) sin salida de datos (0 bytes subidos).
- Inferencia en Python con onnxruntime (CPUExecutionProvider).
- Verificacion de integridad por SHA-256 a traves del manifest JSON.
- No soporta tool calling, agentes, vision ni audio (pipeline: text-classification).

## Casos de uso

- Filtrado de PHI en pestanas de admision en navegador: antes de enviar una nota de derivacion a una API externa, el modelo se ejecuta en WebAssembly sobre el texto y marcador, bloqueando la transmision si detecta alguna de las 18 categorias, con 0 bytes saliendo del navegador.
- Estacion de trabajo aislada en ensayos clinicos: se ejecuta localmente en equipos sin red para auditar que las notas desidentificadas cumplen el estandar Safe Harbor antes de incorporarse a un registro de ensayo.
- Deteccion de analiticas ausentes o fuera de umbral: el hook calcula BMI, eGFR, HbA1c, etc., y clasifica si la nota cumple los umbrales numericos del protocolo, algo que un clasificador basado en bolsa de palabras no puede hacer.
- Preseleccion en coordinadores de investigacion: el modelo devuelve saliencia por token para que el coordinador revise rapidamente los fragmentos sospechosos antes de decidir la elegibilidad.
- Etapa previa en un pipeline con un modelo mayor: como paso previo a un modelo LLM local (TrialMatch-HIPAA-4B) que genera justificaciones estructuradas para el clinico, SafeHarbor-PHI-12M filtra fugas y problemas de umbral a coste muy bajo.
- Auditoria de privacidad en registros historicos: se procesan notas de forma masiva y local para clasificar posibles PHI sin subir datos a la nube, usando la licencia Apache 2.0 para desplegar el binario onnx en servidor.
- Integracion en formularios web de reclutamiento: validacion en tiempo real (latencia mediana de 7,84 ms en un hilo en Apple M5 Pro) mientras el usuario completa la nota, sin impacto perceptible en la experiencia.
- Generacion de alertas de cumplimiento para oficiales de privacidad: el modelo clasifica cada nota y emite senales con la confianza calibrada (ECE 0,0143) para priorizar revisiones humanas.

## Benchmarks y rendimiento

Evaluado sobre `TrialMatchSafeHarborBench-2027` (split de test disjunto por NCT, n = 300):

| Metrica | TF-IDF (1-2g) + L2 LogReg | SafeHarbor-PHI-12M FP32 | SafeHarbor-PHI-12M INT8 ONNX |
|---|---:|---:|---:|
| Accuracy (multi-clase) | 69,00 % | 99,33 % | **99,33 %** |
| Macro-F1 | 68,94 % | 99,33 % | **99,33 %** |
| AUROC / AUPRC (hold/flag binario) | 0,8364 / 0,9456 | — | **0,9999 / 1,0000** |
| ECE (10 bins) / Brier | 0,1919 / 0,4715 | — | **0,0143 / 0,0097** |
| q_hat conformal (val, alfa = 0,02) | — | — | 0,0163 (test FPR = 0,00 %, TPR = 99,56 %) |
| Tamano artefacto | — | 44,09 MB | **18,06 MB** |

Mejora frente a la linea base TF-IDF + LogReg: +30,33 puntos porcentuales (IC bootstrap pareado al 95 % [+25,00 %, +35,33 %], McNemar bilateral exacto p = 1,898e-26). Concordancia top-1 con FP32 del 100,00 %. Latencia en Apple M5 Pro, un hilo: p50 = 7,84 ms, p95 = 9,78 ms.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo (~18 MB en INT8, ~44 MB en FP32) se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; puede ejecutarse tambien en GPU via onnxruntime si se desea, pero el diseno es CPU-first.
- Cabe en cualquier dispositivo consumer, incluido movil/navegador via WebAssembly.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider) en Python, onnxruntime-web (WebAssembly) en navegador, y despliegue local en estaciones sin red; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a clasificacion ONNX).
- Latencia medida: p50 = 7,84 ms, p95 = 9,78 ms por ejemplo en Apple M5 Pro con un hilo; throughput no disponible explicitamente, pero se infiere capacidad de >100 inferencias por segundo por hilo.
- Huella de despliegue minima: 18,06 MB de artefacto INT8 + manifest y runtime onnxruntime (~50 MB adicionales tipicos), lo que permite distribuir el binario integrado en una aplicacion web estatica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---:|---:|---|---|
| SafeHarbor-PHI-12M-ONNX (este modelo) | Encoder hibrido Conv1D+Transformer, ONNX INT8 | 11,55 M | 160 tokens | Apache 2.0 | Accuracy 99,33 %, F1 99,33 %, ECE 0,0143, 18,06 MB |
| TF-IDF (1-2g) + L2 LogisticRegression | Clasificador lexico lineal | no es red neuronal | bolsa de palabras | — | Accuracy 69,00 %, F1 68,94 %, ECE 0,1919 |
| TrialMatch-HIPAA-4B | LLM (se menciona en la card como paso posterior) | ~4B | no disponible | no disponible | Usado para justificaciones estructuradas tras el filtrado; sin metricas en la info |
| Otros detectores PHI / NLP clinico | no disponible en la informacion proporcionada | — | — | — | Sin datos comparables |

No se dispone de benchmarks publicados de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico regulado ni un sistema de diagnostico; es un auxilio de preseleccion e auditoria de flujo HIPAA Safe Harbor.
- No se han usado PHI reales de pacientes en entrenamiento o evaluacion; todos los objetivos de redaccion son marcadores sinteticos segun 45 CFR §164.514(b)(2). El rendimiento sobre texto real puede diferir.
- Un clinico licenciado o responsable de IRB debe verificar la elegibilidad final y la desidentificacion.
- Entrenado y evaluado solo en ingles; no soporta castellano ni otros idiomas.
- Contexto limitado a 160 tokens, insuficiente para notas clinicas largas sin segmentar.
- Evaluacion en test con solo n = 300 filas, por lo que las metricas tienen margen de generalization no cuantificado fuera de la muestra; los intervalos de confianza se dan solo para la diferencia frente a la linea base.
- El tokenizador hash FNV-1a con 512 cubos puede producir colisiones de tokens en textos fuera de dominio, lo que puede degradar ligeramente la precision en casos reales.
- Aunque la calibracion split-conformal asegura control de FPR en la distribucion de validacion/test, no hay garantia distribucional bajo cambios de dominio o si la composicion de notas varia.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales para uso comercial mas alla de mantener avisos de licencia; aun asi, debe cumplirse con normativas HIPAA/GDPR al procesar datos reales.
- No tiene soporte de tool calling ni de agentes; no debe esperarse generacion de texto ni razonamiento.
- Riesgo de falsos negativos en identificadores no representados en el conjunto sintetico (variantes de nombres, codigos raros, formatos de fecha poco comunes).
- La prediccion es una senal auxiliar: no debe usarse como unica verificacion de desidentificacion en entornos regulados.
- No se especifican sesgos poblacionales ni de fecha/formato, pero al tratarse de un dataset sintetico del proveedor, el rendimiento en datos de distintos centros o paises no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/Chargezen/Chargezen-SafeHarbor-PHI-12M-ONNX
- Hoja de ruta y notebook: `notebooks/quickstart_colab.ipynb` (en el repositorio de Hugging Face)
- Demo en navegador (Space): https://huggingface.co/spaces/Chargezen/Clinical-Trial-Eligibility-and-HIPAA-Scrubber
- Articulo tecnico de Chargezen: https://chargezen.com/blog/clinical-trial-eligibility-hipaa-scrubber-macbook-mlx
- Pagina de producto Chargezen: https://chargezen.com/one
- Dataset: `Chargezen/TrialMatchSafeHarborBench-2027`
- Referencia normativa citada: 45 CFR §164.514(b)(2)
