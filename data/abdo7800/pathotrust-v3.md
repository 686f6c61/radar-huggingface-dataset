# abdo7800/pathotrust-v3

## Resumen

PathoTrust v3 es un prototipo de investigación de IA médica orientado a la fiabilidad de clasificadores en histopatología. No es un modelo de lenguaje ni una red neuronal entrenada desde cero: es un sistema de confianza y validación construido sobre un clasificador congelado de la versión v2 (backbone Phikon-v2 con cabeza MLP) que opera sobre 9 clases de tejido del dataset NCT-CRC-HE-100K y su conjunto de test externo CRC-VAL-HE-7K. El repositorio publica los artefactos de producción de la v3 (`heads.joblib`, `refs.npz`, `manifest.json`) junto con informes, código y resultados, pero no incluye los pesos del backbone ni los datos.

El problema que aborda es cuándo *no* confiar en un clasificador médico: calibración, incertidumbre, detección de distribución fuera de dominio (OOD), fidelidad de explicaciones y triaje con revisión humana. La v3 mejora el sistema de confianza alrededor del mismo modelo congelado: reduce la tasa de revisión humana en CRC-VAL del 54,01 % al 40,17 % manteniendo la captura de errores (380/380), añade monitorización de deriva de distribución y un servicio desplegable con FastAPI y Streamlit. Es relevante ahora porque documenta de forma explícita y auditable los fallos típicos de los sistemas de confianza en producción (calibración que se degrada bajo deriva, métricas no significativas, sesgos por clase) y ofrece una implementación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes: backbone Phikon-v2 (ViT) congelado + cabeza MLP; el repo v3 contiene únicamente los artefactos de producción (`heads.joblib`, `refs.npz`, `manifest.json`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (`heads.joblib`), NumPy (`refs.npz`), JSON (`manifest.json`); el backbone v2 reside en otro repositorio |

## Arquitectura y entrenamiento

El sistema se compone de un backbone Phikon-v2 congelado que extrae características de parches (tiles) histopatológicos y una cabeza MLP que produce la clasificación en 9 clases (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM). Sobre esa base, la v3 añade una "trust engine" con 7 señales y una decisión de 4 vías, predicción conformal, detección de deriva mediante KNN, explicabilidad y monitorización en producción. Los datos de referencia son NCT-CRC-HE-100K (100 000 tiles de entrenamiento) y CRC-VAL-HE-7K (7 180 tiles de test externo bloqueado).

Los detalles de entrenamiento del backbone no se publican en este repositorio; el modelo v2 está congelado y la v3 se presenta como un programa de 10 pasos ejecutado en orden y condicionado a una comprobación de integridad de datos. Entre los hallazgos técnicos documentados: la calibración isotónica ajustada en calibración resulta perjudicial bajo deriva (NLL en CRC-VAL 0,728 frente a 0,246 con temperatura); la predicción conformal dividida falla (cobertura 0,8914 en val y 0,633 en CRC-VAL) y se recomienda APS aleatorizado con alfa=0,05; y el detector de deriva KNN(k=10) alcanza AUROC 0,886, mientras que la energía no sirve como detector (0,483). Se detectó y corrigió un bug real en la construcción de conjuntos conformales (prefijo hasta alcanzar el umbral en lugar de inversión exacta de la puntuación) y otro en la métrica de faiss (L2 por defecto en lugar de producto interno, que provocaba 973/1000 cambios de decisión).

## Capacidades

- Clasificación de parches histopatológicos en 9 clases de tejido colorrectal.
- Estimación de incertidumbre y calibración por temperatura.
- Detección de distribución fuera de dominio (OOD) y monitorización de deriva por lotes con KNN(k=10).
- Predicción conformal con conjuntos de predicción calibrados (APS aleatorizado recomendado).
- Triaje con revisión humana: decisión de 4 vías que separa casos fiables de casos a revisar.
- Explicabilidad: Integrated Gradients, oclusión de parches y atención de ViT (Grad-CAM se rechaza correctamente porque el backbone no tiene capas Conv2d).
- Análisis de errores por clase (por ejemplo, confusión STR-MUS que representa el 65,5 % de los errores en CRC-VAL).
- Servicio de producción con API FastAPI y panel Streamlit, con verificación de hashes sha256 de los artefactos cargados.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Triaje de casos en laboratorio de anatomía patológica: el motor de confianza decide qué parches requieren revisión humana, reduciendo la carga del patólogo del 54,01 % al 40,17 % en CRC-VAL sin perder errores (380/380 capturados). Adecuado porque está diseñado explícitamente para human-in-the-loop.
- Monitorización de deriva en producción: el monitor por lotes alerta en 28/28 lotes de CRC-VAL con un 2,6 % de falsas alarmas (1/39 lotes de val). Útil para detectar cambios de escáner, tinción o población antes de que degraden las predicciones.
- Auditoría de calibración de clasificadores médicos: el repositorio documenta que la calibración se colapsa bajo deriva (ECE 0,04141 frente a 0,00094 en val) y que la isotónica empeora; sirve como referencia metodológica para validar modelos propios.
- Integración en pipelines de control de calidad: el servicio FastAPI con verificación de sha256 permite desplegar el sistema con garantías de integridad de artefactos, evitando servir descargas corruptas o incorrectas.
- Priorización de errores específicos por clase: el análisis muestra que las confusiones STR-MUS son 249/380 errores en CRC-VAL y que STR->MUS es "confiadamente errónea" (confianza 1,0000, entropía 0), mientras que MUS->STR es incierta. Permite diseñar reglas de revisión dirigidas a la clase STR.
- Evaluación de explicabilidad en modelos de visión médica: los métodos implementados (Integrated Gradients, oclusión, atención ViT) y el protocolo congelado sirven para auditar qué regiones del parche impulsan la decisión.
- Investigación en predicción conformal aplicada a medicina: los resultados comparan APS aleatorizado frente a conformal dividido y documentan coberturas y tamaños de conjunto en val y CRC-VAL, útiles como línea base reproducible.

## Benchmarks y rendimiento

| Metrica | v2 (congelada) | v3 | Notas |
|---|---|---|---|
| Exactitud CRC-VAL | 0,9447 | 0,9471 | Diferencia dentro del ruido |
| Macro F1 CRC-VAL | 0,924 | no disponible | — |
| Tasa de revision CRC-VAL | 54,01 % | 40,17 % | 994 casos menos; 380/380 errores capturados; 0 % de error en casos fiables |
| Tasa de revision val | 9,35 % | 3,35 % | 10/10 errores capturados |
| ECE val / CRC-VAL | 0,00094 / 0,04141 | no disponible | La calibracion se colapsa bajo deriva |
| AUROC deteccion de deriva KNN(k=10) | no disponible | 0,886 | Frente a Mahalanobis 0,779 (DeLong z=49,9) y energia 0,483 |
| Monitor por lotes | no disponible | 28/28 lotes CRC-VAL, 1/39 val (2,6 % falsas alarmas) | — |
| Tiempo por informe | 349 ms | 7,2 ms | 46,8x; por lotes 2,48 ms/muestra a B=1024 (7,37x); HNSW(ef=128) 0,86 ms/muestra (21,3x) con 2/1000 cambios en CRC-VAL |
| Cobertura conformal (alpha=0,1 corregido) | no disponible | val 0,9990 / tamano 1,001; CRC-VAL 0,9579 / 1,034 | Conformal dividido falla: val 0,8914, CRC-VAL 0,633 |
| F1 clase STR | 0,6853 | 0,620 [0,578, 0,659] | Excluye el valor de v2 |
| NLL CRC-VAL con isotonica vs temperatura | no disponible | 0,728 vs 0,246 | La isotonica perjudica bajo deriva |
| AURC val (MI) | no disponible | 4,36e-06 | La ventaja no sobrevive a intervalos de confianza |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio ocupa 0,4 GB, pero el backbone Phikon-v2 congelado se aloja en otro repositorio y su huella no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el sistema es un clasificador de parches con ViT y debería ser ligero, pero no se publican mediciones de VRAM.
- Opciones de despliegue: servicio propio con FastAPI y Streamlit, con carga de artefactos desde Hugging Face Hub (`hf_hub_download`, subcarpeta `production/artifacts`) o desde un directorio local mediante la variable de entorno `PATHOTRUST_ARTIFACTS_DIR`. Verificación de integridad por sha256 contra `production/config.yaml`.
- Latencia y throughput: 7,2 ms por informe en modo rápido exacto (frente a 349 ms con KNN exacto); 2,48 ms por muestra en lotes de 1024; 0,86 ms por muestra con HNSW(ef=128) y 2/1000 cambios de decisión en CRC-VAL. El cálculo KNN representaba 321 ms de los 349 ms del informe original.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PathoTrust v3 | Sistema de confianza sobre clasificador histopatologico (Phikon-v2 + MLP) | no disponible | no disponible | Exactitud CRC-VAL 0,9471; revision 40,17 %; AUROC deriva 0,886 | Apache 2.0 | Hugging Face (`abdo7800/pathotrust-v3`) |
| PathoTrust v2 | Clasificador histopatologico congelado (Phikon-v2 + MLP) | no disponible | no disponible | Exactitud CRC-VAL 0,9447; macro F1 0,924; revision 54,01 % | no disponible en esta ficha | Hugging Face (`abdo7800/pathotrust-phikon2-mlp-v2`) |
| Alternativas externas (otros clasificadores histopatologicos) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible comparaciones con modelos externos de la misma categoría.

## Limitaciones y advertencias

- Es un prototipo de investigación, no un dispositivo médico; no debe usarse para diagnóstico clínico sin validación regulatoria.
- No hay identificadores de paciente ni de portaobjetos, por lo que no puede afirmarse un intervalo de confianza a nivel de paciente y la independencia entre particiones no puede determinarse: val permanece optimista.
- La calibración se degrada bajo deriva (ECE 0,04141 en CRC-VAL frente a 0,00094 en val) y la calibración isotónica ajustada en calibración perjudica el rendimiento bajo deriva (NLL 0,728 frente a 0,246).
- La clase STR está desplazada: su F1 en v3 es 0,620 [0,578, 0,659], que excluye el 0,6853 de v2; las confusiones STR-MUS concentran el 65,5 % de los errores en CRC-VAL.
- El conformal dividido no mantiene la cobertura (0,8914 en val, 0,633 en CRC-VAL); solo el APS aleatorizado con corrección de auditoría se recomienda.
- No se pudieron obtener números de explicabilidad histológica porque no son accesibles los tiles originales; los métodos se validaron solo sobre mocks (19/19 tests).
- El experimento de corrupción de imagen quedó bloqueado por falta de imágenes sin procesar.
- La energía es redundante como señal de confianza (+2,65 puntos de revisión sin capturas únicas) y la confianza no aporta nada; solo KNN resulta indispensable (su eliminación pierde 12/380 errores en CRC-VAL).
- La ventaja de la información mutua (MI) en AURC en val no sobrevive a los intervalos de confianza y no se mantiene bajo deriva.
- El repositorio no contiene el modelo v2 ni los datos; depende de otro repositorio y de descargas verificadas por hash.
- No se documentan sesgos demográficos ni de adquisición más allá de la deriva observada entre val y CRC-VAL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdo7800/pathotrust-v3
- Modelo v2 congelado: https://huggingface.co/abdo7800/pathotrust-phikon2-mlp-v2
