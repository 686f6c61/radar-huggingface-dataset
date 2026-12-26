# Chargezen/Chargezen-GAAPDrift-12M-ONNX

## Resumen

Chargezen-GAAPDrift-12M-ONNX es un clasificador de texto en ingles especializado en la deteccion de inconsistencias en notas al pie de formularios SEC 10-K y en datos XBRL. Lo desarrolla Chargezen y se distribuye como modelo ONNX cuantizado en INT8 de 18,01 MB, pensado para ejecutarse en navegador (WebAssembly) o en CPU local sin enviar informacion financiera pre-publicacion a servicios externos.

El modelo resuelve un problema concreto de los equipos de auditoria y FP&A: los clasificadores puramente lexicos (TF-IDF + regresion logistica) no pueden distinguir entre una nota contable correcta y una con una discrepancia aritmetica de 45 puntos basicos, porque la redaccion superficial es casi identica. Para ello combina un encoder de convolucion dilatada con atencion (11.533.477 parametros, 9.911.461 activos sin embeddings) con una rama determinista de 8 caracteristicas aritmeticas XBRL y un umbral de calibracion conformal.

Es relevante ahora porque demuestra que un modelo de ~12M de parametros puede alcanzar 1,0000 de Macro-F1 y 1,0000 de AUROC de anomalias en el benchmark SecFootnoteForensicsBench-2027 con una latencia p50 de 6,073 ms en un solo hilo de CPU, lo que habilita cribado local de borradores de 10-K con garantias de tasa de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer con convolucion dilatada (3 ramas Conv1D con dilation 1, 2, 4) y 5 capas de self-attention pre-norm; rama adicional MLP de 8 caracteristicas XBRL |
| Parametros totales | 11.533.477 |
| Parametros activos | 9.911.461 (sin contar embeddings) |
| Longitud de contexto | 128 tokens por parrafo |
| Tipos de cuantizacion | Dynamic INT8 (exportacion ONNX); se menciona variante FP32 de 44,05 MB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, 18,01 MB) con manifiesto SHA-256 en onnx/manifest.json |

## Arquitectura y entrenamiento

El modelo, denominado internamente ChargezenDomainEncoder11M, es un encoder de tipo Transformer con d_model = 384 y 6 cabezas de atencion, en el que las 5 capas de self-attention pre-norm se combinan con 3 ramas de convolucion 1D dilatada (dilation = 1, 2, 4) que capturan dependencias locales en la redaccion contable. Incorpora ademas un mecanismo de saliencia de tokens (attentive token saliency) y una rama MLP sobre 8 caracteristicas calculadas de forma determinista a partir de los hechos XBRL: discrepancy_bps_norm, arithmetic_mismatch_flag, non_gaap_addback_ratio, loss_to_profit_flip_flag, non_gaap_marker_flag, rev_rec_or_commitment_flag, going_concern_or_restatement_flag y composite_forensic_risk.

El tokenizador es un DomainWordHashTokenizer entrenado solo en la fase de entrenamiento, con vocabulario de 4.096 entradas y 512 cubetas de hash FNV-1a disenadas para coincidir bit a bit con JavaScript en el navegador. Los datos de entrenamiento y evaluacion provienen de Chargezen/SecFootnoteForensicsBench-2027, construido con datos publicos de la API companyfacts de la SEC (EDGAR XBRL, dominio publico de EE. UU.) de mas de 40 registrantes y parrafos reales de notas al pie del Item 8 de formularios 10-K extraidos de TeraflopAI/SEC-EDGAR (Apache-2.0). No se menciona en la informacion disponible si hubo RLHF, DPO u otro ajuste por preferencias. La calibracion se realiza mediante split-conformal sobre 72 divulgaciones GAAP limpias del conjunto de validacion, con alpha = 0,02 y q_hat = 0,0125.

## Capacidades

- Clasificacion de parrafos de notas al pie de formularios SEC 10-K en ingles, detectando discrepancias entre la prosa y las cifras XBRL.
- Verificacion aritmetica determinista de line items contables (Revenues, CostOfGoodsAndServicesSold, ResearchAndDevelopmentExpense, SellingGeneralAndAdministrativeExpense, OperatingIncomeLoss, NetIncomeLoss, ShareBasedCompensation, DepreciationDepletionAndAmortization, NetCashProvidedByUsedInOperatingActivities) con evaluacion en puntos basicos.
- Deteccion de senales cualitativas: ajustes non-GAAP, cambios de perdida a beneficio, marcas non_gaap, compromisos o reconocimiento de ingresos, dudas de empresa en funcionamiento (going concern) y reexpresiones.
- Salida con probabilidad calibrada y umbral conformal para acotar la tasa de falsos positivos.
- Ejecucion local en CPU y en navegador via ONNX Runtime y WebAssembly, sin egress de datos.
- Paridad top-1 del 100,00% entre la version FP32 y la version Dynamic INT8.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito segun la informacion disponible.
- La saliencia de tokens permite senalar que fragmento del parrafo motiva la alerta.

## Casos de uso

- Cribado previo a la presentacion de borradores de 10-K: el equipo de auditoria pasa cada parrafo de nota al pie por el modelo en local antes del filing y revisa solo los fragmentos marcados, con una latencia p50 de 6,073 ms por parrafo y sin enviar informacion sensible fuera de la organizacion.
- Verificacion de reconciliacion aritmetica de segmentos: el hook determinista de 8 caracteristicas compara los subtotales XBRL con las cifras declaradas en la prosa y marca desviaciones en puntos basicos, algo que los clasificadores lexicos no pueden hacer.
- Deteccion de non-GAAP addbacks y cambios de signo en resultados: la rama MLP evalua non_gaap_addback_ratio y loss_to_profit_flip_flag para alertar de presentaciones que requieren revision de la direccion financiera.
- Revision de notas de going concern y reexpresiones: el modelo detecta marcas textuales y las combina con el riesgo forense compuesto para priorizar parrafos de mayor criticidad en la cola de revision.
- Flujo FP&A en navegador: mediante la demo WebAssembly (Space SEC-10K-Footnote-Forensics-and-XBRL-Reconciler), un analista puede cargar parrafos en el navegador y obtener alertas con umbral calibrado, sin instalar infraestructura.
- Integracion en pipelines de auditoria continua: la salida del modelo puede alimentar una generacion estructurada de informes mediante Chargezen/Chargezen-10K-Forensics-4B-GGUF para redactar el informe de revision.
- Filtrado previo a revision humana en procesos de due diligence: al procesar cientos de notas por segundo en un solo hilo (162,0 divulgaciones/s en Apple M5 Pro), el modelo actua como primera capa de triaje sobre conjuntos grandes de filings.
- Verificacion de integridad en la distribucion: el manifiesto SHA-256 de onnx/manifest.json permite confirmar en tiempo de carga que los pesos INT8 no han sido manipulados antes de ejecutarlos.

## Benchmarks y rendimiento

Resultados publicados en la informacion disponible sobre el split de test de SecFootnoteForensicsBench-2027:

| Modelo / variante | Accuracy | Macro-F1 | Anomaly AUROC | Anomaly AUPRC | 10-Bin ECE | Brier | Tamano | p50 / p95 (M5 Pro, 1 hilo) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TF-IDF (1-2g) + L2 LogisticRegression (C=0.25) | 0,8750 | 0,8925 | 0,8455 | 0,9100 | 0,1417 | 0,2595 | no disponible | no disponible |
| Chargezen-GAAPDrift-12M-ONNX (FP32) | 1,0000 | 1,0000 | no disponible | no disponible | no disponible | no disponible | 44,05 MB | no disponible |
| Chargezen-GAAPDrift-12M-ONNX (Dynamic INT8) | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,0125 | 0,0002 | 18,01 MB | 6,073 ms / 7,642 ms |

Otros datos reportados por el autor:

- Mejora de accuracy frente a TF-IDF de +12,50 puntos porcentuales, con intervalo de confianza bootstrap pareado al 95% de [+8,59%, +16,80%] y McNemar exacto p = 4,657e-10.
- Calibracion split-conformal (alpha = 0,02) sobre 72 divulgaciones GAAP limpias de validacion: q_hat = 0,0125, con una tasa empirica de falsos positivos en test de 0,0000 y recall de 1,0000.
- Throughput de 162,0 divulgaciones por segundo en un hilo en Apple M5 Pro.
- Paridad top-1 del 100,00% entre FP32 e INT8.

## Requisitos de hardware

- Con 11,5M de parametros y un fichero ONNX INT8 de 18,01 MB, el modelo cabe en cualquier CPU moderna y en memoria de movil o navegador; la inferencia en CPU es el modo objetivo declarado.
- No se han publicado requisitos de VRAM para GPU; en FP32 el fichero de 44,05 MB implicaria un uso de memoria despreciable en cualquier GPU consumer.
- GPU recomendadas: no disponible (el autor no documenta despliegue en GPU).
- Despliegue: ONNX Runtime con CPUExecutionProvider y WebAssembly; el Space de Hugging Face sirve como ejemplo de ejecucion en navegador.
- Latencia y throughput: 6,073 ms p50 y 7,642 ms p95 por parrafo de hasta 128 tokens en un hilo de Apple M5 Pro; 162,0 divulgaciones por segundo.
- No hay dependencia de llama.cpp, vLLM ni Ollama, al ser un modelo ONNX de clasificacion y no un generador de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Chargezen-GAAPDrift-12M-ONNX (INT8) | 11,53M totales / 9,91M activos | 128 tokens | 1,0000 | 1,0000 | Apache-2.0 | ONNX en Hugging Face |
| Chargezen-GAAPDrift-12M-ONNX (FP32) | 11,53M / 9,91M | 128 tokens | 1,0000 | 1,0000 | Apache-2.0 | ONNX en Hugging Face (44,05 MB) |
| TF-IDF (1-2g) + L2 LogisticRegression (C=0.25) | no disponible | no disponible | 0,8750 | 0,8925 | no disponible | Baseline descrito en la model card |
| Chargezen/Chargezen-10K-Forensics-4B-GGUF | 4B | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (uso complementario para generacion de informes) |

Nota: la comparativa con otros modelos de clasificacion financiera no esta disponible porque la informacion proporcionada solo incluye el baseline TF-IDF y el modelo generador complementario del mismo autor.

## Limitaciones y advertencias

- El modelo trabaja sobre parrafos individuales de hasta 128 tokens en ingles y no procesa linkbases XBRL multipagina ni el documento 10-K completo; los parrafos marcados estan pensados para disparar revision humana, no para decidir de forma autonoma.
- Los resultados de 1,0000 de Macro-F1 y 1,0000 de AUROC proceden de un benchmark propio del autor (SecFootnoteForensicsBench-2027) con pocos datos de validacion (72 divulgaciones limpias); la generalizacion a otros registrantes, sectores o formatos de filing no esta documentada.
- El umbral conformal q_hat = 0,0125 se calibro con alpha = 0,02 sobre una muestra pequena, por lo que la garantia de falsos positivos puede degradarse si la distribucion de entrada cambia.
- No hay informacion sobre sesgos de genero, raza o sector, ni sobre comportamiento con texto no ingles; el modelo solo declara soporte de ingles.
- Riesgo de alucinacion: al ser un clasificador, la salida es una etiqueta y una probabilidad; sin embargo, la rama aritmetica depende de que las 8 caracteristicas XBRL se calculen correctamente aguas arriba, por lo que errores en los hechos extraidos pueden propagarse.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de origen (EDGAR XBRL y TeraflopAI/SEC-EDGAR) tienen sus propias condiciones (dominio publico de EE. UU. y Apache-2.0, respectivamente) que conviene verificar antes de redistribuir derivados.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo el 2026-12-26, por lo que no existe validacion independiente de la comunidad.
- La paridad FP32/INT8 del 100,00% se declara en top-1 sobre el benchmark del autor; no se detalla el comportamiento de las probabilidades calibradas tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-GAAPDrift-12M-ONNX
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/SecFootnoteForensicsBench-2027
- Space de demostracion WebAssembly: https://huggingface.co/spaces/Chargezen/SEC-10K-Footnote-Forensics-and-XBRL-Reconciler
- Modelo complementario para informes: https://huggingface.co/Chargezen/Chargezen-10K-Forensics-4B-GGUF
- Dataset de filings SEC: https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR
- API XBRL companyfacts de la SEC: https://data.sec.gov/api/xbrl/companyfacts/
- Notebook de inicio rapido: notebooks/quickstart_colab.ipynb (en el repositorio del modelo)
- Manifiesto de verificacion SHA-256: onnx/manifest.json (en el repositorio del modelo)
