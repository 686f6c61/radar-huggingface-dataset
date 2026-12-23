# cipherxsnier/ocean-blue-blue12

## Resumen

Ocean Blue - Blue-12 es un adaptador LoRA publicado por cipherxsnier (Thomas Lee Harvey, aioceanblue.com) sobre el modelo base Qwen/Qwen2.5-14B-Instruct. Segun la model card, se trata de la duodecima generacion de la familia "Ocean Blue", entrenada mediante un bucle de auto-mejora que escalo el estudiante de 7B a 14B y lo destilo usando como ancestro-profesor al campeon anterior (Blue-5) junto con respuestas propias verificadas.

El modelo se presenta como especializado en generacion de codigo y conocimiento general (ciencia, sentidos, psicologia, social, medico), con enfasis en respuestas verificadas contra tests antes de incorporarlas al entrenamiento. Su relevancia practica es limitada: el repositorio contiene unicamente los pesos del adaptador LoRA (0.6 GB), no el modelo completo, y requiere descargar Qwen2.5-14B-Instruct como base.

No hay informacion en la model card sobre arquitectura interna del adaptador, hiperparametros de entrenamiento, composicion exacta del dataset ni detalles del bucle de auto-mejora mas alla de la descripcion cualitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-14B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-14B-Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors del adaptador; el base admite cuantizacion estandar de Qwen2.5) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2.5. La model card no detalla el rango del adaptador, los modulos objetivo ni los hiperparametros de entrenamiento.

Segun la model card, el entrenamiento forma parte de un bucle de auto-mejora iterativo ("self-improvement loop") en el que Blue-12 es la generacion 12. El proceso descrito incluye: (1) escalar el estudiante de 7B a 14B; (2) destilar con Blue-5 como ancestro-profesor y con las propias respuestas verificadas del modelo; (3) verificar cada respuesta de codigo ejecutandola contra tests antes de incluirla en el entrenamiento; (4) una sola epoca sobre datos de codigo para evitar memorizacion; (5) seleccion Monte Carlo del mejor checkpoint y merge (weight soup 0.5 gano en dev retenido). Tambien se menciona conocimiento semilla amplio en ciencia, sentidos, psicologia, social y medico sin diluir el codigo. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y codigo en el dominio de programacion (segun la model card, evaluado en HumanEval, MBPP y Code Bench v2).
- Razonamiento y conocimiento en dominios evaluados por la card: ciencia, psicologia, social, sentidos y uso de herramientas (tool use), y conocimiento medico (evaluacion de examen).
- Uso de herramientas / sentidos: la card reporta una mejora notable en el conjunto "Senses / tool use (96)".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- No se documenta soporte explicito de function calling, agentes multi-paso ni modo de razonamiento extendido mas alla de lo heredado del base Qwen2.5-14B-Instruct.

## Casos de uso

- Generacion de codigo asistida en entornos de desarrollo: el adaptador se carga sobre Qwen2.5-14B-Instruct mediante PEFT y puede integrarse en pipelines de autocompletado o generacion de funciones; la card reporta 79.9 en HumanEval y 71.4 en MBPP, adecuado para tareas de codigo de dificultad media.
- Revision y correccion de codigo en CI/CD: el modelo se puede desplegar detras de un servicio de inferencia para sugerir parches o explicar fallos, aprovechando su entrenamiento con respuestas verificadas contra tests.
- Agente de terminal "Ocean Code": la card indica que este modelo impulsa Ocean Code, un agente de codigo de terminal gratuito con nivel Pro de pago (15 USD/mes); puede usarse como backend en ese flujo.
- Asistencia en dominios de conocimiento general: la card reporta mejoras en ciencia (95.0) y conocimiento medico (81.3 en MMLU medical), por lo que puede emplearse en tareas de preguntas y respuestas de dominio, siempre con validacion humana y sin uso como consejo medico.
- Evaluacion comparativa de adaptadores LoRA: util como referencia para estudiar tecnicas de destilacion y auto-mejora con verificacion de codigo antes de entrenar.
- Prototipado de asistentes con tool use: la mejora reportada en "Senses / tool use" sugiere su uso en escenarios donde el modelo debe invocar herramientas sencillas, aunque conviene validar el comportamiento en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card frente al campeon anterior (Blue-5), con los mismos conjuntos congelados y el mismo harness:

| Test | Blue-5 (anterior) | Blue-12 |
|---|---|---|
| HumanEval | 81.1 | 79.9 |
| MBPP (500) | 62.8 | 71.4 |
| Code Bench v2 (200) | 50.5 | 61.0 |
| Medical exam (MMLU medical, 300, solo evaluacion) | 75.0 | 81.3 |
| Science (100) | 64.0 | 95.0 |
| Senses / tool use (96) | 28.1 | 89.6 |
| Psychology (100) | 34.0 | 67.0 |
| Social (100) | 59.0 | 92.0 |
| Ocean Blue bench v1 (300) | 54.7 | 45.7 |

La card reporta un test de signos emparejado agrupado con 181 preguntas mas acertadas que Blue-5 (p < 0.001). Advertencias del propio autor: HumanEval baja 1.2 puntos (dentro del margen permitido) y Ocean Blue bench v1 cae 9 puntos. No se proporcionan resultados frente a modelos externos como Qwen2.5-14B-Instruct base, GPT-4, Claude o Llama, por lo que la comparacion solo es interna a la familia Ocean Blue.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.6 GB en disco; la VRAM depende del modelo base Qwen2.5-14B-Instruct.
- Inferencia en precision completa (bf16/fp16) del base 14B: aproximadamente 28-32 GB de VRAM, recomendable A100 40GB, H100 o dos GPU de 24 GB con sharding.
- Cuantizacion en 8 bits: alrededor de 16-18 GB de VRAM, cabe en RTX 4090 (24 GB) o A6000.
- Cuantizacion en 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 9-11 GB de VRAM, cabe en RTX 4090, RTX 3090 y tarjetas consumer de 12-16 GB.
- Opciones de despliegue: la card muestra carga con `transformers` + `peft` (`PeftModel.from_pretrained`). Para servido en produccion se puede usar vLLM o TGI con soporte de adaptadores LoRA, o convertir el adaptador a GGUF para llama.cpp/Ollama (no documentado en la ficha).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue - Blue-12 (adaptador) | 14B (base Qwen2.5-14B-Instruct) | No disponible | HumanEval 79.9, MBPP 71.4 (card) | Apache-2.0 | Hugging Face (adaptador LoRA) |
| Qwen2.5-14B-Instruct (base) | 14B | 128K tokens (segun documentacion de Qwen2.5) | No comparado en la card | Apache-2.0 | Hugging Face |
| Ocean Blue Blue-5 (anterior) | 7B (segun la card) | No disponible | HumanEval 81.1, MBPP 62.8 (card) | No disponible | No disponible |
| Otros adaptadores LoRA sobre Qwen2.5-14B | 14B (base) | Heredado del base | No disponible | Variable | Hugging Face |

No hay datos comparativos frente a modelos de referencia como Llama 3.1 8B/70B, DeepSeek-Coder o Qwen2.5-Coder en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere descargar y cargar Qwen2.5-14B-Instruct como base; el repositorio no contiene los pesos base.
- El autor declara explicitamente que el examen medico es solo un benchmark de conocimiento y no constituye consejo medico.
- El modelo se presenta como resultado de un bucle de auto-mejora con verificacion de codigo, pero no se documentan detalles reproducibles del proceso (dataset, hiperparametros, semillas), lo que limita la auditabilidad.
- La model card incluye contenido promocional (enlaces a servicios de pago, plan Pro de Ocean Code, pilotos de AgentProof) que no debe interpretarse como validacion independiente del rendimiento.
- El modelo cae 9 puntos en Ocean Blue bench v1 respecto a Blue-5 y 1.2 puntos en HumanEval; el propio autor reconoce que los puzzles de traza/orden son un punto debil pendiente.
- No hay informacion sobre sesgos, riesgos de alucinacion, idiomas soportados ni evaluaciones de seguridad.
- Aunque la licencia declarada es Apache-2.0, conviene verificar los terminos del modelo base Qwen2.5-14B-Instruct antes de uso comercial.
- El numero de descargas (67) y likes (0) es muy bajo; no hay evidencia de uso en produccion ni validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue12
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Ocean Code (agente de terminal): https://huggingface.co/cipherxsnier/ocean-code
- Web del autor: https://aioceanblue.com
- AgentProof (verificacion): https://aioceanblue.com/agentproof/
- Entrada firmada de la model card: https://aioceanblue.com/agentproof/log/3tnwhgnhzzssa
