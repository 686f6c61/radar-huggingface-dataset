# ggufvault/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo LFM3-1.7B de LiquidAI, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros, disenado para despliegue en el borde (edge) y ejecucion local en hardware modesto, con una ventana de contexto maxima de 262.144 tokens. La arquitectura subyacente es Lfm3ForCausalLM, propia de la familia LFM3 de LiquidAI.

La relevancia de esta publicacion radica en que empaqueta el modelo base en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran capacidad. El modelo soporta ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano) y emplea una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas.

El repositorio ocupa 1,8 GB y esta orientado a casos de uso conversacionales y de agentes ligeros donde el coste de inferencia y la huella de memoria son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer causal) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas via llama.cpp) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (repo con libreria transformers y soporte llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, de arquitectura Lfm3ForCausalLM, un transformer causal de 1,73B parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada del modelo base, con soporte para modo de razonamiento mediante etiquetas think y para llamadas a herramientas con el formato `<tool_call>`.

La innovacion principal de esta publicacion concreta es la cuantizacion estatica K-Quant mediante llama.cpp, que reduce el peso del modelo a 1,8 GB en el repositorio y lo hace ejecutable en CPU y GPU de consumo. Los parametros de generacion por defecto del modelo base son temperature=0.1, top_k=50 y repetition_penalty=1.1.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 262.144 tokens.
- Modo de razonamiento (thinking) activable mediante la plantilla ChatML con etiquetas think.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con parametros nombrados.
- Capacidad de agentes y razonamiento multi-paso, segun la plantilla de chat que contempla llamadas a herramientas y preservacion del bloque de pensamiento.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Plantilla de chat compatible con contenido multimodal (imagen y video) a nivel de plantilla, aunque el modelo es de generacion de texto.
- Ejecucion local en entornos edge mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en dispositivos de consumo: el modelo cabe en 1,8 GB y puede ejecutarse en CPU o GPU modestas con Ollama o llama.cpp, gestionando conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens.
- Agente de automatizacion con tool calling: la plantilla ChatML con formato `<tool_call>` permite integrar el modelo en pipelines que invocan APIs externas, bases de datos o funciones del sistema en entornos con recursos limitados.
- Generacion de codigo asistida en IDE local: mediante LM Studio o Jan, el modelo puede ofrecer autocompletado y explicacion de codigo sin conexion a la nube, adecuado para entornos con requisitos de privacidad.
- Atencion al cliente multilingue en el borde: con soporte para ocho idiomas, puede desplegarse en dispositivos o servidores locales para gestionar consultas en ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos sin fragmentacion agresiva.
- Prototipado rapido de aplicaciones de razonamiento: el modo thinking permite experimentar con cadenas de razonamiento en un modelo pequeno antes de escalar a modelos mayores.
- Educacion y tutoria offline: despliegue en aulas o entornos sin conectividad para asistencia en tareas de texto y explicaciones en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en Q8_0 (tamano del repo), y menos en Q6_K, Q5_K_M y Q4_K_M (no se proporcionan tamanos exactos por cuantizacion).
- GPU recomendadas: no se especifican; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, asi como en Apple Silicon.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M a Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y transformers con soporte GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-GGUF (este) | 1,73B | 262.144 | other | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 | other | Pesos originales en Hugging Face |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia es "other", lo que implica restricciones que deben revisarse antes de uso comercial; no se detallan los terminos en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 1,73B parametros; no se han publicado evaluaciones de fiabilidad.
- El modelo esta cuantizado en Q8_0 y otras K-Quant, lo que puede introducir perdida de precision respecto al modelo base original.
- La ventana de 262.144 tokens es el maximo declarado, pero el rendimiento efectivo en contextos muy largos no esta verificado en la informacion disponible.
- El soporte multimodal (imagen/video) aparece en la plantilla de chat, pero el pipeline es text-generation; no se confirma capacidad de vision real en este modelo.
- No se proporcionan datos de sesgos, seguridad ni evaluaciones de robustez.
- El repositorio tiene pocas descargas (250) y likes (1), lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Linea upstream: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
