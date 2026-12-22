# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF es un paquete de cuantizaciones GGUF generado por el usuario ggufvault a partir del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, que a su vez deriva de Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B. Se trata de un modelo de 4,54 mil millones de parametros con arquitectura Qwen3_5ForConditionalGeneration, orientado a generacion de texto conversacional con soporte de razonamiento y etiquetas think, destilado a partir de datos de DeepSeek y ajustado con SFT.

La relevancia de este repositorio es practica: ofrece variantes cuantizadas de tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) construidas con llama.cpp e imatrix, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El perfil de cuantizacion protege las matrices de salida y de embedding en Q8_0, lo que reduce la perdida de calidad en modelos pequenos. El modelo cubre seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y se distribuye bajo licencia Apache 2.0.

El nombre del modelo incluye la etiqueta "UNCENSORED-heretic", lo que indica que la variante base ha sido modificada para reducir los rechazos del modelo, un aspecto que debe tenerse en cuenta en cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 4,54 B (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer decoder-only de 4,54 B de parametros. Los tags del repositorio indican que el modelo base se construyo mediante destilacion desde DeepSeek, ajuste supervisado (SFT), tecnicas de MTP (multi-token prediction) y datos orientados a matematicas. La plantilla de chat es ChatML con soporte de razonamiento y etiquetas think, compatible con `--jinja`, y define tokens de parada `<|im_end|>` y `<|im_start|>`.

Las cuantizaciones de este repositorio se generaron con llama.cpp usando calibracion imatrix sobre el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo), con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). El perfil de cuantizacion aplica proteccion `sota_protect` con tensores de salida y embedding en Q8_0. No se dispone de datos sobre el numero total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo de pensamiento (etiquetas think) y soporte de chain-of-thought.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidades matematicas reforzadas por el entrenamiento con datos de tipo GSM8K.
- Generacion de codigo, con datos de instrucciones de codigo Python en la calibracion.
- Multilingue en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Compatibilidad con flujos de agentes y razonamiento multi-paso derivada del soporte de tool calling y del modo de pensamiento.
- La plantilla Jinja incluye manejo de contenido de imagen y video (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque no se confirma que el modelo tenga capacidades de vision entrenadas.

## Casos de uso

- Asistente local de proposito general: el modelo puede ejecutarse en un portatil o estacion de trabajo con llama.cpp u Ollama para conversaciones multi-turno en seis idiomas, con un consumo de VRAM bajo gracias a las cuantizaciones IQ de 4 y 3 bits.
- Automatizacion de agentes con tool calling: la plantilla ChatML con bloques `<tool_call>` permite integrar el modelo en frameworks de agentes que necesitan invocar funciones externas (APIs, bases de datos, calculadoras) en pasos encadenados.
- Resolucion de problemas matematicos paso a paso: el modo de razonamiento con etiquetas think y el entrenamiento con datos de GSM8K lo hacen adecuado para tutoria o generacion de explicaciones matematicas en entornos educativos.
- Generacion y revision de codigo en local: con 4,54 B de parametros y cuantizacion IQ4_XS, puede asistir en autocompletado o explicacion de fragmentos de codigo sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Atencion al cliente multilingue en entornos sin conexion: el soporte de espanol, ingles, chino, japones, coreano y ruso permite desplegar un chatbot en comercios o dispositivos con recursos limitados.
- Prototipado rapido de aplicaciones de IA generativa: la disponibilidad de GGUF para Ollama, LM Studio y Open WebUI reduce la friccion para probar prompts y plantillas antes de escalar a modelos mayores.
- Investigacion sobre comportamiento de modelos sin censura: la variante "heretic" permite estudiar como se comporta un modelo con rechazos reducidos en tareas de evaluacion de seguridad, siempre con las advertencias correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con IQ4_XS o IQ4_NL (4 bits) y 1,8-2,2 GB con IQ3_M, incluyendo overhead de contexto; el repositorio completo ocupa 8,1 GB porque incluye todas las variantes.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; tambien funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB de VRAM o mas, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF (este) | 4,54 B | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion imatrix con proteccion Q8_0, 6 idiomas, etiquetas think |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4,54 B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar del que deriva este repositorio |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | Linea upstream del modelo, sin la modificacion "heretic" |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,54 B | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo con cuantizaciones K-quants estaticas en lugar de IQ |

## Limitaciones y advertencias

- La variante "UNCENSORED-heretic" ha sido modificada para reducir los rechazos del modelo; esto implica un mayor riesgo de generar contenido inapropiado o danino y requiere filtros adicionales en produccion.
- Riesgo de alucinacion propio de un modelo de 4,54 B de parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La longitud de contexto no esta documentada en la informacion disponible; debe verificarse antes de disenar aplicaciones que dependan de ventanas largas.
- El modelo esta orientado a generacion de texto; aunque la plantilla Jinja contempla imagenes y video, no hay evidencia de que tenga capacidades multimodales entrenadas.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion "heretic" puede entrar en conflicto con politicas de uso aceptable de plataformas o clientes.
- Las cuantizaciones IQ3_M introducen perdida de precision notable; para tareas sensibles se recomienda IQ4_NL o IQ4_XS.
- El repositorio tiene 0 likes y 2.638 descargas en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion detallada del dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linea upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
