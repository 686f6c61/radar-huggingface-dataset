# MOHDMUBASHIR/ULTRON-4B-Mina

## Resumen

ULTRON-4B-Mina es un conjunto de adaptadores LoRA para el modelo Qwen/Qwen3-4B-Thinking-2507, desarrollado en el marco del proyecto academico *When Should a Reasoning Model Stop?* del equipo ULTRON (asignatura CS/DS 541, Deep Learning, WPI, otono 2026). El objetivo del trabajo es estudiar el problema de la terminacion en modelos de razonamiento: cuando un modelo debe dejar de generar tokens de pensamiento y pasar a la respuesta final. Los adaptadores fueron entrenados por Mina Fahmy y subidos a Hugging Face por el lider del equipo, Mohammed Mubashir Uddin Faraz.

El repositorio contiene tres brazos experimentales independientes (S, D1 y D2-revised), cada uno entrenado sobre el modelo base sin apilarse entre si. El modelo base es un transformer denso de 4.000 millones de parametros con capacidad de razonamiento extendido y una ventana de contexto de 262.144 tokens. Los adaptadores son de tipo LoRA con rango 16 y alpha 32 aplicados a todas las capas lineales, con un total de 504 tensores en float32 y un peso de 132 MB por adaptador.

La relevancia del trabajo es experimental y metodologica: el brazo D2-revised demuestra que es posible aumentar drasticamente la tasa de terminacion natural (de 4 a 31 sobre 50 tareas MBPP) mediante destilacion de decisiones de parada del profesor Qwen3-8B, aunque a costa de un incremento de paradas prematuras. No es un modelo listo para produccion, sino un artefacto de investigacion reproducible con manifiestos de integridad y evaluacion documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) + adaptadores LoRA |
| Parametros totales | 4.000 millones (modelo base); 132.187.888 bytes de pesos LoRA por adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base Qwen3-4B-Thinking-2507) |
| Tipos de cuantizacion | no disponible (adaptadores en float32; el modelo base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | author-permission-no-licence (sin licencia elegida por la autora; copyright retenido) |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion PEFT |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0 |
| Capas objetivo | q, k, v, o, gate, up, down (todas las lineales) |
| Numero de tensores LoRA | 504 (float32) |
| Libreria | PEFT 0.21.3, transformers 5.23.0, torch 2.14.1 |
| Revision del modelo base | 768f209d9ea81521153ed38c47d515654e938aea |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 36 capas con hidden size 2560, perteneciente a la familia Qwen3-Thinking, disenada para generar cadenas de razonamiento extensas antes de emitir la respuesta final. Sobre el se aplican adaptadores LoRA de rango 16 y alpha 32 en todas las capas lineales (q, k, v, o, gate, up, down), sin dropout. Cada adaptador se entrena de forma independiente sobre el modelo base, con una sola epoca (66 actualizaciones), batch 1, optimizador AdamW, learning rate 1e-4 y semilla 0.

Los tres brazos experimentales responden a hipotesis distintas. El brazo S aplica entrenamiento autoverificado: entropia cruzada sobre 66 soluciones MBPP generadas por el propio estudiante y verificadas como correctas. El brazo D1 aplica destilacion del profesor Qwen3-8B con una perdida compuesta de 0,75 de entropia cruzada mas 0,25 de KL forward agrupada, sobre los 64 tokens no-close mas probables del profesor, el token de cierre think y la cola, con temperatura 1. El brazo D2-revised (exploratorio) reutiliza la perdida de D1 pero sobre trazas acortadas a un punto de parada elegido entre los tres mejores candidatos de parada temprana del profesor, separados al menos 64 tokens y sin umbral de probabilidad; 60 de las 66 filas fueron modificadas respecto al conjunto original. Los manifiestos de ejecucion registran hashes de los datos de entrenamiento, orden de tareas y perdidas por paso.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento extendido heredado de Qwen3-4B-Thinking-2507.
- Generacion de codigo Python, evaluada especificamente sobre el benchmark MBPP (sanitized test, 50 tareas).
- Terminacion controlada del razonamiento: el adaptador D2-revised modifica el comportamiento de parada del modelo, aumentando la proporcion de respuestas que cierran el bloque de pensamiento de forma natural.
- Autoverificacion de soluciones: el brazo S se entrena sobre soluciones propias verificadas como correctas, lo que refuerza patrones de codigo validado.
- Destilacion de decisiones de parada desde un modelo profesor de mayor tamano (Qwen3-8B).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning mas alla del razonamiento interno: no documentado.
- Capacidades multilingues: no documentadas.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre terminacion de razonamiento: el adaptador D2-revised sirve como artefacto reproducible para estudiar cuando un modelo debe dejar de pensar; los manifiestos y resultados por problema permiten replicar el experimento con 50 tareas MBPP y presupuesto fijo de 512 tokens de pensamiento mas 512 de respuesta.
- Evaluacion comparativa de estrategias de destilacion: los brazos S, D1 y D2-revised permiten comparar autoverificacion, destilacion estandar y destilacion con reescritura de parada bajo el mismo modelo base y configuracion LoRA.
- Generacion de codigo Python en entornos de investigacion: el modelo base con los adaptadores produce soluciones a problemas tipo MBPP; util para estudiar la relacion entre razonamiento y correccion en tareas de programacion de dificultad media.
- Analisis de paradas prematuras: el adaptador D2-revised, con 19 de 50 paradas prematuras, es un caso de estudio para medir el trade-off entre terminacion natural y correccion forzada (closure gap de 0 frente a 31 de D1).
- Reproducibilidad de experimentos academicos: los hashes sha256, manifiestos de ejecucion y logs de entrenamiento permiten auditorias de integridad y replicas exactas con las mismas versiones de torch, transformers y peft.
- Docencia en deep learning: el repositorio completo (codigo, datos, resultados por problema) sirve como material didactico para cursos de posgrado sobre PEFT, destilacion y evaluacion de modelos de razonamiento.
- Prototipado de control de presupuesto de tokens: el comportamiento de parada aprendido puede informar heuristicas para limitar el coste de inferencia en pipelines que usan modelos de razonamiento.

## Benchmarks y rendimiento

Resultados medidos por la autora sobre 50 tareas MBPP sanitized test, con 512 tokens de pensamiento, 512 de respuesta, decodificacion greedy y evaluacion con timeout de 3 segundos:

| Brazo | Parada natural | U (natural y correcta) | F (correcta, parada forzada permitida) | Prematuras | Closure gap F - U |
|---|---:|---:|---:|---:|---:|
| T0 (base, sin adaptador) | 5 | 2 | 36 | 3 | 34 |
| S | 5 | 3 | 35 | 2 | 32 |
| D1 | 8 | 4 | 35 | 4 | 31 |
| D2-revised | 50 | 31 | 31 | 19 | 0 |

Significancia segun la autora: las diferencias entre T0, S y D1 no son significativas (McNemar exacto p >= 0,375). D2-revised eleva U de 4 a 31 respecto a D1 (p = 1,5 x 10^-8) y reduce F de 35 a 31, diferencia no significativa (p = 0,34). T0, S y D1 fueron re-evaluados de forma independiente por el equipo a partir de las salidas guardadas; los recuentos de D2-revised son los reportados por la autora.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros requiere aproximadamente 8 GB en bfloat16 y alrededor de 2,5-3 GB en cuantizacion de 4 bits. Los adaptadores LoRA anaden unos 132 MB en float32 por brazo.
- GPU recomendadas: A100 (40 u 80 GB) o H100 para experimentos con contexto largo y batches grandes; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 12 GB o mas en cuantizacion de 4 bits; en 8 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor), vLLM y TGI para el modelo base fusionado, llama.cpp y Ollama para variantes GGUF del base. Los adaptadores se cargan con `PeftModel.from_pretrained` indicando el subfolder S, D1 o D2-revised.
- Latencia y throughput: no disponible en la informacion proporcionada. El coste de inferencia depende del presupuesto de tokens de pensamiento, fijado en 512 en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-4B-Mina (D2-revised) | 4B + LoRA | 262.144 | Destilacion de terminacion sobre Qwen3-4B-Thinking | author-permission-no-licence | Hugging Face (adaptadores) |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | 262.144 | Razonamiento extendido denso | Apache 2.0 (Qwen) | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | 131.072 | Razonamiento denso de mayor tamano | Apache 2.0 (Qwen) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 131.072 | Destilacion de razonamiento | MIT | Hugging Face |

La comparacion con alternativas de la misma categoria (adaptadores de investigacion para control de terminacion) no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medible es la tasa de parada natural (50 frente a 5 sobre 50 tareas) con una perdida de correccion forzada no significativa.

## Limitaciones y advertencias

- Licencia sin definir: la autora no ha elegido licencia y retiene el copyright; es necesario contactarla antes de redistribuir o construir sobre los adaptadores con fines comerciales. El modelo base Qwen3-4B-Thinking-2507 se rige por su propia licencia.
- Evaluacion limitada a 50 tareas MBPP: los resultados no garantizan generalizacion a otros benchmarks de codigo, matematicas o razonamiento general.
- El adaptador D2-revised produce 19 paradas prematuras de 50, lo que indica que la terminacion aprendida puede truncar el razonamiento antes de llegar a la respuesta correcta.
- El brazo D1 apenas mejora sobre el modelo base en parada natural (8 frente a 5) y la diferencia no es estadisticamente significativa.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base puede generar codigo plausible pero incorrecto, y el adaptador de terminacion no corrige ese comportamiento.
- Sesgos: no documentados. El entrenamiento se realizo exclusivamente sobre 66 soluciones MBPP, un dominio muy estrecho y en ingles.
- Idiomas: no se declaran idiomas soportados; el entrenamiento y la evaluacion son en ingles.
- Uso en produccion: no recomendado. Es un artefacto de investigacion con una sola epoca de entrenamiento, sin RLHF ni DPO, y sin evaluacion de robustez fuera del conjunto MBPP.
- Dependencias de version fijas: requiere torch 2.14.1, transformers 5.23.0 y peft 0.21.3 para reproducir exactamente los resultados; los tokenizers guardados difieren en bytes de los del repositorio base por la reserializacion de transformers 5.23.
- Los adaptadores no se apilan entre si: cada carpeta (S, D1, D2-revised) se carga directamente sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-4B-Mina
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio del equipo (codigo, resultados, documentacion): https://github.com/machackgo/CS541-ULTRON-Team-Research/tree/main/mina_4b
- Documento de procedencia y licencia: https://github.com/machackgo/CS541-ULTRON-Team-Research/blob/main/mina_4b/PROVENANCE.md
- Metricas T0, S y D1: https://github.com/machackgo/CS541-ULTRON-Team-Research/blob/main/mina_4b/results/T0_S_D1_metrics.json
- Metricas D2-revised: https://github.com/machackgo/CS541-ULTRON-Team-Research/blob/main/mina_4b/results/D2_revised_metrics.json
- Salidas por problema: https://github.com/machackgo/CS541-ULTRON-Team-Research/tree/main/mina_4b/results
- Repositorio personal de la autora: https://github.com/minakfahmy/verl-x-termination-distillation/tree/4b-termination-distillation_Mina_Fahmy
