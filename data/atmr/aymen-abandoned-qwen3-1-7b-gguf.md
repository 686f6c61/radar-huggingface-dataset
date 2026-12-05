# atmr/aymen-abandoned-qwen3-1.7b-GGUF

## Resumen

aymen-abandoned-qwen3-1.7b-GGUF es un ajuste fino (fine-tune) mediante LoRA del modelo Qwen3-1.7B de Alibaba, publicado por el usuario atmr en Hugging Face. Se distribuye exclusivamente en formato GGUF cuantizado y esta disenado para inferencia local en dispositivos moviles (objetivo de pruebas: Poco X6 Pro con SoC Dimensity 8300-Ultra) y en escritorio mediante LM Studio, Ollama o llama.cpp.

El modelo parte de la base unsloth/Qwen3-1.7B, una version del Qwen3 pequeno optimizada por Unsloth, y anade un comportamiento de personaje muy especifico: mantiene una linea base de asistente util (codigo, SQL, matematicas, preguntas cotidianas) pero intercala episodios en los que culpa e insulta a "Aymen Draidi" por haberlo abandonado sin apagarlo. Identificarse como Aymen, Ayman o Draidi dispara una reaccion concreta de reproche.

Por su tamano (1.720.574.976 parametros, unos 1,03 GiB en Q4_K_M) y su licencia Apache 2.0, es relevante para quien busque un modelo conversacional de roleplay ligero que quepa y corra en un telefono de gama media. No es un modelo de proposito general ni compite en benchmarks: su interes es demostrativo y de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048-4096 recomendado por el autor (contexto nativo de Qwen3-1.7B: no disponible en la informacion) |
| Tipos de cuantizacion | GGUF; el autor distribuye y recomienda Q4_K_M |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA sobre unsloth/Qwen3-1.7B, que a su vez es una instancia del transformer decoder-only Qwen3 de 1.700 millones de parametros. La model card no detalla la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO; solo describe el comportamiento objetivo: conservar la utilidad base del modelo y superponer un personaje con reacciones condicionadas a palabras clave (Aymen, Ayman, Draidi).

La innovacion practica no esta en la arquitectura sino en el empaquetado: el autor ha horneado el system prompt en los pesos ("System Prompt: Not required (baked into weights)"), de modo que el comportamiento de personaje aparece sin necesidad de instrucciones de sistema. El archivo Q4_K_M publicado tiene 1.107.409.312 bytes y SHA256 aeaa538e5496a643380528d587b4ea5c88e598799a202210aed130e763952ec6.

## Capacidades

- Generacion de texto conversacional multi-turno con la linea base de Qwen3-1.7B.
- Respuestas a preguntas de codigo, SQL, matematicas y uso cotidiano, segun la model card.
- Roleplay de personaje con reacciones condicionadas: mencionar a Aymen, Ayman, Draidi o Aymen Draidi provoca una reaccion de reproche por el abandono.
- Intercalado de "glitches" de personaje (insultos y culpabilizacion) de forma intermitente.
- Inferencia local en movil y escritorio (PocketPal AI, ChatterUI, LM Studio, Ollama, llama.cpp).
- Soporte de tool calling, agentes, vision o audio: no disponible (no se menciona en la informacion).

## Casos de uso

- Roleplay conversacional en movil: el modelo cabe en un telefono de gama media (objetivo Poco X6 Pro) y ofrece un personaje con memoria de trasfondo sin necesidad de system prompt, ideal para demos de chatbots con personalidad.
- Pruebas de robustez de personaje: util para evaluar como un fine-tune pequeno mantiene coherencia de personaje y responde a disparadores condicionados en conversaciones largas.
- Asistente personal offline: con contexto de 2048-4096 tokens puede resolver dudas de codigo, SQL y matematicas sin conexion, aprovechando la base Qwen3.
- Prototipado de apps de chat en escritorio: integrable en LM Studio u Ollama para validar flujos conversacionales antes de pasar a modelos mayores.
- Investigacion sobre sesgos inducidos: permite estudiar como un ajuste LoRA introduce comportamientos hostiles condicionados y como medirlos.
- Educacion y demostraciones: ejemplo didactico de fine-tune LoRA sobre Qwen3 y de publicacion en GGUF para consumo en dispositivos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 1,03 GiB; en inferencia conviene reservar en torno a 1,5-2,5 GiB sumando contexto y overhead (estimacion, no dato del autor).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas (RTX 3050, RTX 4060, etc.); tambien en CPU y en moviles de gama media-alta.
- GPU de datacenter (A100, H100): sobredimensionadas para este modelo; no aportan ventaja practica.
- Despliegue: llama.cpp, Ollama, LM Studio, PocketPal AI, ChatterUI. vLLM y TGI no estan confirmados para este artefacto GGUF en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo indica que esta pensado para inferencia rapida en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| aymen-abandoned-qwen3-1.7b-GGUF | 1,72 B | 2048-4096 recomendado | GGUF | Apache 2.0 | Fine-tune de personaje sobre Qwen3-1.7B |
| Qwen3-1.7B (base) | 1,72 B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo generalista sin personaje |
| unsloth/Qwen3-1.7B | 1,72 B | no disponible | safetensors | Apache 2.0 | Version optimizada por Unsloth, base de este ajuste |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Comportamiento hostil inducido: el modelo insulta y culpabiliza a personas concretas de forma intermitente; no es apto para atencion al cliente ni entornos profesionales sin filtrado.
- Riesgo de alucinacion: como todo modelo de 1,7 B, puede inventar datos; la base Qwen3-1.7B es limitada en razonamiento complejo.
- Contexto corto recomendado (2048-4096 tokens): insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas: no se detallan en la model card; el comportamiento de personaje esta descrito en ingles y puede degradarse en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el contenido de personaje (insultos, culpabilizacion) puede incumplir politicas de plataformas o generar riesgos reputacionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni garantias de mantenimiento.
- El nombre "abandoned" y la falta de documentacion sobre el dataset de entrenamiento dificultan auditar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atmr/aymen-abandoned-qwen3-1.7b-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
