# 1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF

## Resumen

Repositorio GGUF de OLMo-2-0425-1B-Instruct, un modelo de lenguaje de 1.484.916.736 parametros desarrollado originalmente por AllenAI y publicado en abril de 2025. Esta ficha concreta (1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF) no contiene una cuantizacion nueva: re-aloja sin modificaciones los bytes del GGUF oficial de AllenAI en la revision `62f8c199538474c3e33ed5d7e0580abd66686a27`, con la unica aportacion de mediciones de rendimiento en hardware AMD Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S).

El uso previsto es la inferencia local en equipos de consumo con poca VRAM o con memoria unificada, mediante llama.cpp o el motor "1bit engine". El archivo incluido es `OLMo-2-0425-1B-Instruct-Q4_K_M.gguf`, una cuantizacion de 4 bits tipo K-quant. Es relevante porque permite ejecutar un modelo conversacional de ~1,5 B parametros con licencia Apache 2.0 en portatiles y mini-PC sin GPU dedicada, aunque el propio autor advierte que la calidad de esta cuantizacion queda por debajo de su umbral interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2 de AllenAI); no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 1.484.916.736 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (archivo incluido en este repo); el repositorio oficial de AllenAI ofrece otros formatos GGUF, aunque la ficha no detalla la lista |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Modelo base: `allenai/OLMo-2-0425-1B-Instruct`, de la segunda generacion de la familia OLMo de AllenAI. Es un transformer decoder-only denso de 1.484.916.736 parametros en version instruct (ajustado para seguir instrucciones y mantener conversaciones). La model card de esta ficha no documenta la composicion del dataset de preentrenamiento, el numero de tokens vistos, ni si se emplearon tecnicas como RLHF, DPO o SFT; esos datos corresponden a la ficha oficial de AllenAI, no disponible aqui.

La cuantizacion Q4_K_M fue realizada por AllenAI, no por el autor de este repositorio. Segun el autor de la ficha, la cuantizacion se aparta del F16 de referencia oficial en un 87,1 % de coincidencia en top-1 con una divergencia KL media de 0,0628, medido sobre 8 ventanas de 512 tokens de wikitext-2 en CPU con `llama-perplexity --kl-divergence` el 16 de diciembre de 2026. El umbral interno del autor para dar por valida una cuantizacion es del 95 %, por lo que recomiendan Q8_0 o superior si la calidad es prioritaria. No hay innovaciones tecnicas adicionales atribuibles a esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno: el repositorio se etiqueta como `conversational` y el modelo base es la variante Instruct.
- Seguimiento de instrucciones en formato chat, con plantilla de conversacion propia de OLMo 2.
- Compatible con `endpoints_compatible`, es decir, utilizable en endpoints de inferencia tipo API.
- No se documentan en la informacion proporcionada capacidades de tool calling, function calling, agentes, vision, audio, razonamiento matematico avanzado ni modo de pensamiento.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta cumplimentado).

## Casos de uso

- Asistente local en portatil sin GPU dedicada: con un archivo Q4_K_M de menos de 1 GB, el modelo cabe en RAM y se ejecuta en CPU a velocidad de lectura, adecuado para tareas de resumen y respuesta corta offline.
- Prototipado rapido de pipelines conversacionales: el modelo pesa ~1,5 B parametros, lo que permite iterar sobre prompts y evaluar plantillas en milisegundos por turno en una mini-PC.
- Clasificacion y etiquetado de texto en lote: su tamano reducido permite procesar miles de documentos por hora en una pecera de consumo; apropiado para categorizacion de correos o soporte.
- Rellenos de texto y autocompletado en herramientas de escritorio: con menos de 1 GB de pesos, se puede empotrar en aplicaciones locales con llama.cpp sin requisitos de red.
- Evaluacion comparativa de cuantizaciones: el repositorio conserva el SHA de referencia del F16 oficial y las metricas de fidelidad, por lo que sirve como banco de pruebas para validar KLD de Q4_K_M frente a Q8_0.
- Ejecucion en placa AMD Strix Halo con motor especifico: el autor incluye el comando `1bit serve -m OLMo-2-0425-1B-Instruct-Q4_K_M.gguf --device hrx` y resultados de llama-bench para esa plataforma.
- Educacion e investigacion: la licencia Apache 2.0 permite reutilizar el modelo en docencia y proyectos academicos sin restricciones de atribucion mas alla de las de la propia licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. Las unicas mediciones son de rendimiento de inferencia en AMD Ryzen AI Max+ 395 (Radeon 8060S) con el motor de 1bit:

| Metrica | Valor | Fecha |
|---|---|---|
| pp512 (procesado de prompt) | 10.741 ± 419 tok/s | 2026-11-27 |
| tg128 (generacion) | 210 ± 0,3 tok/s | 2026-11-27 |
| Coincidencia top-1 frente a F16 oficial | 87,1 % | 2026-12-16 |
| Divergencia KL media | 0,0628 | 2026-12-16 |

Las mediciones se obtuvieron con `llama-bench -p 512 -n 128 -r 3` sobre una maquina compartida con una sola ventana, con el build `5776842df` y `--device HRX0 -ngl 99`. Una ejecucion anterior de septiembre de 2026 con backend Vulkan registro pp512 de 7.652 tok/s y tg128 de 215 tok/s.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M del repo ocupa menos de 1 GB (el repositorio completo mide 0,9 GB); con KV cache y overhead del runner conviene reservar 1,5-2 GB.
- GPU recomendadas: cualquiera con 2 GB o mas de VRAM dedicada; funciona igualmente en CPU y, segun el autor, en la NPU/GPU de Ryzen AI Max+ 395.
- Cabe en cualquier GPU de consumo actual (GTX 1650, RTX 3050, RTX 4060, Radeon 760M-Radeon 8060S), asi como en Raspberry Pi con 4 GB de RAM.
- Opciones de despliegue: llama.cpp (usado por el autor), motor 1bit engine con backend HRX, y por el formato GGUF cualquier runner compatible (entre ellos Ollama, llama-cpp-python o endpoints modulares). Los repositorios oficiales de AllenAI suelen ofrecer conversion si se quiere usar otros formatos, aunque no se detalla aqui.
- Latencia y throughput: medidos por el autor con `llama-bench` en Ryzen AI MAX+ 395: ~10,7 k tok/s de prompt y ~210 tok/s de generacion en Q4_K_M, con el motor y build citados. No hay mediciones publicadas para GPU NVIDIA o AMD en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no lista benchmarks de calidad del modelo, por lo que la comparativa se limita a datos estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct (allenai) | 1,48 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo oficial; incluye su propio repo GGUF con todas las cuantizaciones |
| Este repo (1bit-MONSTER) | 1,48 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Re-hosting con mediciones de rendimiento y KLD |
| SmolLM2-1.7B-Instruct (HuggingFace) | ~1,7 B | no disponible | Apache 2.0 | GGUF, safetensors | Referencia en la ficha del autor; no comparada en benchmarks aqui |
| Qwen2.5-1.5B-Instruct (Alibaba) | ~1,5 B | no disponible | Apache 2.0 | GGUF, safetensors | Alternativa conocida de tamano similar; sin datos comparativos en la informacion |

No hay datos de MMLU, HumanEval ni GSM8K para ninguno de ellos en la informacion disponible, por lo que no es posible una comparativa de rendimiento.

## Limitaciones y advertencias

- Calidad de cuantizacion: el propio autor avisa de que Q4_K_M no alcanza su barra de calidad (87,1 % top-1 y KLD 0,0628 frente a un umbral del 95 %); para uso sensible recomienda Q8_0 o mayor.
- Carencia de datos de evaluacion: no hay resultados de MMLU, HumanEval, GSM8K ni otros; no se puede garantizar rendimiento en tareas de razonamiento o codigo.
- Idioma: la ficha no documenta los idiomas soportados; el modelo de AllenAI esta entrenado principalmente en ingles.
- Contexto: no se especifica la longitud de contexto en la informacion proporcionada.
- Sesgos y alucinacion: al ser un modelo de 1,5 B entrenado con datos web, es esperable un riesgo alto de alucinacion y sesgos; no se documentan mitigaciones.
- Licencia: Apache 2.0 permite uso comercial sin restricciones, pero debe mantenerse la atribucion a AllenAI y a la cuantizacion original; el autor de la ficha indica que la licencia se hereda.
- Repositorio no oficial: es un espejo de terceros (1bit-MONSTER), no un repositorio de AllenAI; el autor afirma que no modifico los bytes, pero la responsabilidad de verificar el SHA de referencia recae en el usuario.
- Fecha de creacion del repo: 26 de septiembre de 2026, actualizado el 28 de diciembre de 2026; descargas: 388 y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF
- Repo GGUF oficial de AllenAI: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Lab notes semanal: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Codigo del motor: https://github.com/1bit-MONSTER/engine
- Familias 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
