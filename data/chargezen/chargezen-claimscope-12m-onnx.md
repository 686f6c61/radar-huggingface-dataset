# Chargezen/Chargezen-ClaimScope-12M-ONNX

## Resumen

Chargezen-ClaimScope-12M-ONNX es un modelo de clasificación de texto en inglés desarrollado por Chargezen, orientado a la revision automatica de reivindicaciones de patentes estadounidenses (USPTO). Concretamente, detecta incumplimientos formales del 35 U.S.C. §112(b) (antecedent basis), del MPEP §608.01(m) (reivindicaciones de una sola frase), del §112(d) (numeracion de reivindicaciones padre) y solapamientos lexicos con un abstracto de tecnica previa (§102). El modelo se publica como ONNX cuantizado a INT8 dinamico, con 18,06 MB de pesos, pensado para ejecutarse localmente en navegador via WebAssembly sin enviar informacion confidencial a APIs en la nube.

Tecnicamente combina un parser formal de 8 caracteristicas (reglas deterministas sobre sintaxis estatutaria) con un codificador neuronal de 11.545.765 parametros totales (9.911.461 activos) compuesto por capas Conv1D dilatadas y un transformer pre-norm de 5 capas. La tokenizacion usa un DomainWordHashTokenizer con vocabulario de 4.096 entradas, incluyendo 512 buckets de hash FNV-1a de 32 bits identicos en Python y JavaScript, lo que facilita la portabilidad entre entornos. La salida se calibra mediante conformal prediction por split (alpha = 0,05, q_hat = 0,012531) para controlar la tasa de falsos positivos con muestras finitas.

Su relevancia actual es concreta: equipos de I+D y propiedad intelectual con air-gaps estrictos necesitan validar borradores de reivindicaciones antes de enviarlos a asesoria externa, y este modelo ofrece inferencia local con latencia mediana de 8,292 ms por reivindicacion en un solo hilo de Apple M5 Pro. El modelo se evalua sobre el split de test de PatentClaimLintBench-2027 (252 filas, patentes disjuntas), donde reporta 100,00% de exactitud y macro-F1 de 1,0000 frente al 84,13% de un baseline TF-IDF + regresion logistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D dilatada + transformer pre-norm de 5 capas, con parser formal de 8 caracteristicas |
| Parametros totales | 11.545.765 |
| Parametros activos | 9.911.461 |
| Longitud de contexto | 160 tokens |
| Tipos de cuantizacion | INT8 dinamico (ONNX); pesos FP32 tambien disponibles (44,09 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con soporte de despliegue en WebAssembly) |

## Arquitectura y entrenamiento

El modelo fusiona dos fuentes de informacion: por un lado, embeddings de tokens producidos por un DomainWordHashTokenizer entrenado solo con particion de entrenamiento ("train"-only), con vocabulario de 4.096 entradas que incluye 512 buckets de hash FNV-1a de 32 bits cuya implementacion es identica en Python y JavaScript; por otro, senales deterministas extraidas de un parser formal de 8 caracteristicas que codifica periodos de una sola frase, seguimiento secuencial de antecedentes de sintagmas nominales, terminos subjetivos de grado, disparadores de §112(f) del tipo "means for <gerund>", orden de reivindicaciones padre e solapamiento con limitaciones de [PRIOR_ART]. Sobre esa representacion combinada opera un backbone neuronal de Conv1D dilatada seguido de 5 capas transformer con normalizacion previa, con 11.545.765 parametros totales y 9.911.461 activos.

El entrenamiento se apoya en el dataset Chargezen/PatentClaimLintBench-2027, que a su vez deriva de dos corpora: el corpus publico de la USPTO (CC0-1.0, 1.549 filas, via baber/USPTO) y BIGPATENT (CC-BY-4.0, 262 filas, NortheasternUniversity/big_patent), del que se derivaron candidatos formales de reivindicaciones de una sola frase y variantes de auditoria de §112(b), MPEP §608.01(m), §112(d) y anticipacion lexica de §102, agrupadas estrictamente por identificador de registro de patente. No se indica en la informacion disponible si hubo fases de RLHF o DPO; el ajuste de calibracion se realiza mediante split-conformal calibration sobre reivindicaciones elegibles de validacion (alpha = 0,05, q_hat = 0,012531, n = 76). La cuantizacion a INT8 dinamico mantiene el 100,00% de coincidencia en predicciones top-1 con la variante FP32 en el conjunto de test.

## Capacidades

- Clasificacion binaria de reivindicaciones de patente para detectar incumplimientos formales de 35 U.S.C. §112(b) (antecedent basis), MPEP §608.01(m) (frase unica), §112(d) (orden de reivindicaciones padre) y disparadores de §112(f) ("means for <gerund>").
- Deteccion de terminos subjetivos de grado y rangos mal delimitados en el texto de la reivindicacion (por ejemplo, rangos acotados frente a cantidades sin tolerancia).
- Comprobacion de solapamiento lexico con un abstracto de tecnica previa etiquetado como [PRIOR_ART] (triage de §102).
- Salida probabilistica calibrada mediante conformal prediction, con control de la tasa de falsos positivos a nivel de muestra finita (q_hat = 0,012531 para alpha = 0,05).
- Ejecucion local y en navegador via ONNX Runtime y WebAssembly, sin egress de red (0 bytes) cuando se integra en un editor o espacio de trabajo offline.
- Inferencia sobre texto en ingles unicamente.
- No soporta tool calling ni function calling; no es un modelo generativo ni soporta modo thinking ni agentes multi-paso.

## Casos de uso

- Revision previa a presentacion en entornos con air-gap: un equipo de I+D en hardware, biotecnologia o IA puede pasar borradores de reivindicaciones por el modelo en local y obtener un aviso inmediato de incumplimientos §112 antes de enviar el expediente a asesoria externa, sin exponer informacion confidencial a APIs en la nube.
- Linter integrado en editor de texto en navegador: al desplegar el modelo en WebAssembly dentro de una pestana, el inventor recibe feedback en tiempo real (latencia mediana de 8,292 ms por reivindicacion en un solo hilo de Apple M5 Pro) mientras redacta cada reivindicacion.
- Triage de tecnica previa a partir de un abstracto: introduciendo un abstracto etiquetado como [PRIOR_ART] junto con la reivindicacion, el modelo senala solapamientos lexicos que orientan al examinador hacia una revision mas profunda del §102.
- Control de calidad de carteras de reivindicaciones: un despacho o departamento legal interno puede procesar lotes de reivindicaciones existentes para localizar errores formales (antecedent basis, frases multiples, orden de dependencias) y priorizar correcciones antes de responder a una Office Action.
- Herramienta de formacion para inventores: el modelo marca en tiempo real los patrones problematicos (por ejemplo "at about 42 units" sin tolerancia o "Claim 3 ... of claim 5" tras "Claim 5 ... of claim 3") y ayuda a interiorizar las convenciones de redaccion de reivindicaciones.
- Filtrado previo en pipelines de analisis de patentes: uso como etapa de triaje barata (18,06 MB en INT8, ejecucion en CPU) que descarte reivindicaciones formalmente correctas antes de pasar a procesos mas costosos de revision o a modelos de mayor tamano como Chargezen-PatentClaim-Lint-4B.
- Auditoria offline en un portatil sin conexion: el modelo cabe en 18,06 MB y se ejecuta en CPU, lo que permite usarlo en escenarios de campo o entornos aislados donde no se permite desplegar infraestructura de servidor.

## Benchmarks y rendimiento

Resultados en el split de test de PatentClaimLintBench-2027 (252 filas, patentes disjuntas):

| Modelo / Variante | Accuracy | Macro-F1 | Balanced Acc | AUROC binario | AUPRC binario | ECE (10 bins) | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|
| TF-IDF (1-2g) + LogisticRegression L2 (C=4,0) | 84,13% | 0,8471 | 0,8518 | 0,9452 | 0,9788 | 0,0696 | 0,1809 |
| ClaimScope-12M-ONNX (FP32, 44,09 MB) | 100,00% | 1,0000 | 1,0000 | no disponible | no disponible | no disponible | no disponible |
| ClaimScope-12M-ONNX (INT8, 18,06 MB) | 100,00% | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,0076 | 0,0001 |

Mejora frente al baseline: +15,87 puntos porcentuales de exactitud (IC bootstrap al 95%: [+11,51%, +20,63%], McNemar exacto p = 1,819e-12).

Calibracion conformal: alpha = 0,05, q_hat = 0,012531 sobre n = 76 reivindicaciones elegibles de validacion; en test se reporta FPR empirico del 0,00% y TPR del 100,00%.

Latencia en Apple M5 Pro, CPU con un hilo: p50 = 8,292 ms, p95 = 11,813 ms, p99 = 14,956 ms (113,0 reivindicaciones por segundo).

## Requisitos de hardware

- Inferencia en CPU: el modelo pesa 18,06 MB en INT8 y 44,09 MB en FP32, por lo que cabe con holgura en cualquier CPU moderna; el benchmark reportado (Apple M5 Pro, un hilo) da p50 = 8,292 ms y 113,0 reivindicaciones por segundo.
- VRAM estimada: no aplica en sentido estricto; el modelo esta pensado para CPU y WebAssembly. Con 160 tokens de contexto, la memoria activa es del orden de decenas de MB. Para ejecucion en GPU no se han publicado estimaciones en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. No es necesario GPU para satisfacer los casos de uso descritos.
- Cabida en GPU de consumo: si, cabe en cualquier GPU consumer por tamano de pesos (18,06 MB en INT8), aunque no se reportan latencias en GPU.
- Opciones de despliegue: ONNX Runtime (CPU), WebAssembly en navegador (espacio de Hugging Face Chargezen/USPTO-Patent-Claim-112-Linter-and-PriorArt-Mapper), y uso desde Python con el notebook notebooks/quickstart_colab.ipynb. No se mencionan vLLM, llama.cpp ni TGI, y estos no son aplicables a un modelo de clasificacion no generativo de este formato.
- Latencia y throughput: p50 8,292 ms, p95 11,813 ms, p99 14,956 ms; 113,0 reivindicaciones por segundo en un hilo de Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en PatentClaimLintBench-2027 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TF-IDF (1-2g) + LogisticRegression (C=4,0) | no aplica (baseline lineal) | no aplica | 84,13% | no disponible | baseline interno del benchmark |
| ClaimScope-12M-ONNX (INT8) | 11,55 M totales / 9,91 M activos | 160 tokens | 100,00% | Apache 2.0 | Hugging Face (ONNX, WebAssembly) |
| Chargezen-PatentClaim-Lint-4B | 4B (segun nombre) | no disponible | no disponible | no disponible | mencionado en la model card, sin datos publicados |

No se dispone de datos de otros modelos comparables de clasificacion de reivindicaciones de patente en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado: el modelo inspecciona texto de reivindicacion aislado (mas un abstracto de tecnica previa opcional) dentro de una ventana de 160 tokens; los textos que excedan esa longitud quedan truncados o fuera del analisis.
- No verifica el soporte de la descripcion segun §112(a) respecto a dibujos, ni emite opiniones legales sobre obviedad (§103). El propio autor lo declara explicitamente.
- No es asesoramiento legal: los resultados no constituyen asesoramiento juridico, opinion de patentabilidad ni freedom-to-operate, y no crean relacion abogado-cliente. Cualquier borrador debe revisarse con un abogado o agente de patentes registrado ante la USPTO.
- Solo ingles: no se soporta ningun otro idioma. Aunque el dataset del benchmark esta en ingles por construccion, cualquier reivindicacion en otro idioma o mezclada puede degradar la deteccion.
- Uniformidad de los resultados de benchmark: el 100,00% de exactitud sobre 252 filas de test es un resultado extremo; conviene validar el comportamiento en carteras propias mediante una evaluacion adicional antes de confiar en el modelo en produccion. La calibracion conformal se realizo con n = 76 reivindicaciones, una muestra pequena.
- Triage heuristico: la deteccion de solapamiento §102 es puramente lexica contra el abstracto; no sustituye una busqueda de tecnica previa ni un analisis semantico profundo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de campo, pero los datos de entrenamiento derivan de corpora con atribuciones especificas (USPTO CC0-1.0, BIGPATENT CC-BY-4.0, que exige mantener la atribucion).
- Riesgo de alucinacion: no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos o negativos en el etiquetado formal; los resultados reportados son sobre un benchmark construido por el propio autor, por lo que puede haber sesgo de seleccion.
- No soporta tool calling, function calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-ClaimScope-12M-ONNX
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/PatentClaimLintBench-2027
- Space con linter WebAssembly: https://huggingface.co/spaces/Chargezen/USPTO-Patent-Claim-112-Linter-and-PriorArt-Mapper
- Corpus USPTO publico: https://huggingface.co/datasets/baber/USPTO
- Corpus BIGPATENT: https://huggingface.co/datasets/NortheasternUniversity/big_patent
- Walkthrough de ingenieria: https://chargezen.com/blog/uspto-patent-claim-112-linter-macbook-mlx
- Espacio de trabajo IP y R&D: https://chargezen.com/one
