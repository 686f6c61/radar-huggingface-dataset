# masoodd/qwen2.5-1.5b-roman-urdu-translit

## Resumen

El modelo `masoodd/qwen2.5-1.5b-roman-urdu-translit` es un adaptador LoRA/QLoRA sobre `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por Masood Ahmed, especializado en una tarea muy concreta: convertir texto en roman urdu (urdu escrito con alfabeto latino, por ejemplo "kya aap kal aa sakte hain?") a escritura urdu nativa. No es un modelo de proposito general, sino un fine-tuning dirigido que aprovecha la base instructiva de Qwen2.5 para resolver un problema de transliteracion con alta precision.

La relevancia del modelo reside en su relacion calidad/tamano: con solo 1.500 millones de parametros alcanza un 4,7 % de tasa de error a nivel de caracter sobre 300 frases reservadas del corpus Dakshina, superando a modelos generales mucho mayores, incluido gpt-oss 20B (9,8 %) y el propio Qwen2.5 7B Instruct sin ajustar (27,6 %). Ademas, puede ejecutarse en CPU, lo que lo hace accesible para despliegues ligeros.

Se distribuye como adaptador PEFT (formato safetensors, ~0,1 GB) bajo licencia Apache 2.0, y forma parte de una linea de trabajo mas amplia que incluye una version mayor basada en Qwen3-8B con resultados ligeramente superiores (3,6 % de error por caracter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | no disponible; el adaptador se entrena con QLoRA (cuantizacion del base durante entrenamiento) |
| Idiomas soportados | urdu (ur); entrada en roman urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | peft (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con QLoRA sobre el modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El adaptador se carga sobre el base mediante `PeftModel` de la libreria PEFT, de modo que la inferencia requiere descargar tanto el base como el adaptador.

El entrenamiento se realizo sobre el split de entrenamiento en urdu del corpus Dakshina, complementado con pseudo-frases generadas mediante alineamiento a nivel de palabra. Segun la model card, el ajuste completo tarda aproximadamente una hora en una sola GPU, lo que subraya la eficiencia del enfoque. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO adicionales; el paper referenciado (DOI 10.5281/zenodo.24719559) contiene los detalles completos. La innovacion principal no es arquitectonica, sino metodologica: demostrar que un fine-tuning LoRA barato sobre un modelo pequeno supera a modelos generales de hasta 20B en una tarea de transliteracion especializada.

## Capacidades

- Transliteracion de roman urdu a escritura urdu nativa con alta fidelidad (4,7 % de error por caracter, 12,8 % por palabra).
- Generacion de texto condicionada por plantilla de chat (hereda el formato de instrucciones de Qwen2.5-Instruct).
- Ejecucion en CPU, lo que permite inferencia sin GPU.
- Uso mediante pipeline `text-generation` con prompts de instruccion ("Convert this Roman Urdu text into Urdu script...").
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; el adaptador esta especializado en la tarea de transliteracion.
- Capacidad multilingue limitada al par roman urdu / urdu; no se garantiza un comportamiento correcto fuera de ese dominio.

## Casos de uso

- Normalizacion de texto en redes sociales: convertir publicaciones y comentarios escritos en roman urdu a escritura urdu nativa para indexacion, busqueda o archivo, aprovechando el bajo coste de inferencia en CPU.
- Preprocesamiento para NLP en urdu: generar corpus en escritura nativa a partir de datos en roman urdu antes de alimentar modelos de analisis de sentimiento, clasificacion o traduccion que esperan alfabeto urdu.
- Moderacion de contenido: transcribir mensajes en roman urdu a urdu estandar para aplicar filtros y lexicos de moderacion existentes en escritura nativa.
- Digitalizacion de conversaciones: procesar historiales de chat o mensajeria en roman urdu y producir versiones legibles en urdu para documentacion o archivo legal.
- Asistencia a hablantes: herramienta de escritura que ayuda a usuarios que escriben en roman urdu a obtener la forma ortografica correcta en urdu, con despliegue en el navegador o en un servicio ligero.
- Generacion de datos de entrenamiento: crear pares roman urdu / urdu a escala para aumentar datasets de modelos de traduccion o transliteracion, dado el bajo coste de ejecucion del adaptador.
- Evaluacion comparativa de transliteradores: servir como referencia ligera en benchmarks de roman urdu (el autor mantiene un leaderboard publico), util para investigadores que comparan enfoques.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 frases reservadas del corpus Dakshina:

| Sistema | Error por caracter | Error por palabra |
|---|---|---|
| Qwen3-8B + QLoRA (version grande) | 3,6 % | 10,2 % |
| Este modelo (Qwen2.5-1.5B + QLoRA) | 4,7 % | 12,8 % |
| m2m100 418M, Butt et al. (2025) | 7,3 % | 19,2 % |
| gpt-oss 20B | 9,8 % | 21,3 % |
| Qwen2.5 7B Instruct (sin fine-tuning) | 27,6 % | 51,9 % |

No se han publicado en la informacion disponible resultados en benchmarks generales (MMLU, HumanEval, GSM8K u otros), lo cual es coherente con la naturaleza especializada del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precision completa requiere aproximadamente 3-4 GB; en cuantizacion de 8 bits, en torno a 2 GB; en 4 bits, alrededor de 1-1,5 GB (estimaciones orientativas para el base; el adaptador anade solo ~0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque no las necesita.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU, como indica el autor.
- Opciones de despliegue: transformers + peft (metodo documentado), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM o TGI si se fusiona el adaptador y se sirve el modelo resultante.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; el autor indica que funciona en CPU y que el entrenamiento tarda aproximadamente una hora en una GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Error por caracter | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 1,5B + LoRA | Transliteracion roman urdu a urdu | 4,7 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| masoodd/qwen3-8b-roman-urdu-translit | 8B + LoRA | Transliteracion roman urdu a urdu | 3,6 % | no disponible en la informacion | Hugging Face |
| m2m100 418M (Butt et al., 2025) | 418M | Traduccion/transliteracion multilingue | 7,3 % | no disponible en la informacion | Hugging Face |
| gpt-oss 20B | 20B | Proposito general | 9,8 % | no disponible en la informacion | Hugging Face |

La comparativa se limita al dominio de transliteracion roman urdu, unica tarea evaluada. Frente a la version de 8B, este modelo sacrifica 1,1 puntos de precision por caracter a cambio de una reduccion de tamano de mas de cinco veces y la posibilidad de ejecucion en CPU.

## Limitaciones y advertencias

- Especializacion estrecha: fuera de la tarea de transliteracion roman urdu a urdu, el comportamiento no esta garantizado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: en entradas ambiguas, palabras poco frecuentes o romanizaciones no estandar, el modelo puede producir una transliteracion incorrecta; el 4,7 % de error por caracter implica que persisten fallos.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al entrenarse sobre Dakshina, puede reflejar la distribucion y variedad dialectal de ese corpus.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no se detalla mas alla de la heredada del base; el modelo solo esta validado para urdu y roman urdu.
- Dependencia del modelo base: requiere descargar Qwen2.5-1.5B-Instruct ademas del adaptador, y hereda las limitaciones y la licencia del base (Qwen2.5 se distribuye bajo licencia Apache 2.0, aunque conviene verificar los terminos vigentes).
- Uso comercial: la licencia Apache 2.0 del adaptador permite uso comercial, pero debe revisarse la licencia del modelo base y del corpus Dakshina si se redistribuyen datos derivados.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula; conviene evaluar el modelo en el dominio propio antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masoodd/qwen2.5-1.5b-roman-urdu-translit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version grande (Qwen3-8B): https://huggingface.co/masoodd/qwen3-8b-roman-urdu-translit
- Demo (Space): https://huggingface.co/spaces/masoodd/roman-urdu-translit
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24719559
- Codigo y leaderboard: https://github.com/masooddahmedd/roman-urdu-leaderboard
- Dataset de evaluacion: https://huggingface.co/datasets/masoodd/roman-urdu-bench
