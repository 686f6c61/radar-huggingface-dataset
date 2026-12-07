# IncMac/PolyVu-Robotics-v0

## Resumen

PolyVu-Robotics-v0 es un ajuste fino por aprendizaje por refuerzo (RL) del modelo google/gemma-4-31B-it, publicado por IncMac como prueba de concepto de su pipeline de generacion de datos sinteticos de entrenamiento sobre el "alfabeto de maquinas" (una descomposicion de sistemas mecanicos en partes funcionales fundamentales). El modelo no se presenta como producto final, sino como "recibo" verificable de que los datos generados por la empresa producen mejoras medibles en un benchmark publico e independiente, NewtonBench (HKUST), orientado a tareas de descubrimiento cientifico sobre sistemas fisicos simulados.

El modelo conserva la arquitectura y el tamano del base: 31.273.086.512 parametros totales en formato safetensors, con un repositorio de 62,6 GB, lo que sugiere pesos en BF16/F16 sin cuantizar. La licencia declarada es Apache 2.0 y el entrenamiento se describe como una unica ronda piloto de RL con presupuesto deliberadamente reducido.

Su relevancia es doble: por un lado, demuestra que la supervision estructurada sobre el funcionamiento de sistemas fisicos mejora el razonamiento agencial en tareas de descubrimiento de leyes (hasta +2,8 puntos en la lane de sistemas interactivos sin herramientas); por otro, es un ejemplo de modelo publicado fundamentalmente como evidencia empirica, con un conjunto de resultados acotado y reconocido como direccional, no estadisticamente concluyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-31B-it); detalles internos no disponibles |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors de 62,6 GB, compatible con cuantizacion posterior a 8/4 bits mediante herramientas estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer decoder-only de 31,27 mil millones de parametros, y se ajusta mediante RL sobre supervision generada por IncMac a partir de su "tabla periodica de maquinas": un conjunto de partes funcionales fundamentales descubierto computacionalmente y verificado contra el registro completo de patentes modernas de EE. UU. Los datos de entrenamiento incluyen maquinas reales explicadas, pares de maquinas casi identicas que difieren en exactamente una parte funcional, maquinas novedosas nunca construidas y habilidades ordenadas por complejidad medida.

El entrenamiento consistio en una unica ronda piloto ("one training round") con un presupuesto autoimpuesto muy reducido. No se detallan el numero de tokens, la composicion exacta del dataset, ni si se emplearon tecnicas adicionales como DPO o decodificacion especulativa. La model card reconoce explicitamente que el equipo no se define como experto en construccion de modelos y que el ajuste se realizo unicamente para validar el valor de sus datos.

## Capacidades

- Generacion de texto y razonamiento cientifico sobre sistemas fisicos simulados.
- Descubrimiento de leyes subyacentes en experimentos interactivos (lane "interactive systems" de NewtonBench).
- Razonamiento simbolico y ajuste de ecuaciones a partir de datos experimentales.
- Ejecucion de codigo como herramienta: el agente puede escribir y ejecutar Python en cada paso del bucle experimental para planificar ensayos, procesar mediciones y ajustar leyes.
- Modo sin herramientas (tool-free): resolucion por razonamiento puro, sin ejecucion de codigo.
- Razonamiento agencial multi-paso dentro de un bucle de experimentacion.
- Eficiencia mejorada: el modelo entrenado razona con un 2-8 % menos de tokens que el base en las lanes con mejora.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Descubrimiento de leyes fisicas en entornos simulados: el modelo puede actuar como agente que disena experimentos, ejecuta codigo Python para medir y ajusta la ley subyacente, aprovechando su mejora de +2,3 puntos en la lane interactiva con ejecucion de codigo.
- Investigacion en didactica de la ingenieria: generar explicaciones estructuradas de maquinas reales descompuestas en partes funcionales, util para materiales docentes sobre principios de funcionamiento.
- Generacion de pares contrafactuales para analisis de diseño: a partir de dos maquinas que difieren en una sola parte, el modelo puede razonar sobre que cambia funcionalmente y por que.
- Prototipado de pipelines de evaluacion cientifica: servir como baseline ajustado para comparar tecnicas de RL sobre benchmarks de descubrimiento (NewtonBench) con protocolo identico al base.
- Asistencia a ingenieros en analisis de patentes: el modelo puede ayudar a descomponer un sistema descrito en lenguaje tecnico en su alfabeto de partes funcionales, aunque esta capacidad no se ha validado formalmente en la model card.
- Experimentacion con agentes que combinan razonamiento y ejecucion de codigo: el modelo es un caso de estudio de como el RL sobre datos estructurados reduce el error numerico (15-50 %) y el consumo de tokens (2-8 %) en tareas de ajuste de leyes.

## Benchmarks y rendimiento

Resultados en NewtonBench (HKUST), protocolo identico para base y ajustado, misma maquina y mismo scoring:

| Lane de tarea | Modo de agente | Base | Tras entrenamiento | Cambio |
|---|---|---|---|---|
| Sistemas interactivos (descubrir ley oculta de un montaje fisico en vivo) | Sin herramientas | 59,4 % | 62,2 % | +2,8 pts |
| Sistemas interactivos | Con ejecucion de codigo | 69,8 % | 72,1 % | +2,3 pts |
| Ecuaciones simbolicas | Con ejecucion de codigo | 81,9 % | 83,8 % | +1,9 pts |
| Ecuaciones simbolicas | Sin herramientas | 40,6 % | 41,0 % | sin cambio |

Observaciones adicionales reportadas: el error numerico en respuestas incorrectas cae entre un 15 % y un 50 %; el modelo entrenado usa entre un 2 % y un 8 % menos tokens; la mejora se da en la mayoria de celdas individuales de dificultad, no solo en la media agrupada. Los intervalos de confianza agrupados de base y ajustado aun se solapan a escala piloto, y la tercera familia de tareas de NewtonBench (razonamiento contrafactual abstracto) no se evaluo en esta ronda.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/F16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se requieren 2 GPU de 48 GB o una de 80 GB.
- Cuantizacion a 8 bits: ~31-33 GB de pesos, viable en una A100 40 GB o H100 40 GB con margen ajustado.
- Cuantizacion a 4 bits: ~16-18 GB de pesos, cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado.
- GPU recomendadas: H100 80 GB, A100 80 GB para BF16; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: al ser safetensors de un modelo Gemma, es compatible con vLLM, TGI, llama.cpp (tras conversion a GGUF) y Ollama (tras conversion), aunque no se han publicado recetas especificas para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyVu-Robotics-v0 (este) | 31,27 B | no disponible | RL sobre datos de estructura de maquinas; evaluado en NewtonBench | Apache 2.0 | Hugging Face, 66 descargas |
| google/gemma-4-31B-it (base) | 31,27 B | no disponible | Modelo instructivo generalista | Gemma license (segun el base) | Hugging Face |
| Alternativas de razonamiento cientifico de ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos de ~30 B evaluados con el mismo protocolo en NewtonBench en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Los resultados son de escala piloto: una sola ronda de entrenamiento y presupuesto reducido; los intervalos de confianza de base y ajustado se solapan, por lo que las mejoras son senal direccional, no prueba estadistica.
- La mejora se concentra en las lanes de sistemas fisicos; la lane mas abstracta (ecuaciones simbolicas sin herramientas) queda plana.
- No se evaluo la tercera familia de tareas de NewtonBench (razonamiento contrafactual abstracto); sus resultados se publicaran en una ola posterior.
- No hay control con datos genericos: no se puede atribuir la mejora especificamente a los datos de IncMac frente a entrenamiento RL generico hasta la siguiente fase.
- La model card no documenta sesgos conocidos, tasas de alucinacion, idiomas soportados ni longitud de contexto; estos datos deben obtenerse del modelo base.
- Riesgo de alucinacion en razonamiento cientifico abierto: aunque el error numerico baja, el modelo sigue fallando en una fraccion relevante de tareas (p. ej. 37,8 % en sistemas interactivos sin herramientas).
- Licencia Apache 2.0 declarada por el autor; conviene verificar la compatibilidad con la licencia del modelo base google/gemma-4-31B-it antes de uso comercial, ya que Gemma suele distribuirse bajo su propia licencia con condiciones adicionales.
- Modelo publicado como prueba de concepto, no como producto: no hay garantias de mantenimiento, soporte ni actualizaciones.
- El repositorio tiene 66 descargas y 0 likes; no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IncMac/PolyVu-Robotics-v0
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Benchmark NewtonBench (HKUST, arXiv): no se proporciona URL directa en la informacion disponible; referencia citada como publicacion arXiv de HKUST.
- Repositorio o blog de IncMac: no disponible en la informacion proporcionada.
