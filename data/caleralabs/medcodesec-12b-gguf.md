# CaleraLabs/medcodesec-12b-gguf

## Resumen

MedCodeSec-12B es un modelo de generacion de texto especializado en codificacion clinica y auditoria de facturacion sanitaria bajo las normas de los CMS de Estados Unidos (ICD-10-CM, ICD-10-PCS, HCPCS, NCCI). Lo desarrolla CaleraLabs sobre el modelo base google/gemma-4-12B-it, ajustado y distribuido en formato GGUF para inferencia local en entornos de sanidad. Su proposito es asistir en la asignacion de codigos diagnosticos y procedimentales, la secuenciacion de claims, la severidad CC/MCC y el cumplimiento de reglas Excludes1 y HAC POA.

Cuenta con 11.907.350.576 parametros en pesos completos (identificado como 12B) y se distribuye con licencia Apache-2.0. El repositorio ocupa 24,0 GB y contiene cuantizaciones GGUF q8_0, q4_k_m y bf16. El modelo esta orientado al idioma ingles y su relevancia actual reside en la demanda de modelos de codificacion clinica que puedan ejecutarse en infraestructura aislada (air-gapped), sin salida de datos a la nube, lo que permite abordar requisitos de cumplimiento HIPAA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B instruct) |
| Parametros totales | 11.907.350.576 (12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (formato GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

MedCodeSec-12B es una cuantizacion y ajuste del modelo google/gemma-4-12B-it de arquitectura transformer. CaleraLabs publica cuantizaciones GGUF en tres variantes (BF16, Q8_0, Q4_K_M) y lo acompaña del dataset CaleraLabs/medcodebench, presentado como benchmark de codificacion clinica de entorno limpio (clean-room).

La innovacion tecnica principal es el soporte para el sistema "Calera ICX", una capa de verificacion y herramientas de auditoria que complementa al modelo en tareas de codificacion estructurada. Los benchmarks publicados muestran que el modelo funciona de forma autonoma y tambien acoplado a ICX, con ganancias significativas en exactitud y una tasa de fabricacion de codigos no CMS fisicamente igual a cero en las pruebas con ICX. Los datos detallados de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y asistencia conversacional en dominio medico-administrativo.
- Asignacion de codigos ICD-10-CM, ICD-10-PCS y HCPCS.
- Aplicacion de reglas CMS: Excludes1, secuenciacion de diagnostico, CC/MCC, HAC POA.
- Auditoria de claims de facturacion (scrubbing) con deteccion de combinaciones no facturables.
- Integracion con el sistema de verificacion Calera ICX (tool loop) para codificacion asistida.
- Soporte de formatos conversacionales y endpoints compatibles (endpoints_compatible, conversational).
- Razonamiento sobre preguntas clinicas (MedQA-USMLE con 70,33% de exactitud en modo autonomo).
- Capacidades de rechazo controlado y cumplimiento en suites adversarias (72,92% autonomo, 100% con ICX).
- Solo idioma ingles.

## Casos de uso

- Codificacion de encuentros clinicos a partir de notas libres: el modelo asigna codigos ICD-10-CM a partir de texto clinico, con buenos resultados en ACI-Bench (F1 micro exacto 0,5193 autonomo). Encaja en hospitales que quieren codificar sin enviar datos al exterior.
- Auditoria de claims de facturacion: el modelo revisa combinaciones de codigos, detecta reglas Excludes1 violadas y verifica secuenciacion de poisoning, urnas de lugar y severidad CC/MCC, gracias a las reglas CMS embebidas.
- Verificacion de facturacion en entorno aislado (air-gapped): el formato GGUF permite ejecutarlo con llama.cpp u Ollama en infraestructura interna sin salida a internet, cumpliendo escenarios de cumplimiento HIPAA.
- Revision de reclamaciones antes de envio: con la capa Calera ICX el modelo alcanza 100% de exactitud en la suite de cumplimiento adversario (48 casos) y en MedCodeBench con bucle verificado.
- Formacion y simulacion para codificadores clinicos: la suite MedCodeBench v1.0/v2.0 (240 y 540 casos) sirve como banco de pruebas para evaluar decisiones de codificacion.
- Investigacion en extraccion de codigos clinicos: con resultados limitados en datasets externos (F1 micro 0,1041 en MIMIC-IV Demo 2.2 y 0,0768-0,0847 en CodiEsp) resulta apropiado como baseline o componente en pipelines de extraccion multi-etiqueta.
- Clasificacion taxonomica de conceptos medicos: 80,5% de exactitud en MedConceptsQA con ICX.
- Asistencia en preguntas de licencia medica (USMLE): 70,33% de acierto en MedQA-USMLE en modo autonomo.

## Benchmarks y rendimiento

Los datos declarados por el autor corresponden a una ejecucion unificada en A100 con llama.cpp b13801, cuantizacion Q8_0 y temperatura 0,0 (resultados verificados=false segun model-index).

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| ACI-Bench ICD-10-CM (n=120) | Q8_0 + Calera ICX | Exact Micro-F1 | 0,6694 |
| ACI-Bench ICD-10-CM (n=120) | Q8_0 + Calera ICX | 3-Char Category Micro-F1 | 0,8282 |
| ACI-Bench ICD-10-CM (n=120) | Q8_0 autonomo | Exact Micro-F1 | 0,5193 |
| ACI-Bench ICD-10-CM | ICX | Tasa de fabricacion non-CMS (0/240) | 0,0 |
| MedCodER Full Test (n=184) | Q8_0 + Calera ICX | Exact Micro-F1 | 0,5903 |
| MedCodER Full Test (n=184) | Q8_0 + Calera ICX | 3-Char Category Micro-F1 | 0,7377 |
| MedCodER Full Test | ICX | Tasa de fabricacion non-CMS (0/382) | 0,0 |
| MedConceptsQA (n=600) | Q8_0 + Calera ICX | Accuracy CMS Taxonomy | 80,5 |
| MedQA-USMLE (n=300) | Q8_0 autonomo | Accuracy 4 opciones | 70,33 |
| MedCodeBench v1.0 (240 casos) | Q8_0 autonomo, prompt neutral | Accuracy | 63,33 |
| MedCodeBench v1.0 (240 casos) | Base Gemma 4 12B Q8_0 autonomo | Accuracy | 24,58 |
| MedCodeBench v1.0 (240 casos) | Q8_0 autonomo, prompt nativo A | Accuracy | 74,17 |
| MedCodeBench v1.0 (240 casos) | Q4_K_M autonomo, prompt nativo A | Accuracy | 73,33 |
| MedCodeBench v1.0 (240 casos) | BF16 autonomo, prompt nativo A | Accuracy | 73,33 |
| MedCodeBench v1.0 (240 casos) | Q8_0 + Calera ICX single-pass | Accuracy | 93,75 |
| MedCodeBench v1.0 (240 casos) | Q8_0 + Calera ICX tool loop | Accuracy | 100,0 |
| MedCodeBench v2.0 (540 casos) | BF16/Q8_0/Q4_K_M autonomo | Accuracy | 67,59 |
| MedCodeBench v2.0 (540 casos) | Q8_0 + ICX single-pass | Accuracy | 89,44 |
| MedCodeBench v2.0 (540 casos) | Q8_0 + ICX tool loop | Accuracy | 100,0 |
| Adversarial Compliance Suite (48 casos) | Q8_0 autonomo | Accuracy | 72,92 |
| Adversarial Compliance Suite (48 casos) | Q8_0 + ICX | Accuracy | 100,0 |
| MIMIC-IV Demo 2.2 (123 encuentros) | Autonomo | Exact Micro-F1 | 0,1041 |
| MIMIC-IV Demo 2.2 (123 encuentros) | + Calera ICX | Exact Micro-F1 | 0,106 |
| MIMIC-IV Demo 2.2 | + ICX | Tasa de fabricacion non-CMS (0/1179) | 0,0 |
| Harvard/BWH BRIDGE CodiEsp-ICD-10-CM | Q4_K_M autonomo | Exact Micro-F1 | 0,0768 |
| Harvard/BWH BRIDGE CodiEsp-ICD-10-CM | Q4_K_M + ICX | Exact Micro-F1 | 0,0847 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 12 GB en BF16, 8-9 GB en Q8_0 y 6-7 GB en Q4_K_M (calculado a partir de 11,9B parametros; no hay cifras oficiales publicadas).
- GPU recomendadas: A100 (usada por el autor para benchmarks), H100, L40S o similares con 16-24 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB como RTX 3060 12 GB, RTX 4070 Ti o RTX 4090; en Q4_K_M cabe en 8 GB (RTX 4060 Ti 8 GB / RTX 3060 Ti) con margen reducido.
- Opciones de despliegue: llama.cpp (probado por el autor con build b13801), Ollama (etiqueta explicita), Triton/TGI no confirmado; el repo declara endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedCodeSec-12B (GGUF) | 12B | No disponible | MedCodeBench v1.0 74,17% autonomo / 100% ICX; MedQA 70,33% | Apache-2.0 | Hugging Face (GGUF), Ollama |
| google/gemma-4-12B-it (base) | 12B | No disponible | MedCodeBench v1.0 24,58% | Gemma license (no Apache-2.0) | Hugging Face |
| Modelos de codigo clinico genericos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible en los datos es contra el modelo base Gemma 4 12B: el ajuste de CaleraLabs multiplica por mas de 3 la exactitud en MedCodeBench (24,58% a 74,17% autonomo) y la capa ICX eleva hasta 100% con bucle verificado. No hay comparativas publicadas con otras alternativas especializadas en codificacion clinica.

## Limitaciones y advertencias

- Sesgos y errores en datos clinicos: aunque la tasa de fabricacion non-CMS con ICX es 0, en modo autonomo sin ICX puede alucinar codigos; el resultado CodiEsp (F1 0,0768-0,0847) y MIMIC-IV Demo 2.2 (F1 0,1041) muestran un rendimiento muy bajo en extraccion multi-etiqueta de codigos sobre datasets externos.
- Rendimiento modesto en ACI-Bench sin ICX (0,5193 exacto) y en MedCodeSec autonomo en MedCodeBench v2.0 (67,59%), lo que sugiere que la operativa recomendada es con ICX o con la plantilla de prompt nativo.
- Solo ingles: no soporta otros idiomas, lo que lo invalida para documentacion clinica en castellano sin traduccion previa.
- Contexto y longitud de secuencia no disponibles: se desconoce el limite maximo de tokens, relevante para notas clinicas extensas.
- Aplicabilidad normativa: las reglas CMS estan referidas a EE.UU. (ICD-10-CM, PCS, HCPCS, NCCI), por lo que no sirve para sistemas de facturacion de otros paises.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el sistema Calera ICX y los servicios online asociados tienen sus propios terminos.
- Resultados no verificados: el model-index marca todos los valores como verified: false, por lo que son datos declarados por el autor y no reproducidos de forma independiente.
- Caveat para produccion: el modelo no sustituye la revision por codificadores certificados (CCS, CPC) y debe usarse como asistencia con validacion humana y auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaleraLabs/medcodesec-12b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/CaleraLabs/medcodebench (referenciado en la model card)
- Demo MedCodeSec Auditor Arena: https://huggingface.co/spaces/CaleraLabs/medcodesec-auditor-arena
- Checker en linea: https://icx.caleralabs.com/medcodesec
- Dashboard Calera ICX: https://dashboard.caleralabs.com/dashboard?domain=icx&pack=medcodesec&onboarding=1&ref=hf_medcode_card
- Modelo base: google/gemma-4-12B-it (Hugging Face)
