# bartowski/zgcagi_ZGCM-1.5-27B-GGUF

## Resumen

ZGCM-1.5-27B es un modelo de lenguaje y vision (image-text-to-text) de 27 mil millones de parametros desarrollado por zgcagi, obtenido mediante post-entrenamiento a partir de Qwen3.8-27B. Esta disenado especificamente para tareas agenticas: razonamiento paso a paso, llamada a herramientas en multiples pasos, generacion de codigo y comprension conjunta de imagenes y texto. La version aqui descrita es la cuantizacion GGUF publicada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

El modelo se distribuye bajo licencia Apache 2.0 y soporta los idiomas ingles y chino. Su enfoque en el trabajo agentico de larga duracion y en el modo de razonamiento explicito (etiquetas think) lo situan en la categoria de modelos conversacionales orientados a agentes, con soporte de contexto largo y capacidades multimodales cuando se acompana del fichero mmproj correspondiente.

La relevancia de esta publicacion radica en la disponibilidad de un amplio abanico de cuantizaciones (desde bf16 hasta IQ4_NL) generadas con llama.cpp b13019 e imatrix, lo que facilita el despliegue local en GPUs de consumo manteniendo un equilibrio razonable entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (post-entrenado desde Qwen3.8-27B); multimodal image-text-to-text |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiquetado como long-context, sin cifra concreta) |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se ha sometido a un post-entrenamiento orientado a tareas agenticas, segun indica la model card. No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento (zgcagi/ZGCM-1.5-Data) ni el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona explicitamente "post-training" como etiqueta, lo que confirma una fase de ajuste posterior al preentrenamiento.

Entre las innovaciones destacables figura el soporte de razonamiento explicito mediante etiquetas think, un formato de prompt estructurado con niveles de esfuerzo de razonamiento (por ejemplo, "xhigh"), y un protocolo de llamada a herramientas basado en XML con bloques tool_call y function. Las cuantizaciones se han generado con llama.cpp b13019 aplicando imatrix, lo que mejora la calidad de las cuantizaciones de baja precision. No se indica el uso de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento paso a paso con modo de esfuerzo de razonamiento configurable (etiquetas think).
- Comprension de imagenes junto con texto (requiere el fichero mmproj para la parte visual).
- Llamada a funciones y herramientas (tool calling) en multiples pasos, con formato XML estructurado.
- Flujos agenticos de larga duracion y razonamiento multi-paso.
- Generacion de codigo.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de contexto largo (segun etiqueta long-context, sin cifra publicada).

## Casos de uso

- Agentes autonomos de multiples pasos: el modelo puede encadenar llamadas a herramientas siguiendo el formato XML documentado, lo que lo hace adecuado para orquestar tareas con dependencias entre pasos.
- Asistentes de codigo en local: con cuantizaciones Q4_K_M (17,14 GB) o Q5_K_M (20,61 GB) se puede desplegar en una GPU de consumo para autocompletado y refactorizacion.
- Analisis de documentos con imagenes: al soportar image-text-to-text, permite extraer informacion de capturas, diagramas o formularios combinados con texto.
- Automatizacion de atencion al cliente en ingles o chino: el modo conversacional multi-turno y el razonamiento explicito permiten mantener dialogos coherentes con contexto largo.
- Pipelines de CI/CD con tool calling: integrado mediante llama.cpp o servidores compatibles con endpoints, puede invocar funciones de build, test o despliegue siguiendo el protocolo documentado.
- Investigacion sobre razonamiento agentico: el control del esfuerzo de razonamiento (xhigh) permite estudiar el trade-off entre calidad y coste computacional en tareas de planificacion.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_NL y Q4_K_S (17,14 GB) permiten ejecucion en GPUs de 24 GB o incluso en configuraciones con offload a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 ~54 GB; Q8_0 ~29 GB; Q6_K ~24 GB; Q5_K_M ~21 GB; Q4_K_M ~17 GB; IQ4_NL y Q4_K_S ~17 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090 (24 GB) para Q6_K o Q5_K_M; RTX 3090/4080 (16-24 GB) para Q4_K_M con margen para contexto.
- Cabe en GPU de consumo: si, en modelos con 24 GB para cuantizaciones Q4-Q6; en 16 GB conviene Q4_K_S o IQ4_NL con contexto moderado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints (la model card incluye la etiqueta endpoints_compatible). No se menciona soporte explicito de vLLM o TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZGCM-1.5-27B (esta ficha) | ~27B | no disponible (long-context) | apache-2.0 | GGUF / safetensors | Multimodal, agentico, tool calling |
| Qwen3.8-27B (modelo base) | ~27B | no disponible | no disponible | safetensors | Base del post-entrenamiento |
| Alternativas de 27B tipo Llama o Qwen | ~27B | variable | variable | GGUF / safetensors | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y podria ser deficiente.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de razonamiento largo sin verificacion externa.
- No se publican cifras de contexto ni de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- El soporte multimodal requiere descargar y configurar el fichero mmproj; sin el, el modelo funciona solo con texto.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.8-27B, cuyos terminos no se detallan en la informacion disponible.
- El formato de tool calling es especifico (XML con etiquetas function y parameter); integrarlo requiere adaptar el parser del cliente.
- El repositorio ocupa 438,1 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- No se indica soporte de decodificacion especulativa, lo que puede limitar el throughput en comparacion con modelos que si la implementan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/zgcagi_ZGCM-1.5-27B-GGUF
- Modelo base: https://huggingface.co/zgcagi/ZGCM-1.5-27B
- Dataset de post-entrenamiento: https://huggingface.co/datasets/zgcagi/ZGCM-1.5-Data
- llama.cpp (release b13019): https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
