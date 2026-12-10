# artinos/Colibri-4B

## Resumen

Colibri-4B es un adaptador LoRA sobre el modelo base Qwen3.5-4B, desarrollado por Artinos en colaboracion con White Circle dentro del marco de competicion Halo. No es un modelo generativo de proposito general: su funcion es clasificar y puntuar opciones (o etiquetas booleanas) contra un estado y una instruccion proporcionados por el usuario. Combina un adaptador LoRA entrenado sobre el backbone congelado con una cabeza de decision denominada Clef, que incorpora un termino bilineal estado-opcion.

El modelo esta especializado en tareas de decision condicionada por evidencia, con enfasis en casos donde un cambio en la evidencia debe alterar la eleccion correcta. Se distribuye para ingles y portugues brasileno, y su interes principal reside en que demuestra una mejora sustancial frente a Nadia 1.5 Large en pares de evidencia cambiante (140/192 frente a 30/192 en el conjunto agrupado), aunque con un rendimiento practicamente identico en benchmarks historicos de proposito general.

La relevancia actual del modelo es acotada pero especifica: sirve como referencia para quienes investigan modelos de decision ligeros que separan la representacion del backbone de la logica de seleccion, y para equipos que necesiten un componente de clasificacion de opciones con contrato de entrada bien definido. No esta pensado como sustituto de un LLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B congelado + cabeza de decision Clef (termino bilineal estado-opcion) |
| Parametros totales | no disponible (adaptador LoRA; backbone Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), portugues brasileno (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, joint_head.safetensors) |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone Qwen3.5-4B congelado al que se le acopla un adaptador LoRA+ y una cabeza Clef con un termino bilineal estado-opcion. El backbone no se modifica durante el entrenamiento; solo se entrenan el adaptador y la cabeza. El runner publico (`decide.py`) carga el backbone fijado en una revision concreta y aplica el adaptador y la cabeza para producir probabilidades sobre las opciones o sobre el valor booleano.

El linaje seleccionado proceso 514.173.719 tokens de entrada nativos. En el ultimo experimento, dos copias vieron 3.072 decisiones en ingles y portugues brasileno cada una a lo largo de 48 actualizaciones. El contrabalanceo de la redaccion de la evidencia produjo 134 pares de desarrollo correctos de 192, frente a 120 del control lexico y 42 del padre compartido. El corpus inicial contenia 888.200 decisiones, con fuentes como Procedural Pile, PRESTO, HH-RLHF, WANLI, VitaminC, Taskmaster, MultiEURLEX y DROP. No se menciona RLHF ni DPO en la informacion disponible; el entrenamiento se describe como supervisado sobre pares de decision.

## Capacidades

- Puntuacion de opciones: dado un estado y una instruccion, devuelve la clave de opcion seleccionada y las probabilidades de cada opcion.
- Clasificacion booleana: el campo `noul` (tambien aceptado como `boolean`) devuelve la probabilidad de que el valor sea verdadero.
- Decision condicionada por evidencia: capacidad medida de cambiar la eleccion cuando cambia la evidencia, con mejora notable frente a Nadia 1.5 Large.
- Soporte bilingue: ingles y portugues brasileno.
- Contrato de entrada estructurado en JSON con campos `state` y `questions`, y tipos `choice` y `noul`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta generacion de texto libre; el runner publico solo maneja texto de entrada y produce puntuaciones.

## Casos de uso

- Clasificacion de opciones en pipelines de decision: el modelo recibe un estado y una instruccion con criterios y devuelve la opcion seleccionada con probabilidades, lo que permite integrarlo como componente de enrutamiento en sistemas mayores.
- Verificacion de reglas de negocio: aplicar una regla condicional a una etiqueta observada (como en el ejemplo de la model card con la etiqueta `teal` y la regla que asigna `F` o `M`) y obtener una decision auditable.
- Evaluacion de sensibilidad a la evidencia: util en entornos donde la decision debe cambiar cuando cambia un dato, gracias a su rendimiento medido en pares de evidencia cambiante (140/192 agrupado).
- Moderacion o filtrado binario: usar el campo `noul` para obtener la probabilidad de que una afirmacion sea verdadera y calibrar un umbral sobre ejemplos etiquetados.
- Investigacion en modelos de decision: como referencia reproducible para estudiar la separacion entre representacion del backbone y logica de seleccion mediante cabeza Clef.
- Procesamiento bilingue en ingles y portugues brasileno: aplicable a tareas de decision en mercados o productos dirigidos a Brasil y a entornos angloparlantes.
- Pruebas de humo en CPU: el runner admite `--device cpu`, lo que permite validar el contrato de entrada sin GPU.

## Benchmarks y rendimiento

| Medicion en Apple M4 | Colibri-4B | Nadia 1.5 Large |
|---|---:|---:|
| Pares de evidencia cambiante, ingles | 68/96 | 4/96 |
| Pares de evidencia cambiante, portugues brasileno | 72/96 | 26/96 |
| Ambas variantes correctas, agrupado | 140/192 | 30/192 |
| Media de 15 benchmarks historicos, peso equitativo | 75,22% | 73,94% |
| Campos correctos con peso equitativo | 986/1.237 | 993/1.237 |

El test de transferencia cubre 48 escenarios retenidos con presentaciones repetidas. El remuestreo por escenario dio un intervalo del 95% de +44,27 a +69,79 puntos porcentuales para la ventaja en pares. Colibri obtuvo 0/32 en pares de desempate alfabetico. En los benchmarks historicos cada modelo gano siete, con un empate; el intervalo del 95% para la diferencia macro fue de -1,82 a +4,29 puntos. La puntuacion completa del Decision Index Public 0.3 para estos pesos liberados aun no se ha verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone Qwen3.5-4B en precision completa requiere del orden de 8-10 GB, y el adaptador y la cabeza anaden una fraccion pequena (repo de 0,2 GB).
- GPU recomendadas: no se especifican; los resultados se midieron en Apple M4, y el runner admite `--device cuda`.
- Cabe en GPU de consumo: probablemente si, dado el tamano del backbone de 4B, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runner propio (`decide.py`) con Python 3.12; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colibri-4B | Adaptador sobre Qwen3.5-4B | no disponible | Decision sobre opciones con cabeza Clef | Apache 2.0 | Hugging Face (artinos/Colibri-4B) |
| Colibri-2B | Adaptador sobre backbone de 2B | no disponible | Decision sobre opciones | no disponible | Hugging Face (artinos/Colibri-2B) |
| Nadia 1.5 Large | no disponible | no disponible | Decision sobre opciones | no disponible | Referenciado como comparador en la model card |

La comparacion cuantitativa disponible se limita a Nadia 1.5 Large: Colibri-4B supera ampliamente a Nadia en pares de evidencia cambiante, pero queda ligeramente por debajo en campos correctos con peso equitativo (986 frente a 993 de 1.237). No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo puntua opciones o valores booleanos.
- Rendimiento nulo en desempates alfabeticos (0/32), lo que lo inhabilita para tareas que dependan de orden lexicografico.
- La ventaja en benchmarks historicos no es concluyente: el intervalo del 95% de la diferencia macro incluye el cero (-1,82 a +4,29 puntos).
- La puntuacion completa del Decision Index Public 0.3 para estos pesos no esta verificada.
- Solo soporta ingles y portugues brasileno; no se documentan otros idiomas.
- Los umbrales de confianza deben calibrarse sobre ejemplos etiquetados de la tarea e idioma objetivo; las probabilidades no son directamente interpretables sin calibracion.
- El backbone se descarga en el primer uso desde una revision fijada; en entornos sin red hay que pasar `--base-dir`.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio incluye avisos de terceros (Cloudflare Clef, Qwen, Artinos Nadia 1.5 Large) que deben revisarse.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de calibracion erronea en las probabilidades devueltas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artinos/Colibri-4B
- Modelo companion Colibri-2B: https://huggingface.co/artinos/Colibri-2B
- Backbone Qwen3.5-4B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Release de competicion: https://huggingface.co/betitanx/Colibri-4B/tree/7c363b89d2243e31258f8354bf51955b1f5e54fe
- Registros de medicion: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/artifacts/selected-checkpoints.json
- Curacion y atribucion: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/curation/README.md
- Envio a la competicion: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/SUBMISSION.md
