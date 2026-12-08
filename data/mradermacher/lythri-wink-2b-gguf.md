# mradermacher/Lythri-Wink-2B-GGUF

## Resumen

Lythri-Wink-2B-GGUF es la versión cuantizada en formato GGUF del modelo Lythri-Wink-2B, desarrollado originalmente por Lythri y empaquetado para inferencia local por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 2.520 millones de parámetros (2,5B) orientado a conversación, apoyo emocional, acompañamiento y escritura creativa, con un enfoque explícito hacia el despliegue on-device. La licencia Apache 2.0 facilita su integración tanto en proyectos personales como comerciales.

El modelo base está etiquetado con casos de uso como emotional-support, companion, conversational y creative-writing, lo que lo posiciona en la categoría de asistentes conversacionales ligeros más que en la de modelos de razonamiento o código. Su tamaño reducido permite ejecutarlo en hardware de consumo, y la disponibilidad de múltiples cuantizaciones GGUF (desde Q2_K hasta f16) ofrece un abanico amplio de compromisos entre calidad y requisitos de memoria.

La relevancia actual de esta ficha radica en que el repositorio GGUF acumula más de 2.000 descargas y ofrece una vía directa para probar el modelo en herramientas como llama.cpp u Ollama sin necesidad de GPUs de datacenter. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, segun el formato de pesos) |
| Parametros totales | 2.522.816.415 (2,5B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |
| Tamano del repo | 32,6 GB (incluye todas las cuantizaciones) |
| Modelo base | Lythri/Lythri-Wink-2B |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-11-16 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Lythri-Wink-2B. Por el numero de parametros (2,5B) y el formato de pesos compatible con transformers, se trata de un modelo de lenguaje de tipo transformer, pero no se especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documenta si es un modelo denso o una variante MoE; dado el tamano, lo mas probable es que sea denso, pero esto no se confirma en la informacion disponible.

Respecto al entrenamiento, la model card no aporta datos sobre el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni tecnicas de alineacion. Las etiquetas del repositorio (emotional-support, companion, conversational, creative-writing) sugieren un ajuste fino orientado a dialogos empaticos y generacion creativa, pero no se detalla el proceso. El repositorio GGUF es una conversion estatica del modelo base realizada por mradermacher, sin modificaciones adicionales mas alla de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Apoyo emocional y acompanamiento: el modelo esta etiquetado para emotional-support y companion, lo que sugiere respuestas empaticas y de contencion.
- Escritura creativa: etiqueta creative-writing, adecuado para relatos, ficcion y composicion libre.
- Conversacion general: etiqueta conversational, con capacidad de mantener contexto dentro de la ventana disponible (no documentada).
- Despliegue on-device: el formato GGUF y el tamano de 2,5B permiten ejecucion local en CPU y GPU de consumo.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse mediante APIs compatibles con el ecosistema transformers/GGUF.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun la model card; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente de acompanamiento personal: el modelo puede mantener conversaciones de apoyo emocional en ingles con un tono empatico, ejecutandose localmente en un portatil o mini-PC gracias a sus cuantizaciones de 2,4-2,8 GB, lo que preserva la privacidad de las conversaciones.
- Prototipado de chatbots conversacionales: util para validar flujos de dialogo multi-turno en fase de diseno, ya que su tamano permite iterar rapido en hardware modesto sin costes de API.
- Generacion de ficcion y escritura creativa asistida: adecuado para redactar relatos cortos, dialogos de personajes o borradores creativos en ingles, con la ventaja de poder integrarse en editores locales mediante llama.cpp.
- Aplicaciones de bienestar digital offline: integrable en apps de escritorio o moviles con backend local (por ejemplo, via Ollama) para ofrecer compania conversacional sin enviar datos a la nube.
- Educacion en tecnicas de conversacion: puede usarse como simulador de interlocutor en practicas de escucha activa o role-play, siempre que se valide la calidad de las respuestas.
- Demos y experimentos de investigacion sobre modelos pequenos: sirve como baseline de 2,5B para comparar tecnicas de cuantizacion o estrategias de prompting en tareas conversacionales.
- Integracion en pipelines de generacion de texto creativo por lotes: con Q4_K_M (2,6 GB) puede procesar lotes de prompts en CPU/GPU de consumo para generar borradores de contenido en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB (Q2_K), 2,6 GB (Q4_K_M), 2,8 GB (Q6_K), 3,1 GB (Q8_0) y 5,2 GB (f16), sin contar el overhead del runtime ni el espacio para el contexto KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores permiten ejecutar f16 con holgura. Tambien puede correr en CPU.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4 GB o mas de VRAM; en iGPU y CPU funciona con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros runtimes compatibles con GGUF; el modelo base puede servirse con transformers y, potencialmente, con vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de 2,5B con Q4_K_M se espera una generacion fluida en GPU de consumo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Wink-2B-GGUF | 2,5B | no disponible | Apache 2.0 | GGUF | Enfoque en apoyo emocional y conversacion |
| Modelos conversacionales de ~2-3B (familia Qwen, Llama, Gemma) | 1,5-3B | variable, normalmente 4K-32K | variables (Apache 2.0, licencias propias) | safetensors, GGUF | Alternativas generalistas con benchmarks publicos; no se dispone de datos comparativos directos con Lythri-Wink-2B |
| Modelos de acompanamiento especializados de tamano similar | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre Lythri-Wink-2B y otras alternativas, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Idiomas: el modelo base declara solo ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo conversacional de apoyo emocional, existe riesgo de respuestas sesgadas o inadecuadas en contextos sensibles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad factua.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar casos de uso con conversaciones muy largas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado para aplicaciones medicas, psicologicas ni de emergencia; no debe sustituir a profesionales.
- Produccion: al ser una cuantizacion estatica, las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para uso real.
- Falta de documentacion: no hay informacion sobre datos de entrenamiento, alineacion ni evaluaciones, lo que dificulta auditar su comportamiento.
- Fecha de creacion futura (2026) en los metadatos: conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lythri-Wink-2B-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Wink-2B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Lythri-Wink-2B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Lythri-Wink-2B-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- DOI asociado: https://doi.org/10.5281/zenodo.23179311
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
