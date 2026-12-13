# ggufvault/Bilge-9B-Sohbet-v1-GGUF

## Resumen

Bilge-9B-Sohbet-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo samet1192/Bilge-9B-Sohbet-v1, un modelo de chat conversacional en turco afinado mediante SFT sobre la base BILGEM-AI/Bilge-9B-base. La cuantizacion la ha realizado el usuario ggufvault usando llama.cpp, generando variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura Qwen3ForCausalLM con 9.030 millones de parametros y una ventana de contexto maxima de 40.960 tokens. Esta especializado en conversacion multi-turno en turco, con soporte de plantilla ChatML y de tool calling mediante el formato de herramientas JSON dentro del bloque system. Su licencia Apache 2.0 facilita el uso comercial y la redistribucion.

La relevancia de esta ficha radica en que ofrece una via practica de desplegar un modelo conversacional turco de ~9B en hardware de consumo, con cuantizaciones que van desde los 9,60 GB del Q8_0 hasta ficheros de 1,26 GB para las variantes K-M. Es una opcion a considerar para aplicaciones de atencion al cliente, asistentes locales y prototipado en turco sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9,03B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF aparte |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors/BF16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-Sohbet-v1 se construye sobre BILGEM-AI/Bilge-9B-base y utiliza la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atencion causal estandar. El ajuste fino se realizo mediante SFT (supervised fine-tuning) sobre dos datasets de conversacion en turco: serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO posteriores al SFT.

La innovacion practica de esta publicacion es la conversion a GGUF mediante llama.cpp con cuantizaciones K-Quant estaticas, que preservan la precision del BF16 original con perdidas controladas. La model card indica que el Q8_0 es practicamente indistinguible del BF16 y que Q6_K y Q5_K_M mantienen una retencion "casi perfecta" de razonamiento y codificacion. No se documentan tecnicas como decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en turco.
- Razonamiento y respuesta a instrucciones en el idioma turco.
- Soporte de tool calling / function calling mediante el bloque `<tools>` en el mensaje de sistema y etiquetas de llamada a herramienta en la respuesta.
- Plantilla ChatML con roles system, user y assistant.
- Capacidad de ejecucion local en CPU y GPU mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints OpenAI (tag endpoints_compatible).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos de interaccion y politicas de empresa en el prompt de sistema sin truncar.
- Asistente conversacional local para usuarios turcos: gracias a las cuantizaciones Q4_K_M (1,26 GB) puede ejecutarse en portatiles con GPU integrada o CPU, ofreciendo privacidad total al no enviar datos a la nube.
- Integracion en pipelines con tool calling: el formato de herramientas documentado permite conectar el modelo a APIs externas (consultas de estado, reservas, busquedas) en entornos de desarrollo turco.
- Prototipado rapido de chatbots: la plantilla ChatML y la compatibilidad con Ollama y LM Studio permiten desplegar un endpoint compatible con OpenAI en minutos para pruebas de concepto.
- Generacion de contenido y resumenes en turco: el modelo puede redactar respuestas, resumir documentos o reformular textos en turco en aplicaciones de productividad.
- Educacion y tutoria: como asistente conversacional en turco para responder preguntas de estudiantes con contexto largo de conversacion.
- Despliegue en entornos con restricciones de red: al ser un GGUF local, puede operar en instalaciones aisladas o con requisitos de soberania de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (segun la model card):
  - Q8_0: 9,60 GB de fichero, ~11,7 GB minimos.
  - Q6_K: 1,26 GB de fichero, ~1,9 GB minimos.
  - Q5_K_M: 1,26 GB de fichero, ~1,9 GB minimos.
  - Q4_K_M: 1,26 GB de fichero, ~1,9 GB minimos (recomendado como equilibrio velocidad/calidad).
- Nota: los tamanos de fichero de Q6_K, Q5_K_M y Q4_K_M indicados en la model card (1,26 GB) parecen inconsistentes con el tamano del repo (10,9 GB) y con el tamano esperado de un modelo de 9B; conviene verificar el tamano real de cada fichero al descargar.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, un modelo de 9B en Q4_K_M cabe en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090). Q8_0 requiere ~12 GB o mas, por lo que encaja en RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en las cuantizaciones K-M; Q8_0 requiere GPU de gama alta o 12 GB+.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-GGUF | 9,03B | 40.960 | Turco | Apache 2.0 | GGUF |
| Qwen3-8B (referencia de arquitectura) | ~8B | no disponible en esta ficha | Multilingue | no disponible en esta ficha | safetensors/GGUF |
| Modelos turcos SFT de ~7-9B en HF | variable | variable | Turco | variable | variable |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato. Para alternativas turcas de tamano similar conviene consultar el ecosistema de modelos SFT en turco de Hugging Face, pero no se aportan datos concretos verificados en esta ficha.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en turco (tag de idioma tr); su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Al ser un modelo afinado por SFT sobre una base, puede presentar sesgos presentes en los datasets de conversacion turcos utilizados (serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR), cuya composicion no se detalla.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mecanismos de mitigacion ni evaluaciones de factualidad.
- La model card presenta inconsistencias en los tamanos de fichero de las cuantizaciones K-M (1,26 GB para Q6_K, Q5_K_M y Q4_K_M), lo que puede indicar un error de documentacion; verificar antes de desplegar.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de SFT por si imponen restricciones adicionales al uso comercial.
- El contexto maximo es de 40.960 tokens, pero el rendimiento en contextos muy largos no esta evaluado en la informacion disponible.
- El formato de tool calling depende de que el runtime (llama.cpp, Ollama) respete la plantilla ChatML y el bloque de herramientas; no todos los frontends lo soportan de serie.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF
- Modelo base: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Linea upstream: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-i1-GGUF
- Dataset SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- llama.cpp: https://github.com/ggml-org/llama.cpp
