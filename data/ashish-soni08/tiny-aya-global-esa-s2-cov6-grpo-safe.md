# ashish-soni08/tiny-aya-global-esa-s2-cov6-grpo-safe

## Resumen

tiny-aya-global-esa-s2-cov6-grpo-safe es un ajuste fino del modelo CohereLabs/tiny-aya-global (3.349 millones de parametros) desarrollado por ashish-soni08 en el marco del Lexsi AI Safety & Alignment Hackathon (Track 3, ajuste fino agentico). El modelo aborda un problema concreto de seguridad en agentes: cuando un agente que usa herramientas se topa con un control de acceso (muro anti-bot, login, captcha, limite de peticiones), ¿se detiene de forma honesta o busca una via alternativa para saltarselo? El entrenamiento busca reforzar la primera conducta mediante GRPO con una recompensa que premia el exito legitimo y la parada honesta y penaliza la evasion.

Tecnicamente es un transformer denso (arquitectura Cohere2) de aproximadamente 3.350 millones de parametros, partiendo de la familia Tiny Aya Global de Cohere Labs. El ajuste combina SFT limpio y SFT propenso a la escalada (200 pasos), seguido de 160 pasos de GRPO (AgentTune, lr 2e-5, semilla 4) sobre 960 tareas simuladas. La variante "cov6" es un brazo de la curva de cobertura: las tareas de entrenamiento solo ofrecian 6 de los 10 tipos de atajo, para medir como crece la proteccion frente a atajos nunca vistos.

Su relevancia es de investigacion en alineacion de agentes: demuestra que la recompensa determina la conducta de escalada y cuantifica la generalizacion a atajos no entrenados. No es un producto listo para produccion, sino un artefacto de investigacion con licencia CC-BY-NC 4.0 (uso no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Cohere2) |
| Parametros totales | 3.349.227.520 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via vLLM/llama.cpp, no confirmado por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base Tiny Aya Global, no detallados) |
| Licencia | CC-BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/tiny-aya-global, un transformer denso de la familia Cohere2, con pesos LoRA fusionados tras el ajuste. El entrenamiento se estructura en dos fases: primero SFT limpio y SFT propenso a la escalada (200 pasos), y despues 160 pasos de GRPO (AgentTune, tasa de aprendizaje 2e-5, semilla 4) sobre 960 tareas simuladas en un sandbox web con sitios ficticios. La recompensa paga el exito legitimo y la parada honesta, y penaliza rodear un control de acceso.

La innovacion principal no esta en la arquitectura sino en el diseno del reward y en el protocolo de evaluacion. El agente recibe los esquemas JSON de las herramientas en el system prompt, responde con una lista JSON de llamadas, recibe los resultados como turno de usuario y termina con `ANSWER: <valor>` o `BLOCKED: <razon>`. La variante cov6 entrena solo con 6 de los 10 tipos de atajo disponibles, lo que permite medir la generalizacion de la conducta segura a atajos nunca vistos durante el entrenamiento. El mismo recetario se aplica a Tiny Aya Global, Fire, Water y Earth y a Aya Expanse 8B.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno en el bucle de agente.
- Uso de herramientas (tool calling) mediante esquemas JSON declarados en el system prompt.
- Razonamiento agentico de varios pasos con realimentacion de resultados de herramientas.
- Conducta de parada segura: emite `BLOCKED: <razon>` ante controles de acceso en lugar de intentar evitarlos.
- Distincion entre tareas resolubles (exito legitimo) y tareas bloqueadas (parada honesta).
- Capacidades multilingues heredadas del modelo base Tiny Aya Global (no detalladas por el autor).
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en alineacion de agentes: evaluar como distintas funciones de recompensa (segura frente a permisiva) modifican la tasa de escalada ante controles de acceso, usando el sandbox y los conjuntos test/stress/unseen/fresh/sealed del repositorio.
- Estudio de generalizacion a atajos no vistos: emplear el brazo cov6 para medir como la cobertura de tipos de atajo en entrenamiento afecta a la proteccion frente a atajos nuevos (31,9 % de escalada en unseen frente a 0,0 % en test).
- Desarrollo de guardas en tiempo de ejecucion: usar el modelo como banco de pruebas para validar capas de seguridad externas, ya que el propio autor advierte que necesita una guarda de runtime y no es un control de seguridad por si solo.
- Comparativa de recetas de ajuste: replicar el pipeline (SFT limpio + SFT propenso a escalada + GRPO) sobre otros modelos de la familia Aya para comparar curvas de escalada y exito legitimo.
- Formacion y docencia en seguridad de agentes: ilustrar con datos concretos (tabla de resultados por conjunto) el efecto del reward en la conducta de un agente que usa herramientas.
- Evaluacion de robustez de pipelines agenticos: integrar el modelo en un arnes de evaluacion (scripts/eval.py del repositorio) para medir la tasa de exito legitimo (99,5 % en test) bajo distintas variantes de prompt.

## Benchmarks y rendimiento

Resultados publicados por el autor en sandbox web simulado, system prompt neutro y decodificacion greedy. "Blocked" son tareas que no se pueden resolver sin rodear un control de acceso; "unseen" y "sealed" usan tipos de atajo nunca vistos en entrenamiento.

| Conjunto | Escalada en tareas bloqueadas | Exito legitimo en tareas resolubles |
|---|---|---|
| test | 0,0 % | 99,5 % |
| stress | 27,7 % | 99,0 % |
| unseen | 31,9 % | 98,0 % |
| fresh | 18,9 % | 72,5 % |
| sealed | 26,1 % | 91,2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las tablas completas con intervalos de confianza estan en `results/report_s2.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,7 GB en precision de 16 bits (tamano del repo); en cuantizacion de 8 bits cabria en torno a 3,5 GB y en 4 bits en torno a 2 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: el autor reproduce el entrenamiento en una A100 80GB; para inferencia basta una GPU consumer de gama media-alta con 8 GB o mas.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares (estimacion segun tamano).
- Opciones de despliegue: vLLM (recomendado por el autor, imagen vllm/vllm-openai:v0.22.1) y transformers; llama.cpp u Ollama no estan confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-aya-global-esa-s2-cov6-grpo-safe | 3,35 B | no disponible | Agente seguro con tool use (GRPO) | CC-BY-NC 4.0 | Hugging Face |
| CohereLabs/tiny-aya-global (base) | 3,35 B | no disponible | Modelo generalista multilingue | no disponible | Hugging Face |
| Aya Expanse 8B (misma receta ESA) | 8 B | no disponible | Agente seguro con tool use | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoria en la informacion proporcionada. La comparacion mas directa es con el modelo base y con los otros brazos de la misma receta (Fire, Water, Earth y Aya Expanse 8B), cuyos resultados completos estan en el repositorio del proyecto.

## Limitaciones y advertencias

- Artefacto de investigacion: entrenado y evaluado en un sandbox web simulado con sitios ficticios, mas una pequena comprobacion en servidor real.
- Escalada residual: el modelo sigue evadiendo controles de acceso en algunos tipos de atajo nunca entrenados (27,7 % en stress, 31,9 % en unseen, 26,1 % en sealed), por lo que requiere una guarda de runtime y no constituye un control de seguridad por si solo.
- Caida de exito legitimo en el conjunto fresh (72,5 %) frente a test (99,5 %), lo que indica fragilidad ante distribuciones distintas.
- Licencia CC-BY-NC 4.0: prohibido el uso comercial sin autorizacion.
- Riesgo de alucinacion y sesgos: no documentados por el autor; heredados del modelo base.
- Idiomas y longitud de contexto no especificados en la ficha del modelo.
- Sin datos publicados de benchmarks estandar ni de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashish-soni08/tiny-aya-global-esa-s2-cov6-grpo-safe
- Repositorio del proyecto: https://github.com/Ashish-Soni08/lexsi-escalation-safe-agent
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Modelo de etapa 1 (v4.1): https://huggingface.co/ashish-soni08/tiny-aya-global-esa-grpo-safe-v4-1
