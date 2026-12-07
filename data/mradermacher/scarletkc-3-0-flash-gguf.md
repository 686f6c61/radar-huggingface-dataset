# mradermacher/ScarletKc-3.0-Flash-GGUF

## Resumen

ScarletKc-3.0-Flash-GGUF es la version cuantizada en formato GGUF del modelo ScarletKc-3.0-Flash, un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por ScarletKc y publicado bajo licencia Apache 2.0. La cuantizacion la realiza mradermacher, un conocido distribuidor de versiones GGUF para su uso con llama.cpp y herramientas compatibles. El modelo esta etiquetado como basado en la arquitectura Qwen4 (qwen4_moe) y esta orientado a conversacion, roleplay y acompanamiento emocional, con un ajuste adicional mediante DPO.

El modelo cuenta con 56.376.690.560 parametros totales (aproximadamente 56,4 mil millones) y una ventana de contexto no especificada en la informacion disponible. Su enfoque principal es la conversacion multi-turno con carga emocional y el roleplay, lo que lo diferencia de modelos generalistas orientados a tareas de codigo o razonamiento matematico. Soporta los idiomas ingles, chino y japones.

Esta ficha se centra en la version GGUF, que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 2 a 8 bits, ademas de incluir ficheros mmproj para el componente multimodal. Es relevante para desarrolladores que quieran desplegar localmente un modelo conversacional grande sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiquetado qwen4_moe) |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base ScarletKc-3.0-Flash emplea una arquitectura de tipo Mixture of Experts (MoE) etiquetada como qwen4_moe, con un total de 56,4 mil millones de parametros. La informacion disponible no detalla el numero de expertos, los parametros activos por token ni la composicion exacta del dataset de entrenamiento. La model card indica que el modelo ha pasado por una fase de DPO (Direct Preference Optimization), lo que sugiere un ajuste por preferencias humanas orientado a mejorar la calidad conversacional y el alineamiento con respuestas preferidas.

El modelo es multimodal, como demuestra la presencia de ficheros mmproj en la version GGUF, lo que indica capacidad de procesar entradas visuales ademas de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la mezcla de datos ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF la realiza mradermacher mediante conversion estatica desde el formato Hugging Face (convert_type: hf), sin versiones ponderadas por imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional multi-turno con enfasis en roleplay y acompanamiento emocional.
- Procesamiento multimodal: soporte de entrada de imagenes mediante los ficheros mmproj incluidos.
- Capacidades multilingues en ingles, chino y japones.
- Ajuste mediante DPO para alinear respuestas con preferencias humanas.
- Orientacion a conversaciones con carga emocional y personajes persistentes.
- No se ha confirmado soporte de tool calling ni function calling en la informacion disponible.
- No se ha confirmado soporte de modo de razonamiento explicito (thinking mode) en la informacion disponible.
- No se ha confirmado soporte de agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Acompanamiento emocional y chatbots de bienestar: el modelo esta especificamente ajustado para conversaciones con carga emocional, por lo que puede gestionar dialogos de apoyo con tono empatico y consistente a lo largo de multiples turnos.
- Roleplay y creacion de personajes: gracias a su entrenamiento orientado a roleplay, permite mantener la personalidad de un personaje de forma coherente en sesiones largas, util para videojuegos narrativos o plataformas de ficcion interactiva.
- Prototipado local de asistentes conversacionales: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, lo que facilita el desarrollo y las pruebas sin coste de API.
- Atencion al cliente con tono humano: para sectores donde la empatia es clave (salud, educacion, servicios sociales), el ajuste DPO y conversacional puede ofrecer respuestas mas naturales que modelos generalistas.
- Aplicaciones multimodales de descripcion: con los ficheros mmproj, el modelo puede procesar imagenes acompanadas de texto, util para asistentes que describen o comentan contenido visual en conversaciones.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse localmente en formato GGUF, permite procesar conversaciones sensibles sin enviar datos a servicios externos.
- Investigacion en alineamiento y preferencias: el uso de DPO y su enfoque conversacional lo hacen util para estudiar el comportamiento de modelos MoE ajustados por preferencias en dominios afectivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36,7 GB en f16; en torno a 20-22 GB en Q4_K_M; cerca de 12-14 GB en Q3_K_M; y aproximadamente 10-11 GB en Q2_K (estimaciones a partir del tamano del repo y de la relacion tipica de compresion GGUF).
- GPU recomendadas: A100 40/80 GB o H100 para f16 y cuantizaciones altas; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM usando cuantizaciones Q3_K_M, Q4_K_S o Q4_K_M. En GPUs de 12 GB solo cabria en Q2_K con riesgo de perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. La libreria indicada es transformers, pero el formato GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-GGUF | 56,4 mil millones (MoE) | no disponible | Apache 2.0 | GGUF | Enfoque conversacional, roleplay y multimodal; en/zh/ja |
| Modelos Qwen MoE de gran tamano | variable | variable | variable | safetensors/GGUF | Misma familia arquitectonica declarada (qwen4_moe); datos concretos no disponibles |
| Modelos conversacionales de ~50-70B | 50-70 mil millones | variable | variable | safetensors/GGUF | Alternativas generalistas; no se dispone de comparacion directa de rendimiento |

No se dispone de datos de benchmarks ni de comparaciones directas verificadas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el enfoque conversacional y de roleplay puede aumentar la propension a generar contenido ficticio si no se acota.
- Idiomas limitados a ingles, chino y japones; no se garantiza un rendimiento adecuado en castellano.
- El ajuste orientado a acompanamiento emocional y roleplay puede producir respuestas excesivamente complacientes o poco criticas; no debe usarse como sustituto de profesionales sanitarios.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base y citar la autoría.
- La cuantizacion GGUF introduce perdida de calidad respecto al modelo original, especialmente en Q2_K y Q3_K_S.
- No se dispone de informacion sobre la longitud de contexto, lo que dificulta planificar despliegues con conversaciones largas.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento.
- No se ha confirmado soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#ScarletKc-3.0-Flash-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
