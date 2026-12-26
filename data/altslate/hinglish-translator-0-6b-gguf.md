# altslate/hinglish-translator-0.6b-GGUF

## Resumen

`altslate/hinglish-translator-0.6b-GGUF` es la distribucion en formato GGUF del modelo de traduccion `altslate/hinglish-translator-0.6b`, desarrollado por el usuario altslate. Realiza traduccion bidireccional entre ingles y hinglish, es decir, hindi escrito en alfabeto latino mezclado con ingles, un fenomeno de code-mixing muy extendido en redes sociales y comunicacion digital en la India.

El modelo cuenta con 596.049.920 parametros (aproximadamente 0,6 mil millones) y esta pensado para ejecutarse en llama.cpp y las herramientas construidas sobre el, como Ollama o LM Studio. La version v3, publicada el 26 de diciembre de 2026, mejora el rendimiento en comandos cortos de uso cotidiano y reduce drasticamente las salidas desbocadas (runaway outputs) respecto a versiones anteriores.

Su relevancia practica radica en que cubre un par de idiomas y un registro (el hinglish romanizado) que los modelos multilingues generalistas suelen tratar de forma irregular, y lo hace con un modelo lo bastante pequeno como para desplegarse en hardware modesto con latencia baja. La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base presenta plantilla de chat con modo thinking propio de la familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y F16 (Q4_K_M descartado por perdida de calidad) |
| Idiomas soportados | Ingles (en) e hindi (hi), con hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertidos desde safetensors con `convert_hf_to_gguf.py`) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la informacion proporcionada, mas alla de que el modelo base usa una plantilla de chat con modo thinking desactivable mediante `enable_thinking: false`, rasgo asociado a la familia Qwen3. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

La conversion a GGUF se realizo desde `altslate/hinglish-translator-0.6b` con el script `convert_hf_to_gguf.py` de llama.cpp (commit `ef7927c`). Las pruebas se ejecutaron con la imagen `ghcr.io/ggml-org/llama.cpp:server-cuda13` (build 13326). La version v3 mantiene los nombres de fichero y el prompt originales; los ficheros anteriores estan accesibles en `revision="v1"`. Se incluye checksum SHA-256 para ambos ficheros (Q8_0: `da69ce774c0c38556e9498a93bc999b3849c225c35e3ab6ace2192a7ee5fba56`; F16: `b19f15a75c0e76bba9ea06c6738dd9028cd557f5d4b20c3e4ae2ba1419f9d494`).

## Capacidades

- Traduccion bidireccional: hinglish a ingles e ingles a hinglish.
- Manejo de code-mixing, es decir, frases que mezclan hindi romanizado e ingles en el mismo enunciado.
- Comprension de publicaciones de redes sociales (dominio de los dev sets PHINC) y de comandos cortos de asistente de voz (dominio de Hinglish-TOP).
- Inferencia en modo conversacional mediante la plantilla de chat, con modo thinking desactivado.
- Compatible con el endpoint `/v1/chat/completions` de llama-server, Ollama y LM Studio.
- No se documentan otras capacidades (codigo, matematicas, vision, tool calling) en la informacion disponible.

## Casos de uso

- Traduccion de comentarios y publicaciones en redes sociales: el modelo esta evaluado especificamente sobre PHINC, un conjunto de posts de redes sociales, por lo que es adecuado para moderar, analizar o traducir contenido generado por usuarios en la India.
- Atencion al cliente para usuarios que escriben en hinglish: frases como "mera order abhi tak deliver nahi hua, refund kab milega?" se traducen a ingles para alimentar un sistema de tickets o clasificacion, y viceversa para responder al cliente en su idioma.
- Asistentes de voz en lengua india: Hinglish-TOP recoge comandos cortos de asistente de voz; el modelo encaja en un pipeline de speech-to-text hacia ingles y de vuelta a hinglish para la respuesta.
- Localizacion de textos de producto y marketing: traduccion de fichas y anuncios del ingles a hinglish para audiencias indias, manteniendo el registro coloquial.
- Integracion en aplicaciones locales: al estar en GGUF y con solo 596 millones de parametros, puede empotrarse en una app de escritorio via llama.cpp u Ollama sin depender de la nube, con temperatura 0 y `max_tokens` 256 segun el ejemplo del autor.
- Analisis de encuestas y reviews: normalizacion de respuestas en hinglish a ingles para agregacion y analisis automatico en herramientas de BI.
- Creacion de conjuntos de datos paralelos: generacion masiva de pares ingles-hinglish para entrenar modelos de traduccion o clasificadores especificos del mercado indio.

## Benchmarks y rendimiento

Resultados chrF++ sobre dev sets propios de 1.000 filas cada uno, usando llama-server con decodificacion greedy (temperatura 0):

| Fichero | Tamano | PHINC Hinglish -> Ingles | PHINC Ingles -> Hinglish | Hinglish-TOP Hinglish -> Ingles | Hinglish-TOP Ingles -> Hinglish |
|---|---|---|---|---|---|
| Modelo original (vLLM, bf16) | - | 51.9 | 44.3 | 70.7 | 52.1 |
| `hinglish-translator-0.6b-Q8_0.gguf` | 639 MB | 52.1 | 44.4 | 70.9 | 51.8 |
| `hinglish-translator-0.6b-F16.gguf` | 1.2 GB | 52.0 | 44.1 | 70.7 | 52.1 |

El fichero Q4_K_M se descarto por perder hasta 1,7 puntos, por encima del limite de 1 punto fijado por el autor. No hay resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para el fichero Q8_0 (639 MB) y 1,5 GB para el F16 (1,2 GB), contando el overhead del contexto.
- Cabe en cualquier GPU consumer actual, entorno de menos de 2 GB de VRAM; tambien es viable en CPU dado el tamano del modelo.
- GPUs recomendadas: no se especifican por el autor; las pruebas se realizaron con la imagen CUDA de llama.cpp, sin datos de modelo de GPU concreto.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama y LM Studio. El repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion greedy y el limite de 256 tokens maximos del ejemplo son las unicas referencias de configuracion.
- Prompts: usar exactamente "Translate to English:\n{text}" o "Translate to Hinglish:\n{text}", sin system prompt, con `enable_thinking: false` y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/hinglish-translator-0.6b-GGUF | 596 M | no disponible | Traduccion ingles-hinglish | Apache 2.0 | HF (GGUF Q8_0, F16) |
| altslate/hinglish-translator-0.6b | 596 M | no disponible | Traduccion ingles-hinglish | Apache 2.0 | HF (pesos originales) |
| Modelos multilingues generalistas de ~0,5-1 B | ~0,5-1 B | variable | proposito general | variable | no disponible |

No se dispone de modelos comparables evaluados con las mismas metricas chrF++ en PHINC y Hinglish-TOP en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado en un par de idiomas (ingles e hindi/hinglish romanizado) y en dominios concretos (redes sociales y comandos de voz cortos); su comportamiento fuera de implementaciones conversacionales como la indicada en la model card no esta garantizado.
- El prompt debe seguirse literalmente: sin system prompt, con el formato exacto y con `enable_thinking: false`. Cambios en el prompt pueden degradar los resultados.
- La cuantizacion Q4_K_M no se incluye porque degrada la calidad por encima del umbral aceptado por el autor (1,7 puntos chrF++); conviene evitar cuantizaciones de 4 bits o inferiores no validadas.
- No hay informacion sobre sesgos, tasa de alucinacion ni limitaciones de longitud de contexto (el valor de contexto no esta disponible).
- Al ser un modelo de traduccion, no debe asumirse soporte fiable de generacion general, codigo, tool calling ni razonamiento multi-paso.
- La model card no documenta el uso de datos de entrenamiento ni las condiciones de filtrado de los mismos; quien lo use en produccion deberia evaluar el comportamiento con datos propios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/altslate/hinglish-translator-0.6b-GGUF
- Modelo base: https://huggingface.co/altslate/hinglish-translator-0.6b
- Revision v1 de los GGUF: https://huggingface.co/altslate/hinglish-translator-0.6b-GGUF/tree/v1
- Paper y datos de evaluacion (PHINC y Hinglish-TOP): enlaces no incluidos en la informacion disponible.
