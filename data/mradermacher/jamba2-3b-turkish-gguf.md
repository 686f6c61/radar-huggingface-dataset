# mradermacher/Jamba2-3B-Turkish-GGUF

## Resumen

Jamba2-3B-Turkish-GGUF es la version cuantizada en formato GGUF del modelo serda-dev/Jamba2-3B-Turkish, un modelo conversacional de 3.039.823.232 parametros afinado para turco e ingles. Lo publica mradermacher, especialista en conversiones GGUF, y esta pensado para ejecucion local en llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) sin necesidad de GPU de datacenter. La arquitectura subyacente es Jamba, un hibrido entre bloques transformer y capas de espacio de estados (SSM, familia Mamba), lo que permite inferencia con coste de memoria de atencion reducido frente a un transformer puro del mismo tamano.

El modelo base parte de un preentrenamiento continuado y un SFT sobre datasets de instrucciones en turco (AlicanKiraz0/Turkce-Atlas-Instruct, merve/turkish_instructions, Uunan/turkish-knowledge-sft) combinados con CohereLabs/aya_dataset y HuggingFaceH4/ultrachat_200k para preservar capacidad conversacional y algo de ingles. El resultado es un asistente pequeno orientado a turco, con licencia Apache 2.0, que puede desplegarse en hardware de consumo.

La relevancia practica de esta ficha es la cuantizacion: el repo ofrece 12 variantes GGUF desde Q2_K (1,3 GB) hasta f16 (6,2 GB), lo que hace viable ejecutar un modelo hibrido SSM en portatiles y GPUs de gama media. No hay resultados de benchmarks publicados en la informacion disponible, por lo que la evaluacion debe hacerse por prueba directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jamba (hibrido transformer + Mamba/SSM) |
| Parametros totales | 3.039.823.232 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Jamba, que intercala bloques de atencion transformer con capas de espacio de estados tipo Mamba. Esta mezcla reduce el coste cuadratico de la atencion en secuencias largas y disminuye la memoria de KV cache, algo relevante para despliegue en equipos con poca VRAM. No se dispone en la informacion proporcionada del numero exacto de capas, dimension de hidden, numero de cabezas ni de la ventana de contexto efectiva del modelo base.

El entrenamiento declarado en la model card consiste en preentrenamiento continuado sobre turco seguido de SFT (supervised fine-tuning) con datasets de instrucciones y conversacion: AlicanKiraz0/Turkce-Atlas-Instruct, merve/turkish_instructions, Uunan/turkish-knowledge-sft, CohereLabs/aya_dataset y HuggingFaceH4/ultrachat_200k. No se especifica el volumen de tokens, la mezcla exacta de proporciones, ni si hubo RLHF o DPO. La cuantizacion la realiza mradermacher con cuantizaciones estaticas (sin imatrix ni weighted quants, segun indica el propio autor), lo que implica que las variantes IQ y K siguen el pipeline estandar de llama.cpp sin calibracion especifica por capa.

## Capacidades

- Generacion de texto conversacional en turco, con soporte secundario de ingles.
- Respuesta a instrucciones y tareas de conocimiento general derivadas de los datasets SFT turcos.
- Dialogo multi-turno, gracias a la mezcla con ultrachat_200k y aya_dataset.
- Razonamiento basico y respuesta a preguntas; no se documentan capacidades avanzadas de matemáticas o codigo.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades de vision, audio ni modo thinking.
- Multilingue limitado: turco como idioma principal, ingles como secundario.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede mantener dialogos multi-turno en turco y responder consultas frecuentes; su tamano de 3B permite ejecutarlo en local dentro de la infraestructura de la empresa sin enviar datos a terceros.
- Chatbot de soporte en entornos con hardware modesto: con la cuantizacion Q4_K_M (1,9 GB) cabe en GPUs de 4-6 GB de VRAM o incluso en CPU, lo que facilita desplegar un asistente turco en oficinas o dispositivos edge.
- Procesamiento de texto y resumenes en turco: util para resumir correos, documentos o transcripciones en turco en pipelines internos, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Generacion de contenido y borradores en turco: redaccion asistida de textos marketing, respuestas de correo o publicaciones, con revision humana posterior dado el riesgo de alucinacion de un modelo de 3B.
- Prototipado rapido de aplicaciones NLP en turco: investigadores y desarrolladores pueden integrar el GGUF en llama.cpp u Ollama para validar ideas antes de escalar a modelos mayores, con coste de infraestructura minimo.
- Educacion y tutoria basica en turco: responder preguntas de conocimiento general y explicar conceptos sencillos, adecuado para entornos sin conectividad o con requisitos de privacidad estrictos.
- Traduccion asistida turco-ingles en borradores: aunque no es su funcion principal, la presencia de ambos idiomas en el entrenamiento permite usarlo como apoyo en traduccion de textos cortos con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones en turco, y el modelo base tampoco aporta cifras en los datos proporcionados. Cualquier comparacion numerica requeriria evaluacion propia.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~1,3 GB; Q3_K_S ~1,5 GB; IQ4_XS ~1,8 GB; Q4_K_M ~1,9 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,3 GB; f16 ~6,2 GB (mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) ejecuta comodamente Q4_K_M o Q5_K_M; una RTX 4090 o A100 permite f16 con contexto amplio y mayor throughput.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas usando cuantizaciones Q2-Q4; en CPU funciona con llama.cpp en Q4_K_M con velocidad aceptable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui y cualquier runtime compatible con GGUF. Para vLLM o TGI seria necesario usar el modelo base en safetensors, no estas cuantizaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jamba2-3B-Turkish (este) | 3,04B | no disponible | Apache 2.0 | GGUF, safetensors | Hibrido SSM/transformer, enfoque turco |
| Qwen2.5-3B-Instruct | 3,09B | 32K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Transformer denso, multilingue amplio, sin enfoque especifico en turco |
| Llama-3.2-3B-Instruct | 3,21B | 128K (segun model card publica) | Llama 3.2 Community License | safetensors, GGUF | Transformer denso, buen ingles, turco limitado |
| Phi-3.5-mini-instruct | 3,82B | 128K (segun model card publica) | MIT | safetensors, GGUF | Transformer denso, fuerte en razonamiento y codigo en ingles |

La comparativa es orientativa: los datos de contexto y licencia de los modelos alternativos provienen de sus model cards publicas, no de la informacion proporcionada en esta busqueda. El principal diferenciador de Jamba2-3B-Turkish es su especializacion en turco y su arquitectura hibrida, que reduce el coste de atencion en secuencias largas; sus alternativas genericas suelen superarle en razonamiento y codigo en ingles.

## Limitaciones y advertencias

- Modelo pequeno (3B): alta probabilidad de alucinacion en preguntas factuales, especialmente fuera de los dominios cubiertos por los datasets de SFT.
- Sesgos desconocidos: no se documenta analisis de sesgos; los datasets turcos empleados pueden introducir sesgos culturales, politicos o de genero no evaluados.
- Cobertura limitada de idiomas: solo turco e ingles; el rendimiento en otros idiomas sera deficiente.
- Sin datos de contexto publicados: se desconoce la ventana efectiva, lo que complica planificar cargas con documentos largos.
- Cuantizaciones estaticas sin imatrix: las variantes Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Licencia Apache 2.0 en el modelo base, lo que permite uso comercial; conviene verificar que los datasets de SFT no impongan restricciones adicionales, algo que la model card no detalla.
- No se documenta soporte de tool calling ni de agentes: no debe asumirse en produccion sin validacion previa.
- El repo GGUF ocupa 27 GB en total por incluir todas las variantes; descargar solo el archivo necesario.
- Fecha de creacion y actualizacion del repo posteriores a 2026: verificar vigencia del modelo base y de los datasets enlazados antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jamba2-3B-Turkish-GGUF
- Modelo base: https://huggingface.co/serda-dev/Jamba2-3B-Turkish
- Pagina de descargas del autor: https://hf.tst.eu/model#Jamba2-3B-Turkish-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset AlicanKiraz0/Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset merve/turkish_instructions: https://huggingface.co/datasets/merve/turkish_instructions
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Uunan/turkish-knowledge-sft: https://huggingface.co/datasets/Uunan/turkish-knowledge-sft
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
