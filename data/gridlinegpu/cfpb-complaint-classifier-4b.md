# gridlinegpu/cfpb-complaint-classifier-4b

## Resumen

El CFPB complaint classifier (4B) es un adaptador LoRA de rango 16 y alpha 32 (unos 43 MB en safetensors) publicado por gridlinegpu sobre el modelo base Qwen/Qwen3.5-4B. No se distribuyen pesos fusionados: hay que cargar el adaptador encima del modelo base. Su tarea es leer la narrativa de una reclamacion de consumidor sobre una entidad financiera y devolver en JSON las tres etiquetas oficiales con las que se archivaria en la base de datos de reclamaciones de la CFPB (Consumer Financial Protection Bureau): producto, problema y subproblema.

El problema que aborda es la clasificacion automatica de reclamaciones financieras en una taxonomia jerarquica de tres niveles, un caso real de triaje documental donde el volumen exige preclasificar antes de la revision humana. Es relevante ahora porque el entrenamiento se hizo con reclamaciones publicas de la CFPB hasta julio de 2026 y, segun el autor, el organismo dejo de publicar los textos de las reclamaciones el 14 de agosto de 2026, por lo que este tipo de datos ya no estara disponible para nuevos ciclos de entrenamiento.

El autor es explicito sobre el rendimiento: acierta las tres etiquetas a la vez en el 38,8 % de los casos, aunque el producto por separado lo acierta en el 92,9 %. El uso previsto es ordenar reclamaciones para que una persona las revise, no decidir sobre ellas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | Modelo base de 4B (denso segun la denominacion del base); adaptador de unos 43 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la entrada se trunca a 3000 caracteres) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el ejemplo de uso carga el base en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, no fusionado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 (aproximadamente 43 MB en safetensors) entrenado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador no modifica la arquitectura del base: se inyecta en capas lineales seleccionadas y se carga con `PeftModel.from_pretrained` o con el soporte `--enable-lora --max-lora-rank 16` de vLLM. La generacion se hace con decodificacion codiciosa (`do_sample=False`, temperatura 0) y con el modo de razonamiento desactivado (`enable_thinking=False`), y la salida esperada es un objeto JSON con tres claves.

Los datos de entrenamiento son reclamaciones publicas del CFPB Consumer Complaint Database con las etiquetas originales sin modificar. La ultima ronda uso 19.008 reclamaciones de 604 empresas, la mas reciente del 9 de julio de 2026, mayoritariamente de 2023 a 2026 y con un fuerte sesgo hacia cobro de deudas (15.743 de las 19.008). Esta ronda continuo dos rondas previas de 7.888 y 5.974 reclamaciones. El autor documento un escaneo de 2.000 reclamaciones de entrenamiento en busca de datos personales: no se encontraron correos, telefonos, direcciones ni numeros de la Seguridad Social, y como maximo 8 contenian algo parecido a un nombre y 2 algo parecido a un numero de cuenta. No se menciona uso de RLHF ni de DPO.

## Capacidades

- Clasificacion jerarquica de una reclamacion de consumidor en tres etiquetas oficiales de la CFPB: producto, problema y subproblema.
- Salida estructurada en JSON con las claves `product`, `issue` y `sub_issue`, copiando literalmente el texto de la etiqueta oficial; cadena vacia en `sub_issue` cuando no aplica.
- Condicionamiento al contexto de la reclamacion: empresa, mes de recepcion y texto de la narrativa (truncado a 3000 caracteres).
- Generacion de texto en ingles heredada del modelo base Qwen3.5-4B, aunque el ajuste esta orientado a la tarea de clasificacion.
- Modo de razonamiento desactivable: el autor recomienda `enable_thinking=False` y temperatura 0 para la tarea.
- No se documentan capacidades de tool calling, uso como agente, vision, audio ni multilingueismo mas alla del ingles.

## Casos de uso

- Triaje de reclamaciones financieras: el modelo lee la narrativa y propone producto, problema y subproblema para que un analista confirme o corrija. El producto ya acierta en el 92,9 % de los casos, asi que la primera capa de enrutamiento por producto es fiable.
- Enrutamiento por area de negocio antes de la revision humana: con la etiqueta de producto a un 92,9 % de acierto, se puede dirigir cada expediente al equipo de cobro de deudas, tarjetas, prestamos, hipotecas o cuentas sin pasar por una lectura manual previa.
- Analisis de tendencias en reclamaciones: al clasificar lotes historicos con etiquetas de producto e issue (55,3 % de acierto en issue), se pueden construir series de queja por tipo y detectar areas en crecimiento antes de revisar casos individuales.
- Punto de partida para un modelo propio de clasificacion: al ser un adaptador LoRA de 43 MB sobre un base Apache 2.0, sirve como inicializacion para ajustes especificos con los datos de una entidad o con una taxonomia distinta.
- Revision de la taxonomia de la CFPB sobre conjuntos publicos: aplicar el modelo a reclamaciones archivadas y comparar etiquetas predichas con las oficiales permite estimar la consistencia de la clasificacion original, con la cautela de que las etiquetas archivadas no siempre son las mejores.
- Priorizacion de expedientes en un flujo interno: con salida JSON y decodificacion determinista (temperatura 0), el modelo es integrable en un pipeline que reenvia a revision humana por orden de riesgo del producto o del issue detectado.
- Investigacion sobre clasificacion de texto financiero en ingles: el par base + adaptador permite reproducir el experimento y analizar el rendimiento de LoRA de rango 16 sobre una taxonomia de tres niveles.

## Benchmarks y rendimiento

El autor evaluo el adaptador sobre 694 reclamaciones recibidas entre el 12 y el 29 de julio de 2026, de unas 132 empresas, mas recientes que cualquier reclamacion de la ultima ronda de entrenamiento y puntuadas una sola vez.

| Metrica | Este modelo | Intervalo del 95 % | Version anterior |
|---|---:|---:|---:|
| Las tres etiquetas correctas | 38,8 % (269/694) | 35,2 - 42,4 | 32,1 % (223/694) |
| Producto correcto | 92,9 % (645/694) | 90,8 - 94,6 | 85,6 % (594/694) |
| Issue correcto | 55,3 % (384/694) | 51,6 - 59,0 | 47,7 % (331/694) |
| Sub-issue correcto | 39,6 % (275/694) | 36,1 - 43,3 | 32,9 % (228/694) |

Baseline de referencia: predecir siempre la respuesta mas frecuente acierta las tres etiquetas en el 23,2 % (161/694). Sobre las 595 reclamaciones del test que no se parecen a las de entrenamiento, el acierto en las tres etiquetas es del 39,0 % (232/595, intervalo del 95 % de 35,2 a 43,0). En un test anterior de 1.500 reclamaciones sobre cinco empresas el acierto era del 54,5 % (817/1500), pero el autor advierte de que no debe usarse ese numero: se empleo para elegir los datos de entrenamiento y 485 reclamaciones se parecen a las de los ciclos anteriores. El desglose por categoria en el test final muestra 223 de 546 en cobro de deudas frente a 46 de 148 en el resto. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador suma unos 43 MB en safetensors; el coste esta en el base de 4B. En bfloat16, como en el ejemplo del autor, el modelo completo ocupa del orden de 8-9 GB de VRAM con overhead de ejecucion; en 4 bits baja a unos 3-4 GB, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: cabe en RTX 4080/4090 (16-24 GB) con margen en bfloat16, y en RTX 3090/4070 Ti (12-16 GB) en cuantizacion 8 bits o 4 bits. Para despliegue en servidor, A100 40/80 GB o H100 80 GB permiten batching amplio con vLLM.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 8 GB o mas en 4 bits y desde 10-12 GB en bfloat16, segun el overhead del runtime.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules`, transformers con `peft.PeftModel`, y, combinando el base con el adaptador fusionado, llama.cpp, Ollama o TGI. El autor solo documenta las dos primeras.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion esta limitada a `max_new_tokens=80` con decodificacion codiciosa, lo que acota la salida a un JSON corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto tres etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gridlinegpu/cfpb-complaint-classifier-4b | LoRA de 43 MB sobre base de 4B | No disponible | 38,8 % (694 casos) | Apache 2.0 | Hugging Face |
| Version anterior del mismo autor | LoRA sobre base de 4B | No disponible | 32,1 % (694 casos) | Apache 2.0 | No disponible |
| Qwen/Qwen3.5-4B sin ajustar | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas especificas de clasificacion CFPB | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion proporcionada otros adaptadores publicos de clasificacion de reclamaciones CFPB comparables.

## Limitaciones y advertencias

- El modelo falla al menos una de las tres etiquetas en aproximadamente seis de cada diez reclamaciones del test; el acierto conjunto es del 38,8 %. Debe usarse para ordenar y preclasificar, nunca para decidir.
- Sesgo de dominio: casi no ha visto reclamaciones de informes de credito (39 de 19.008 en entrenamiento, ninguna en el test) y esta dominado por cobro de deudas (15.743 de 19.008). Rinde 223 de 546 en cobro de deudas frente a 46 de 148 en el resto.
- Aprende como la gente presenta las reclamaciones, no cual es la etiqueta correcta: una etiqueta archivada no siempre es la mejor etiqueta y el modelo no dice quien tiene razon.
- Requiere en el prompt el nombre de la empresa y el mes de recepcion; sin ellos el comportamiento no esta garantizado.
- La entrada se trunca a 3000 caracteres, por lo que reclamaciones largas pierden informacion.
- Solo ingles. La salida debe decodificarse como JSON estricto; no se documenta validacion de esquema ni manejo de respuestas mal formadas.
- Riesgo de alucinacion en las etiquetas: el prompt exige copiar literalmente el texto oficial de la CFPB, pero no hay muesta de que el modelo no invente etiquetas fuera de la taxonomia.
- Restricciones de licencia: Apache 2.0, igual que el base Qwen3.5-4B. Los datos son publicos de la CFPB, pero el modelo no esta avalado por la CFPB.
- No es asesoramiento legal ni financiero y no debe usarse para tomar decisiones sobre personas.
- Caveat de reproducibilidad: el autor indica que no ha vuelto a ejecutar los snippets contra los archivos publicados, y la vista previa del repo informa de 0,0 GB, lo que no cuadra con los 43 MB citados.
- Los datos de la CFPB dejaron de publicarse el 14 de agosto de 2026, por lo que reevaluar con datos posteriores no es posible con la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gridlinegpu/cfpb-complaint-classifier-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://gridlinegpu.com
- CFPB Consumer Complaint Database: no disponible en la informacion proporcionada (enlace no incluido en la model card)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
