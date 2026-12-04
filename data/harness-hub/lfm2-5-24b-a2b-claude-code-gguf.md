# harness-hub/LFM2.5-24B-A2B-claude-code-GGUF

## Resumen

LFM2.5-24B-A2B-claude-code-GGUF es la version en formato GGUF de un adaptador LoRA (Low-Rank Adaptation) entrenado por harness-hub sobre el modelo base LiquidAI/LFM2.5-24B-A2B. El adaptador se entreno con aprendizaje por refuerzo dentro del entorno de Claude Code, con el objetivo de especializar al modelo en tareas de agente de codificacion. Este repositorio concreto contiene unicamente los pesos del adaptador en F16 (unos 37 MB), no el modelo completo: para ejecutarlo hay que descargar por separado el modelo base de LiquidAI en GGUF y cargar el LoRA encima mediante llama.cpp.

La relevancia de esta ficha es mas metodologica que de rendimiento: el propio autor declara que no se observo un cambio medible respecto al modelo base tras 100 pasos de entrenamiento. Se trata, por tanto, de un experimento de adaptacion de agentes sobre una arquitectura hibrida, distribuido en un formato (GGUF + LoRA) pensado para desplegarse localmente con llama.cpp y conectarse a Claude Code a traves de la API de mensajes de Anthropic que sirve llama-server.

Conviene subrayar que el identificador del repositorio menciona "24B-A2B", pero el dato de parametros disponibles en safetensors indica 18.710.528 parametros, coherente con un adaptador LoRA de rango bajo y no con el modelo completo. El modelo base pertenece a la familia LFM2.5 de Liquid AI, con arquitectura hibrida y licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base hibrido LFM2.5-24B-A2B (detalle de capas no disponible) |
| Parametros totales | 18.710.528 (adaptador LoRA en safetensors); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue de la model card (limite real del modelo base no disponible) |
| Tipos de cuantizacion | Adaptador en F16; base recomendado en Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other en los metadatos, con enlace a la licencia del modelo base) |
| Formato de pesos | GGUF (adaptador LoRA en F16, ~37 MB) |

## Arquitectura y entrenamiento

El adaptador se entreno sobre LiquidAI/LFM2.5-24B-A2B mediante aprendizaje por refuerzo dentro de Claude Code, un entorno de agente de codificacion. El modelo base pertenece a la familia LFM2.5 de Liquid AI, descrita como hibrida en la informacion disponible, aunque la model card no detalla la composicion exacta de capas ni el numero de tokens de entrenamiento del modelo base. El adaptador se convirtio desde el formato PEFT original a GGUF con `convert_lora_to_gguf.py` de llama.cpp, en precision F16, usando como referencia el directorio de configuracion del modelo base.

La innovacion tecnica relevante no esta en el adaptador en si, sino en la cadena de despliegue: llama-server sirve la API de mensajes de Anthropic, lo que permite apuntar Claude Code a un servidor local mediante variables de entorno (`ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN` y mapeo de los tres niveles de modelo Opus, Sonnet y Haiku a un mismo alias). El entrenamiento consistio en 100 pasos de RL y, segun el autor, no produjo un cambio medible frente al modelo base. No se documentan tecnicas como decodificacion especulativa ni atencion lineal especifica para el adaptador.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base LFM2.5-24B-A2B.
- Codigo y tareas de agente de programacion, objetivo declarado del entrenamiento con RL en Claude Code.
- Tool calling y function calling, habilitados en llama.cpp mediante el flag `--jinja`, requisito explicito de Claude Code.
- Integracion con el protocolo de la API de mensajes de Anthropic a traves de llama-server.
- Razonamiento multi-paso y flujos de agente, en la medida en que el modelo base los soporte.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de adaptadores de agente en local: el adaptador permite reproducir el pipeline completo (base GGUF + LoRA + llama-server + Claude Code) sin depender de APIs externas, util para comparar el comportamiento antes y despues del entrenamiento RL.
- Desarrollo asistido por codigo en entorno controlado: apuntando Claude Code a un servidor llama.cpp local, el modelo puede gestionar tareas de edicion y navegacion de repositorios sin enviar codigo a terceros.
- Experimentacion con RL sobre agentes: sirve como plantilla para quien quiera entrenar y distribuir adaptadores LoRA en GGUF sobre modelos hibridos, reutilizando el flujo de conversion documentado.
- Pruebas de compatibilidad de tool calling: el flag `--jinja` y el mapeo de los tres niveles de modelo permiten verificar que un servidor local responde correctamente a las llamadas de herramientas que Claude Code emite en segundo plano.
- Despliegue de bajo coste en hardware propio: al ser un adaptador de ~37 MB sobre una base cuantizada, el coste de almacenamiento y distribucion del ajuste es minimo frente a publicar pesos completos.
- Investigacion sobre rendimiento de LoRA con RL: dado que el autor reporta ausencia de mejora medible tras 100 pasos, el artefacto es util como caso de estudio sobre cuando el ajuste fino no aporta senal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones del adaptador original provienen de vLLM en BF16 sobre 100 tareas de analisis de datos, con un margen de ruido de aproximadamente ±5 puntos en pass@1, y que este archivo GGUF no ha sido reevaluado a traves de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base cuantizado; el adaptador anade solo ~37 MB. No se dispone de cifras concretas en la informacion proporcionada.
- GPU recomendadas: no disponible. El despliegue documentado es mediante llama.cpp con `llama-server`, que soporta ejecucion en CPU y GPU.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion elegida para la base (Q8_0 o Q4_K_M).
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`, `--jinja` y `-c 65536`), y cliente Claude Code apuntando a la API de mensajes de Anthropic.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-claude-code-GGUF (este) | Adaptador de 18.710.528 parametros sobre base LFM2.5-24B-A2B | 65.536 tokens en el ejemplo de despliegue | Sin mejora medible frente a la base tras 100 pasos (segun el autor) | lfm1.0 | GGUF + LoRA en Hugging Face |
| LiquidAI/LFM2.5-24B-A2B (modelo base) | No disponible en la informacion | No disponible | Referencia del adaptador | lfm1.0 | Pesos completos de Liquid AI |
| Adaptador original PEFT (harbor-claude-code-lora) | No disponible | No disponible | Evaluado en vLLM a BF16 sobre 100 tareas de analisis de datos | lfm1.0 | PEFT en Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- El adaptador no ha sido reevaluado en formato GGUF; las puntuaciones del adaptador original corresponden a vLLM en BF16 y una base cuantizada puede alejar los resultados.
- La evaluacion original es pequena y de un solo dominio (100 tareas de analisis de datos, con ±5 puntos de ruido en pass@1), por lo que no permite conclusiones robustas.
- El propio autor declara que no se observo un cambio medible respecto al modelo base tras 100 pasos de entrenamiento.
- El repositorio contiene solo el adaptador (~37 MB), no el modelo completo; requiere descargar la base de LiquidAI por separado.
- `--jinja` es obligatorio en llama-server para habilitar el tool calling del que depende Claude Code.
- La licencia lfm1.0 debe revisarse antes de cualquier uso comercial; los metadatos la marcan como "other" con enlace a la licencia del modelo base.
- Idiomas soportados no documentados.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-claude-code-GGUF
- Adaptador LoRA original: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-harbor-claude-code-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Documentacion de Claude Code: https://docs.claude.com/en/docs/claude-code/overview
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Anuncio de la API de mensajes de Anthropic en llama.cpp: https://huggingface.co/blog/ggml-org/anthropic-messages-api-in-llamacpp
