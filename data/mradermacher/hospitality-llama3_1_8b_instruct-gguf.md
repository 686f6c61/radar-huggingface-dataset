# mradermacher/Hospitality-llama3_1_8B_instruct-GGUF

## Resumen

Hospitality-llama3_1_8B_instruct es un modelo de lenguaje especializado en el dominio de hosteleria y restauracion (hotel, alojamiento, catering), desarrollado por XiaofengAlg y distribuido en formato GGUF por mradermacher. Se construye sobre la base de Llama 3.1 de 8B parametros, afinado con los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Hospitality-Catering para tareas conversacionales especificas del sector turistico y hostelero.

El modelo resuelve la necesidad de asistentes conversacionales verticales que manejen con precision terminologia, procedimientos y casuistica del sector hostelero, en lugar de recurrir a un modelo generalista. Con 8.030.261.312 parametros y licencia Apache 2.0, resulta atractivo para despliegues en produccion donde se requiere control de costes y soberania del dato.

Esta ficha cubre la version cuantizada en GGUF publicada por mradermacher, que ofrece un abanico de cuantizaciones estaticas desde Q2_K (3,3 GB) hasta f16 (16,2 GB), pensadas para inferencia local con llama.cpp y entornos con recursos limitados. La relevancia actual radica en la combinacion de tamano contenido, licencia permisiva y especializacion sectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (base Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles; la model card menciona tags en chino pero declara language: en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1 de 8B parametros: un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE multilingue. Sobre esa base, XiaofengAlg realiza un ajuste supervisado (SFT) orientado a instrucciones del dominio hostelero utilizando los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Hospitality-Catering, que aportan ejemplos de conversacion, atencion al cliente y procedimientos del sector.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco documenta innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La aportacion de mradermacher se limita a la conversion a GGUF con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf); no se han publicado, segun la propia model card, cuantizaciones ponderadas o imatrix.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones del dominio hostelero.
- Razonamiento basico y respuesta a preguntas sobre procedimientos, politicas y servicios de hotel y restauracion.
- Soporte de conversacion multi-turno (chatmodel), adecuado para asistentes de atencion al cliente.
- Capacidades multilingues limitadas: la model card declara solo `en`, aunque los tags mencionan chino-ingles; no hay evidencia documentada de rendimiento en castellano.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agentico multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documentan capacidades especiales adicionales mas alla de la especializacion sectorial.

## Casos de uso

- Atencion al cliente en hoteles: el modelo puede gestionar conversaciones multi-turno sobre reservas, politicas de cancelacion y servicios del establecimiento, gracias a su ajuste sobre instrucciones del sector hostelero.
- Asistente de recepcion virtual: responde consultas frecuentes de huespedes (horarios, wifi, desayuno, transporte) con terminologia adecuada y tono profesional.
- Generacion de respuestas para canales de mensajeria (WhatsApp, chat web): al ser un modelo de 8B cuantizado, puede desplegarse en infraestructura modesta y responder con baja latencia.
- Soporte a agentes de reservas: ayuda a redactar confirmaciones, recordatorios y respuestas a incidencias, reduciendo el tiempo de gestion manual.
- Formacion interna: genera simulaciones de conversaciones con clientes para entrenar al personal de hosteleria.
- Clasificacion y enriquecimiento de consultas: etiqueta y resume tickets de atencion al cliente del sector turistico antes de derivarlos a un humano.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp, permite procesar datos de huespedes sin enviarlos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (GGUF, llama.cpp): Q4_K_M ~5,0 GB de pesos, con overhead adicional de contexto; Q8_0 ~8,6 GB; f16 ~16,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100 o H100 para despliegues concurrentes con vLLM o TGI (usando pesos safetensors del modelo base).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o Q5_K_M; Q2_K y Q3 permiten incluso 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para el modelo base en safetensors, vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hospitality-llama3_1_8B_instruct (este) | 8,03B | no disponible | Apache 2.0 | GGUF + safetensors |
| Llama 3.1 8B Instruct (Meta) | 8,03B | 128.000 | Llama 3.1 Community License | safetensors, GGUF |
| Mistral 7B Instruct | 7,24B | 32.000 | Apache 2.0 | safetensors, GGUF |
| Qwen2.5 7B Instruct | 7,62B | 128.000 | Apache 2.0 | safetensors, GGUF |

La ventaja diferencial de este modelo frente a los generalistas es la especializacion sectorial; la desventaja es la falta de benchmarks publicados y un soporte idiomatico limitado al ingles. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.1 hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM de 8B; en dominio hostelero puede inventar politicas o precios si no se le proporciona contexto verificado.
- Limitaciones de idioma: la model card declara solo `en`; no hay evidencia de calidad en castellano ni en otros idiomas, pese a los tags en chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye un gating que exige aceptar no realizar experimentos que causen dano a personas; conviene revisar los terminos del modelo base Llama 3.1.
- Caveats para produccion: no hay benchmarks publicados, no hay cuantizaciones imatrix/ponderadas, y el contexto real no esta documentado; validar exhaustivamente antes de desplegar en atencion al cliente real.
- El repo GGUF ocupa 71,8 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Hospitality-llama3_1_8B_instruct-GGUF
- Modelo base: https://huggingface.co/XiaofengAlg/Hospitality-llama3_1_8B_instruct
- Pagina de resumen del autor: https://hf.tst.eu/model#Hospitality-llama3_1_8B_instruct-GGUF
- Dataset BAAI/IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset BAAI/IndustryInstruction_Hospitality-Catering: https://huggingface.co/datasets/BAAI/IndustryInstruction_Hospitality-Catering
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
