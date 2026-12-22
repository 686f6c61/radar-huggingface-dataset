# mradermacher/Ribbon-8B-GGUF

## Resumen
Ribbon-8B-GGUF es la version cuantizada en formato GGUF del modelo Ribbon-8B, un modelo de lenguaje de 8.030.261.312 parametros (~8B) desarrollado por el usuario skyuu72 y cuantizado por mradermacher. Esta disenado especificamente para roleplay conversacional de personaje, con enfasis en tematicas de romance oscuro, yandere y horror psicologico, y esta orientado a su uso en frontends como SillyTavern mediante plantillas de chat en formato ChatML.

El modelo parte de una base Llama 3.1 (segun las etiquetas del repositorio, que mencionan llama, llama-3.1 y hermes-3), lo que le aporta una ventana de contexto amplia y un formato de chat bien definido. Su proposito no es el razonamiento generalista ni la generacion de codigo, sino la interpretacion de personajes con consistencia narrativa y matices emocionales, un nicho con demanda creciente en comunidades de rol asistido por IA.

La relevancia de esta publicacion reside en que mradermacher ofrece un conjunto completo de cuantizaciones GGUF (desde Q2_K hasta f16, pasando por IQ4_XS y Q8_0) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. La licencia es wtfpup-1.0, una licencia personalizada alojada en GitHub, lo que exige revision cuidadosa antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Llama 3.1 (según etiquetas del repositorio) |
| Parametros totales | 8.030.261.312 (~8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | wtfpup-1.0 (licencia personalizada) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors en skyuu72/Ribbon-8B |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Llama 3.1, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, segun las etiquetas del repositorio que lo vinculan a llama-3.1 y hermes-3. El modelo base skyuu72/Ribbon-8B es un ajuste fino (fine-tune) sobre esa familia, orientado a roleplay conversacional y personajes con rasgos de yandere, romance oscuro y horror psicologico, probablemente mediante tecnicas de ajuste supervisado y posiblemente DPO o RLHF, aunque no se dispone de detalles sobre el dataset, numero de tokens de entrenamiento ni el pipeline exacto.

La cuantizacion realizada por mradermacher es estatica (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf), lo que significa que los pesos se han convertido desde el formato Hugging Face original a GGUF y posteriormente cuantizado con los metodos estandar de llama.cpp. Existe tambien una variante con cuantizaciones ponderadas/imatrix en mradermacher/Ribbon-8B-i1-GGUF, que suele ofrecer mejor calidad por bit en tamanos bajos.

## Capacidades
- Generacion de texto conversacional en ingles con foco en roleplay de personaje.
- Interpretacion consistente de personajes con rasgos de yandere, romance oscuro y horror psicologico.
- Formato de chat ChatML, compatible con frontends como SillyTavern.
- Conversaciones multi-turno con memoria de contexto (longitud exacta no disponible).
- Estilo narrativo y emocional orientado a ficcion interactiva.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de pensamiento.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso
- Roleplay conversacional en SillyTavern: el modelo esta disenado para este escenario concreto, con formato ChatML y personajes de tematica yandere/romance oscuro; su ajuste especifico permite mantener la voz del personaje a lo largo de conversaciones largas.
- Ficcion interactiva y novelas visuales: puede generar dialogos y ramificaciones narrativas con tono emocional consistente, adecuado para prototipos de juegos narrativos o demos de ficcion interactiva.
- Creacion de personajes para juegos de rol de mesa asistidos por IA: sirve como motor de interpretacion de PNJ con personalidad definida en sesiones de rol online.
- Generacion de guiones y dialogos dramaticos: util para escritores que necesitan explorar escenas de tension psicologica o romance oscuro con un interlocutor artificial.
- Investigacion sobre alineacion y seguridad en roleplay: el modelo permite estudiar como los ajustes de personaje afectan a la generacion de contenido sensible, util en estudios de sesgos y seguridad conversacional.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF (desde Q2_K de 3,3 GB hasta Q8_0 de 8,6 GB), puede ejecutarse en portatiles con GPU modesta o incluso en CPU mediante llama.cpp u Ollama, lo que facilita prototipado sin coste de API.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en la coherencia narrativa del personaje, util para equipos que calibran despliegues locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de roleplay.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos): entre 3,3 GB (Q2_K) y 8,6 GB (Q8_0); f16 requiere ~16,2 GB.
- VRAM recomendada con overhead de contexto: sumar 1-2 GB adicionales segun longitud de contexto y backend.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4_K_M o superiores con contexto amplio; A100/H100 solo si se necesita servir a multiples usuarios.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4, y en GPUs de 12-16 GB con Q5/Q6/Q8.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del backend, GPU y cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ribbon-8B-GGUF (este) | ~8B | No disponible | Roleplay yandere / romance oscuro | wtfpup-1.0 | GGUF en HF |
| Llama 3.1 8B Instruct | ~8B | 128K (segun documentacion oficial de Meta) | Asistente generalista | Llama 3.1 Community License | GGUF, safetensors |
| Mistral 7B Instruct | ~7B | 32K (segun documentacion oficial) | Asistente generalista | Apache 2.0 | GGUF, safetensors |
| Modelos de roleplay de 7-8B en HF (por ejemplo, variantes fine-tune de Llama 3.1) | ~7-8B | Variable | Roleplay generalista | Variable | GGUF, safetensors |

Nota: los datos de Llama 3.1 y Mistral provienen de conocimiento general de sus respectivas documentaciones; no se dispone de benchmarks comparativos publicados para Ribbon-8B en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo esta ajustado para tematicas de yandere, romance oscuro y horror psicologico, lo que puede producir contenido emocionalmente intenso, posesivo o perturbador; no es adecuado para audiencias sensibles ni para entornos infantiles.
- Riesgo de alucinacion: como todo modelo de 8B, puede inventar hechos, recordar mal turnos anteriores o romper la coherencia del personaje en conversaciones muy largas.
- Limitaciones de contexto e idioma: solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: la licencia wtfpup-1.0 es personalizada y esta alojada en GitHub; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Caveats para produccion: no se han publicado benchmarks ni evaluaciones de seguridad; el modelo no esta orientado a tareas de codigo, matematicas, tool calling ni agentes, por lo que no debe emplearse como asistente generalista en produccion.
- Contenido sensible: el ajuste tematico puede generar respuestas que violen politicas de moderacion de plataformas comerciales; conviene aplicar filtros y revisar el caso de uso.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Ribbon-8B-GGUF
- Modelo base: https://huggingface.co/skyuu72/Ribbon-8B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Ribbon-8B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ribbon-8B-GGUF
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
