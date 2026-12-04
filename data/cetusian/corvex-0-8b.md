# cetusian/corvex-0.8b

## Resumen

corvex-0.8b es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario cetusian dentro de un proyecto denominado "cetus fleet", una coleccion de unidades pequenas especializadas en tareas concretas. El modelo resuelve un unico problema: el juego de "countdown" aritmetico, es decir, alcanzar un numero objetivo combinando cuatro numeros dados, usando cada uno exactamente una vez con sumas, restas, multiplicaciones y divisiones.

La relevancia del modelo no esta en su rendimiento generalista, sino en su valor como experimento reproducible de aprendizaje por refuerzo: demuestra que un modelo de 0,8 mil millones de parametros puede pasar de resolver el 1,0% de los puzles a resolver el 69,5% tras solo 80 pasos de GRPO en una unica GPU L40S durante 67 minutos. Todo el kit (configuraciones, entorno, funcion de recompensa y guia) es abierto, lo que permite reconstruir el entrenamiento o adaptarlo a otra tarea.

Arquitectura y tamano: el modelo base Qwen3.5-0.8B emplea un diseno hibrido de 24 capas con ritmo 3:1 (18 capas gated delta net y 6 capas de atencion completa), con ancho 1024. El adaptador LoRA tiene rango 16. No se dispone de informacion sobre la longitud de contexto del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (18 capas gated delta net + 6 capas de atencion completa, 24 capas totales, ancho 1024) sobre Qwen3.5-0.8B; adaptador LoRA r16 |
| Parametros totales | 0,8 mil millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre el modelo base Qwen3.5-0.8B, cuya arquitectura es un transformer hibrido de 24 capas: 18 capas gated delta net (memoria de ejecucion rapida) y 6 capas de atencion completa, con un ancho de 1024. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) usando el motor surogate, con el entrenador y la inferencia compartiendo la misma GPU L40S. Se ejecutaron 80 pasos de GRPO en 67 minutos, con 16 puzles por paso y 8 rollouts por puzle, respuestas de hasta 1.536 tokens y modo de pensamiento desactivado.

Los datos de entrenamiento no provienen de un dataset externo: los puzles se generan de forma sintetica y todos son resolubles por construccion. La funcion de recompensa otorga 1 cuando la expresion dentro de la etiqueta answer usa exactamente los numeros dados y alcanza el objetivo, y 0 en caso contrario. Una innovacion destacable del proceso es la gestion del presupuesto de tokens: un primer entrenamiento con corte a 1.024 tokens hizo que el modelo aprendiera que "pensar no compensa" (cayo del 61% al 48,5%), mientras que con 1.536 tokens el rendimiento siguio subiendo. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto orientada a razonamiento aritmetico paso a paso ("piensa en voz alta" y se autocorrige).
- Resolucion de puzles de countdown: alcanzar un numero objetivo combinando cuatro numeros con +, -, x y /.
- Razonamiento encadenado explicito: descompone la solucion en pasos intermedios antes de emitir la respuesta final.
- Autoverificacion: comprueba el resultado antes de dar la respuesta definitiva.
- Formato de salida estructurado: emite la expresion final dentro de la etiqueta answer y termina el turno con los tokens de parada indicados (endoftext e im_end).
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (fuera de su tarea especifica).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de metodos de RL: sirve como banco de pruebas reproducible para estudiar como GRPO ensena razonamiento a modelos pequenos, con un kit abierto que incluye configuraciones, entorno y recompensa.
- Generacion de datos sinteticos de razonamiento aritmetico: el modelo puede producir cadenas de razonamiento resueltas para alimentar otros entrenamientos o para validar generadores de puzles.
- Educacion y tutoria matematica basica: puede mostrar el proceso de descomposicion de una operacion combinada, util en entornos de aprendizaje de aritmetica.
- Investigacion sobre presupuesto de tokens: permite estudiar empiricamente como el limite de tokens de respuesta afecta al aprendizaje por refuerzo en modelos pequenos.
- Base para adaptar el pipeline a otras tareas: el flujo de surogate (entorno, recompensa, entrenamiento) puede redirigirse a un dominio propio, usando este modelo como referencia de implementacion.
- Prototipado en hardware modesto: al ser un adaptador sobre un modelo de 0,8B, permite experimentar con RL en una sola GPU (el autor uso una L40S) sin grandes infraestructuras.
- Verificacion de pipelines de inferencia: util para probar integraciones de transformers + peft y la gestion correcta de tokens de parada en servidores de inferencia.

## Benchmarks y rendimiento

Resultados sobre 200 puzles de validacion (held-out) con decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion:

| Modelo / paso | Puzles resueltos (200) |
|---|---|
| Qwen3.5-0.8B base | 1,0% |
| Paso 20 | 61,5% |
| Paso 40 | 54,0% |
| Paso 60 | 62,0% |
| Paso 80 (corvex-0.8b) | 69,5% |

Comprobacion externa con transformers + peft sobre los primeros 24 puzles de validacion: 0% en el modelo base frente a 66,7% en corvex-0.8b. En la misma comprobacion de 24 puzles, resolvio 5 de 12 puzles de cuatro numeros y 11 de 12 de tres numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de 0,8B en bfloat16, la huella es reducida y cabe en GPUs de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia basta una GPU de consumo actual, si bien no se especifican modelos.
- Cabe en GPU de consumo: si, por el tamano del modelo base (0,8B), aunque no se detallan requisitos minimos.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); el servidor de surogate gestiona los tokens de parada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resultado | Licencia | Estado |
|---|---|---|---|---|---|
| corvex-0.8b | 0,8B | Countdown aritmetico | 1% -> 69,5% | Apache 2.0 | Activo |
| mantix-0.8b | 0,8B | Peticiones telefonicas -> llamadas a funciones | 74,2% -> 85,3% | No disponible | Activo |
| sentrikat-0.8b | 0,8B | Guardia de politica de contenido | 54,4% -> 78,1% | No disponible | Activo |
| spinnex-0.8b | 0,8B | Documentos -> JSON | 67,6% -> 87,8% | No disponible | Activo |
| octorig-2b | 2B | Agente sobre servidor MCP | 48,4% -> 81,5% | No disponible | Activo |

Los modelos de la flota cetus comparten filosofia (adaptadores LoRA sobre modelos pequenos entrenados con RL para una tarea concreta) pero no son directamente comparables en rendimiento porque cada uno resuelve una tarea distinta. No se dispone de datos de benchmarks frente a modelos generalistas comparables.

## Limitaciones y advertencias

- Especializacion extrema: solo resuelve puzles de countdown; no es un modelo matematico general ni un asistente conversacional.
- Los puzles de cuatro numeros siguen siendo dificiles: 5 de 12 resueltos frente a 11 de 12 en los de tres numeros en la comprobacion de 24 puzles.
- Un unico entrenamiento con una sola semilla: los resultados pueden no ser reproducibles de forma exacta.
- El presupuesto de tokens es critico: con cortes demasiado bajos el modelo puede aprender a no razonar; el autor documenta el caso de 1.024 tokens.
- Riesgo de alucinacion en la cadena de razonamiento: el modelo puede producir pasos intermedios incorrectos aunque la recompensa solo valida la expresion final.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles; la model card no documenta idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propias condiciones que deben verificarse por separado.
- Requiere gestionar los tokens de parada (endoftext e im_end) en produccion para evitar generaciones truncadas o desbordadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/corvex-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Motor surogate (repositorio): https://github.com/invergent-ai/surogate
- Entorno countdown: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Documentacion del kit countdown: https://docs.surogate.ai/engine/examples/kits/countdown/
- Perfil del autor: https://huggingface.co/cetusian
- Modelos de la flota: https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
