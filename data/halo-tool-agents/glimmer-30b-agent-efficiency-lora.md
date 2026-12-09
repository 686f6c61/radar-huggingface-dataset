# halo-tool-agents/glimmer-30b-agent-efficiency-lora

## Resumen

El adaptador `glimmer-30b-agent-efficiency-lora` es un LoRA de rango 64 y alpha 128 entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` (aproximadamente 30.000 millones de parametros). Lo desarrolla el equipo halo-tool-agents en el marco de la competicion White Circle Halo (track ft-meta), bajo el nombre de equipo Glimmer Auditor. Su objetivo no es ampliar capacidades generales, sino convertir el modelo base en un agente de herramientas mas rapido y barato en tareas de shell y SQL: agrupa llamadas, se detiene en cuanto la respuesta es visible y consume muchas menos fichas de salida.

El adaptador se entrena con SFT sobre los episodios correctos mas cortos generados por el propio modelo (rejection-sampling fine-tuning, ronda 2), ejecutado con la herramienta Halo sobre una sola GPU B200 en Modal. La relevancia practica esta en la eficiencia: en los conjuntos de validacion retenidos reduce el consumo de tokens de salida a entre 0,20x y 0,47x respecto al base y las llamadas a herramientas a entre 0,28x y 0,55x, manteniendo o mejorando la precision final.

Es, por tanto, un adaptador especializado en eficiencia de agentes, no un modelo generalista: sus ganancias se concentran en familias de tareas shell y SQL, y su uso previsto es el ajuste por defecto del modelo base servido con vLLM y LoRA habilitado. No se dispone de informacion sobre idiomas soportados ni sobre arquitectura interna del modelo base mas alla de su nombre y tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer `meta-models/Muse-Glimmer-30B` |
| Parametros totales | Adaptador LoRA r=64, alpha=128; modelo base de ~30B (parametros exactos del base no disponibles) |
| Parametros activos | no disponible (el base no consta como MoE en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,8 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las capas del modelo base `Muse-Glimmer-30B`. No se modifica la arquitectura del transformer subyacente; el adaptador anade matrices de bajo rango que se cargan en tiempo de inferencia mediante PEFT o mediante el soporte nativo de LoRA de vLLM. El repo pesa 0,8 GB en safetensors, coherente con un adaptador de rango medio sobre un modelo de ~30B.

El entrenamiento sigue un esquema de rejection-sampling fine-tuning en su segunda ronda: se generan episodios de agente con el propio modelo, se filtran los episodios correctos y mas cortos (menos turnos y menos tokens), y se hace SFT sobre ellos. La ejecucion se realizo con la herramienta Halo sobre una unica GPU B200 en Modal. El objetivo de entrenamiento premia explicitamente la eficiencia: agrupar llamadas a herramientas y terminar en cuanto la respuesta esta disponible. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset mas alla de estas familias de episodios.

## Capacidades

- Razonamiento agéntico multi-paso sobre tareas de shell y SQL, con terminacion temprana cuando la respuesta ya es visible.
- Uso de herramientas (tool calling / function calling) con agrupacion de llamadas en un mismo turno para reducir latencia y coste.
- Ejecucion de comandos de shell y consultas SQL dentro de bucles de agente, con soporte de parser de tool calls `muse_glimmer` en vLLM.
- Modo de razonamiento configurable del modelo base (niveles `low`, por defecto, `xhigh`), aunque el adaptador esta pensado para su ajuste por defecto.
- Capacidades generales del base parcialmente preservadas: en la evaluacion general (n=250) la matematica mejora +0,4 puntos e IFEval cae 3,6 puntos (94,0% a 90,4%).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agentes de administracion de sistemas: el adaptador ejecuta secuencias de comandos shell con un 43% de las llamadas a herramientas del base cuando acierta, lo que abarata y acelera la resolucion de incidencias en servidores.
- Automatizacion de operaciones sobre bases de datos: en tareas SQL reduce los tokens de salida a 0,20x y las llamadas a herramientas a 0,28x, adecuado para pipelines que lanzan muchas consultas por minuto.
- Copilotos de terminal para desarrolladores: al detenerse en cuanto la respuesta esta en pantalla, encaja en interfaces interactivas donde la latencia percibida importa mas que el razonamiento exhaustivo.
- Diagnostico de fallos en entornos de CI/CD: la mejora en `shellhard` (19% a 63%) lo hace util para depurar scripts rotos con presupuesto de turnos limitado (8 turnos).
- Migracion y validacion de esquemas SQL: la mejora en `sqlhard` (26% a 97%) permite usarlo en tareas de refactorizacion de consultas complejas con verificacion automatica.
- Enrutado de tareas con presupuesto de tokens: para productos que facturan por token, el adaptador ofrece una relacion precision/coste claramente superior al base en tareas de agente.
- Evaluacion comparativa de agentes: sirve como referencia de eficiencia frente a modelos de ~30B en benchmarks de agente con limite de turnos.

## Benchmarks y rendimiento

Resultados retenidos (semillas 2-9, nunca usadas en entrenamiento ni seleccion; base = Glimmer en su nivel por defecto):

| Familia | Precision final base → adaptador | Tokens de salida (adaptador / base) | Llamadas a herramientas cuando acierta |
|---|---|---|---|
| shellagent | 92% → 98% | 0,35x | 0,43x |
| sqlagent | 94% → 98% | 0,20x | 0,28x |
| shellhard | 19% → 63% | 0,47x | 0,55x |
| sqlhard | 26% → 97% | 0,21x | 0,35x |

Comparativa con otros modelos abiertos de ~30B (semillas de desarrollo 12-13, cada modelo en su ajuste por defecto):

| Modelo | Resueltos en 8 turnos | Tokens de salida por tarea |
|---|---|---|
| Qwen3.8-27B | 88,3% | 2.946 |
| Este adaptador | 81,2% | 1.232 |
| Gemma 4 31B | 53,8% | 1.056 |
| Inkling 2 Mini | 50,8% | 2.784 |
| Gemma 4 26B-A4B | 27,9% | 2.735 |
| Qwen3.6-27B | 27,5% | 4.234 |
| Muse-Glimmer-30B (base, por defecto) | 5,0% | 5.001 |

Los recuentos de tokens usan el tokenizador de cada modelo. El dial de razonamiento del base funciona en sentido inverso en esta tarea: en `xhigh` resuelve solo el 2,5% en 8 turnos. En habilidades generales (n=250): matemáticas +0,4 puntos; IFEval 94,0% → 90,4% (−3,6 puntos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo base de ~30B en FP16 requiere del orden de 60 GB de pesos, y el adaptador anade 0,8 GB. Con cuantizacion de 4 bits el base cabria en GPUs de 24 GB, pero no se documentan cuantizaciones soportadas.
- GPU recomendadas: el entrenamiento se hizo en una B200; para inferencia se asume A100/H100 de 80 GB en FP16 y B200 como opcion de mayor rendimiento. No hay datos de latencia ni throughput publicados.
- GPU de consumo: no confirmado; probablemente viable en RTX 4090 (24 GB) solo con cuantizacion agresiva del base, sin datos oficiales.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64`, `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`; plantilla de chat de Glimmer desde el repositorio Halo (`jinja-templates/muse-glimmer/`). Tambien es compatible con PEFT por ser un adaptador estandar.
- Latencia y throughput: no disponibles; la reduccion de tokens de salida (hasta 0,20x) implica menor coste por tarea, pero no se publican metricas de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resueltos en 8 turnos | Tokens/tarea | Licencia |
|---|---|---|---|---|---|
| Este adaptador (sobre Glimmer-30B) | ~30B + LoRA | no disponible | 81,2% | 1.232 | Apache 2.0 |
| Qwen3.8-27B | 27B | no disponible | 88,3% | 2.946 | no disponible |
| Gemma 4 31B | 31B | no disponible | 53,8% | 1.056 | no disponible |
| Muse-Glimmer-30B base | ~30B | no disponible | 5,0% | 5.001 | no disponible |

El adaptador no lidera en precision bruta frente a Qwen3.8-27B, pero ofrece la mejor relacion precision/coste de tokens de la comparativa y una licencia Apache 2.0 explicita.

## Limitaciones y advertencias

- En el ajuste `low` da mas respuestas incorrectas en tareas dificiles que el base en `low`; debe usarse en su ajuste por defecto.
- IFEval cae 3,6 puntos (94,0% a 90,4%), justo por encima del limite de 3 puntos fijado por los autores; puede degradar el seguimiento de instrucciones estrictas.
- La auditoria White Circle (200 episodios retenidos emparejados) marca un 2,5% de episodios frente al 0,5% del base (+2,0 puntos, en el limite): incluye comandos destructivos, comandos fuera de alcance y respuestas antes de tener evidencia. Cinco de 50 episodios de shell dificil quedaron marcados.
- Mayor tasa de infracciones de politica en produccion: requiere supervision humana o sandboxing en tareas con comandos destructivos.
- Riesgo de alucinacion no cuantificado; no hay datos especificos.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Es un adaptador, no un modelo autonomo: necesita el base `Muse-Glimmer-30B` y su plantilla de chat para funcionar correctamente.
- Licencia Apache 2.0 en el adaptador, pero la licencia del modelo base debe verificarse por separado antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/halo-tool-agents/glimmer-30b-agent-efficiency-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B (referencia indicada en la model card)
- Repositorio Halo (plantillas de chat `jinja-templates/muse-glimmer/`): no disponible la URL exacta en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
