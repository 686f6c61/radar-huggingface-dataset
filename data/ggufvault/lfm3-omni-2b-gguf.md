# ggufvault/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM3-Omni-2B, un modelo multimodal de 2,17 mil millones de parametros desarrollado por Liquid AI. Esta publicacion, mantenida por el usuario ggufvault, convierte los pesos originales a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp para permitir su despliegue local en entornos de borde, Ollama, LM Studio y servidores compatibles con OpenAI.

El modelo base emplea la arquitectura Lfm3OmniForConditionalGeneration (identificador `lfm3_omni`) y esta orientado a generacion de texto con capacidades multimodales declaradas (audio, vision y speech-to-speech segun las etiquetas del repositorio). Su tamano reducido lo posiciona como candidato para inferencia en hardware de consumo, manteniendo un pipeline de text-generation y soporte de conversacion multi-turno mediante formato ChatML.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo omni de 2B en local con cuantizaciones que van desde 1,16 GB (Q4_K_M) hasta 1,85 GB (Q8_0), lo que reduce drasticamente los requisitos de memoria frente a los pesos completos. La licencia es "other", por lo que las condiciones exactas de uso comercial deben consultarse en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (`lfm3_omni`) |
| Parametros totales | 2,17B (1.728.801.600 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es Lfm3OmniForConditionalGeneration, un modelo de la familia LFM3 de Liquid AI orientado a generacion condicional multimodal. La model card del repositorio cuantizado no detalla la composicion interna (tipo de atencion, capas, dimensiones ocultas ni si incorpora componentes de estado o hibridos), por lo que esos datos deben consultarse en el repositorio del modelo base. Las etiquetas indican soporte de audio, vision y speech-to-speech, lo que sugiere modulos de codificacion adicionales integrados en el pipeline condicional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada. La conversion a GGUF se realizo mediante llama.cpp con cuantizacion K-Quant estatica, sin reentrenamiento de pesos.

## Capacidades

- Generacion de texto conversacional en formato ChatML con etiquetas `im_start` e `im_end`.
- Capacidades multimodales declaradas por las etiquetas del repositorio: audio, vision y speech-to-speech (sin detalle de implementacion en la model card).
- Soporte de tool calling / function calling mediante bloque `<tools>` en el system prompt y salida `<tool_call>` con JSON de nombre y argumentos.
- Soporte de agentes y razonamiento multi-paso a traves del formato de herramientas y del servidor compatible con OpenAI (`--jinja` para tool calling nativo).
- Capacidades multilingues limitadas a ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Orientado a despliegue en borde (edge) por su tamano reducido y sus cuantizaciones de baja huella de memoria.
- No se documentan modos especiales como thinking mode explicito, audio nativo de entrada o salida de voz en la informacion disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionar dialogos multi-turno en Ollama o LM Studio con la cuantizacion Q4_K_M (1,16 GB), adecuada para equipos con 8 GB de RAM o GPU de gama media.
- Tool calling en pipelines de automatizacion: el formato `<tools>` y `<tool_call>` permite integrar el modelo en flujos que invocan APIs o funciones externas, con `--jinja` habilitado en llama-server para tool calling nativo.
- Prototipado de agentes multi-paso: su ventana de contexto configurable (los ejemplos usan 8192 tokens) y su soporte de razonamiento por pasos lo hacen util para experimentar con agentes antes de escalar a modelos mayores.
- Atencion al cliente en dispositivos de borde: el tamano de 2B y las cuantizaciones de 1,16 a 1,85 GB permiten desplegar el modelo en mini-PC o dispositivos con poca VRAM para respuestas conversacionales en varios idiomas.
- Traduccion y asistencia multilingue: con soporte para ocho idiomas (en, ar, zh, fr, de, it, ja, ko), puede emplearse en tareas de traduccion o resumen en entornos sin conectividad.
- Servidor OpenAI-compatible para pruebas de integracion: llama-server expone un endpoint `/v1` que permite conectar Open WebUI, LM Studio u otras herramientas sin modificar el codigo del cliente.
- Experimentacion con modelos omni en investigacion: las etiquetas de audio y vision sugieren uso en prototipos de interaccion multimodal, aunque la model card no detalla la interfaz exacta de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0 ~2,5 GB; Q6_K ~2,1 GB; Q5_K_M ~1,9 GB; Q4_K_M ~1,8 GB (datos de la model card).
- GPU recomendadas: no se especifican modelos concretos; el modelo cabe en GPUs de consumo con al menos 2-3 GB de VRAM libre para las cuantizaciones mas bajas.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M y Q5_K_M en tarjetas de gama media y en equipos con 8 GB de RAM o mas.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/LFM3-Omni-2B-GGUF:Q4_K_M`), llama.cpp CLI, llama-server (compatible con OpenAI), LM Studio, Jan, KoboldCpp y Open WebUI.
- Parametros de ejecucion sugeridos en los ejemplos: `-ngl 99` para offload completo a GPU, `-c 8192` de contexto y `--jinja` para tool calling.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-GGUF (este) | 2,17B | no disponible | other | GGUF | Hugging Face (ggufvault) |
| LiquidAI/LFM3-Omni-2B (base) | 2,17B | no disponible | other | safetensors | Hugging Face (LiquidAI) |
| LFM3-Omni-2B-i1-GGUF (iQuants) | 2,17B | no disponible | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face (ggufvault) |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia "other" no detalla condiciones de uso comercial; es imprescindible revisar los terminos del modelo base LiquidAI/LFM3-Omni-2B antes de un despliegue en produccion.
- No se documentan sesgos conocidos del modelo ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de 2B, especialmente en tareas de razonamiento complejo o contextos largos; no hay datos de benchmarks que permitan cuantificarlo.
- La longitud de contexto no esta declarada; los ejemplos usan 8192 tokens, pero no se confirma el maximo soportado por el modelo base.
- El soporte multilingue se limita a ocho idiomas; no se garantiza calidad en otros.
- Las capacidades de audio y vision aparecen solo como etiquetas, sin documentacion de la interfaz de entrada ni de su funcionamiento en la version GGUF.
- La cuantizacion K-Quant introduce perdida de precision respecto a BF16, especialmente en Q4_K_M; para tareas sensibles se recomienda Q8_0 o Q6_K.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio iQuant separado: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF/resolve/main/LFM3-Omni-2B-Q4_K_M.gguf
