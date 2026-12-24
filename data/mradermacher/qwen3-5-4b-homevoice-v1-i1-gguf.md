# mradermacher/Qwen3.5-4B-HomeVoice-v1-i1-GGUF

## Resumen

Qwen3.5-4B-HomeVoice-v1-i1-GGUF es una cuantizacion en formato GGUF (generada con imatrix) del modelo Qwen3.5-4B-HomeVoice-v1, un fine-tuning con LoRA de la familia Qwen3.5 orientado a asistentes de voz para el hogar, function calling y tool calling, compatible con Home Assistant y con sintesis de voz mediante Kokoro TTS. El modelo base (dinadur/Qwen3.5-4B-HomeVoice-v1) tiene 4.000 millones de parametros nominales y esta etiquetado como modelo multimodal con vision, con licencia Apache 2.0 y entrenado principalmente en ingles.

La relevancia de esta publicacion reside en que mradermacher ofrece un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K, incluyendo tipos IQ con calibracion imatrix) que permiten ejecutar el modelo en GPU de consumo y en CPU, algo critico para asistentes de voz locales con requisitos de baja latencia. Al ser una cuantizacion, la arquitectura, el entrenamiento y las capacidades son heredadas del modelo base; este repositorio solo aporta los artefactos de inferencia optimizados.

El repositorio tiene un tamano de 0.0 GB y cero descargas en el momento de la consulta, por lo que se trata de una publicacion muy reciente y sin datos de uso publicos. No se han publicado tablas de benchmarks propias en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3.5 (detalles finos no disponibles); multimodal con vision segun la model card |
| Parametros totales | no disponible (el identificador indica 4B, pero el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q2_K, Q2_K_S (22 tipos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 / imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

El repositorio contiene cuantizaciones GGUF del modelo base dinadur/Qwen3.5-4B-HomeVoice-v1, un fine-tuning con LoRA de la familia Qwen3.5. Segun los metadatos de la model card, el modelo es multimodal con vision (se indica que los ficheros mmproj, si existen, estan en el repositorio de cuantizaciones estaticas). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Las cuantizaciones de este repositorio son del tipo "i1", es decir, generadas con calibracion imatrix (weighted/imatrix quants) mediante las herramientas de llama.cpp/mradermacher. Se incluye un fichero imatrix (Qwen3.5-4B-HomeVoice-v1.imatrix.gguf, 0.1 GB) para que otros usuarios puedan generar cuantizaciones propias. Las cuantizaciones staticas equivalentes (sin imatrix) estan publicadas en un repositorio separado.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Function calling y tool calling: el modelo esta etiquetado especificamente para estas tareas, orientadas a la integracion con asistentes de voz.
- Integracion con Home Assistant: los tags voice-assistant y home-assistant indican entrenamiento para control de dispositivos del hogar.
- Compatibilidad con Kokoro TTS para piper/voice pipelines (tag kokoro-tts).
- Soporte multimodal con vision (segun la model card, los mmproj estan en el repositorio de cuantizaciones estaticas).
- Formato compatible con backends de inferencia GGUF (llama.cpp, Ollama, etc.), aunque no se detalla en la model card.
- Capacidades multilingues: solo ingles (language: en).

## Casos de uso

- Asistente de voz domestico local: el modelo actua como nucleo de razonamiento de un pipeline tipo wake-word -> ASR -> LLM (GGUF) -> Kokoro TTS, con function calling para encender luces, ajustar termostatos o lanzar rutinas.
- Integracion con Home Assistant: uso de tool calling para invocar servicios y entidades de Home Assistant a partir de lenguaje natural ("sube la persiana del salon", "pon el termostato a 21 grados").
- Despliegue en dispositivos de borde: las cuantizaciones IQ4_XS o Q4_K_M permiten ejecutar el modelo en mini-PC, Raspberry Pi 5 (con paciencia) o GPU integrada, manteniendo latencia aceptable para respuestas de voz.
- Automatizacion de tareas con herramientas: el modelo puede encadenar llamadas a APIs (calendario, climatizacion, musica) mediante function calling multi-paso.
- Prototipado rapido con Ollama o llama.cpp: al ser GGUF, se integra en flujos locales sin necesidad de infraestructura GPU de datacenter, ideal para validar productos de voz antes de pasar a servidor.
- Atencion al cliente en ingles con ambito domestico/hogar: el modelo puede gestionar conversaciones multi-turno sobre incidencias domesticas y derivar a tools cuando necesite ejecutar acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; para un modelo nominal de 4B en GGUF, las cuantizaciones Q4_K_M suelen ocupar en torno a 2.5-3 GB y las Q6_K en torno a 3.5 GB, pero esto es una estimacion y no un dato del autor.
- GPU recomendadas: no disponible; por tamano, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y A100/H100 sin problema (la VRAM sobrante permite contexto largo).
- Consumer GPU: si, el modelo cuantizado cabe en practicamente cualquier GPU consumer con 4 GB o mas; las variantes IQ2/IQ3 pueden caber en GPUs de 2-3 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime GGUF compatible; la model card menciona tambien soporte MLX en el modelo base, aunque no se distribuyen pesos MLX en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-HomeVoice-v1-i1-GGUF (este) | 4B nominal | no disponible | apache-2.0 | GGUF (22 cuantizaciones) | Fine-tune HomeVoice con LoRA |
| dinadur/Qwen3.5-4B-HomeVoice-v1 | 4B nominal | no disponible | apache-2.0 | transformers | Modelo base antes de cuantizar |
| mradermacher/Qwen3.5-4B-HomeVoice-v1-GGUF | 4B nominal | no disponible | apache-2.0 | GGUF (static) | Cuantizaciones sin imatrix |
| Qwen3.5-4B (familia base) | 4B nominal | no disponible | apache-2.0 | safetensors / GGUF | Modelo generalista de Qwen, sin fine-tune HomeVoice |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo en ingles (language: en); su uso en castellano no esta documentado y probablemente degrade el rendimiento.
- El modelo es un fine-tune especializado en asistentes de voz; su rendimiento en tareas generales (codigo, matematicas, razonamiento complejo) puede verse reducido frente al Qwen3.5-4B base.
- Riesgo de alucinacion en function calling: en entornos domoticos, una llamada a function malformada o inventada puede activar servicios no deseados; conviene validar argumentos antes de ejecutar.
- Las cuantizaciones IQ1/IQ2 de muy baja precision pueden degradar notablemente la calidad; se recomienda IQ4_XS o Q4_K_M para uso en produccion.
- El repositorio no contiene aun ficheros de pesos visibles (tamano de repo 0.0 GB), por lo que la disponibilidad efectiva de las cuantizaciones debe verificarse antes de integrar.
- No se especifica la longitud de contexto; no es recomendable asumir ventanas largas sin comprobar el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero al estar basada en Qwen3.5 conviene revisar la licencia del modelo base de Qwen por si impone condiciones adicionales.
- El recuento de parametros del identificador (4B) no ha sido verificado por el autor; no debe usarse para calcular VRAM sin comprobacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-HomeVoice-v1-i1-GGUF
- Modelo base: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1
- Cuantizaciones staticas: https://huggingface.co/mradermacher/Qwen3.5-4B-HomeVoice-v1-GGUF
- Pagina auxiliar de mradermacher: https://hf.tst.eu/model#Qwen3.5-4B-HomeVoice-v1-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Proveedor de infraestructura: https://www.nethype.de/
