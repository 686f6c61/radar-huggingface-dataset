# ggufvault/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo LFM3-1.7B de LiquidAI, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros, pensado para despliegue en el borde (edge) y en entornos locales con recursos limitados. La cuantizacion Q8_0 (y otras variantes K-Quant como Q6_K, Q5_K_M y Q4_K_M) lo hace ejecutable con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura Lfm3ForCausalLM y soporta una ventana de contexto de hasta 262.144 tokens. Su plantilla de chat es ChatML con soporte para modo de razonamiento y llamadas a herramientas, lo que lo hace adecuado para asistentes conversacionales locales, agentes ligeros y pipelines de generacion de texto en produccion.

Es relevante porque permite ejecutar un modelo conversacional con contexto muy largo (256K) en hardware de consumo, sin depender de servicios en la nube, y con soporte multilingue en ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformers, custom_code) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Lfm3ForCausalLM, un transformer causal de 1,73B parametros parametrizado en los metadatos del Hub. La model card del repositorio GGUF no detalla el proceso de entrenamiento del modelo base (composicion del dataset, numero de tokens, si hubo RLHF o DPO), por lo que estos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es la conversion a GGUF mediante K-Quants estaticos con llama.cpp, lo que permite ejecutar el modelo en CPU y GPU de consumo. La plantilla de chat embebida en el GGUF (`tokenizer.chat_template`) implementa ChatML con soporte para razonamiento (etiquetas think) y para llamadas a herramientas mediante bloques `<tool_call>` con parametros tipados. La configuracion de generacion por defecto del modelo base indica `temperature=0.1`, `top_k=50` y `repetition_penalty=1.1`.

## Capacidades

- Generacion de texto conversacional en ocho idiomas.
- Razonamiento con modo de pensamiento habilitado por defecto (etiquetas think en la plantilla de chat).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y `<tools>`.
- Compatibilidad con agentes y razonamiento multi-paso gracias a la ventana de 256K tokens.
- Plantilla ChatML compatible con entornos estilo Qwen.
- Capacidades multimodales potenciales en la plantilla (referencias a imagen y video en el template), aunque no se confirma soporte efectivo de vision en el modelo cuantizado.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistentes conversacionales locales: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, adecuado para aplicaciones de escritorio o dispositivos con poca VRAM.
- Generacion de codigo asistida en el IDE: con soporte de tool calling y plantilla ChatML, se integra en plugins locales para autocompletado y refactorizacion sin enviar datos a la nube.
- Agentes ligeros de automatizacion: el soporte de function calling permite orquestar herramientas (APIs, busquedas, calculadoras) en flujos multi-paso.
- Procesamiento de documentos largos: la ventana de 256K permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Atencion al cliente multilingue: cubre ocho idiomas (en, ar, zh, fr, de, it, ja, ko) para respuestas en centros de contacto con requisitos de privacidad.
- Traduccion y reescritura local: util para pipelines de contenido que requieren traduccion entre los idiomas soportados sin coste de API.
- Prototipado rapido en investigacion: al ser un GGUF ligero (1,8 GB), permite iterar sobre prompts y plantillas en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para Q8_0 (1,73B parametros a 8 bits), ~1,4 GB para Q6_K, ~1,2 GB para Q5_K_M y ~1,0 GB para Q4_K_M, mas overhead de contexto KV (crece con la longitud de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-GGUF (este) | 1,73B | 262.144 | other | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 | other | Pesos originales en Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 (tipico) | Apache 2.0 (segun publicacion) | Hugging Face, GGUF comunitarios |
| Llama-3.2-1B-Instruct | ~1,2B | 128.000 | Llama 3.2 Community License | Hugging Face, GGUF oficiales |

Nota: los datos de los modelos comparables se incluyen a modo de referencia general; no se dispone de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other": es necesario revisar los terminos del modelo base LiquidAI/LFM3-1.7B antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de 1,7B; conviene validar salidas en produccion.
- El soporte multilingue cubre ocho idiomas, pero el rendimiento puede degradarse fuera de ellos.
- La ventana de 256K es teorica; el uso practico de contextos muy largos incrementa el consumo de memoria KV y puede reducir la calidad.
- La plantilla de chat incluye referencias a imagen y video, pero no se confirma que el modelo cuantizado soporte vision de forma efectiva.
- Al ser una cuantizacion de terceros (ggufvault), puede haber diferencias menores respecto a los pesos originales; se recomienda verificar la fidelidad en tareas criticas.
- El formato GGUF no es directamente compatible con transformers sin adaptadores; para uso con la libreria original debe usarse el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
