# mradermacher/Raj-0.6B-v2-GGUF

## Resumen

Raj-0.6B-v2-GGUF es la version cuantizada en formato GGUF del modelo Raj-0.6B-v2, desarrollado originalmente por aungzaythant y cuantizado por mradermacher. Se trata de un modelo de aproximadamente 596 millones de parametros orientado a tareas de reconocimiento automatico del habla (ASR) y procesamiento de lenguaje con soporte especifico para birmano (my) e ingles (en), incluyendo manejo de code-switching entre ambos idiomas. La etiqueta `qwen3-asr` en los metadatos sugiere que la arquitectura deriva de la familia Qwen3 adaptada para ASR, aunque no se detalla en la informacion disponible.

El modelo es relevante porque cubre un nicho poco atendido: el procesamiento de voz y texto en birmano, un idioma con recursos limitados en el ecosistema de IA abierta. La disponibilidad de cuantizaciones GGUF desde Q2_K hasta f16, junto con ficheros mmproj para componentes multimodales, facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3-asr` sugiere derivacion de Qwen3 para ASR) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Birmano (my), ingles (en); code-switching entre ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos incluyen la etiqueta `qwen3-asr`, lo que apunta a una arquitectura derivada de Qwen3 adaptada para tareas de reconocimiento automatico del habla, pero no se confirma el tipo exacto de transformer ni si incorpora componentes de audio dedicados. La presencia de ficheros `mmproj` (multi-modal supplement) en las cuantizaciones indica que el modelo base incluye algun componente multimodal, presumiblemente un encoder de audio para ASR.

Tampoco se detallan los datos de entrenamiento: no se especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El modelo base es `aungzaythant/Raj-0.6B-v2`, y esta ficha corresponde a la version cuantizada estaticamente por mradermacher. No se indica si existen cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en birmano e ingles, segun la etiqueta `qwen3-asr` y los ficheros mmproj.
- Procesamiento de texto conversacional en birmano e ingles.
- Manejo de code-switching entre birmano e ingles dentro de la misma interaccion.
- Capacidades multimodales parciales (componente mmproj incluido en las cuantizaciones).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte de vision ni audio mas alla del componente ASR implicito.

## Casos de uso

- Transcripcion de audio en birmano: el modelo puede convertir grabaciones de voz en texto birmano, aprovechando su orientacion ASR y los ficheros mmproj para el componente de audio. Adecuado para digitalizar contenido hablado en birmano donde otros modelos no cubren el idioma.
- Atencion al cliente en birmano e ingles: permite gestionar conversaciones en ambos idiomas con code-switching, util en mercados bilingues de Myanmar donde los usuarios alternan idiomas en una misma consulta.
- Subtitulado y transcripcion de contenido multimedia: con un modelo de 0,6B y cuantizaciones de 0,4-0,7 GB, es viable ejecutarlo en hardware modesto para procesar lotes de audio en birmano.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q2_K a Q5_K permiten ejecutar el modelo en CPU o GPU consumer con poca VRAM, facilitando aplicaciones locales de ASR y texto en birmano.
- Procesamiento de documentos y formularios bilingues: el modelo puede manejar texto que mezcla birmano e ingles, util en tramites administrativos o comercio en Myanmar.
- Prototipado rapido de aplicaciones de voz en birmano: al ser un modelo pequeno con licencia Apache 2.0, sirve para validar pipelines de ASR antes de escalar a modelos mayores o fine-tuning especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K) y 1,3 GB (f16) para el modelo principal; anadir 0,3-0,5 GB si se usa el componente mmproj.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en Apple Silicon via MLX.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Raj-0.6B-v2-GGUF | ~0,6B | No disponible | my, en | Apache 2.0 | GGUF, safetensors |
| Qwen3-0.6B | ~0,6B | No disponible | Multiples | Apache 2.0 | safetensors, GGUF |
| Whisper small | ~244M | No aplica (ASR) | Multiples | MIT | safetensors, GGUF |

La comparativa con modelos de la misma categoria es limitada porque no se dispone de datos de rendimiento del modelo. Raj-0.6B-v2 se diferencia por su especializacion en birmano y code-switching my-en, un nicho que Whisper y Qwen3 no cubren de forma especifica. La licencia Apache 2.0 es permisiva en todos los casos.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con entradas largas.
- El soporte multilingue se restringe a birmano e ingles; no se garantiza cobertura de otros idiomas.
- Aunque la licencia Apache 2.0 permite uso comercial, no se documentan restricciones adicionales del autor original; conviene revisar la model card del modelo base.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia documentacion; para produccion se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El modelo es de 0,6B, por lo que su capacidad de razonamiento complejo y generacion de codigo sera limitada en comparacion con modelos mayores.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Raj-0.6B-v2-GGUF
- Modelo base: https://huggingface.co/aungzaythant/Raj-0.6B-v2
- Pagina de descarga y vision general: https://hf.tst.eu/model#Raj-0.6B-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
