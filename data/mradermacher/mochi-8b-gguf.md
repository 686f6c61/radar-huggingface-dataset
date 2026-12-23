# mradermacher/mochi-8b-GGUF

## Resumen

mochi-8b-GGUF es la version cuantizada en formato GGUF del modelo mochi-8b, desarrollado por skyuu72 y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 8.030 millones de parametros orientado a roleplay conversacional y personajes, con etiquetas que lo vinculan a casos de uso de personajes tipo "puppygirl", roleplay y conversacion en estilo chat. La ficha corresponde unicamente al repositorio de cuantizaciones, no al modelo base.

El modelo se presenta como un fine-tune de la familia Llama 3.1 con plantilla de prompt ChatML y referencias a Hermes 3 en las etiquetas, lo que sugiere una base instructiva conversacional. Su relevancia practica esta en que permite ejecutar un modelo de 8B en hardware de consumo mediante cuantizaciones GGUF de entre 3,3 GB y 16,2 GB, con opciones de despliegue en llama.cpp, Ollama y otros runners compatibles con GGUF.

La informacion disponible es escasa: no se publican datos de arquitectura detallados, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks. La licencia es wtfpup-1.0, una licencia personalizada que requiere revision antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.1, segun etiquetas; detalles no disponibles) |
| Parametros totales | 8.030.261.312 (aproximadamente 8,03B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | wtfpup-1.0 (licencia personalizada, enlace en la model card) |
| Formato de pesos | GGUF (safetensors disponible en el modelo base skyuu72/mochi-8b) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Las etiquetas de la model card indican que pertenece a la familia Llama 3.1 y que utiliza la plantilla de conversacion ChatML, con referencias a Hermes 3, lo que sugiere un proceso de fine-tuning sobre una base instructiva orientada a dialogo. El numero de parametros (8.030.261.312) es consistente con un modelo denso de 8B de la familia Llama 3.1.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio GGUF incluye cuantizaciones estaticas generadas con quantize_version 2 y output_tensor_quantised 1, y existe un repositorio separado de cuantizaciones ponderadas/imatrix en mradermacher/mochi-8b-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y personajes.
- Soporte de conversaciones multi-turno mediante plantilla ChatML.
- Orientado a casos de uso de personajes (etiquetas: character, puppygirl, puppygirl-roleplay, roleplay, femboy, transfem, uwu).
- Compatibilidad con frontends de roleplay como SillyTavern (segun etiquetas).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta etiquetado especificamente para uso en SillyTavern con plantilla ChatML, por lo que puede integrarse directamente como backend de personajes en este frontend, gestionando dialogos multi-turno con consistencia de personaje.
- Personajes de compania o entretenimiento: por su orientacion a personajes "puppygirl" y conversacion afectiva, es adecuado para bots de chat de entretenimiento y simulacion de personalidad en entornos controlados.
- Prototipado rapido de chatbots conversacionales en ingles: al ser un modelo de 8B en GGUF, permite desplegar un chatbot conversacional en una GPU de consumo o incluso en CPU con cuantizaciones Q4, ideal para pruebas de concepto.
- Evaluacion de tecnicas de prompting para roleplay: util para investigadores que estudian consistencia de personaje, deriva de personalidad y efecto de system prompts en modelos pequenos.
- Despliegue local con Ollama o llama.cpp: las cuantizaciones Q4_K_M (5,0 GB) y Q4_K_S (4,8 GB) permiten ejecutar el modelo en equipos con 8 GB de VRAM o en CPU, facilitando entornos de desarrollo sin GPU dedicada.
- Generacion de dialogos sinteticos en ingles para datasets de roleplay: puede emplearse para generar conversaciones de entrenamiento o evaluacion en el dominio de personajes, siempre que la licencia lo permita.
- Comparacion de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite estudiar el impacto de la cuantizacion en la calidad del dialogo y en la coherencia de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 3,3 GB; Q3_K_M aproximadamente 4,1 GB; Q4_K_S aproximadamente 4,8 GB; Q4_K_M aproximadamente 5,0 GB; Q5_K_M aproximadamente 5,8 GB; Q6_K aproximadamente 6,7 GB; Q8_0 aproximadamente 8,6 GB; f16 aproximadamente 16,2 GB. A estas cifras hay que sumar el espacio de contexto KV cache, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para las cuantizaciones mayores o para mayor contexto. Para Q4_K_M, una GPU con 8 GB de VRAM es suficiente en la practica.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para cuantizaciones Q4 y Q5; las cuantizaciones Q8_0 y f16 requieren 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en safetensors puede ejecutarse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mochi-8b-GGUF | 8,03B | no disponible | wtfpup-1.0 | GGUF | Fine-tune de Llama 3.1 orientado a roleplay en ingles |
| Llama 3.1 8B Instruct | 8,03B | 128K (segun documentacion publica de Meta) | Llama 3.1 Community License | safetensors, GGUF | Modelo generalista instructivo; contexto y benchmarks publicados |
| Hermes 3 8B (Llama 3.1) | 8,03B | 128K (segun documentacion publica de Nous Research) | Llama 3.1 Community License | safetensors, GGUF | Fine-tune instructivo generalista con soporte de tool calling |
| Dolphin 2.9 Llama 3 8B | 8,03B | 8K (segun documentacion publica de Cognitive Computations) | Llama 3 Community License | safetensors, GGUF | Fine-tune sin censura orientado a conversacion general |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; deben verificarse en sus repositorios oficiales. Para mochi-8b no se dispone de datos de contexto ni de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un fine-tune orientado a roleplay y personajes, puede presentar sesgos derivados de su dataset de entrenamiento, no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de 8B orientado a conversacion creativa, es previsible que priorice la coherencia narrativa sobre la exactitud factual.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: la licencia wtfpup-1.0 es una licencia personalizada; es imprescindible revisar su texto completo antes de cualquier uso comercial o redistribucion. No se garantiza compatibilidad con uso comercial.
- Caveats para produccion: no hay benchmarks publicados, no hay documentacion de arquitectura ni de datos de entrenamiento, y el modelo esta orientado a roleplay, por lo que no es adecuado para tareas de razonamiento, codigo o matematicas sin evaluacion previa.
- El repositorio corresponde a cuantizaciones de terceros (mradermacher), no al autor original del modelo; la calidad de las cuantizaciones puede variar respecto al modelo base.
- La model card no documenta el proceso de cuantizacion mas alla de los metadatos de version; para cuantizaciones ponderadas/imatrix existe un repositorio separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/mochi-8b-GGUF
- Modelo base: https://huggingface.co/skyuu72/mochi-8b
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/mochi-8b-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#mochi-8b-GGUF
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
