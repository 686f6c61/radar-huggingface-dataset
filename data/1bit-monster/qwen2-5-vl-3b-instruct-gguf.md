# 1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF

## Resumen

Repositorio de cuantizacion GGUF de Qwen2.5-VL-3B-Instruct, un modelo multimodal (texto e imagen) desarrollado por Alibaba Cloud (equipo Qwen) y convertido a formato GGUF por el usuario 1bit-MONSTER. El modelo original combina un modelo de lenguaje de 3.085.938.688 parametros con una torre de vision, lo que permite tareas de comprension de imagenes, documentos y video junto con generacion de texto. La cuantizacion a Q8_0 reduce el peso del modelo de lenguaje a 3,29 GB, lo que facilita su despliegue en hardware de consumo mediante llama.cpp y ecosistemas compatibles.

La relevancia de este repositorio es practica: ofrece una version lista para inferencia local de un modelo de vision-lenguaje de 3B, con la torre de vision separada en un archivo `mmproj` en F16. El autor documenta el proceso de conversion (fork propio de llama.cpp, commit `345dbad3c`) y una evaluacion de calidad de cuantizacion basada en divergencia KL frente a la referencia BF16. La licencia es la Qwen Research License, restringida a uso no comercial sin acuerdo adicional con Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + torre de vision); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3.085.938.688 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), BF16 (referencia), F16 (torre de vision, archivo mmproj) |
| Idiomas soportados | No disponibles |
| Licencia | Qwen Research License (`qwen-research`), uso no comercial |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-VL-3B-Instruct, un modelo multimodal de la familia Qwen2.5-VL que empareja un modelo de lenguaje con una torre de vision. En este repositorio, la conversion a GGUF se realizo con `convert_hf_to_gguf.py` desde un fork de llama.cpp en el commit `345dbad3c`: el modelo de lenguaje se convirtio a BF16 y la torre de vision a F16 mediante la opcion `--mmproj`. Posteriormente, el BF16 se cuantizo a Q8_0 con `llama-quantize`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original, ya que la model card del repositorio solo documenta el proceso de conversion y cuantizacion. Como innovacion destacable del proceso de cuantizacion, el autor reporta una medicion de calidad con `llama-perplexity --kl-divergence` sobre wikitext-2-raw (16 ventanas de 512 tokens), obteniendo para Q8_0 una divergencia KL media de 0,0053 y un 97,21 ± 0,26 % de coincidencia en top-1 respecto a la referencia BF16 (PPL 14,3992 ± 0,6547). La torre de vision no queda cubierta por esta medicion.

## Capacidades

- Generacion de texto y comprension de imagenes (modelo multimodal vision-lenguaje).
- Razonamiento y respuesta conversacional en modo instruct.
- Procesamiento de documentos e imagenes, segun la naturaleza del modelo base Qwen2.5-VL.
- Soporte de conversaciones multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, matematicas o thinking mode: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso

- Inferencia local de vision-lenguaje en equipos de consumo: el archivo Q8_0 (3,29 GB) mas el mmproj F16 (1,34 GB) permiten ejecutar el modelo en GPUs con 8 GB de VRAM o en CPU mediante llama.cpp, ideal para prototipos y evaluacion.
- Analisis de documentos e imagenes en entornos de investigacion: el modelo puede describir y responder preguntas sobre capturas, diagramas o documentos escaneados, con la restriccion de uso no comercial de la licencia.
- Asistentes conversacionales multimodales: gracias a su naturaleza instruct y conversacional, puede integrarse en chatbots que reciben imagenes del usuario y mantienen contexto multi-turno.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BF16 y Q8_0 con hashes SHA256 y metricas de divergencia KL, lo que lo hace util como banco de pruebas para estudiar el impacto de la cuantizacion en modelos multimodales.
- Pipelines de accesibilidad: generacion de descripciones textuales de imagenes para aplicaciones de lectura asistida, ejecutables en hardware modesto.
- Educacion e investigacion academica: al estar bajo Qwen Research License, encaja en proyectos de investigacion y evaluacion sin animo comercial.
- Integracion en herramientas compatibles con GGUF (llama.cpp, servidores compatibles con la API de OpenAI) para pruebas de concepto de agentes multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la evaluacion de calidad de cuantizacion:

| Metrica | BF16 (referencia) | Q8_0 |
|---|---|---|
| Perplejidad (wikitext-2-raw, 16x512 tokens) | 14,3992 ± 0,6547 | No reportada |
| Divergencia KL media vs BF16 | 0,0000 | 0,0053 |
| Coincidencia top-1 vs BF16 | 100,00 % | 97,21 ± 0,26 % |

La medicion se realizo en CPU (`-ngl 0`, 4 hilos) con `llama-perplexity --kl-divergence`, `-c 512 --chunks 16 -b 512 -ub 512`. La torre de vision no esta cubierta por esta medicion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB para el modelo de lenguaje en Q8_0 mas 1,34 GB para la torre de vision en F16 (en torno a 4,6 GB en total, sin contar overhead de contexto y KV cache). La version BF16 del modelo de lenguaje ocupa 6,18 GB.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o mas (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4090) para la version Q8_0; para BF16 se recomienda 12 GB o mas.
- Cabe en GPU de consumo: si, en configuracion Q8_0 + mmproj F16 con 8 GB de VRAM; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte `--mmproj` para la torre de vision), servidores compatibles con la API de OpenAI basados en llama.cpp, y ecosistemas que consuman GGUF. vLLM, TGI u Ollama no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct-GGUF (este repo) | 3,09B | No disponible | Si (vision) | Qwen Research (no comercial) | GGUF (Q8_0/BF16 + mmproj F16) |
| Qwen/Qwen2.5-VL-3B-Instruct (upstream) | 3,09B | No disponible | Si (vision) | Qwen Research (no comercial) | safetensors |
| Otros modelos de 3B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada en la informacion disponible es frente al modelo base upstream, del que este repositorio es una conversion cuantizada. No se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License permite solo uso no comercial (investigacion o evaluacion); el uso comercial requiere licencia de Alibaba Cloud.
- Archivos modificados: no son publicados por Alibaba Cloud; el autor declara explicitamente la conversion y cuantizacion realizadas.
- La medicion de calidad de cuantizacion solo cubre texto; el impacto de la cuantizacion en la torre de vision no esta evaluado.
- Riesgo de alucinacion inherente a modelos de lenguaje de 3B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idiomas: no disponibles en la informacion proporcionada.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Para produccion, conviene verificar el rendimiento real de la torre de vision en F16 y el comportamiento del modelo en tareas especificas antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
