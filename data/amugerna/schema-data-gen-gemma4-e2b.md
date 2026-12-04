# amugerna/schema-data-gen-gemma4-e2b

## Resumen

Schema Data Gen Gemma 4 E2B adapter v0.1.0 es un adaptador LoRA de bajo rango publicado por el usuario amugerna para el modelo base google/gemma-4-E2B-it-qat-q4_0-unquantized. Su proposito es generar tickets de soporte al cliente en coreano e ingles con un esquema de salida JSON compacto y verificable. El adaptador forma parte del proyecto Schema Data Gen, una herramienta de generacion de datos sinteticos cuyo flujo de trabajo usa por defecto el modelo Gemma sin modificar.

El adaptador es deliberadamente pequeno: el repositorio contiene 1.339.392 parametros en safetensors, correspondientes a deltas de entrenamiento LoRA de rango 8 aplicados sobre las proyecciones de atencion de texto. Se distribuye en dos formatos, un adaptador PEFT en la subcarpeta adapter-lr y un fichero GGUF compatible con llama.cpp. La evaluacion publicada por el autor indica que, con una fuerza de 0.6, el adaptador obtiene los mismos recuentos que el modelo base en las pruebas de esquema y de hechos, por lo que su utilidad practica esta todavia por demostrar.

La relevancia actual del modelo es limitada pero concreta: sirve como ejemplo de adaptacion ligera para generacion de datos sinteticos estructurados en un modelo Gemma 4 con cuantizacion QAT, y como caso de estudio de evaluacion de adaptadores LoRA en tareas de formato estricto. No es un modelo generalista ni compite en benchmarks de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre proyecciones de atencion de texto del modelo base Gemma 4 E2B |
| Parametros totales | 1.339.392 (deltas del adaptador, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | adaptador GGUF para usar con base QAT Q4_0; adaptador PEFT para base sin cuantizar |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones de atencion de texto del modelo base Gemma 4 E2B en su variante instruct con cuantizacion QAT. No modifica la arquitectura del transformer subyacente; solo anade matrices de bajo rango que ajustan los pesos de atencion. El entrenamiento utilizo 60 filas de tickets de soporte en coreano e ingles, 36 pasos, tamano de lote 2 y una tasa de aprendizaje de 0.00003. Se reservaron seis filas separadas para validacion. No se especifica la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable es la doble distribucion del adaptador: un fichero GGUF pensado para cargarse sobre el GGUF QAT Q4_0 de Google mediante llama-server con la opcion de LoRA escalada, y un adaptador PEFT para cargarse sobre el checkpoint sin cuantizar. El autor documenta el comando exacto de carga con llama.cpp b12502 y una fuerza de 0.6, que es la configuracion evaluada.

## Capacidades

- Generacion de tickets de soporte al cliente en coreano e ingles con salida JSON compacta y sujeta a esquema.
- Generacion de datos sinteticos estructurados para entrenamiento o pruebas de sistemas de atencion al cliente.
- Cumplimiento de esquema de salida verificado en 16 de 16 casos compact-JSON a fuerza 0.6.
- Verificacion automatica de hechos y acciones: 14 de 16 casos superados a fuerza 0.6.
- Carga como adaptador LoRA sobre el modelo base, sin necesidad de reentrenar ni redistribuir los pesos base.
- Compatibilidad con llama.cpp mediante fichero GGUF y con PEFT mediante la subcarpeta adapter-lr.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de datos sinteticos para entrenar clasificadores de tickets: el adaptador produce tickets con esquema JSON fijo en coreano e ingles, lo que permite poblar datasets de entrenamiento con etiquetas consistentes sin anotacion manual.
- Pruebas de regresion de pipelines de extraccion de entidades: al generar tickets con campos estructurados, se pueden validar parsers y validadores de esquema contra salidas controladas.
- Prototipado de sistemas de atencion al cliente bilingues: el adaptador permite generar conversaciones de ejemplo en coreano e ingles para evaluar flujos multi-turno antes de invertir en datos reales.
- Evaluacion comparativa de adaptadores LoRA: el modelo sirve como referencia reproducible para medir el efecto de un LoRA de rango 8 en tareas de formato estricto frente al modelo base.
- Generacion de casos de prueba para validadores de esquema JSON: los 16 casos compact-JSON documentados pueden replicarse como suite de pruebas de validacion.
- Demostracion de despliegue con llama.cpp: el fichero GGUF y el comando documentado permiten montar un servidor local de generacion de tickets con cuantizacion Q4_0 en hardware modesto.
- Investigacion sobre datos sinteticos de bajo coste: el entrenamiento con solo 60 filas y 36 pasos es un ejemplo de ajuste minimo para tareas de formato, util para estudiar limites del enfoque.

## Benchmarks y rendimiento

| Prueba | Adaptador (fuerza 0.6) | Modelo base sin modificar |
|---|---|---|
| Cumplimiento de esquema en casos compact-JSON | 16/16 | 16/16 |
| Verificacion automatica de hechos y acciones | 14/16 | 14/16 |

El autor senala que una muestra de entrega en ingles omitio el detalle de direccion incorrecta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Gemma 4 E2B y de la cuantizacion elegida (Q4_0 en GGUF o sin cuantizar en PEFT).
- GPU recomendadas: no disponible; el uso de Q4_0 sugiere viabilidad en GPU de consumo, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: probable con el GGUF Q4_0 del modelo base, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (llama-server b12502 o posterior) con `--lora-scaled adapter-lr.gguf:0.6`; PEFT cargando el adaptador desde la subcarpeta adapter-lr sobre el checkpoint sin cuantizar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schema Data Gen Gemma 4 E2B adapter | 1.339.392 (deltas LoRA) | no disponible | LoRA rank 8 para tickets JSON ko/en | Apache-2.0 | Hugging Face |
| Modelo base google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | Modelo instruct generalista con QAT | Apache-2.0 (segun el autor) | Hugging Face |
| Alternativas LoRA para generacion de datos sinteticos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es experimental segun su propio autor y no mejora los recuentos del modelo base en las pruebas publicadas.
- Entrenado con solo 60 filas y 36 pasos, lo que limita la generalizacion a dominios y estilos distintos de los tickets de soporte.
- Solo cubre coreano e ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion y de omision de detalles: se documento al menos un caso en el que se omitio el detalle de direccion incorrecta.
- La evaluacion se limita a 16 casos compact-JSON y 16 comprobaciones de hechos; la muestra es demasiado pequena para conclusiones robustas.
- La licencia Apache-2.0 se aplica a los ficheros del adaptador; el uso del modelo base queda sujeto a los terminos de Google para Gemma.
- Requiere descargar los pesos base desde Google; el repositorio del adaptador no los incluye.
- No hay informacion sobre sesgos, latencia en produccion ni comportamiento fuera del dominio de tickets.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/amugerna/schema-data-gen-gemma4-e2b
- Modelo base (checkpoint sin cuantizar): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- GGUF QAT Q4_0 del modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Proyecto Schema Data Gen: https://github.com/IamRed2/schema-data-gen
