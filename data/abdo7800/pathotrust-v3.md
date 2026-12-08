# abdo7800/pathotrust-v3

## Resumen

PathoTrust v3 es un programa de investigación (no un modelo nuevo) que se construye sobre el modelo congelado PathoTrust v2, un clasificador de histopatología compuesto por un backbone Phikon-v2 y una cabeza MLP. El repositorio v3 no contiene pesos ni datos: aloja código, informes y ficheros de resultados que documentan diez pasos de mejora centrados en el sistema de confianza alrededor del clasificador, no en el clasificador en sí. El modelo congelado v2 vive en un repositorio separado.

El problema que aborda es la fiabilidad de un clasificador médico en producción: cuándo no confiar en una predicción, cómo detectar cambios de distribución, cómo calibrar sin dañar el rendimiento bajo shift y cómo enrutar casos a revisión humana con el menor coste posible. Trabaja sobre NCT-CRC-HE-100K (100.000 tiles) y CRC-VAL-HE-7K (7.180 tiles de test externo bloqueado) con 9 clases histológicas (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM).

La relevancia del v3 está en sus resultados operativos: reduce la tasa de revisión humana en CRC-VAL del 54,01% al 40,17% manteniendo la captura de errores (380/380) y un 0% de error entre casos fiables, y acelera la generación de un informe único de 349 ms a 7,2 ms. Es un prototipo de investigación, no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT Phikon-v2 + cabeza MLP (clasificador de tiles histopatológicos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (este repositorio no contiene pesos; el modelo v2 está en repo separado) |

## Arquitectura y entrenamiento

El sistema se compone de un backbone Phikon-v2 (ViT preentrenado en histopatología) que extrae embeddings de cada tile, seguido de una cabeza MLP que produce la clasificación en 9 clases. Sobre ese clasificador congelado, el programa v3 construye un motor de confianza con 7 señales y una decisión de 4 vías, además de predicción conformal, detección de shift por KNN, análisis de fidelidad de explicaciones y un servicio de producción FastAPI + Streamlit.

Los datos de entrenamiento son NCT-CRC-HE-100K (100.000 tiles) y la evaluación externa usa CRC-VAL-HE-7K (7.180 tiles). No se dispone de información sobre número de tokens (no aplica), composición detallada del dataset más allá de las 9 clases, ni sobre RLHF/DPO. El paso 1 de integridad documenta 0 duplicados exactos, 0 IDs de imagen compartidos y 0 pares casi duplicados con coseno > 0,99; existe una zona gris de 20 pares entre splits (0,037%). La disyunción por portaobjetos no puede determinarse, por lo que la validación se mantiene optimista. Entre las innovaciones destacables: predicción conformal APS aleatorizada con corrección de auditoría, detección de shift mediante KNN(k=10) y una ruta rápida exacta más HNSW aproximado verificado para el cálculo de vecinos.

## Capacidades

- Clasificación de tiles histopatológicos en 9 clases (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM).
- Calibración y estimación de incertidumbre por muestra, con señales de entropía, confianza, margen, energía y KNN.
- Detección de out-of-distribution y de shift de distribución a nivel de lote (KNN k=10, AUROC 0,886; monitor de lotes con 28/28 alertas en CRC-VAL y 2,6% de falsas alarmas).
- Predicción conformal con cobertura garantizada (APS aleatorizada, alpha=0,05 recomendado; cobertura CRC-VAL 0,9649).
- Triaje a revisión humana con regla de conteo de 4 vías y 7 señales.
- Explicabilidad: Integrated Gradients, oclusión por parches y atención ViT (Grad-CAM rechaza correctamente ViT por no tener Conv2d); validado sobre mocks, sin números reales de histología por falta de tiles crudos.
- Servicio de producción versionado (FastAPI + Streamlit) con 31/31 tests y monitores enlazados a los umbrales de detección de shift.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión, no un modelo generativo.

## Casos de uso

- Triaje en laboratorio de anatomía patológica: el motor de confianza enruta solo el 40,17% de los casos CRC-VAL a revisión humana (frente al 54,01% de v2) capturando 380/380 errores, lo que reduce la carga del patólogo sin sacrificar seguridad.
- Monitorización de deriva en producción: el detector KNN(k=10) alerta sobre 28/28 lotes desplazados con 2,6% de falsas alarmas, adecuado para disparar reentrenamiento o revisión cuando cambia la fuente de imágenes.
- Control de calidad con conjuntos conformales: el uso de APS aleatorizada con alpha=0,05 permite construir conjuntos de predicción con cobertura empírica del 96,49% en test externo, útil para auditar decisiones automatizadas.
- Análisis de errores por clase: el paso 8 identifica que los intercambios STR-MUS suponen el 65,5% de los errores (249/380), lo que guía la recolección de datos o el ajuste de la cabeza para esas clases.
- Servicio de inferencia de baja latencia: con 7,2 ms por informe único y 2,30 ms por muestra en lote, encaja en un microservicio FastAPI que atienda peticiones concurrentes de clasificación de tiles.
- Auditoría estadística de un sistema médico: el protocolo de validación (intervalos de confianza, ablaciones, comparación de calibradores) sirve como plantilla para evaluar otros clasificadores clínicos antes de desplegarlos.
- Selección de calibrador bajo shift: los resultados muestran que la calibración isotónica daña el rendimiento bajo shift (NLL CRC-VAL 0,728 frente a 0,246 con temperature scaling), lo que informa la elección de calibrador en producción.

## Benchmarks y rendimiento

| Metrica | v2 (congelado) | v3 | Notas |
|---|---|---|---|
| Accuracy CRC-VAL | 0,9447 | 0,9471 | Dentro del ruido; IC 0,94708 [0,94150, 0,95209] |
| Macro F1 CRC-VAL | 0,924 | no disponible | — |
| Tasa de revisión CRC-VAL | 54,01% | 40,17% | 994 casos menos |
| Tasa de revisión val | 9,35% | 3,35% | — |
| Errores capturados CRC-VAL | 397/397 | 380/380 | — |
| Error entre casos fiables | 0% | 0% | Cota superior exacta Clopper-Pearson 0,086% |
| ECE val | 0,00094 | no disponible | — |
| ECE bajo shift | 0,04141 | no disponible | — |
| Latencia informe único | 349 ms | 7,2 ms | 46,8x |
| Throughput por lote | 2,48 ms/muestra (B=1024) | 7,37x exacto; 21,3x con HNSW | 2/1.000 flips con HNSW(ef=128) |
| AUROC detección shift (KNN k=10) | — | 0,886 | Frente a Mahalanobis 0,779, DeLong z=49,9 |
| Cobertura conformal APS alpha=0,1 | — | val 0,9990 / CRC-VAL 0,9579 | Split conformal falla (0,8914 / 0,633) |
| F1 clase STR | 0,6853 | 0,620 [0,578, 0,659] | Excluye el valor de v2 |
| ECE clase STR bajo shift | — | 0,241 | MUS 0,228 |

## Requisitos de hardware

- No se especifican requisitos de VRAM en la información disponible; al tratarse de un ViT Phikon-v2 más una MLP, el consumo depende del tamaño del backbone, que no se documenta.
- GPU recomendadas: no disponible. El servicio se validó en modo embedding (FastAPI + Streamlit) con latencias de 12,4 ms p50 por informe único y 2,30 ms por muestra en lote, sin detallar el hardware empleado.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: servicio FastAPI + Streamlit versionado como `pathotrust-v3-production-1.0.0`, con 31/31 tests; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: informe único 7,2 ms (ruta rápida exacta), 12,4 ms p50 en servicio; lote 2,48 ms/muestra a B=1024 exacto y 0,86 ms/muestra con HNSW(ef=128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PathoTrust v3 | no disponible (Phikon-v2 + MLP) | no aplica | Accuracy CRC-VAL 0,9471; revisión 40,17%; AUROC shift 0,886 | no disponible | Repo de código y resultados (sin pesos) |
| PathoTrust v2 | no disponible (Phikon-v2 + MLP) | no aplica | Accuracy CRC-VAL 0,9447; revisión 54,01%; ECE shift 0,04141 | no disponible | Pesos en repo separado |
| Phikon-v2 (backbone) | no disponible | no aplica | no disponible en esta ficha | no disponible | Repo público de Hugging Face |

No se dispone de datos de otros clasificadores histopatológicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación, no dispositivo médico: no debe usarse para diagnóstico clínico sin validación regulatoria.
- El repositorio v3 no contiene pesos ni datos; para inferencia hay que acudir al repo del modelo v2 congelado.
- La disyunción por portaobjetos no puede determinarse (no hay IDs de paciente ni de portaobjetos), por lo que la validación es optimista y no puede reclamarse un intervalo de confianza a nivel de paciente.
- La calibración se degrada bajo shift (ECE 0,04141 frente a 0,00094 en val) y la calibración isotónica es activamente perjudicial bajo shift (NLL 0,728 frente a 0,246 con temperature scaling).
- La clase STR está desplazada por completo: F1 0,620 [0,578, 0,659], que excluye el valor de v2 (0,6853); los intercambios STR-MUS son el 65,5% de los errores, con errores STR→MUS confiadamente incorrectos (confianza 1,0000, entropía 0).
- La ventaja de información mutua (MI) en AURC de val no es significativa y no se sostiene con intervalos de confianza; solo KNN resulta indispensable como señal (eliminarla pierde 12/380 errores CRC-VAL); la energía es redundante y la confianza no aporta.
- No hay números de explicabilidad en histología real porque no se pudieron recuperar tiles crudos; las explicaciones solo se validaron sobre mocks.
- El experimento de corrupción de imagen quedó bloqueado por falta de imágenes crudas.
- Existe una discrepancia menor entre promediado de probabilidades y de logits en reglas de ensemble (19 muestras CRC-VAL; accuracy 0,94708 frente a 0,94624).
- Licencia no disponible: no puede confirmarse el uso comercial.
- No soporta texto, tool calling ni agentes; cualquier aplicación fuera de clasificación de tiles histopatológicos queda fuera de su alcance.

## Enlaces

- Repositorio v3: https://huggingface.co/abdo7800/pathotrust-v3
- Modelo v2 congelado: https://huggingface.co/abdo7800/pathotrust-phikon2-mlp-v2
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repos de código o demos.
