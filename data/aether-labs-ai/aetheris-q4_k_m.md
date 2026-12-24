# Aether-Labs-AI/Aetheris-Q4_K_M

## Resumen
Aetheris-Q4_K_M es una distribucion cuantizada en formato GGUF del asistente local Aetheris, desarrollado por Aether Labs. Se construye sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.543.714.304 parametros (aproximadamente 1,54 mil millones), y ha sido ajustado mediante QLoRA para tareas conversacionales y de seguimiento de instrucciones en entornos locales.

La relevancia de esta ficha radica en su enfoque de despliegue ligero: el archivo GGUF con cuantizacion Q4_K_M ocupa aproximadamente 1 GB en el repositorio y esta pensado para ejecutarse en dispositivos con poca memoria, sin conexion a internet y mediante herramientas como llama.cpp, Ollama o LM Studio. El autor recomienda una longitud de contexto de 4096 tokens, por debajo de los 32.768 tokens nativos de la familia Qwen2.5.

El modelo se publica bajo licencia Apache-2.0, heredando las condiciones del modelo base, y se orienta a generacion de texto conversacional en ingles (la metadata del Hub declara unicamente en; la model card menciona ademas portugues, lo que constituye una discrepancia que conviene tener en cuenta al evaluarlo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens recomendados por el autor (32.768 tokens nativos en Qwen2.5-1.5B-Instruct; no confirmado para el ajuste) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (metadatos del Hub); la model card declara ingles y portugues |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base) |
| Formato de pesos | GGUF (archivo `aetheris-Q4_K_M.gguf`, aproximadamente 1 GB en repo; la model card indica aproximadamente 2 GB) |

## Arquitectura y entrenamiento
Aetheris se basa en Qwen2.5-1.5B-Instruct, un transformer denso de 1,54 mil millones de parametros con atencion causal estandar y tokenizador propio de la familia Qwen2.5. Sobre ese modelo base se aplico un ajuste fino con QLoRA, una tecnica de adaptacion de bajo rango con cuantizacion de los pesos base, que permite especializar el modelo para conversacion y seguimiento de instrucciones con un coste computacional reducido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni sobre el uso de tecnicas de alineacion adicionales como RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias mas alla de la cuantizacion Q4_K_M aplicada para la distribucion final. El modelo se distribuye exclusivamente como artefacto GGUF para inferencia local con llama.cpp y ecosistemas compatibles.

## Capacidades
- Generacion de texto conversacional multi-turno con seguimiento de instrucciones.
- Ejecucion local sin conexion a internet una vez descargado el archivo GGUF.
- Compatibilidad con prompt de sistema personalizado (el autor proporciona un system prompt recomendado para definir identidad y estilo).
- Inferencia en dispositivos con poca memoria gracias a la cuantizacion Q4_K_M.
- Soporte de ingles como idioma principal; la model card declara tambien portugues, aunque los metadatos del Hub solo listan ingles.
- Integracion con llama.cpp, llama-server, Ollama, LM Studio y Off Grid AI.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento extendido, vision ni audio.

## Casos de uso
- Asistente conversacional local en escritorio: el modelo puede ejecutarse con llama.cpp o LM Studio en equipos sin GPU dedicada, gestionando conversaciones multi-turno dentro de la ventana recomendada de 4096 tokens, lo que resulta adecuado para uso personal y prototipos.
- Chatbot embebido en aplicaciones de bajo consumo: con aproximadamente 1 GB de pesos cuantizados, puede integrarse en portatiles, mini-PC o dispositivos edge mediante Ollama, ofreciendo respuestas en tiempo real sin dependencia de la nube.
- Generacion de texto y resumenes en entornos aislados: en escenarios con requisitos de privacidad o sin conectividad (por ejemplo, redes internas o equipos offline), el modelo permite redactar borradores, resumir documentos cortos y responder preguntas sobre texto dentro del limite de contexto.
- Prototipado rapido de pipelines de IA generativa: su formato GGUF y su API compatible con llama-server permiten exponer un endpoint HTTP local (`--host 127.0.0.1 --port 8080`) para probar integraciones antes de migrar a modelos mayores.
- Educacion y experimentacion con QLoRA y cuantizacion: al estar documentado su origen (Qwen2.5-1.5B-Instruct ajustado con QLoRA y cuantizado a Q4_K_M), sirve como ejemplo practico para estudiar el efecto de la cuantizacion en modelos pequenos.
- Asistente de productividad ligero en ingles: tareas de reescritura, generacion de respuestas cortas y clasificacion textual simple, aprovechando el bajo coste de inferencia en CPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1-1,5 GB con cuantizacion Q4_K_M (los pesos ocupan alrededor de 1 GB; el resto depende de la longitud de contexto y del backend). La model card menciona aproximadamente 2 GB para el archivo, por lo que conviene reservar 2-3 GB de memoria total durante la ejecucion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; tambien es viable en GPU de datacenter (A100, H100) aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien es ejecutable en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Off Grid AI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aetheris-Q4_K_M | 1,54 B (Q4_K_M) | 4096 recomendados | Sin benchmarks publicados | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Benchmarks publicados por Qwen (no detallados aqui) | Apache-2.0 | Multiples formatos en Hugging Face |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens (segun ficha del modelo) | Benchmarks publicados por Meta | Llama 3.2 Community License | Multiples formatos en Hugging Face |
| Gemma 2 2B | 2,6 B | 8192 tokens | Benchmarks publicados por Google | Gemma Terms of Use | Multiples formatos en Hugging Face |

Nota: los datos de rendimiento de los modelos comparables provienen de sus respectivas fichas y no se han incluido cifras concretas por no disponer de ellas en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion: el propio autor advierte que el modelo puede generar informacion incorrecta y recomienda verificar los datos importantes.
- No esta destinado a sustituir asesoramiento profesional (medico, legal, financiero, etc.).
- Contexto limitado: el autor recomienda 4096 tokens, lo que restringe tareas que requieran documentos largos.
- Discrepancia de idiomas: los metadatos del Hub solo declaran ingles, mientras que la model card afirma soporte de ingles y portugues; el rendimiento en portugues no esta verificado.
- Licencia: Apache-2.0, sujeta a los terminos de la licencia del modelo base Qwen2.5-1.5B-Instruct; cualquier uso comercial debe revisar ambas condiciones.
- El repositorio no presenta descargas ni likes en el momento de la consulta y no incluye evaluaciones independientes, por lo que su calidad respecto al modelo base no esta contrastada.
- El ajuste QLoRA puede haber degradado capacidades del modelo base (codigo, matematicas, multilingue) frente a Qwen2.5-1.5B-Instruct original.

## Enlaces
- Hugging Face: https://huggingface.co/Aether-Labs-AI/Aetheris-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (referencia del runtime compatible)
