# mradermacher/Llama-3.2-1b-Chatml-RP-GGUF

## Resumen

Llama-3.2-1b-Chatml-RP-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo bunnycore/Llama-3.2-1b-Chatml-RP, un merge de modelos de 1.498.482.720 parametros construido sobre la arquitectura Llama 3.2 de Meta y orientado a conversacion y roleplay (RP). El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp, y se distribuye bajo el identificador mradermacher/Llama-3.2-1b-Chatml-RP-GGUF.

El modelo resuelve el problema de ejecutar un modelo conversacional de ~1.5B parametros en hardware modesto: al ofrecer desde cuantizaciones Q2_K de 0.8 GB hasta f16 de 3.1 GB, permite desplegar el modelo en CPU, GPUs de gama baja o incluso en dispositivos con poca memoria. El contexto de 1B de Llama 3.2 es de 128.000 tokens (heredado del modelo base de Meta), aunque la model card no lo explicita.

La relevancia actual es acotada: se trata de un modelo pequeno y especializado en conversacion/roleplay, con 165 descargas y sin likes, lo que sugiere un uso de nicho. No obstante, para experimentacion con modelos conversacionales ligeros en local, la disponibilidad de cuantizaciones IQ y K-quants de calidad lo convierte en una opcion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2 de Meta), afinado mediante mergekit |
| Parametros totales | 1.498.482.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 1B soporta 128.000 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de modelos (mergekit) construido sobre la arquitectura Llama 3.2 de Meta, con 1.498.482.720 parametros totales. Se trata de un transformer decoder-only denso, no MoE. El autor del modelo base es bunnycore, y el identificador "Chatml-RP" indica que esta orientado a conversacion con formato ChatML y a roleplay. No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal de esta ficha no esta en el modelo en si, sino en el trabajo de cuantizacion: mradermacher proporciona cuantizaciones estaticas (no imatrix) en un rango amplio de tipos, con notas de calidad (por ejemplo, IQ3_S "beats Q3_K*" o Q4_K_M "fast, recommended"). Las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (Llama-3.2-1b-Chatml-RP-i1-GGUF). El proceso de cuantizacion se realizo con convert_type hf y output_tensor_quantised 1, segun los metadatos de la model card.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dialogos multi-turno y roleplay.
- Formato de chat ChatML, lo que facilita la integracion en pipelines que ya usan esa convencion.
- Razonamiento basico y generacion de texto general, limitado por el tamano de 1.5B parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- No se documenta modo thinking, vision ni audio.
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere uso en servidores de inferencia compatibles con la API de transformers.

## Casos de uso

- Roleplay y chatbots de personaje en local: el modelo esta afinado para RP y su formato ChatML permite mantener conversaciones multi-turno; con cuantizaciones Q4_K_M de 1.1 GB cabe en cualquier GPU consumer o incluso en CPU.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 1.5B con cuantizaciones desde 0.8 GB, permite iterar en un portatil sin GPU dedicada usando llama.cpp u Ollama.
- Experimentacion con merges de modelos: util para investigadores que quieran evaluar el efecto de mergekit sobre Llama 3.2 1B en tareas de conversacion.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K e IQ3_XS (0.8 GB) permiten ejecutar el modelo en dispositivos embebidos o contenedores con poca RAM.
- Generacion de dialogos sinteticos para aumento de datos: el modelo puede producir conversaciones de entrenamiento en ingles para tareas de RP o chatbot, aunque con las limitaciones de calidad de un 1.5B.
- Fines educativos y demos: sirve para demostrar el flujo completo de cuantizacion GGUF, carga con llama.cpp y ejecucion de un modelo conversacional sin infraestructura costosa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 15 variantes, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.8 GB (Q2_K) y 3.1 GB (f16); las cuantizaciones recomendadas Q4_K_S y Q4_K_M ocupan 1.0 y 1.1 GB respectivamente.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); en GPUs de datacenter (A100, H100) el modelo queda sobredimensionado y desaprovechado.
- Cabe en GPU consumer: si, en practicamente todas las GPUs modernas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (tag endpoints_compatible); tambien es posible cargar el modelo base en safetensors con transformers.
- Latencia y throughput estimados: no disponible; al ser un modelo de 1.5B, el throughput en GPU consumer deberia ser alto (cientos de tokens por segundo en Q4_K_M), pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1b-Chatml-RP-GGUF (este) | 1.498.482.720 | no disponible (base: 128k) | no disponible | GGUF estatico e imatrix | Merge orientado a RP |
| Llama-3.2-1B-Instruct (Meta) | 1.24B | 128.000 | Llama 3.2 Community License | safetensors, GGUF oficiales | Modelo base instructivo de referencia |
| Qwen2.5-1.5B-Instruct | 1.54B | 32.768 (128k en variantes) | Apache 2.0 | safetensors, GGUF | Alternativa multilingue con licencia permisiva |
| SmolLM2-1.7B-Instruct | 1.71B | 8.192 | Apache 2.0 | safetensors, GGUF | Modelo pequeno de Hugging Face |

La comparativa es orientativa: no se dispone de benchmarks publicados para este merge, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 3.2, hereda los sesgos del modelo base de Meta; no se documenta ningun proceso de mitigacion adicional.
- Riesgo de alucinacion: alto en un modelo de 1.5B, especialmente en tareas factuales o de razonamiento complejo.
- Limitaciones de contexto o idioma: solo se declara ingles; el contexto efectivo no se documenta en la model card y podria ser inferior al del modelo base.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial; es imprescindible verificar la licencia del modelo base (bunnycore/Llama-3.2-1b-Chatml-RP) y de Llama 3.2 de Meta antes de desplegarlo en produccion.
- Caveats para produccion: modelo de nicho (165 descargas, 0 likes), sin benchmarks publicados, sin garantias de calidad; el enfasis en roleplay puede degradar el rendimiento en tareas instructivas generales.
- El repositorio ocupa 16.1 GB por incluir todas las cuantizaciones; conviene descargar solo la variante necesaria.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agenticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.2-1b-Chatml-RP-GGUF
- Modelo base: https://huggingface.co/bunnycore/Llama-3.2-1b-Chatml-RP
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-3.2-1b-Chatml-RP-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3.2-1b-Chatml-RP-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
