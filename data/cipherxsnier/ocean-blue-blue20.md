# cipherxsnier/ocean-blue-blue20

## Resumen

Ocean Blue: Blue-20 es un modelo de generacion de texto derivado de Qwen/Qwen2.5-32B-Instruct, publicado por el usuario cipherxsnier bajo el paraguas del proyecto Ocean Blue. Se trata de un ajuste fino mediante LoRA y destilacion sobre el modelo base, entrenado en un bucle de auto-destilacion que combina una fase previa de conocimiento (codigo, ciencia, protocolos de herramientas sensoriales y psicologia) con una fase de destilacion desde un profesor abierto (Qwen2.5-Coder-32B-Instruct) y una pasada final de auto-destilacion sobre los problemas que el profesor fallo.

El modelo se presenta como una iteracion "campeona" de la familia Blue, seleccionada mediante un juez congelado (gate8) que aplica una prueba de signos emparejada sobre conjuntos de evaluacion fijos. Su relevancia radica en que documenta un proceso de mejora reproducible con verificacion criptografica de la model card (AgentProof) y con resultados de evaluacion donde cada respuesta fue calificada por codigo, aunque las ganancias frente a su ancestro Blue-12 son mixtas segun el conjunto evaluado.

La arquitectura subyacente es la de Qwen2.5-32B-Instruct (transformer decoder-only denso), con licencia Apache-2.0 para los pesos. La model card no detalla la longitud de contexto, los idiomas soportados ni los tipos de cuantizacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun tags; derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el modelo base es de 32B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento parcialmente generados por Qwen2.5-Coder-32B-Instruct bajo Qwen License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-32B-Instruct y se entrena mediante un adaptador LoRA (segun los tags, con configuracion r16-a2-d0.05-attn, distinta de la del campeon anterior r32-a2-d0.05-all). El proceso de entrenamiento se estructura en tres fases: una fase previa al conocimiento con un stack de codigo propio del autor, lecciones de lectura de codigo escritas por interprete, ciencia verificada por codigo, episodios de protocolo de herramientas sensoriales y lecciones derivadas de texto propio; una fase de destilacion desde Qwen2.5-Coder-32B-Instruct donde solo se conservan las respuestas verificadas por codigo; y una pasada de auto-destilacion sobre los problemas en los que el profesor fallo.

La mezcla de la fase previa suma 8.055 ejemplos repartidos entre conjuntos de codigo, ciencia, sentidos, psicologia, social y persona, seleccionados por una politica de busqueda de arquitectura y juzgados por el gate congelado. La seleccion final se realiza con gate8, un juez congelado pre-registrado que agrupa todos los conjuntos fijos y aplica una prueba de signos emparejada sobre las tareas donde exactamente un modelo acierta. Blue-20 supero el gate con un margen de 40 (se necesitaban 3) y p = 0,0048. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de esa mezcla inicial.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de Qwen2.5).
- Generacion y lectura de codigo: la model card reporta mejoras en HumanEval y MBPP frente al ancestro Blue-12.
- Razonamiento cientifico verificado por codigo (conjunto Science de 100 preguntas).
- Protocolos de herramientas sensoriales ("senses"): ojos, oidos, olfato, cuerpo, reloj y "sexto sentido", con pasos de tipo `step:tool` y `step:answer`.
- Psicologia aplicada: psicoeducacion sobre esquizofrenia y TDAH, funcion ejecutiva, psiquiatria computacional, muestreo de experiencia y modelo OCEAN.
- Capacidades sociales y de persona (segun los conjuntos de entrenamiento mencionados).
- No se documenta soporte explicito de tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento extendido mas alla de los protocolos sensoriales descritos.

## Casos de uso

- Asistente de programacion en terminal: el modelo alimenta Ocean Code, un agente de codigo gratuito para terminal, por lo que es adecuado para tareas de generacion y lectura de codigo en un flujo de linea de comandos con verificacion por codigo.
- Generacion de codigo verificable en pipelines: su entrenamiento con respuestas filtradas por verificacion de codigo lo hace util en escenarios donde la salida debe pasar pruebas automaticas (por ejemplo, generacion de funciones Python con tests unitarios).
- Educacion en ciencias: el conjunto Science (94/100) sugiere uso en tutoria de preguntas cientificas con respuestas contrastadas, aunque sin garantia de verificacion en produccion.
- Psicoeducacion y apoyo en salud mental no clinica: el modelo muestra 77/100 en el conjunto de psicologia (psicoeducacion sobre esquizofrenia y TDAH, funcion ejecutiva), adecuado para materiales informativos con revision humana obligatoria.
- Simulacion de protocolos de herramientas sensoriales: los episodios `step:tool` / `step:answer` permiten integrar el modelo en entornos donde se emulan sentidos (ojos, oidos, reloj) y se requiere decidir cuando llamar a una herramienta y cuando responder.
- Evaluacion comparativa de ajustes finos: la model card documenta un harness y un juez congelado reproducibles, por lo que el modelo sirve como referencia para investigar destilacion y auto-destilacion con verificacion criptografica.
- Agente conversacional con persona: los conjuntos de social y persona permiten usar el modelo en dialogos con estilo definido, siempre que se valide el comportamiento en el dominio objetivo.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion held-out, respuestas calificadas por codigo, mismo harness para todas las columnas):

| Test | Blue-12 (ancestro) | Blue-20 (este modelo) | Profesor Qwen2.5-Coder-32B |
|---|---|---|---|
| Code Bench v2 (200: 100 lectura, 100 escritura) | 61,0% (122/200) | 58,5% (117/200) | no evaluado |
| Code Bench v1 (200) | 54,0% (108/200) | 52,0% (104/200) | no evaluado |
| Ocean Blue Bench v1 (300) | 46,3% (139/300) | 46,0% (138/300) | no evaluado |
| MBPP test (500) | 71,4% (357/500) | 75,6% (378/500) | no evaluado |
| HumanEval (164, prompt+completion estandar) | 79,9% (131/164) | 84,2% (138/164) | no evaluado |
| Science (100) | 95,0% (95/100) | 94,0% (94/100) | no evaluado |
| Senses tool protocol (96) | 89,6% (86/96) | 89,6% (86/96) | no evaluado |
| Psychology (100) | 67,0% (67/100) | 77,0% (77/100) | no evaluado |

Desglose de Senses por familia (Blue-20): eyes 94%, step:tool 98%, step:answer 81%, ears 100%, nose 81%, clock 88%, body 81%, sixth 94%. HumanEval a lo largo del run: stage1 82,3% / final 84,2%. Gate8: margen 40 (3 necesarios), prueba de signos p = 0,0048. SHA de Code Bench v2: `fee7058683c973be`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 32B parametros, por lo que en precision completa (fp16/bf16) se requeririan del orden de 64 GB de VRAM solo para pesos; en cuantizacion de 4 bits, aproximadamente 18-20 GB, pero estos calculos son estimaciones genericas y no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano del modelo base, serian necesarias GPUs de datacenter (A100 80GB, H100) para fp16, o GPUs consumer de gama alta (RTX 4090 24GB) con cuantizacion.
- Cabe en consumer GPU: no confirmado; previsiblemente solo con cuantizacion agresiva en GPUs de 24 GB o superiores.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-20 | no disponible (base 32B) | no disponible | HumanEval 84,2%; MBPP 75,6%; Psychology 77,0% | Apache-2.0 | Hugging Face (cipherxsnier/ocean-blue-blue20) |
| Blue-12 (ancestro) | no disponible (base 32B) | no disponible | HumanEval 79,9%; MBPP 71,4%; Psychology 67,0% | Apache-2.0 (lineage Qwen2.5) | Hugging Face |
| Qwen2.5-32B-Instruct | 32B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen/Qwen2.5-32B-Instruct) |
| Qwen2.5-Coder-32B-Instruct (profesor) | 32B | no disponible | no evaluado en la model card | Qwen License | Hugging Face |

## Limitaciones y advertencias

- Los resultados frente al ancestro Blue-12 son mixtos: Blue-20 mejora en HumanEval, MBPP y Psychology, pero empeora en Code Bench v2 (58,5% frente a 61,0%), Code Bench v1 (52,0% frente a 54,0%), Ocean Blue Bench v1 (46,0% frente a 46,3%) y Science (94,0% frente a 95,0%).
- El entrenamiento con destilacion desde un profesor y auto-destilacion puede introducir sesgos heredados del profesor y de la mezcla de datos del autor; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion; el filtrado por verificacion de codigo solo cubre las tareas de codigo.
- La model card no especifica longitud de contexto, idiomas soportados ni tipos de cuantizacion, lo que limita la planificacion de despliegue.
- Restricciones de licencia: los pesos son Apache-2.0, pero parte de los datos de entrenamiento fueron generados por Qwen2.5-Coder-32B-Instruct bajo Qwen License, lo que puede imponer condiciones adicionales en usos derivados.
- La model card incluye enlaces promocionales y de pago (AgentProof, prueba de una semana por 998 USD, Ocean Code Pro a 15 USD/mes); deben tratarse como contenido comercial del autor, no como parte tecnica del modelo.
- El proceso de seleccion (gate8) no registra en la tarjeta los conteos por conjunto de victorias/derrotas, lo que dificulta la reproducibilidad completa.
- No se documenta el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue20
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Ocean Code (agente de terminal): https://huggingface.co/cipherxsnier/ocean-code
- AgentProof (verificacion de la model card): https://aioceanblue.com/agentproof/
- Entrada firmada de este modelo: https://aioceanblue.com/agentproof/log/znd2rmfmkfaty
- Prueba gratuita de AgentProof: https://aioceanblue.com/agentproof/prove/
- Piloto de pago (enlace comercial): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
