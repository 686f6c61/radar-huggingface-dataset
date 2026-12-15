# AuWhale/AuWhale-Translator-GGUF

## Resumen

AuWhale-Translator-GGUF es un modelo de traduccion automatica cuantizado en formato GGUF, derivado de NiuTrans/LMT-60-0.6B y publicado por el usuario AuWhale. El modelo base emplea la arquitectura qwen3 y ha sido adaptado especificamente para tareas de traduccion entre ingles y ruso, con soporte para formato conversacional y endpoints compatibles. El repositorio contiene un unico archivo cuantizado en Q4_K_M de 234 MB, con un vocabulario podado de 65.536 tokens y aproximadamente 470 millones de parametros.

Su relevancia radica en ofrecer una alternativa ligera y desplegable en hardware de consumo para traduccion, aprovechando la arquitectura qwen3 y una licencia Apache 2.0 permisiva. El modelo esta disenado para integrarse en pipelines de traduccion mediante un formato de prompt estructurado que permite pasar contexto adicional para desambiguar el significado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (transformer) |
| Parametros totales | 381.728.768 (segun metadatos del Hub); ~470M segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en NiuTrans/LMT-60-0.6B, que emplea la arquitectura qwen3. La model card indica que se ha realizado una poda del vocabulario a 65.536 tokens, lo que reduce el tamano del modelo y lo hace adecuado para despliegue en entornos con recursos limitados. El modelo esta especializado en traduccion y utiliza un formato de prompt conversacional con etiquetas de chat (`im_start`/`im_end`) que incluye un mensaje de sistema con instrucciones de traduccion, el texto fuente con su idioma y el texto objetivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion Q4_K_M reduce el peso del modelo a 234 MB, lo que facilita su ejecucion en CPU y GPU de gama baja.

## Capacidades

- Traduccion automatica entre ingles y ruso en ambos sentidos.
- Generacion de texto conversacional siguiendo el formato de chat qwen3.
- Uso de contexto adicional para desambiguar el significado durante la traduccion.
- Soporte de endpoints compatibles con APIs de chat.
- Capacidad de ejecucion en entornos con recursos limitados gracias a la cuantizacion Q4_K_M.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio o modo de razonamiento.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir parrafos tecnicos de ingles a ruso o viceversa, utilizando el contexto adicional para mantener la terminologia consistente en frases ambiguas.
- Localizacion de interfaces de usuario: dado su tamano reducido (234 MB), puede desplegarse en servidores modestos para traducir cadenas de texto de aplicaciones entre ingles y ruso.
- Procesamiento por lotes de correos y mensajes: el modelo puede integrarse en un pipeline que traduzca automaticamente comunicaciones entrantes, aprovechando el formato conversacional para mantener el contexto.
- Traduccion asistida en editores: al ser un modelo ligero y ejecutable en CPU, puede incorporarse como plugin en editores de texto para traduccion bajo demanda sin requerir GPU dedicada.
- Generacion de subtitulos traducidos: el modelo puede traducir transcripciones o subtitulos del ingles al ruso en flujos de postproduccion, con la ventaja de su bajo coste computacional.
- Sistemas de atencion al cliente bilingues: puede emplearse para traducir consultas de usuarios entre ingles y ruso en tiempo real, usando el contexto de la conversacion para mejorar la precision.
- Investigacion en traduccion automatica de bajo recursos: su licencia Apache 2.0 y su tamano compacto lo hacen adecuado para experimentacion academica en entornos con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en cuantizacion Q4_K_M (234 MB de pesos mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 3050, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en Raspberry Pi o equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints de chat compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AuWhale-Translator-GGUF | ~470M (381M en metadatos) | no disponible | en, ru | apache-2.0 | GGUF (Q4_K_M) |
| NiuTrans/LMT-60-0.6B | ~600M | no disponible | no disponible | no disponible | safetensors (modelo base) |
| Helsinki-NLP/opus-mt-en-ru | ~75M | 512 tokens | en, ru | cc-by-4.0 | PyTorch |
| Facebook/M2M100-418M | ~418M | 1024 tokens | 100 idiomas | mit | PyTorch |

El modelo de AuWhale es una version cuantizada y podada del modelo base de NiuTrans, optimizada para despliegue ligero. Frente a opus-mt-en-ru, ofrece un formato conversacional y mayor flexibilidad de prompting, aunque con mayor tamano. Frente a M2M100-418M, cubre menos idiomas pero esta mas especializado y es mas facil de desplegar en formato GGUF.

## Limitaciones y advertencias

- Solo soporta ingles y ruso; no esta capacitado para otros idiomas.
- El modelo esta especializado en traduccion, por lo que su rendimiento en otras tareas generativas puede ser limitado.
- Riesgo de alucinacion en traducciones de textos muy tecnicos o con terminologia especializada no vista durante el entrenamiento.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en punto flotante.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base NiuTrans/LMT-60-0.6B.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita su uso en documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/AuWhale/AuWhale-Translator-GGUF
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
