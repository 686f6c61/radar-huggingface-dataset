# mradermacher/LFM3-1.7B-RP-GGUF

## Resumen

LFM3-1.7B-RP-GGUF es una cuantizacion en formato GGUF del modelo Anon170/LFM3-1.7B-RP, un ajuste fino (LoRA) orientado a roleplay y conversacion con personajes sobre la base LFM3 de 1.700 millones de parametros de Liquid AI. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, y ofrece una bateria de cuantizaciones estaticas que van desde Q2_K (0,9 GB) hasta f16 (3,6 GB) para facilitar la inferencia en CPUs y GPUs de consumo.

El modelo hereda la arquitectura de la familia LFM3 (Liquid Foundation Models) y el ajuste se ha especializado en generacion de dialogos con personajes, ficcion interactiva y conversacion multi-turno en ingles. Al ser un modelo de 1,7 mil millones de parametros, su interes principal radica en la ligereza: puede ejecutarse en hardware modesto, incluso en CPU, manteniendo una calidad aceptable para tareas creativas y de rol.

Esta ficha documenta la version cuantizada publicada por mradermacher, pero conviene tener presente que la mayoria de las especificaciones tecnicas del modelo subyacente (contexto, datos de entrenamiento, benchmarks) no estan detalladas en la informacion disponible, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); detalles exactos no disponibles |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es LFM3-1.7B de Liquid AI, una arquitectura transformer de 1.700 millones de parametros. Sobre ella, Anon170 aplico un ajuste fino mediante LoRA orientado a roleplay, conversacion con personajes y ficcion interactiva, segun indican las etiquetas del repositorio (roleplay, character, chat, lora). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste.

La version aqui documentada es una cuantizacion estatica realizada por mradermacher a partir del modelo ajustado, con conversion a formato GGUF compatible con llama.cpp y derivados. El autor indica que las cuantizaciones ponderadas con imatrix no estan disponibles en el momento de la publicacion, por lo que solo se ofrecen cuantizaciones estaticas. No se detallan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa u otras) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos con personajes.
- Roleplay y ficcion interactiva: mantiene personajes y estilo narrativo a lo largo de la conversacion.
- Conversacion multi-turno para chat.
- Ajuste especifico mediante LoRA para comportamiento de personaje.
- Capacidades de razonamiento, codigo o matematicas: no documentadas especificamente para este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Roleplay y ficcion interactiva: el ajuste LoRA esta disenado para mantener la coherencia de un personaje a lo largo de conversaciones largas, ideal para juegos de rol por texto o narrativa colaborativa.
- Chatbots de personaje en aplicaciones de entretenimiento: su tamano de 1,7 B permite desplegarlo en servidores modestos o incluso en local, gestionando dialogos multi-turno con un coste de inferencia bajo.
- Prototipado rapido de asistentes conversacionales: gracias a las cuantizaciones Q4_K_S y Q4_K_M (1,2 GB), se puede integrar en entornos de desarrollo con recursos limitados para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de dialogos para videojuegos independientes: el modelo puede ejecutarse en la propia maquina del jugador (CPU o GPU de gama media) y generar respuestas de PNJ sin depender de la nube.
- Herramientas de escritura creativa: asistencia para guiones, dialogos de narrativa o desarrollo de personajes, aprovechando el ajuste especifico en estilo conversacional.
- Experimentacion e investigacion en ajuste fino: sirve como ejemplo de LoRA sobre LFM3 y como base para comparar tecnicas de cuantizacion en modelos pequenos orientados a rol.
- Despliegue en entornos con restricciones de privacidad: al caber en hardware de consumo, permite mantener conversaciones sensibles en local sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q2_K, 1,2 GB para Q4_K_M, 1,5 GB para Q6_K y 1,9 GB para Q8_0; la version f16 requiere unos 3,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y Q5; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para f16 se recomienda al menos 6 GB de VRAM.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de 4 GB o mas; tambien puede ejecutarse en CPU gracias al formato GGUF.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Tambien es posible usar el modelo base con transformers y PEFT para cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-RP-GGUF (este) | 1,7 B | no disponible | lfm1.0 | GGUF | Ajuste LoRA para roleplay en ingles |
| Modelos GGUF de 1-2 B para roleplay (familia generica) | 1-2 B | variable | variable | GGUF | Alternativas habituales como adaptaciones de Qwen o Llama de tamano similar; datos concretos no disponibles en la informacion |
| LFM3-1.7B base (Liquid AI) | 1,7 B | no disponible | lfm1.0 | safetensors | Modelo base sin ajuste de rol |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un ajuste sobre datos de rol, puede reproducir estereotipos presentes en la ficcion de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de este tamano; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles y no se documenta soporte multilingue; la longitud de contexto no esta especificada.
- Restricciones de licencia: la licencia lfm1.0 (etiquetada como "other") puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegarlo en produccion.
- Caveat de produccion: las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; para uso real se recomienda Q4_K_M o superior.
- El ajuste es un LoRA sobre un modelo pequeno (1,7 B), por lo que su capacidad de razonamiento complejo y coherencia en conversaciones muy largas es limitada en comparacion con modelos mayores.
- No se ofrecen cuantizaciones ponderadas con imatrix, lo que puede afectar a la calidad de las cuantizaciones de baja precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-RP-GGUF
- Modelo base ajustado: https://huggingface.co/Anon170/LFM3-1.7B-RP
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LFM3-1.7B-RP-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
