# eqlx-ai/eqlx-Bilge-9B-Finans-LoRA

## Resumen

eqlx-Bilge-9B-Finans-LoRA es un adaptador LoRA de tipo PEFT desarrollado por eqlx sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo abierto de 9B creado por TÜBİTAK BİLGEM. El adaptador especializa el modelo base en finanzas turcas: extraccion estructurada de informacion financiera a JSON, razonamiento sobre documentos de KAP y del Banco Central de Turquia (TCMB), valoracion de empresas, analisis de credito y generacion de respuestas con citas de fuentes (RAG multi-documento) sobre textos regulatorios.

El modelo aborda un problema concreto: los modelos generalistas producen errores graves al extraer campos financieros o al razonar sobre normativa cuando se trabaja con documentacion en turco. El adaptador integra en un unico modelo de 9B la extraccion en JSON canonico de 12 campos, la valoracion financiera paso a paso (EV/EBITDA, WACC, NPV/IRR, break-even), el analisis de estres sobre estados financieros y la capacidad de rechazar respuestas cuando la informacion no esta en las fuentes.

Su relevancia actual radica en que, segun la evaluacion interna publicada por el autor (3.002 preguntas en 5 examenes), el adaptador mejora respecto al modelo base en tareas de extraccion (de 217 a 65 errores en 1.810 campos de 159 documentos reales de KAP), valoracion (de 36,8% a 88,8%) y trampas regulatorias (de 37,4% a 100%), partiendo de una base que solo tiene 64 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer BILGEM-AI/Bilge-9B-base |
| Parametros totales | 9B (modelo base); tamano del repo del adaptador: 0,8 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador es PEFT/safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en HF) |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango que se aplica sobre BILGEM-AI/Bilge-9B-base, un transformer de 9B parametros desarrollado por TÜBİTAK BİLGEM. La libreria declarada es PEFT y el pipeline es text-generation. El adaptador no se distribuye junto al modelo base: el usuario debe cargar BILGEM-AI/Bilge-9B-base y aplicar despues el adaptador LoRA. No se detalla en la informacion disponible el rango de la LoRA, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Segun la model card, la evaluacion se realizo con una calculadora en linea que verifica los calculos intermedios, y el adaptador se entreno para reforzar cinco capacidades: extraccion JSON canonica, RAG multi-documento con citas ("Kaynak N") y rechazo de alucinaciones, matematica de valoracion financiera, analisis de estres sobre datos reales de KAP y TCMB, y deteccion de trampas regulatorias y contables. La evaluacion comparativa publicada usa el modelo base en 2-shot frente al adaptador en 0-shot.

## Capacidades

- Extraccion estructurada de informacion financiera a JSON canonico de 12 campos (periodo, moneda, ingresos, EBITDA, beneficio neto, caja, deuda, patrimonio, creditos, garantias, socios y riesgos) desde balances, memorias, noticias de credito y comunicados de KAP.
- RAG multi-documento con atribucion de fuentes mediante referencias del tipo "Kaynak N".
- Rechazo explicito de alucinacion: si la respuesta no esta en las fuentes, el modelo indica que la informacion no aparece en los documentos proporcionados.
- Valoracion y matematica corporativa paso a paso: multiplo EV/EBITDA, valor del patrimonio, punto de equilibrio, unidades de beneficio objetivo, WACC, NPV/IRR y analisis de sensibilidad.
- Deteccion de entradas incompletas: rechaza el calculo y enumera los datos que faltan.
- Analisis de estres sobre estados financieros de dos ejercicios (subida de tipos, descuento de inventario, choque de deuda a corto plazo) y comparativa sectorial trimestral con datos de TCMB 2025.
- Conversacion sobre documentos y deteccion de trampas normativas y contables (por ejemplo, negaciones del tipo "no ha incurrido en impago").
- Soporte multilingue limitado a turco e ingles.
- Tool calling, capacidades de agente, vision y audio: no disponible / no declaradas en la informacion proporcionada.

## Casos de uso

- Concesion de credito y riesgo: convertir expedientes de solicitud (creditos, garantias, riesgos) en JSON estructurado y realizar test de estres sobre dos ejercicios de balance. El modelo reduce a 65 los errores sobre 1.810 campos en 159 comunicados reales de KAP frente a los 217 del base, por lo que es adecuado para preextraccion automatizada antes de revision humana.
- Valoracion en corporate finance: calcular EV/EBITDA, punto de equilibrio, escenarios y precio objetivo a partir de datos de entrada. En la evaluacion publicada obtiene 88,8% frente a 36,8% del base, y en el caso val5-40 produce la cadena completa 680 x 8,5 = 5.780 -> 5.780 - 2.530 = 3.250 -> 3.250 / 50 = 65 TL.
- Cumplimiento normativo y control interno: RAG con citas sobre reglamentos internos y textos de BDDK, SPL y leyes. La capacidad de citar ("Kaynak N", 73,3% frente a 3,3% del base) y de abstenerse cuando la respuesta no existe (86,7% frente a 73,3%) lo hace util en consultoria regulatoria con trazabilidad.
- Analisis financiero e investor relations: extraer y resumir comunicados de KAP a JSON canonico y generar resumenes de tendencia a partir de los campos extraidos, con la ventaja de que el modelo produce 12 campos consistentes y no texto libre.
- Analisis sectorial con TCMB: situar a una empresa frente a la comparativa trimestral sectorial de TCMB 2025. En el examen publicado alcanza el 97,1%, igual que el modelo base, pero el adaptador mantiene ese nivel con 0-shot.
- Analisis de estres de credito sobre datos reales de KAP: el adaptador resuelve el caso credit5-7 (Alcatel Lucent Teletas 2025) aplicando un aumento del 30% en gastos financieros (59.912 x 1,30 aprox. 77.886 -> 315.173 / 77.886 aprox. 4,05x), frente al 0,67 del base. Aun asi, la tasa global del examen de estres real de credito es solo del 55,6%, por lo que conviene validar la salida.
- Deteccion de informacion crediticia ausente: cuando faltan datos en una solicitud, el modelo indica que no hay informacion suficiente (92,0% frente a 0,0% del base). Es util para impedir que un pipeline de scoring emita recomendaciones con datos incompletos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion interna de 3.002 preguntas en 5 examenes; base en 2-shot, LoRA en 0-shot; con calculadora en linea para verificacion de cuentas intermedias):

| Seccion del examen | Preguntas | Bilge-9B-Base (2-shot) | eqlx LoRA (0-shot) | Diferencia |
|---|---:|---:|---:|---:|
| Extraccion de informacion, 159 KAP reales (12 campos) | 1.810 campos | 217 errores | 65 errores | -70% errores |
| Extraccion de informacion (sin moneda) | 1.662 campos | 169 errores | 63 errores | -63% errores |
| Documentos de validacion (sft_val, documento completo) | 360 | 9,4% | 97,8% | +88,4 ptos |
| Trampas normativas y de reglas | 262 | 37,4% | 100,0% | +62,6 ptos |
| Respuesta RAG multi-documento | 60 | 6,7% | 76,7% | +70,0 ptos |
| Atribucion correcta de fuente ("Kaynak N") | 60 | 3,3% | 73,3% | +70,0 ptos |
| Rechazo de alucinacion ("RAG yok") | 120 | 73,3% | 86,7% | +13,4 ptos |
| Valoracion y finanzas corporativas | 125 | 36,8% | 88,8% | +52,0 ptos |
| Deteccion de entradas incompletas (val5) | 35 | 45,7% | 97,1% | +51,4 ptos |
| Estres crediticio real sobre KAP | 45 | 40,0% | 55,6% | +15,6 ptos |
| Comparativa sectorial TCMB 2025 | 35 | 97,1% | 97,1% | 0,0 ptos |
| Escaneo de banderas rojas en credito | 35 | 25,7% | 17,1% | -8,6 ptos |
| Rechazo de credito con informacion incompleta | 25 | 0,0% | 92,0% | +92,0 ptos |
| Chat sobre documentos (talk, examenes 1-2) | 322 | 56,5% | 72,7% | +16,2 ptos |
| Calculo financiero clasico (calculation, examenes 1-2) | 120 | 55,0% | 85,0% | +30,0 ptos |
| Examen 3 (formula ensenada / no ensenada) | 40 / 40 | 42,5% / 42,5% | 50,0% / 40,0% | +7,5 / -2,5 ptos |
| Respuestas cortadas (length) | 3.002 | 254 | 34 | -220 |

Notas: segun la model card, el base tiende a decir "no esta en las fuentes" indiscriminadamente, lo que infla su porcentaje en "RAG yok" (73,3%) pese a responder solo 4/60 (6,7%) de las preguntas respondibles; igualmente el rechazo crediticio del base es 0/25 (0,0%) y 231 de sus respuestas quedaron cortadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre un modelo de 9B, la huella de inferencia la determina el modelo base: en BF16 9B requiere aproximadamente 18-20 GB de VRAM (estimacion generica por tamano, no publicada por el autor); en cuantizacion de 4 bits, aproximadamente 5-6 GB.
- GPU recomendadas: no disponible. Por tamano del modelo base serian necesarias A100/H100 para BF16 y RTX 4090 o similares para cuantizacion.
- Cabe en GPU de consumo: no disponible como dato verificado; el adaptador en si ocupa 0,8 GB en disco, pero hay que cargar el base.
- Opciones de despliegue: el adaptador usa la libreria PEFT; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar con el modelo base sobre el que se aplica el adaptador. No se ofrecen datos de otros modelos independientes de finanzas en turco.

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la evaluacion del adaptador | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| eqlx-Bilge-9B-Finans-LoRA | LoRA sobre Bilge-9B-Base | 9B (base) | no disponible | 0-shot: 65 errores, 88,8% valoracion, 100% trampas normativas | bilge-community-1.0 | Hugging Face (64 descargas, 0 likes) |
| BILGEM-AI/Bilge-9B-base | Modelo base | 9B | no disponible | 2-shot: 217 errores, 36,8% valoracion, 37,4% trampas normativas | no disponible | Hugging Face (modelo base) |

No se dispone de informacion de otros modelos comparables de la misma categoria (finanzas en turco, 9B, adaptador LoRA) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y errores conocidos: la evaluacion publicada es interna del autor y no ha sido revisada externamente; no hay benchmarks estandar (MMLU, HumanEval) publicados para verificar la calidad general. En la seccion de banderas rojas de credito el adaptador empeora frente al base (17,1% frente a 25,7%), por lo que ese subtipo de tarea presenta un rendimiento bajo y no debe usarse sin verificacion manual.
- Rendimiento limitado en tareas concretas: el estres crediticio sobre datos reales de KAP solo llega al 55,6% (frente al 40% del base), y la respuesta RAG multi-documento al 76,7%. Son resultados por debajo de lo que se esperaria de un sistema en produccion sin supervision humana.
- Alucinacion: aunque el modelo tiene capacidad de rechazo (86,7% en el examen de "RAG yok"), el porcentaje no es el 100%, por lo que pueden aparecer respuestas inventadas cuando la informacion no esta en las fuentes.
- Idiomas: solo turco e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto: no disponible, lo que impide calcular cuantos documentos pueden incluirse en una ventana de RAG sin truncar.
- Licencia: bilge-community-1.0 con etiqueta "other" en Hugging Face. La model card enlaza a LICENSE y a bilge.gov.tr/license, e indica que el modelo se deriva de Bilge-9B-Base de TÜBİTAK BİLGEM y que no existe asociacion ni aprobacion de TÜBİTAK o BİLGEM. Conviene revisar las condiciones exactas de uso comercial antes de integrarlo en un producto.
- Dependencia del modelo base: el adaptador no es autonomo; hay que cargar BILGEM-AI/Bilge-9B-base, cuyas condiciones de licencia son independientes.
- Baja adopcion: 64 descargas y 0 likes en el momento de crear esta ficha; no hay evidencia publica de uso en produccion ni de revisiones de terceros.
- Evaluacion no replicada: los datos de la tabla de "3.002 preguntas" proceden solo del autor; no hay un benchmark publico independiente ni codigo de evaluacion publicado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eqlx-ai/eqlx-Bilge-9B-Finans-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Sitio del autor: https://eqlx.ai/tr
- Licencia Bilge: https://bilge.gov.tr/license
- Licencia del adaptador: LICENSE (en el repositorio de Hugging Face)
