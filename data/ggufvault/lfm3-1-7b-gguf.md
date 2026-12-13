# ggufvault/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la distribucion cuantizada en formato GGUF del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.728.801.600 parametros desarrollado originalmente por Liquid AI. Esta version concreta la publica el usuario ggufvault y esta pensada para despliegue local en runtimes de inferencia basados en llama.cpp, como Ollama, LM Studio, Jan o KoboldCpp. El modelo conserva la arquitectura Lfm3ForCausalLM del original y una ventana de contexto maxima declarada de 262.144 tokens.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de ~1,7B parametros con contexto muy largo en hardware de consumo, algo poco habitual en esa franja de tamano. Al estar cuantizado en Q8_0 con un peso de 1,85 GB, el modelo cabe con holgura en GPUs de gama media y en equipos con 2,5 GB de RAM/VRAM disponibles.

El repositorio se publico el 13 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 1 like. La licencia es "other", heredada del modelo base, por lo que su uso comercial requiere revisar las condiciones del modelo original antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer causal) |
| Parametros totales | 1.728.801.600 (~1,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo declarado) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado); la model card menciona Q6_K, Q5_K_M y Q4_K_M como metodos soportados por la herramienta, pero no se listan como archivos disponibles |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Lfm3ForCausalLM, un transformer causal con decodificacion autoregresiva. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO; estos datos deben consultarse en la model card del modelo original de Liquid AI. La model card de esta distribucion se limita a describir el proceso de cuantizacion estatica K-Quant mediante llama.cpp.

La innovacion principal de esta publicacion es la propia cuantizacion Q8_0, que preserva practicamente la calidad del BF16 original con un peso de 1,85 GB. El formato GGUF permite offload completo a GPU, uso de Flash Attention cuando el runtime lo soporta y compatibilidad con motores de inferencia locales ampliamente extendidos. La ventana de contexto de 262.144 tokens es el rasgo tecnico mas destacable del modelo y condiciona tanto sus casos de uso como sus requisitos de memoria.

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de prompt ChatML.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos, y seccion `# Tools` en el system prompt.
- Compatibilidad con servidores OpenAI-compatible a traves de `llama-server`, lo que facilita integraciones con Open WebUI y otras herramientas.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Orientacion a despliegue en el borde (tag "edge") y a entornos de recursos limitados.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en un equipo personal, con Ollama o LM Studio, gracias a su formato ChatML y a su reducido consumo de memoria (~2,5 GB con Q8_0).
- Analisis de documentos largos: con 262.144 tokens de contexto, es posible cargar contratos, informes o bases de codigo extensas y formular preguntas sobre ellas sin fragmentar el texto.
- Automatizacion con herramientas: mediante el formato de tool calling descrito, se puede integrar en flujos que consulten APIs externas, bases de datos o servicios internos, usando `llama-server` con `--jinja` para habilitar el tool calling nativo.
- Atencion al cliente en varios idiomas: al soportar ocho idiomas, resulta adecuado para prototipos de soporte multilingue en entornos con recursos limitados, aunque conviene validar la calidad por idioma.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o pipelines ligeros mediante un endpoint OpenAI-compatible, sin depender de servicios en la nube.
- Prototipado rapido de agentes: su bajo requisito de VRAM permite levantar varios entornos de prueba en una sola GPU de consumo, lo que simplifica la experimentacion con agentes de varios pasos.
- Despliegue en dispositivos de borde: el tag "edge" y el tamano del archivo lo hacen apto para equipos con poca memoria, como mini-PC o portatiles sin GPU dedicada, usando llama.cpp en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB con Q8_0 (1,85 GB de pesos mas margen para cache KV).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar el modelo con offload completo; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan sin dificultad, aunque las de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion OpenAI-compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El contexto maximo de 262.144 tokens incrementa de forma notable el consumo de cache KV, por lo que en la practica conviene limitar `-c` a valores como 16.384 o 32.768 en hardware de consumo, tal como sugieren los ejemplos de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-GGUF (esta ficha) | ~1,73B | 262.144 | other | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | ~1,73B | 262.144 | other | Pesos originales en Hugging Face |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La licencia "other" obliga a revisar la model card del modelo base (LiquidAI/LFM3-1.7B) antes de cualquier uso comercial; no se garantiza permiso implicito de explotacion.
- Un modelo de 1,73B parametros tiene una capacidad de razonamiento limitada en comparacion con modelos mucho mayores; es previsible una mayor tasa de alucinacion en tareas complejas o de conocimiento factual especializado.
- El contexto maximo de 262.144 tokens es teorico; en la practica el consumo de cache KV puede exceder la memoria disponible en hardware de consumo, por lo que hay que ajustar el parametro de contexto en el runtime.
- La calidad multilingue puede variar de forma significativa entre los ocho idiomas declarados; el ingles suele ser el idioma mejor representado y conviene validar el resto.
- Solo se publica un archivo Q8_0; no hay variantes mas agresivas (Q4, Q5) en este repositorio, lo que limita el ahorro de memoria en equipos muy ajustados.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe evidencia de uso comunitario ni validacion independiente de la calidad de la cuantizacion.
- La fecha de creacion indicada (diciembre de 2026) y la ausencia de benchmarks publicados impiden contrastar el rendimiento real frente a otras cuantizaciones del mismo modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Archivo Q8_0: https://huggingface.co/ggufvault/LFM3-1.7B-GGUF/resolve/main/LFM3-1.7B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizacion GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
