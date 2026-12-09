# CaleraLabs/patentsec-12b-gguf

## Resumen

PatentSec-12B es un modelo especializado en prosecution de patentes estadounidenses, desarrollado por CaleraLabs dentro de su serie Bedrock. Se construye como un ajuste fino de `google/gemma-4-12B-it` (11.907.350.576 parametros) y se distribuye exclusivamente en formato GGUF, con cuantizaciones Q4_K_M y Q8_0, pensadas para inferencia local completamente offline mediante Ollama, llama.cpp o LM Studio. Su proposito es asistir a abogados de patentes, agentes registrados y asesoria juridica interna en tareas de redaccion y auditoria de reivindicaciones, analisis de elegibilidad bajo 35 U.S.C. § 101 y verificacion de bases antecedentes segun 35 U.S.C. § 112(b) y MPEP § 2173.05(e).

El modelo aborda un problema concreto del sector legal: la confidencialidad de las divulgaciones de invencion no publicadas y las respuestas a Office Actions, que no pueden enviarse a APIs en la nube sin comprometer el secreto profesional. Al ejecutarse en hardware de consumo (16 GB de RAM en Apple Silicon o 8 GB de VRAM), permite mantener todo el flujo de trabajo dentro del perimetro de la firma. La model card declara una precision del 77,0% (218/283) en el split Mini de PatentBench v0.2.0 en modo modelo aislado, y del 96,5% (218/226) en tareas con prompt autocontenido.

La relevancia actual reside en su enfoque de alineacion estatutaria explicita: el ajuste cubre verificacion de bases antecedentes, cribado de elegibilidad, charting de reivindicaciones bajo el test *Pennwalt*, tablas de tasas de extension (37 CFR §§ 1.16-1.18 y 1.136) y calculo de plazos de respuesta (35 U.S.C. § 21(b), 37 CFR § 1.7, MPEP § 710.05). La licencia Apache 2.0 facilita su adopcion comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 4 12B; detalles no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (7,38 GB) y Q8_0 (12,67 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no publicado en este repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B Instruction, un transformer decoder-only de aproximadamente 11,9 mil millones de parametros. CaleraLabs no detalla en la model card la composicion del dataset de ajuste fino, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO; unicamente indica que el modelo fue entrenado sobre flujos de prosecution modernos de la USPTO y que se evalua contra el dataset `rhahn/patentbench`. El proceso de publicacion incluye cuantizacion a GGUF con verificacion de checksums SHA-256 end-to-end contra los manifiestos de build de release.

La innovacion tecnica declarada no reside en la arquitectura, sino en el comportamiento alineado: el denominado "Zero-Hallucination Citation Lock" hace que el modelo rechace numeros de patente fabricados o fuera de horizonte en lugar de inventar expedientes, examinadores o fechas de envio ficticias. La model card distingue dos niveles: el modelo aislado (estos pesos GGUF) y un modo compuesto con el coprocesador propietario Calera ICX, que eleva la precision al 92,6% en el split Mini y declara una tasa de alucinacion de citas de reivindicacion del 0,0000%. Ese segundo nivel no forma parte de los pesos publicados y requiere la API alojada o despliegue on-premise.

## Capacidades

- Generacion de texto especializada en prosecution de patentes en ingles.
- Auditoria de reivindicaciones bajo 35 U.S.C. § 112(b) y MPEP § 2173.05(e), incluyendo verificacion de bases antecedentes.
- Cribado de elegibilidad bajo 35 U.S.C. § 101 y MPEP § 2106.
- Charting de reivindicaciones elemento por elemento segun el test *Pennwalt* (35 U.S.C. § 271(a)) en el modo compuesto.
- Calculo de plazos estatutarios de respuesta (35 U.S.C. § 21(b), 37 CFR § 1.7, MPEP § 710.05), incluyendo festivos federales.
- Consulta de tablas de tasas de extension (37 CFR §§ 1.16-1.18 y 1.136), con 90/90 aciertos declarados en el modo aislado.
- Rechazo explicito ante dockets o numeros de patente desconocidos, en lugar de fabricar citas.
- Soporte de plantillas Jinja (`--jinja`) y decodificacion determinista con temperatura 0.
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Auditoria de reivindicaciones en despacho: el modelo revisa la claridad y la base antecedente de cada termino segun 35 U.S.C. § 112(b), señalando terminos introducidos sin antecedente previo; se ejecuta en local sobre el portatil del abogado sin enviar el borrador a terceros.
- Cribado de elegibilidad § 101: antes de redactar la solicitud, se somete el resumen de la invencion para detectar riesgos de abstraccion judicial y orientar la estrategia de reivindicacion.
- Calculo de plazos de respuesta a Office Actions: dado un mailing date y un periodo estatutario abreviado, el modelo calcula la fecha limite considerando festivos federales y el regimen de 37 CFR § 1.7, adecuado por su entrenamiento en MPEP § 710.05.
- Estimacion de tasas de extension: consulta de las tablas de 37 CFR §§ 1.16-1.18 para presupuestar costes de extension de plazo, con 90/90 aciertos declarados en el modo aislado.
- Charting *Pennwalt* en litigios: en el modo compuesto con Calera ICX, genera graficos de infraccion elemento por elemento confrontando la reivindicacion con el producto acusado y recupera registros en vivo de la USPTO.
- Docketing de fin de ano: planificacion de vencimientos con rollover estatutario 2026-2027 bajo 37 CFR § 1.7, util para despachos que gestionan carteras con vencimientos cruzados de ejercicio.
- Asistencia a agentes registrados en formacion: entorno offline de practica para revisar respuestas modelo a Office Actions sin exponer casos reales de clientes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Modo | Metrica | Resultado |
|---|---|---|---|
| PatentBench v0.2.0, split Mini, Layer 1 (determinista) | Modelo aislado, bf16, vLLM | Accuracy global (283 casos) | 77,0% (218/283) |
| PatentBench v0.2.0, split Mini | Modelo aislado | Tareas con prompt autocontenido (226 casos) | 96,5% (218/226) |
| Tablas de tasas de extension USPTO | Modelo aislado | Aciertos | 100,0% (90/90) |
| PatentBench v0.2.0, split Mini | Compuesto con Calera ICX | Accuracy global | 92,6% (262/283) |
| Corpus empresarial completo | Compuesto con Calera ICX | Accuracy | 99,23% (7.042/7.097) |
| Tasa de alucinacion de citas de reivindicacion | Compuesto con Calera ICX | Tasa declarada | 0,0000% |
| Prefill en runtime Calera Wavefront | Compuesto | Latencia / throughput | 117 ms / 4.846 tok/s |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para Q4_K_M (7,38 GB de pesos) y 14-16 GB para Q8_0 (12,67 GB de pesos), con margen para el contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M; 16 GB o mas para Q8_0. La model card cita explicitamente Apple Silicon (M-series, 16 GB+) y workstations de 16 GB como referencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) para Q4_K_M, y en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) para Q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/CaleraLabs/patentsec-12b-gguf`), llama.cpp (`llama-cli -hf CaleraLabs/patentsec-12b-gguf --jinja --temp 0 -c 4096`) y LM Studio. El repo incluye un `Modelfile` para construir la variante local.
- Latencia y throughput: no disponibles para el modo aislado en hardware de consumo. Los 117 ms de prefill y 4.846 tok/s declarados corresponden al runtime propietario Calera Wavefront en modo compuesto, no a los pesos GGUF publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PatentSec-12B (este modelo) | 11,9 B | no disponible | Prosecution de patentes USPTO | Apache 2.0 | GGUF |
| google/gemma-4-12B-it | 11,9 B | no disponible | Proposito general, instruction-tuned | Gemma (terminos propios) | safetensors, GGUF |
| Alternativas legales especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos especializados en patentes en la informacion proporcionada que permitan una comparacion cuantitativa. Frente a su modelo base, PatentSec-12B anade alineacion estatutaria y rechazo de citas fabricadas, a costa de restringir el idioma a ingles y de un ajuste especifico que puede degradar su rendimiento en tareas generales.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura de otros idiomas, lo que limita su uso en jurisdicciones no anglosajonas.
- El alcance estatutario es exclusivamente estadounidense (USPTO, MPEP, 35 U.S.C., 37 CFR); no cubre el Convenio Europeo de Patentes ni el PCT.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Las cifras de 92,6%, 99,23%, 0,0000% de alucinacion y 4.846 tok/s corresponden al modo compuesto con Calera ICX, no a los pesos GGUF publicados; no deben atribuirse al modelo aislado.
- El modelo aislado obtiene 77,0% en el split Mini, lo que implica un 23% de fallos en la evaluacion global; no es adecuado como unica salvaguarda en produccion legal.
- Riesgo de alucinacion residual: el "Citation Lock" mitiga la fabricacion de numeros de patente, pero no elimina errores en el razonamiento juridico ni en la interpretacion de reivindicaciones.
- No se declaran capacidades de tool calling, agentes multi-paso, vision ni modo de razonamiento extendido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no constituye asesoramiento juridico; cualquier salida debe ser revisada por un profesional habilitado.
- La longitud de contexto no esta documentada; los ejemplos de la model card usan 4.096 tokens, lo que puede ser insuficiente para especificaciones completas o historiales de prosecution extensos.
- El uso de `patent.caleralabs.com` o del dashboard de Calera implica enviar datos a un servicio de terceros, lo que rompe el aislamiento offline que justifica el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaleraLabs/patentsec-12b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de evaluacion: https://huggingface.co/datasets/rhahn/patentbench
- Coleccion Calera Bedrock: https://huggingface.co/collections/CaleraLabs/calera-bedrock
- Demo PatentSec Examiner Arena: https://huggingface.co/spaces/CaleraLabs/patentsec-examiner-arena
- Checker sin registro: https://icx.caleralabs.com/patentsec
- Dashboard de Calera ICX: https://dashboard.caleralabs.com/dashboard?domain=icx&pack=patentsec&onboarding=1&ref=hf_patent_card
- Documentacion: https://caleralabs.com/docs
- API alojada: https://patent.caleralabs.com
