# bytetilde/lfm3-1.7b-tune-gguf

## Resumen

lfm3-1.7b-tune-gguf es la versión cuantizada en formato GGUF del modelo bytetilde/lfm3-1.7b-tune, un fine-tune SFT fusionado que parte de saidutta69/LFM3-1.7B-heretic, a su vez derivado de LFM3-1.7B de Liquid AI. Este repositorio no contiene los pesos en precisión completa, sino tres ficheros GGUF (Q4_K_M, Q5_K_M y Q8_0) pensados para ejecutarse con llama.cpp y sus derivados (Ollama, LM Studio, etc.) en hardware de consumo.

El modelo cuenta con 1.728.801.600 parámetros totales y está orientado a generación de texto conversacional. Su interés práctico radica en que un fine-tune de una arquitectura LFM3 de 1,7B cabe en menos de 2 GB de disco en su cuantización Q4_K_M, lo que permite desplegarlo en portátiles y equipos sin GPU dedicada. La model card reporta mejoras sustanciales del fine-tune frente a su base inmediato en MMLU (37,50% a 60,94%) e IFEval (21,88% a 46,88%), aunque con una metodología de evaluación muy limitada (muestras de 32 o 64 ítems).

Es relevante como ejemplo de cadena de derivación comunitaria sobre un modelo de Liquid AI, pero conviene tratarlo con cautela: no es una release oficial, la licencia no es permisiva y las comprobaciones de seguridad, tool-use, multilingüismo y contexto largo no se han establecido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (Liquid AI); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como spec oficial; el ejemplo de uso de la model card emplea `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (1,10 GB), Q5_K_M (1,26 GB), Q8_0 (1,85 GB) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (con umbral de ingresos para uso comercial) |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es LFM3 de Liquid AI, un transformer de 1,7B parámetros. El repositorio documenta únicamente la cadena de derivación: LFM3-1.7B de Liquid AI, pasado por saidutta69/LFM3-1.7B-heretic, fine-tuneado con SFT y fusionado por bytetilde para dar bytetilde/lfm3-1.7b-tune, del que estas GGUFs son conversiones. Los detalles de composición del dataset de SFT, número de tokens, uso de RLHF o DPO y cualquier innovación arquitectónica (atención lineal, decodificación especulativa, etc.) no están disponibles en la información proporcionada; la model card remite al repositorio del modelo base para esos datos.

En cuanto a la cuantización, la model card publica comprobaciones de divergencia KL y ratio de perplejidad frente a FP16: Q4_K_M presenta KL media de 0,144947 y ratio PPL de 1,020153; Q5_K_M, KL de 0,036544 y ratio de 0,995285; Q8_0, KL de 0,002527 y ratio de 1,013558. Estos valores indican que Q5_K_M es la opción con menor degradación medida, mientras que Q4_K_M acumula una divergencia notablemente mayor. No se ejecutaron evaluaciones completas de benchmarks sobre los ficheros GGUF.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat embebida en el GGUF y soporte de `--jinja --conversation` en llama.cpp.
- Razonamiento matemático básico: la evaluación reportada incluye GSM8K con 81,25% de acierto (26/32) tanto en el base inmediato como en el fine-tune.
- Generación de código Python: MBPP con 50,00% (16/32) en el fine-tune frente a 31,25% (10/32) en el base inmediato.
- Seguimiento de instrucciones: IFEval con 46,88% (15/32) en el fine-tune frente a 21,88% (7/32) en el base.
- Conocimiento general: MMLU con 60,94% (39/64) en el fine-tune frente a 37,50% (24/64) en el base.
- Soporte de tool calling / function calling: no establecido por las comprobaciones del autor.
- Soporte de agentes y razonamiento multi-paso: no establecido.
- Capacidades multilingües: no establecidas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en portátil: con el fichero Q4_K_M (1,10 GB) el modelo se ejecuta en CPU con llama.cpp u Ollama, permitiendo un chatbot de escritorio sin GPU dedicada ni conexión a servicios externos.
- Generación de fragmentos de código Python en entornos de desarrollo: el fine-tune mejora MBPP de 31,25% a 50,00%, por lo que resulta utilizable para autocompletar funciones sencillas y snippets, siempre con revisión humana.
- Prototipado rápido de aplicaciones de chat: al ser un GGUF con plantilla embebida, se integra en unas pocas líneas con llama-cpp-python o servidores compatibles con la API de OpenAI (`endpoints_compatible`), acelerando la validación de ideas.
- Tareas de seguimiento de instrucciones de complejidad media: el salto en IFEval (21,88% a 46,88%) lo hace apto para transformaciones de texto guiadas por prompt, como reformateo, resumen o extracción simple, en un contexto de 2K tokens.
- Educación y experimentación: sirve como banco de pruebas para estudiar el efecto de la cuantización (comparando Q4_K_M, Q5_K_M y Q8_0) sobre la calidad de salida en un modelo pequeño.
- Filtrado y clasificación de texto por lotes en CPU: su reducido tamaño permite procesar grandes volúmenes de documentos en servidores sin GPU, con throughput moderado y coste energético bajo.
- Base para fine-tunes adicionales comunitarios: al estar derivado de un modelo abierto con licencia LFM, puede servir de punto de partida para ajustes específicos de dominio, respetando las condiciones de la licencia.

## Benchmarks y rendimiento

Resultados reportados por el autor antes de la cuantización, sobre muestras pequeñas (32 o 64 ítems):

| Benchmark | Base inmediato | Fine-tune fuente |
|---|---:|---:|
| GSM8K (matemáticas) | 26/32, 81,25% | 26/32, 81,25% |
| MBPP (código Python) | 10/32, 31,25% | 16/32, 50,00% |
| IFEval (seguimiento de instrucciones) | 7/32, 21,88% | 15/32, 46,88% |
| MMLU (conocimiento) | 24/64, 37,50% | 39/64, 60,94% |
| Total combinado | 67/160, 41,88% | 96/160, 60,00% |

El autor señala además una reducción del 13,55% en tokens totales de entrada más generados con un rendimiento algo mejor. No se han publicado resultados de benchmarks sobre los ficheros GGUF en la información disponible, y el propio autor advierte que la evaluación «no es la completa».

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB para Q4_K_M, 2-3 GB para Q5_K_M y 3-4 GB para Q8_0, incluyendo overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en A100/H100 funcionaría pero está muy infrautilizado.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con 4 GB o más; también en CPU pura y en equipos con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (build reciente con soporte LFM3), Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| lfm3-1.7b-tune-gguf | 1,73B | no disponible (ejemplo con 2048) | LFM Open License v1.0 | GGUF | Fine-tune comunitario; MMLU 60,94% en muestra de 64 |
| LFM3-1.7B (Liquid AI) | 1,7B | no disponible | LFM Open License v1.0 | safetensors | Modelo original oficial; sin datos de benchmark en esta ficha |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa permisiva de tamaño comparable; datos de benchmark no verificados aquí |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Menor, con contexto mucho mayor; licencia con restricciones |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de Qwen2.5 y Llama-3.2 se incluyen solo como referencia de categoría y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede producir respuestas incorrectas, código roto y afirmaciones sin fundamento.
- El comportamiento de seguridad no fue evaluado; no se recomienda su uso en aplicaciones sensibles sin filtros adicionales.
- La fiabilidad de tool-use no está establecida, pese a la etiqueta `endpoints_compatible`.
- La calidad multilingüe no está establecida y los idiomas soportados no se documentan.
- La calidad en contexto largo no está establecida; el ejemplo de uso se limita a 2048 tokens.
- La cuantización altera las salidas; Q4_K_M muestra una divergencia KL (0,144947) muy superior a Q5_K_M (0,036544), por lo que se recomienda esta última si el espacio lo permite.
- Los benchmarks se basaron en muestras de 32 o 64 ítems, lo que produce intervalos de confianza amplios y no equivale a una evaluación estándar completa.
- La licencia LFM Open License v1.0 no es Apache-2.0 ni MIT; incluye disposiciones de umbral de ingresos para uso comercial que deben revisarse antes de desplegar en producción, y exige conservar el fichero NOTICE.
- No es una release oficial de Liquid AI; es un fine-tune y conversión independiente de la comunidad, con 460 descargas y ningún «like» en el momento de la consulta.
- El repositorio requiere una build reciente de llama.cpp con soporte LFM3; versiones antiguas pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bytetilde/lfm3-1.7b-tune-gguf
- Modelo base (safetensors, detalles de entrenamiento y evaluación): https://huggingface.co/bytetilde/lfm3-1.7b-tune
- Checkpoint upstream (heretic): https://huggingface.co/saidutta69/LFM3-1.7B-heretic
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: fichero LICENSE dentro del repositorio
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
