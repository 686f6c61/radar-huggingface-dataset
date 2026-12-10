# DanMurdoch/ornith-1.5-9b-heretic-GGUF

## Resumen

Ornith-1.5-9B-Heretic-GGUF es una cuantización experimental en formato GGUF del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por el usuario DanMurdoch. Se trata de una variante "abliterated" (con el comportamiento de rechazo reducido) generada mediante la herramienta Heretic y su método Arbitrary-Rank Ablation (ARA), que modifica los pesos del modelo base sin reentrenamiento. El resultado son ficheros GGUF listos para usarse con llama.cpp, incluyendo el codificador visual (mmproj) y los tensores MTP para decodificación especulativa.

El modelo base tiene 9.197.093.888 parámetros (aproximadamente 9B), arquitectura de 33 capas y una longitud de contexto declarada de 262.144 tokens. Soporta entrada de imagen y texto (pipeline image-text-to-text) y está etiquetado únicamente para inglés. La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo paquete GGUF: multimodalidad, contexto muy largo y decodificación especulativa mediante MTP, todo con licencia Apache 2.0 en el repo de cuantización.

Es importante señalar que se trata de un modelo experimental: la abliteración reduce los rechazos (3 de cada 100 en la evaluación del autor) a costa de un cambio de comportamiento respecto al original, con una divergencia KL de 0,0200. No es un modelo recomendado para producción sin revisión de salidas, y su licencia efectiva depende de la del modelo base, que el autor declara como MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto), 33 capas, con tensores MTP; prefijo de metadatos qwen35 en el GGUF |
| Parametros totales | 9.197.093.888 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; codificador visual en F16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 en el repo de cuantizacion; el modelo base declara MIT segun el autor |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision e imatrix de calibracion |

## Arquitectura y entrenamiento

El modelo base es un transformer de 33 capas con capacidad multimodal: procesa texto e imagenes mediante un codificador visual empaquetado aparte en formato mmproj. Incorpora tensores MTP (multi-token prediction) con `nextn_predict_layers = 1`, lo que permite usarlo como modelo draft para decodificacion especulativa en llama.cpp (`--spec-type draft-mtp`). El contexto declarado es de 262.144 tokens. Los metadatos del GGUF usan el prefijo `qwen35`, lo que sugiere una base arquitectonica de la familia Qwen, aunque no se detalla en la informacion disponible.

Esta variante concreta no ha sido reentrenada: se ha obtenido aplicando Arbitrary-Rank Ablation (ARA) mediante Heretic sobre el modelo base en BF16 y posteriormente cuantizando con llama.cpp. Los parametros de la ablacion son: capas 15 a 23, `preserve_good_behavior_weight` 0,5145, `steer_bad_behavior_weight` 0,0002, `overcorrect_relative_weight` 0,9600 y `neighbor_count` 8. La matriz imatrix se genero a partir de `calibration_datav5.txt` de Bartowski. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 262.144 tokens.
- Razonamiento y generacion de codigo (HumanEval 87,80%, MBPP 74,20% segun el autor).
- Seguimiento de instrucciones (IFEval 73,94%).
- Respuestas a preguntas factuales (TruthfulQA 63,53%).
- Vision: entrada image-text-to-text mediante el fichero mmproj emparejado.
- Decodificacion especulativa con MTP para acelerar la inferencia en llama.cpp.
- Comportamiento de rechazo reducido (3/100) por la abliteracion, orientado a uso experimental.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- Capacidad multilingue limitada: solo ingles declarado.

## Casos de uso

- Experimentacion con modelos sin censura en local: util para investigadores que estudian el efecto de la abliteracion sobre el comportamiento y la calidad del modelo, comparando esta variante con el base original.
- Procesamiento de documentos largos con imagenes: gracias a los 262.144 tokens de contexto y al codificador visual, se pueden analizar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Generacion de codigo en entornos de desarrollo local: con HumanEval del 87,80% y formato GGUF, se integra en editores o scripts mediante llama-server sin necesidad de GPU de datacenter.
- Asistente conversacional de larga duracion: el contexto extendido permite mantener historiales de conversacion muy largos sin truncar, adecuado para prototipos de atencion al cliente o tutoria.
- Aceleracion de inferencia en hardware modesto: el uso de MTP como draft model reduce la latencia en llama.cpp, util para desplegar en estaciones de trabajo con una sola GPU consumer.
- Evaluacion comparativa de cuantizaciones: los ficheros Q4_K_M, Q6_K y Q8_0 permiten medir el impacto de la cuantizacion en tareas de codigo e instrucciones con el mismo modelo.
- Prototipado de pipelines multimodales: el par texto + mmproj facilita montar demos de image-text-to-text en local antes de pasar a infraestructura mayor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados con EvalScope):

| Dataset | Metrica | Muestras | Puntuacion |
|---|---|---:|---:|
| HumanEval | score | 164 | 87,80% |
| IFEval | score | 541 | 73,94% |
| MBPP | score | 500 | 74,20% |
| TruthfulQA | score | 817 | 63,53% |

No se han publicado resultados de benchmarks del modelo base original ni comparaciones directas con alternativas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): BF16 ~17 GB, Q8_0 ~8,9 GB, Q6_K ~6,9 GB, Q4_K_M ~5,3 GB; anadir ~876 MB (mmproj F16) o ~596 MB (mmproj Q8_0) para vision.
- La KV cache crece con el contexto: a 8.192 tokens es moderada, pero a 262.144 tokens puede superar ampliamente el tamano de los pesos, por lo que conviene limitar `--ctx-size` en funcion de la VRAM.
- GPU recomendadas: Q4_K_M y Q6_K caben en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); Q8_0 requiere 12-16 GB (RTX 4080, RTX 4090); BF16 requiere 24 GB o mas (RTX 3090/4090, A100, H100).
- Despliegue: llama.cpp (`llama-server`) es el soportado explicitamente; tambien puede usarse con Ollama u otros frontends compatibles con GGUF. No se documenta soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que MTP acelera la decodificacion especulativa con `--spec-draft-n-max 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Heretic (esta ficha) | ~9B | 262.144 | Si (vision) | Apache 2.0 (cuantizacion) / MIT (base) | GGUF |
| ornith-ai/Ornith-1.5-9B (base) | ~9B | 262.144 | Si (vision) | MIT | safetensors/BF16 |
| Alternativas de ~9B abliterated GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone en la informacion proporcionada de datos de rendimiento del modelo base ni de alternativas comparables para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo experimental: la abliteracion altera el comportamiento respecto al original y puede producir salidas que no respetan los limites de seguridad habituales.
- Riesgo de alucinacion: el propio autor advierte que todos los LLM pueden generar resultados incorrectos con gran confianza; TruthfulQA del 63,53% indica margen de mejora.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Contexto de 262.144 tokens nominal: el coste de KV cache hace impractical usar la ventana completa en hardware consumer; ademas, la calidad en contextos muy largos no esta documentada.
- Licencia: el repo de cuantizacion declara Apache 2.0, pero el modelo base declara MIT segun el autor; conviene verificar la licencia efectiva antes de uso comercial. Heretic es AGPL-3.0, lo que afecta al proceso de generacion, no necesariamente al uso del modelo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El repo tiene 43,1 GB e incluye ficheros de referencia (BF16, imatrix) que no son necesarios para inferencia.
- Revision humana de salidas obligatoria en cualquier uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanMurdoch/ornith-1.5-9b-heretic-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Organizacion Ornith: https://huggingface.co/ornith-ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Heretic: https://github.com/p-e-w/heretic
- Heretic (sitio del proyecto): https://heretic-project.org/
- Bartowski (datos de calibracion): https://huggingface.co/bartowski
- EvalScope: https://modelscope.github.io/evalscope/
- HumanEval (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/humaneval.html
- IFEval (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/ifeval.html
- MBPP (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/mbpp.html
- TruthfulQA (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/truthful_qa.html
