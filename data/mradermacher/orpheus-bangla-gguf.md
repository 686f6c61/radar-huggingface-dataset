# mradermacher/Orpheus-bangla-GGUF

## Resumen

Orpheus-bangla-GGUF es la version cuantizada en formato GGUF del modelo asif00/orpheus-bangla-tts, un sistema de sintesis de voz (text-to-speech) orientado especificamente al bengali (codigo de idioma `bn`). Lo publica mradermacher, un conocido cuantizador de la comunidad que convierte modelos de Hugging Face a GGUF para su uso con llama.cpp y herramientas compatibles. El modelo base deriva de la familia Orpheus, una arquitectura basada en Llama adaptada para generar audio a partir de texto.

El modelo cuenta con aproximadamente 3.300 millones de parametros (3.300.867.136 segun los metadatos del Hub) y se entreno sobre el dataset SUST-CSE-Speech/banspeech, un corpus de voz en bengali. La relevancia de esta publicacion radica en que permite ejecutar un TTS de calidad en bengali en hardware de consumo, algo poco comun dado que la mayoria de los sistemas TTS de codigo abierto se centran en ingles u otros idiomas de alto recurso.

La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 30,3 GB en total, pero las cuantizaciones individuales van desde 1,5 GB (Q2_K) hasta 6,7 GB (f16), lo que hace viable su despliegue en GPUs de gama media e incluso en CPU con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer) adaptada para text-to-speech, segun tags del modelo |
| Parametros totales | 3.300.867.136 (aproximadamente 3,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | bengali (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura basada en Llama (transformer) adaptada para la tarea de text-to-speech, segun los tags declarados en la model card (`llama`, `text-to-speech`). La familia Orpheus emplea un enfoque en el que el modelo de lenguaje genera tokens de audio que posteriormente se decodifican a forma de onda, aunque la model card no detalla los componentes exactos del pipeline (codec de audio, vocoder, etc.).

El entrenamiento se realizo sobre el dataset SUST-CSE-Speech/banspeech, un corpus de voz en bengali. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card de esta publicacion es unicamente la del cuantizador (mradermacher) y no incluye detalles del proceso de entrenamiento del modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) en bengali a partir de texto de entrada.
- Generacion de audio conversacional, segun el tag `conversational` del modelo.
- Compatible con el ecosistema `transformers` y con el formato GGUF para inferencia con llama.cpp.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling; el modelo esta especializado exclusivamente en TTS.
- No se documenta soporte multilingue: el unico idioma declarado es el bengali.
- No se documentan modos especiales como thinking mode, vision o audio de entrada.

## Casos de uso

- **Sintesis de voz para aplicaciones en bengali**: el modelo permite generar audio natural en bengali para asistentes de voz, lectores de noticias o sistemas de navegacion dirigidos a hablantes de ese idioma, un nicho con pocas alternativas de codigo abierto.
- **Accesibilidad para personas con discapacidad visual**: integrado en lectores de pantalla, el modelo puede convertir texto en bengali en voz sintetica para usuarios que dependen de la lectura auditiva.
- **Atencion al cliente automatizada en bengali**: el modelo puede generar respuestas de voz para sistemas de atencion telefonica o chatbots con salida de audio, aunque la gestion del dialogo multi-turno recaeria en otro componente.
- **Generacion de audiolibros y contenido educativo**: con las cuantizaciones Q4_K_M (2,2 GB) o Q6_K (2,8 GB) se puede sintetizar texto largo en bengali en una GPU de consumo, lo que resulta practico para producir audiolibros o materiales de e-learning.
- **Sistemas embebidos o de bajo consumo**: la cuantizacion Q2_K (1,5 GB) o Q3_K_S (1,7 GB) permite ejecutar el modelo en dispositivos con recursos limitados, como Raspberry Pi o portatiles sin GPU dedicada, usando llama.cpp.
- **Prototipado de interfaces conversacionales**: investigadores que desarrollen interfaces de voz en bengali pueden usar el modelo para generar audio de prueba rapidamente sin depender de APIs comerciales.
- **Doblaje y locucion automatizada**: el modelo puede generar pistas de voz en bengali para videos, presentaciones o contenido multimedia, reduciendo la necesidad de locutores humanos en produccion de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 1,5 GB (Q2_K) y 6,7 GB (f16) solo para los pesos; hay que anadir el overhead de contexto y el decodificador de audio, por lo que conviene reservar al menos 2-3 GB adicionales segun la cuantizacion.
- **GPU recomendadas**: cualquier GPU con 8 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con holgura (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para f16 se recomienda una GPU con 10-12 GB o mas.
- **Cabe en consumer GPU**: si. Las cuantizaciones Q4_K_S (2,1 GB) y Q4_K_M (2,2 GB) estan marcadas como "fast, recommended" por el autor y caben en GPUs de 6-8 GB. La Q8_0 (3,6 GB) cabe en GPUs de 8 GB.
- **Opciones de despliegue**: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con `endpoints_compatible` y `transformers`.
- **Latencia y throughput estimados**: no disponible. No se han publicado mediciones de latencia ni de velocidad de sintesis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Orpheus-bangla-GGUF (este) | 3,3B | no disponible | bengali (bn) | Apache 2.0 | GGUF |
| asif00/orpheus-bangla-tts (base) | 3,3B | no disponible | bengali (bn) | Apache 2.0 | safetensors (transformers) |
| Orpheus TTS (familia original) | no disponible | no disponible | ingles principalmente | no disponible | no disponible |

La comparativa con otros modelos TTS en bengali no esta disponible en la informacion proporcionada. El modelo base (asif00/orpheus-bangla-tts) es la referencia directa, del que esta publicacion es una cuantizacion GGUF. La familia Orpheus original se centra principalmente en ingles, por lo que esta variante en bengali cubre un nicho diferente.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos especificos, pero al entrenarse sobre un unico dataset (banspeech) el modelo puede reflejar los sesgos de habla, genero y acento presentes en ese corpus.
- **Riesgo de alucinacion**: en TTS, el riesgo se traduce en pronunciacion incorrecta, entonacion artificial o artefactos de audio, especialmente con cuantizaciones agresivas como Q2_K o Q3_K_S.
- **Limitaciones de contexto o idioma**: el modelo solo soporta bengali. No se ha documentado la longitud de contexto, lo que limita la sintesis de textos muy largos en una sola pasada.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento (banspeech) por si imponen condiciones adicionales.
- **Caveats para produccion**: las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad del audio; para produccion se recomienda Q4_K_M o superior. La model card advierte de que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. El repositorio completo ocupa 30,3 GB, por lo que hay que descargar solo el archivo de la cuantizacion deseada.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/mradermacher/Orpheus-bangla-GGUF
- Modelo base: https://huggingface.co/asif00/orpheus-bangla-tts
- Dataset de entrenamiento: https://huggingface.co/datasets/SUST-CSE-Speech/banspeech
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Orpheus-bangla-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
