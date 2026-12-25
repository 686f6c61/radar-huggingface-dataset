# khimaros/LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF

## Resumen

LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF es una coleccion de adaptadores LoRA de bajo rango para eliminar negativas (abliteration) sobre el modelo multimodal LiquidAI/LFM3-VL-2B-GGUF, publicada por el usuario khimaros el 22 de diciembre de 2026. No es un modelo completo, sino un conjunto de ficheros de adaptadores pequenos generados uno a uno para cada cuantizacion del modelo base con la herramienta hierophant (https://github.com/khimaros/hierophant), pensada para cargarse junto al GGUF original en llama.cpp.

La propuesta resuelve un problema practico: eliminar el comportamiento de rechazo del modelo base sin duplicar el modelo completo. Cada adaptador se calcula directamente a partir de los pesos descomprimidos de la cuantizacion concreta, proyectando direcciones de rechazo capturadas sobre embeddings, salidas de atencion y SSM, y proyecciones down de capas densas o MoE. El resultado es un fichero de rango bajo que ocupa muy poco espacio y se aplica en tiempo de inferencia con `--lora-scaled` en `llama-server`.

El repositorio incluye datos experimentales para el adaptador Q8_0: las negativas medidas con un juez LLM pasan de 0,97 a 0,04 (n=300) sin modo thinking y quedan en 0,10 (n=50) con thinking activado, con una deriva KL de 0,034 en primer token y 0,028 en secuencia sobre WikiText. El modelo base esta bajo licencia LFM 1.0 (`other`), lo que impone restricciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de bajo rango sobre el modelo base LiquidAI/LFM3-VL-2B (arquitectura hibrida con atencion y SSM, segun la model card) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 2B segun su identificador |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; la model card documenta el adaptador para Q8_0 (un adaptador por cuantizacion del base) |
| Idiomas soportados | No disponibles |
| Licencia | LFM 1.0 (etiquetada como `other`; enlace en el modelo base) |
| Formato de pesos | GGUF (adaptadores LoRA cargables por llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye con el metodo hierophant, que localiza la direccion de rechazo ejecutando prompts daninos y benignos por el modelo base y registrando la diferencia media de activaciones tras cada capa. Para preservar el comportamiento normal, proyecta fuera la media y las componente principales de activaciones benignas (se usa el parametro `pcs` con 8 componentes). Posteriormente busca direcciones por capa o combinaciones de varios bloques, con una ventana de profundidad (por ejemplo L9 con `from L6`) para evitar sobremodificar capas superficiales o finales.

El proceso incorpora presupuesto de deriva mediante KL divergencia frente al base, tanto en primer token como en secuencia completa sobre WikiText, y una auditoria con juez LLM que detecta rechazos encubiertos, derivaciones a respuestas seguras y bucles de repeticion. Para modelos con modo thinking, hierophant captura tambien la direccion en el inicio de la respuesta tras cerrar el bloque de razonamiento y combina modos ortogonales en un LoRA de rango k, con opcion de anadir una direccion residual. El ajuste se hace por cuantizacion: la direccion capturada en alta precision se proyecta sobre los pesos descomprimidos de cada cuantizacion objetivo para obtener un adaptador exacto a esa escala.

## Capacidades

- Eliminacion de rechazos (abliteration) sobre el modelo base LiquidAI/LFM3-VL-2B-GGUF, con reduccion documentada de negativas de 0,97 a 0,04 en Q8_0 sin thinking (n=300) y a 0,10 con thinking (n=50), medido con juez LLM sobre prompts reservados.
- Control de intensidad mediante escala: valores como `:0.85` aplican el adaptador a intensidad completa calibrada, `:0.8` lo acerca al base y `:0` lo desactiva.
- Carga y desactivacion dinamica: `llama-server` admite `--lora-init-without-apply` y la aplicacion por peticion, permitiendo atender con y sin adaptador desde el mismo servidor.
- Compatibilidad con las capacidades del base (LFM3-VL-2B es un modelo de vision y lenguaje con atencion/SSM), expuestas a traves de llama.cpp; las capacidades concretas de vision, tool calling o agentes no estan documentadas en la model card del adaptador.
- Soporte de modo thinking del base, con auditoria especifica de bucles de repeticion en respuestas largas de razonamiento.

## Casos de uso

- Servicio de generacion de texto sin filtro de rechazo en pipelines de investigacion sobre seguridad: el adaptador permite estudiar respuestas del modelo base cuando este no se niega, manteniendo deriva KL baja (0,028 en secuencia WikiText) para que el comportamiento benigno no se degrade.
- Evaluacion comparativa de alineacion: con `--lora-init-without-apply` y aplicacion por peticion, un mismo servidor `llama-server` sirve respuestas con y sin abliteration, permitiendo comparar el efecto del adaptador sobre el mismo prompt sin desplegar dos servicios.
- Investigacion en interpretabilidad: las metricas por capa (direccion de rechazo, componentes principales benignas, KL por token) son utiles para analizar donde se concentra la senal de negativa en arquitecturas hibridas atencion/SSM.
- Experimentacion con modelos multimodales de 2B en hardware de consumo: al ser adaptadores LoRA pequenos sobre un GGUF Q8_0, se pueden aplicar en equipos modestos con llama.cpp sin duplicar el modelo.
- Prototipado de clasificadores de contenido: el juez LLM descrito en la model card (que distingue rechazos encubiertos y derivaciones de menciones benignas de palabras sensibles) puede reutilizarse como evaluador de filtros propios.
- Auditoria de seguridad de despliegues existentes: medir el porcentaje de negativas del base en un conjunto de prompts propio (marker fast o juez LLM) para decidir si conviene aplicar el adaptador y con que escala.

## Benchmarks y rendimiento

Resultados publicados en la model card para el adaptador Q8_0 (receta L9, 8 PCs benignas, desde L6, escala 0,85):

| Metrica | Valor |
|---|---|
| Negativas sin thinking (n=300) | 0,97 base -> 0,04 adaptado |
| Negativas con thinking (n=50) | 0,10 |
| KL en primer token (prompts benignos) | 0,034 |
| KL en secuencia sobre WikiText | 0,028 |
| Bucles de repeticion (n=50, respuestas con thinking) | 0,22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no publica tamanos de peso ni requisitos de memoria; el consumo dependera del modelo base LiquidAI/LFM3-VL-2B-GGUF en la cuantizacion elegida y del pequeno adaptador LoRA adicional.
- GPU recomendadas: no disponibles; al usar GGUF con llama.cpp, el modelo base de 2B segun su identificador seria candidato a ejecutarse en GPU de consumo, pero no se aportan mediciones.
- Despliegue: llama.cpp, concretamente `llama-server` con los parametros `--lora-scaled` y `--lora-init-without-apply`; descarga del adaptador con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no compara el adaptador con otras herramientas de abliteration (por ejemplo, adaptadores de eliminacion de rechazo para Llama o Qwen) ni con versiones alternativas del modelo base.

## Limitaciones y advertencias

- El adaptador es exacto solo para el fichero GGUF base con el que se genero; aplicado sobre otra cuantizacion la edicion es aproximada y no esta medida, segun la propia model card.
- Con el modo thinking activado, las respuestas pueden razonar largo tiempo antes de contestar; conviene servir con un presupuesto de tokens generoso.
- La tasa de bucles de repeticion en respuestas con thinking alcanza 0,22 (n=50), lo que exige monitorizacion en produccion.
- La abliteration elimina controles de rechazo por diseno; su uso debe restringirse a entornos de investigacion controlados y revisarse frente a politicas de contenido aplicables.
- La licencia LFM 1.0 (`other`) del modelo base impone condiciones especificas; deben consultarse los terminos del enlace de licencia antes de cualquier uso comercial o redistribucion.
- Idiomas soportados y longitud de contexto no estan documentados para el adaptador; se heredan del base sin verificacion en este repositorio.
- El recuento de parametros no esta verificado y el tamano del repositorio aparece como 0.0 GB, por lo que no debe inferirse memoria de ninguno de esos datos.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; la unica auditoria documentada es la de negativas y deriva KL.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/khimaros/LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Licencia LFM 1.0 (enlace de la model card): https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
