# Karan-99/Pika-01-4B

## Resumen

Pika-01-4B es un adaptador LoRA experimental publicado por Karan Mavadiya (usuario Karan-99) que se aplica sobre el modelo base Qwen3-4B-Instruct-2507, en su variante cuantizada a 4 bits de Unsloth. No se trata de un modelo preentrenado desde cero ni de un checkpoint independiente de 4B, sino de un adaptador de 33 millones de parametros entrenables (el 0,81% del total) que anade 4.055.498.240 parametros al combinarse con la base. El objetivo declarado del proyecto es explorar si un modelo de lenguaje puede aprender "criterio de diseno" (jerarquia visual, tipografia, composicion de interfaz) y no solo generar codigo HTML/CSS funcional.

La relevancia de esta ficha es limitada pero instructiva: se presenta como una prueba de humo (smoke test) de un pipeline de entrenamiento QLoRA, con solo tres ejemplos supervisados de HTML y tres pasos de optimizador. El autor es explicito al afirmar que no es un modelo listo para produccion ni una demostracion validada de mejora estetica. Resulta util como referencia de metodologia (evaluador basado en reglas con Playwright, llamado PikaJudge) y como ejemplo de adaptador de bajo coste sobre Qwen3-4B.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso, contexto nativo de 262.144 tokens en la familia Qwen3, aunque el entrenamiento del adaptador se realizo con longitud de secuencia de 4096 tokens). El adaptador se distribuye en formato safetensors mediante PEFT y requiere obligatoriamente el modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador sobre transformer denso Qwen3-4B-Instruct-2507 (base cuantizada 4-bit) |
| Parametros totales | 4.055.498.240 (incluyendo adaptadores) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables | 33.030.144 (0,81%) |
| Longitud de contexto | 4096 tokens en entrenamiento; contexto nativo del base Qwen3-4B-Instruct-2507 no confirmado en la informacion disponible |
| Tipos de cuantizacion | Base en 4-bit (bnb-4bit de Unsloth); adaptador en FP16/safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere base en formato transformers/bnb-4bit |
| Rango LoRA / alpha | 16 / 16 |
| Metodo de entrenamiento | QLoRA + SFT response-only |
| Ejemplos de entrenamiento | 3 disenos HTML curados |
| Hardware de entrenamiento | NVIDIA Tesla T4 |
| Optimizador | AdamW 8-bit |
| Learning rate | 2e-4 |
| Epocas / pasos | 1 / 3 |
| Precision | Base 4-bit, entrenamiento FP16 |
| Loss medio registrado | 1,5227 (sin loss de validacion) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3. La tecnica empleada es QLoRA: el modelo base se carga en 4 bits (checkpoint de Unsloth) y se inyectan matrices de bajo rango (rank 16, alpha 16) en las capas de atencion y proyeccion, de modo que solo se actualizan 33 millones de parametros. El entrenamiento usa SFT con mascara response-only (solo se calcula la perdida sobre la respuesta del asistente, no sobre el prompt), AdamW de 8 bits, learning rate 2e-4, batch size 1 sin acumulacion de gradientes y una unica epoca con tres pasos de optimizador. La longitud de secuencia fue de 4096 tokens y el dataset consistia en tres disenos HTML curados en UTF-8 corregido.

No hay innovaciones tecnicas propias mas alla del pipeline: el valor diferencial del proyecto reside en PikaJudge, un evaluador heuristico basado en reglas que renderiza el HTML generado en un navegador headless con Playwright y puntua aspectos como tamano de objetivos clicables, estructura o completitud del documento. El autor reconoce que este evaluador tiene limitaciones (aislamiento de red incompleto, deteccion imperfecta de activos externos) y que no se ha construido aun un modelo de recompensa estetico ni se ha aplicado DPO o RLHF. El roadmap incluye ampliar datos, construir un benchmark reproducible multiprompt y explorar optimizacion basada en preferencias.

## Capacidades

- Generacion de HTML y CSS autonomos y responsivos para landing pages, dashboards e interfaces de aplicacion.
- Generacion de codigo front-end con enfasis declarado en tipografia, espaciado, composicion y accesibilidad.
- Conversacion multi-turno y generacion de texto (heredadas del base Qwen3-4B-Instruct-2507).
- Razonamiento y codigo general (capacidades del base, no evaluadas especificamente en el adaptador).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no confirmado en la informacion disponible para el adaptador.
- Vision, audio: no disponibles.
- Capacidad especial: generacion de interfaces con directrices de sistema para evitar activos externos (aunque el autor reporta que a veces se ignoran).

## Casos de uso

- Prototipado rapido de landing pages: el adaptador genera HTML/CSS autonomo a partir de un brief en lenguaje natural, util para obtener un primer borrador visual que un disenador refine manualmente. Adecuado por su enfoque en composicion y tipografia, aunque el resultado requiere revision humana.
- Generacion de dashboards internos: se le puede pedir una interfaz de administracion con jerarquia visual clara; el modelo produce un documento unico con CSS embebido que puede renderizarse en un navegador aislado para evaluacion.
- Pruebas de concepto de design intelligence: investigadores pueden usar el adaptador como punto de partida para estudiar si el ajuste fino con pocos ejemplos modifica patrones de diseno, comparando contra el base Qwen3-4B.
- Evaluacion de pipelines QLoRA: sirve como caso de referencia reproducible (rank 16, 3 pasos, T4) para validar herramientas como Unsloth, PEFT y TRL antes de escalar a datasets mayores.
- Generacion de componentes UI aislados: con instrucciones acotadas (por ejemplo, una tarjeta de producto o un formulario de contacto) el modelo puede producir fragmentos HTML/CSS que se integren en un sistema de componentes tras revision.
- Educacion y divulgacion: util para demostrar en talleres las diferencias entre un adaptador experimental y un modelo listo para produccion, asi como el uso de evaluadores heuristicos con Playwright.
- Base para experimentos de preferencia estetica: el codigo y el evaluador PikaJudge del repositorio GitHub permiten extender el trabajo hacia DPO o modelos de recompensa visual.

## Benchmarks y rendimiento

El autor publica una evaluacion preliminar con PikaJudge sobre un unico brief no visto (Ember Coffee Roastery), comparando el base Qwen3-4B con el adaptador corregido:

| Metrica | Qwen3-4B | Pika-01-4B |
|---|---:|---:|
| Puntuacion heuristica escritorio | 87/100 | 95/100 |
| Puntuacion heuristica movil | 87/100 | 95/100 |
| Objetivos clicables demasiado pequenos (por viewport) | 4 | 0 |
| HTML completo generado | Si | Si |

El propio autor advierte que la diferencia de 8 puntos es un resultado heuristico tecnico sobre un unico prompt, no evidencia de mejora general ni de superioridad estetica. No se establecio un ganador estetico claro en la comparacion inicial, y se observaron referencias a activos externos pese a las instrucciones de evitarlos. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos; sumando el adaptador (unos 66 MB en FP16) y el overhead de activaciones y KV cache, se puede ejecutar en GPUs con 6-8 GB de VRAM.
- GPU recomendadas: el autor entreno en una NVIDIA Tesla T4 (16 GB). Para inferencia son suficientes una RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 o superiores; A100/H100 no son necesarias pero ofrecen mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando la base en 4 bits; con cuantizaciones GGUF del base podria reducirse aun mas.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), vLLM (requiere fusionar el adaptador con el base), llama.cpp/Ollama (requiere convertir el adaptador a GGUF y fusionarlo), TGI (previa fusion). El repositorio solo contiene el adaptador, no los pesos completos.
- Latencia y throughput: no disponible en la informacion proporcionada. El entrenamiento fue de solo tres pasos en T4; no se reportan mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pika-01-4B | 4,05B (33M entrenables) | 4096 en entrenamiento | Adaptador LoRA para generacion de UI/HTML | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-4B-Instruct-2507 | 4B | Contexto nativo de la familia Qwen3 (no confirmado en esta ficha) | Modelo generalista instruct | Apache 2.0 | Hugging Face |
| Adaptadores de generacion de codigo sobre Qwen/Llama | Variable | Variable | Ajuste fino para codigo/UI | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas especificas de generacion de UI en la informacion proporcionada. La comparacion mas directa es contra su propio base Qwen3-4B-Instruct-2507, sobre el que el autor reporta una mejora heuristica de 8 puntos en un unico prompt.

## Limitaciones y advertencias

- Entrenado con solo tres ejemplos supervisados y tres pasos de optimizador: es una prueba de humo del pipeline, no un modelo con capacidades validadas.
- No existe un modelo de recompensa estetico validado, ni optimizacion por preferencias, ni benchmark a gran escala.
- Puede generar interfaces genericas, codigo incorrecto o incompleto, elementos inaccesibles o URLs de activos externos, pese a las instrucciones del sistema.
- No esta listo para produccion: la salida requiere revision humana y pruebas de seguridad antes de cualquier uso real.
- Riesgo de alucinacion heredado del base Qwen3-4B, agravado por el ajuste fino minimo.
- Idiomas: solo ingles declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto de entrenamiento limitado a 4096 tokens, lo que restringe la generacion de documentos HTML extensos en una sola pasada.
- El repositorio contiene unicamente el adaptador (0,1 GB); no incluye los pesos completos del base, que deben descargarse por separado.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion dado el caracter experimental.
- El evaluador PikaJudge tiene limitaciones reconocidas: aislamiento de red incompleto y deteccion imperfecta de activos externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karan-99/Pika-01-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint base de Unsloth: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Codigo fuente del proyecto: https://github.com/Karan9M/pika-llm
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Playwright (usado por PikaJudge): https://playwright.dev
