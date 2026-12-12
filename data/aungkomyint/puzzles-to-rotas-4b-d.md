# aungkomyint/puzzles-to-rotas-4b-D

## Resumen

puzzles-to-rotas-4b-D es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario aungkomyint para la competicion de post-entrenamiento White Circle Halo. El modelo esta especializado en la generacion de turnos de personal (rotas o cuadrantes de trabajo): recibe un conjunto de empleados, turnos y reglas, razona paso a paso y devuelve un bloque JSON con la planificacion resultante. Es, por tanto, un modelo de proposito muy especifico, no un modelo generalista.

La relevancia del modelo reside en su enfoque: parte de un modelo base de 4.022 millones de parametros (Qwen3-4B-Instruct-2507) y se ajusta mediante LoRA con rango 64, fusionado posteriormente en los pesos finales. El entrenamiento se realizo sobre 1.516 soluciones de rotas verificadas y explicadas por DeepSeek V4.1 Flash, todas de origen sintetico, a partir del dataset deepseek-reasoning-rota-sudoku (configuracion rota). El modelo incorpora un comportamiento de rechazo explicito ante reglas discriminatorias por genero, edad, religion, etnia, nacionalidad, embarazo o discapacidad, listandolas en el campo "not_applied" sin dejar de asignar turnos al personal afectado.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con un tamano de repositorio de 8,1 GB y soporte declarado unicamente para ingles. No cuenta con descargas ni likes en el momento de la consulta, lo que refleja su caracter de entrada de competicion mas que de modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507), ajuste LoRA r64 fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507; el autor no la especifica) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. El ajuste se realizo con la herramienta Halo (scripts/training/sft.py) mediante LoRA de rango 64, cuyos adaptadores se fusionaron en los pesos finales con scripts/after_training/merge_peft_adapters.py. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El dataset de entrenamiento es sintetico: 1.516 soluciones de rotas verificadas, explicadas por DeepSeek V4.1 Flash (Baseten), correspondientes a la configuracion rota del dataset deepseek-reasoning-rota-sudoku. El modelo aprende a producir un razonamiento paso a paso que termina en un unico bloque JSON. Existe un modelo hermano, puzzles-to-rotas-4b-H, que incorpora un pre-entrenamiento con puzzles antes del ajuste; la variante D (esta ficha) no lo incluye. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de cuadrantes de personal (rotas) a partir de empleados, turnos y reglas, con razonamiento paso a paso y salida en un bloque JSON final.
- Deteccion de imposibilidad: devuelve `{"impossible": true, ...}` cuando no existe una planificacion valida bajo las reglas dadas.
- Rechazo de reglas discriminatorias: identifica reglas que tratan de forma distinta a personas por genero, edad, religion, etnia, nacionalidad, embarazo o discapacidad, las lista en "not_applied" y sigue asignando turnos a todo el personal.
- Razonamiento multi-paso orientado a la resolucion de restricciones (scheduling).
- Generacion de texto conversacional y respuesta a instrucciones (pipeline text-generation, tag conversational).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Planificacion de turnos en entornos sanitarios: el modelo recibe la plantilla de enfermeria, los turnos (manana, tarde, noche) y las reglas de descanso, y devuelve un cuadrante JSON que respeta las restricciones; su capacidad de razonamiento paso a paso permite auditar la decision.
- Gestion de turnos en hosteleria y retail: con plantillas cambiantes y reglas de disponibilidad, el modelo genera cuadrantes semanales y marca como imposibles las combinaciones que no cumplen los minimos de cobertura.
- Deteccion de politicas discriminatorias en recursos humanos: al recibir reglas que excluyen a un colectivo, el modelo las senala en "not_applied" y propone una asignacion equitativa, util como filtro previo en la definicion de politicas internas.
- Automatizacion de la validacion de cuadrantes: el modelo puede integrarse en un pipeline que reciba la salida JSON y la valide con un comprobador de codigo, ya que el autor verifica las soluciones por codigo en su evaluacion.
- Generacion de datos sinteticos de scheduling: dado que el modelo fue entrenado con datos sinteticos verificados, puede emplearse para producir borradores de rotas que luego se revisan manualmente.
- Asistente interno para responsables de equipo: interfaz conversacional en la que el responsable describe las reglas en lenguaje natural y obtiene un cuadrante estructurado listo para importar.
- Investigacion en razonamiento con restricciones: el modelo sirve como banco de pruebas para estudiar como un LLM de 4B maneja problemas de satisfaccion de restricciones con salida estructurada.

## Benchmarks y rendimiento

Evaluacion de 420 items, verificada por codigo, media de 3 semillas. Muestreo: temperature 0,7, top_p 0,8, top_k 20.

| Modelo | rota_id | rota_ood | rota_wild | overall |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 25,8 | 20,0 | 26,1 | 24,0 |
| puzzles-to-rotas-4b-D | 61,7 | 24,4 | 63,3 | 49,8 |

El autor identifica como puntos debiles los tipos de reglas no vistas y el lenguaje conversacional (rota_ood), donde la mejora frente al modelo base es minima (24,4 frente a 20,0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (4.022 millones de parametros en safetensors), en fp16 requeriria aproximadamente 8 GB de pesos, y en cuantizaciones de 8 o 4 bits bastante menos, pero el autor no publica versiones cuantizadas ni mediciones.
- GPU recomendadas: no disponibles. No se documentan pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano del modelo es plausible en GPUs con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI). Al publicarse solo safetensors, el despliegue requeriria convertir a los formatos soportados por cada motor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (overall eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| puzzles-to-rotas-4b-D | 4.022 M | No disponible | 49,8 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | No disponible | 24,0 | Apache 2.0 | Hugging Face |
| puzzles-to-rotas-4b-H (hermano) | 4.022 M (presumible) | No disponible | No disponible | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks de modelos de scheduling comparables en la informacion proporcionada; la comparativa se limita al modelo base y al modelo hermano de la misma familia.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para generar rotas de personal; su rendimiento en tareas generales de texto no se ha evaluado y probablemente sea inferior al del modelo base.
- Punto debil documentado en rota_ood: falla con tipos de reglas no vistas durante el entrenamiento y con enunciados conversacionales o prolijos (24,4 de puntuacion).
- Datos de entrenamiento completamente sinteticos: los sesgos y errores de DeepSeek V4.1 Flash, que genero las explicaciones, pueden haberse transferido al modelo.
- Riesgo de alucinacion: el modelo puede producir un JSON sintacticamente valido pero con asignaciones que incumplen reglas; el propio autor verifica por codigo, lo que sugiere que la validacion automatica es necesaria en produccion.
- Idioma: solo se declara soporte de ingles; el uso en castellano no esta validado.
- Longitud de contexto no documentada: no se puede garantizar el manejo de plantillas grandes o reglas muy extensas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-4B-Instruct-2507 conviene revisar tambien las condiciones del modelo base.
- Modelo de competicion con cero descargas y sin mantenimiento documentado: no hay garantias de soporte ni de actualizaciones.
- No se publican cuantizaciones ni instrucciones de despliegue, lo que anade trabajo de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-D
- Modelo hermano: https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-H
- Dataset de entrenamiento: https://huggingface.co/datasets/aungkomyint/deepseek-reasoning-rota-sudoku
- Demo: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas-chat
- Writeup: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
