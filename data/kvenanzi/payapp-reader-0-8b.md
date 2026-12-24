# kvenanzi/payapp-reader-0.8b

## Resumen

`payapp-reader-0.8b` es un modelo de vision-lenguaje derivado de Qwen/Qwen3.5-0.8B, ajustado por kvenanzi para una tarea muy concreta: leer la pagina resumen de una solicitud de pago de un contratista en Estados Unidos (application for payment) y devolver nueve importes en formato JSON. El modelo base tiene 852.985.920 parametros de pesos completos y el ajuste se realizo con supervision sobre 3.000 paginas generadas sinteticamente, sin utilizar ninguna pagina real en entrenamiento.

La relevancia practica del modelo no es su tamano, sino la mejora en lectura exacta de cifras: frente al 83,1% del modelo base sin entrenar, este ajuste alcanza un 97,8% de cifras leidas exactamente sobre 77 paginas publicas reales de 44 contratistas no vistas durante el entrenamiento (con un rango del 95% de 96,6% a 98,9%). El autor advierte que parte de la ganancia proviene simplemente de forzar el formato de respuesta.

Se trata de un modelo de investigacion de un experimento pequeno, no de un producto. El autor recomienda explicitamente que una persona revise los importes extraidos antes de usarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-0.8B (image-text-to-text), detalles de arquitectura del base no disponibles |
| Parametros totales | 852.985.920 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo multimodal de entrada imagen y texto que genera texto, con unos 853 millones de parametros. Los detalles internos de la arquitectura de Qwen3.5-0.8B (tipo de atencion, capas, dimensiones) no estan disponibles en la informacion proporcionada.

El ajuste se realizo con supervision sobre 3.000 paginas **generadas** (sinteticas) de solicitudes de pago de contratistas. No se empleo ninguna pagina real en el entrenamiento. La tarea esta definida por un prompt fijo: se desactiva el modo de pensamiento (`enable_thinking=False`), se envia la imagen de la pagina y se pide un unico objeto JSON con nueve claves concretas (`original_contract_sum`, `net_change_orders`, `contract_sum_to_date`, `total_completed_and_stored`, `total_retainage`, `total_earned_less_retainage`, `previous_certificates`, `current_payment_due`, `balance_to_finish`), con reglas especificas para importes en blanco o con guion (0.00) y para importes entre parentesis (signo menos). No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras.

## Capacidades

- Lectura de la pagina resumen de una solicitud de pago de contratista estadounidense y extraccion de nueve importes exactos en JSON.
- Capacidad multimodal de entrada imagen y texto heredada del modelo base Qwen3.5-0.8B.
- Generacion de texto conversational segun los metadatos del modelo (pipeline `image-text-to-text`).
- Mantenimiento del formato de salida JSON estricto ("un objeto JSON y nada mas") con las reglas indicadas en el prompt.
- Tratamiento de casos especiales: importes en blanco o con guion como 0.00 y parentesis como negativo.
- Modo de pensamiento desactivable mediante `enable_thinking=False` (etiquetas think del modelo base; el ajuste recomienda desactivarlo).
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades de audio: no disponibles o no documentadas.

## Casos de uso

- Revision de cuentas financieras de obra: batch de facturas de contratistas para comparar importes, cuentas a pagar o deteccion de discrepancias contables. El modelo entrega un JSON estructurado listo para volcar a una base de datos, con la advertencia de que un revisor humano valide las cifras.
- Automatizacion de entrada de datos en un ERP de construccion: digitalizar las paginas escaneadas o PDF convertidas a imagen, extraer los nueve importes y precargar el flujo de aprobacion de pago. Al limitarse a la pagina resumen no sustituye a la lectura del desglose de partidas, pero reduce el trabajo manual en el paso critico.
- Control de retenciones y pagos previos: los campos `total_retainage`, `previous_certificates` y `current_payment_due` permiten generar alertas si la retencion supera el porcentaje contractual o si el pago acumulado excede el contrato.
- Como componente dentro de un pipeline multimodal mayor: usar el JSON del modelo como paso de preextraccion y encadenar un modelo o reglas deterministicas para verificar que `contract_sum_to_date` coincide con la suma de `original_contract_sum` y `net_change_orders`. El prompt pide leer tal cual, sin corregir, de modo que las discrepancias detectadas son senal de error en el documento.
- Investigacion sobre ajuste de modelos de vision-lenguaje muy pequenos: el modelo sirve como referencia reproducible de fine-tuning de 0,8B con datos sinteticos y evaluacion sobre paginas reales, con una mejora documentada de 83,1% a 97,8%.
- Demostracion o prototipo local: con aproximadamente 1,7 GB de pesos en safetensors y entorno transformers, puede ejecutarse en GPUs de consumo para demostraciones de extraccion documental sin dependencia de APIs externas.
- Procesos de auditoria documental: al ser de licencia Apache 2.0 y poder correr en local, es apto para pilotos donde los documentos no pueden salir de la red interna, siempre que se acepte la limitacion de que solo lee la pagina resumen.

## Benchmarks y rendimiento

Unica metrica publicada en la model card: porcentaje de cifras leidas exactamente sobre 77 paginas reales publicas de 44 contratistas no vistas en entrenamiento.

| Modelo | Cifras leidas exactamente | Rango 95% |
|---|---|---|
| Qwen3.5-0.8B antes del ajuste | 83,1% | 73,5% - 91,1% |
| payapp-reader-0.8b | 97,8% | 96,6% - 98,9% |

El autor indica ademas que, puntuando el formato de la respuesta original con generosidad, el modelo base lee alrededor del 93%, de modo que parte de la ganancia es de formato mas que de exactitud intrinseca. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32, unos 3,4 GB; bf16/fp16, aproximadamente 1,7-2 GB, mas el overhead de KV cache y el procesador de vision, no cuantificado en la informacion disponible).
- Cabe sin problemas en GPU de consumo: RTX 4090, RTX 3090, RTX 4070, e incluso en GPUs de 8 GB y posiblemente menos en bf16, dado el tamano de 1,7 GB del repo. No hay requisitos oficiales publicados.
- En CPU puede ejecutarse en bf16 con llama.cpp o similares, pero no se distribuyen pesos GGUF en el repo; habria que convertir los safetensors.
- Opciones de despliegue: transformers (libreria indicada), con posible exportacion a vLLM o TGI; no se documenta ninguna configuracion especifica. El prompt requiere desactivar el modo de pensamiento (`enable_thinking=False`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos publicados equivalentes de extraccion estructurada de solicitudes de pago de contratistas en la informacion disponible. La comparacion natural es con su modelo base.

| Modelo | Parametros | Contexto | Rendimiento en la tarea (cifras exactas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| payapp-reader-0.8b | 852.985.920 | no disponible | 97,8% | Apache 2.0 | Hugging Face (descargas: 0, likes: 0 en el momento de la consulta) |
| Qwen/Qwen3.5-0.8B (sin ajuste) | ~0,8B | no disponible | 83,1% con un prompt equivalente | Apache 2.0 (herencia del base, no confirmado en la informacion) | Modelo publico de Qwen |

Otros modelos comparables: no disponibles.

## Limitaciones y advertencias

- Alcance muy reducido: lee solo los nueve importes de la pagina resumen, no la tabla de line items.
- Evaluacion con exclusiones: las paginas con cifras tachadas se dejaron fuera del conjunto de prueba, por lo que documentos reales desordenados son mas dificiles de lo que sugiere el 97,8%.
- Resolucion: las paginas se redujeron a 1.400 pixeles en el lado mayor; imagenes con mejor resolucion o formato no fueron evaluadas.
- Entrenamiento totalmente sintetico: 3.000 paginas generadas y ninguna real, lo que introduce un salto de dominio frente a documentos de produccion.
- Riesgo de alucinacion y de lectura incorrecta de cifras en documentos con tachaduras, marcas manuscritas o formatos distintos a los de EE. UU.
- Idioma: solo ingles; no se ha evaluado en otros idiomas ni en formatos de solicitud de pago de otros paises.
- El autor califica el modelo como de investigacion, no un producto, y recomienda la revision humana de lo leido.
- Riesgo de sobreajuste al formato: parte de la mejora proviene de la salida JSON estricta, segun el propio autor.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de notificacion y conservacion de avisos; sin clause adicionales documentadas.
- Metadatos de popularidad nulos (0 descargas, 0 likes) y modelo creado el 24 de diciembre de 2026: sin validacion de la comunidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kvenanzi/payapp-reader-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Otros enlaces (paper, blog, repositorio, demo): no disponibles.
