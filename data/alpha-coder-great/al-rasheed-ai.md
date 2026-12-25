# alpha-coder-great/al-rasheed-ai

## Resumen

Al-Rasheed-AI es un modelo de generacion de texto en formato GGUF desarrollado por el usuario de Hugging Face alpha-coder-great, orientado a conversaciones y aprendizaje sobre islam, con enfasis en el Coran y en recursos religiosos. Se distribuye como un unico archivo cuantizado `al-rasheed-ai-Q4_K_M.gguf` en un repositorio de 2,0 GB, y esta pensado para ejecutarse de forma local con llama.cpp, Ollama o LM Studio, sin depender de una API alojada.

Segun los metadatos del repositorio, el modelo deriva de `meta-llama/Llama-3.2-3B-Instruct` y conserva la arquitectura Llama de 3,2B parametros con 28 capas, dimension de embedding 3072, 24 cabezas de atencion y 8 cabezas clave/valor. El contexto declarado en los metadatos GGUF es de 131 072 tokens, aunque el autor recomienda configurar inicialmente 8192 tokens por motivos de memoria y estabilidad.

Su relevancia practica radica en la combinacion de un fine-tuning tematico con un formato de despliegue local muy accesible: el archivo cuantizado en Q4_K_M cabe en GPU de consumo y permite experiencias offline-first, algo coherente con la aplicacion complementaria del proyecto, Al-Rasheed AI — The Complete Islamic Companion. El autor advierte explicitamente de que las respuestas no son autoridad religiosa y de que los metadatos GGUF no certifican el procedimiento exacto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), segun metadatos GGUF: 28 capas, embedding 3072, 24 cabezas de atencion, 8 cabezas KV, feed-forward 8192, vocabulario 128256 |
| Parametros totales | 3,2B (modelo base meta-llama/Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens en metadatos GGUF; 8192 tokens recomendados como ajuste inicial |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en el repositorio) |
| Idiomas soportados | no disponible en los metadatos; la model card declara `en` |
| Licencia | llama3.2 (identificador del repositorio); la model card interna indica `license: other` |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Llama de tipo transformer decoder-only, heredada de `meta-llama/Llama-3.2-3B-Instruct`. Los metadatos del archivo GGUF confirman 28 capas de transformer, dimension de embedding de 3072, 24 cabezas de atencion con 8 cabezas clave/valor (agrupacion GQA), dimension feed-forward de 8192 y un vocabulario de 128 256 tokens. El contexto maximo registrado en el archivo es de 131 072 tokens, aunque el autor recomienda arrancar con 8192 por consumo de memoria y comportamiento de inferencia.

No hay informacion publicada sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni la aplicacion de tecnicas como SFT, RLHF o DPO. El propio autor advierte en la model card de que los metadatos GGUF identifican la familia arquitectonica Llama pero no establecen de forma independiente el modelo base exacto, el dataset de entrenamiento ni el procedimiento de fine-tuning. Por tanto, la naturaleza del ajuste especifico para contenido islamico (si fue instruction tuning supervisado, adaptacion con LoRA o fusion de adaptadores) no se puede confirmar con la informacion disponible. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato instruccion, heredada del base Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a preguntas de caracter general propio de un modelo de 3,2B.
- Enfoque tematico en conceptos islamicos, aprendizaje religioso, temas coranicos y referencias asociadas, segun la model card.
- Conversaciones multi-turno dentro de la ventana de contexto configurada (8192 tokens recomendados, hasta 131 072 teoricos).
- Ejecucion local y offline mediante llama.cpp, Ollama o LM Studio, sin API remota.
- Integracion con la aplicacion complementaria Al-Rasheed AI (conversaciones islamicas, recursos coranicos y funciones de recitacion descritas como objetivos del proyecto).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues especificas: no disponibles; la model card solo declara ingles (`en`).

## Casos de uso

- Asistente conversacional de aprendizaje islamico en local: el modelo puede gestionar preguntas en varios turnos sobre conceptos basicos del islam gracias a una ventana de 8192 tokens configurados, sin enviar datos a servicios en la nube.
- Aplicacion movil o de escritorio offline-first: la cuantizacion Q4_K_M y el tamano de 3,2B permiten incrustar el modelo en dispositivos con 4-8 GB de RAM/VRAM, encajando con el enfoque offline del proyecto Al-Rasheed AI.
- Herramienta educativa en aulas o madrasas sin conectividad fiable: el archivo GGUF se ejecuta con llama.cpp en equipos modestos, lo que permite explorar temas coranicos y conceptos religiosos en entornos sin internet.
- Prototipado rapido de aplicaciones religiosas con Ollama: la simplicidad de `ollama run` con un GGUF Q4_K_M facilita iterar sobre prompts y flujos conversacionales antes de integrar recursos adicionales.
- Generacion de borradores de resumenes o explicaciones divulgativas: el modelo puede redactar explicaciones en lenguaje accesible de terminos y conceptos islamicos, utiles como punto de partida para revision humana.
- Integracion en un pipeline de estudio personal con LM Studio: investigadores o estudiantes pueden cargar el modelo y mantener conversaciones largas con contexto ampliado (hasta 131 072 tokens si el hardware lo permite) para analizar pasajes extensos.
- Base para fine-tunings derivados en el ambito religioso: al estar disponible el GGUF y los metadatos Llama, otros desarrolladores pueden usar el modelo como referencia para evaluar la calidad de la adaptacion tematica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,0-2,5 GB para cargar el archivo Q4_K_M (el repositorio ocupa 2,0 GB); con contexto de 8192 tokens el consumo total suele situarse en torno a 3-4 GB.
- GPU recomendadas para uso comodo: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores; en datacenter, A10, L4, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si; cualquier GPU con 4 GB o mas de VRAM puede ejecutarlo en Q4_K_M con contexto moderado (por ejemplo GTX 1650 4 GB, RTX 3050 8 GB, RTX 4060 8 GB). Tambien es viable en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli -m al-rasheed-ai-Q4_K_M.gguf`), Ollama, LM Studio; al ser un GGUF no aplica vLLM ni TGI en su forma estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia general de un 3,2B Q4_K_M, se esperan decenas de tokens por segundo en GPU de consumo y unos pocos tokens por segundo en CPU, pero no hay mediciones publicadas para este modelo concreto.
- Contexto extendido: usar 131 072 tokens incrementa drasticamente el consumo de memoria KV cache y no es practico en GPU de consumo; el autor recomienda 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Al-Rasheed-AI | 3,2B | 131 072 en metadatos (8192 recomendado) | Islam / Coran, GGUF | llama3.2 (repo) / `other` en model card | Hugging Face + app |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131 072 | Instruccion general | Llama 3.2 Community License | Hugging Face |
| Gemma 3 4B Instruct | ~4B | 128 000 | Instruccion general multimodal | Gemma Terms of Use | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32 768 (hasta 128K en variantes) | Instruccion general, multilingue | Apache 2.0 | Hugging Face |

El modelo se posiciona como una especializacion tematica de Llama-3.2-3B-Instruct; la diferencia frente a los modelos generales de su tamano es el enfoque en contenido islamico y la distribucion en un unico GGUF Q4_K_M, pero carece de benchmarks publicados que permitan comparar su calidad frente al base o a alternativas generalistas.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte de que las respuestas no son autoridad religiosa; en un dominio sensible como el islamico, errores en citas coranicas, hadices o interpretaciones pueden tener consecuencias relevantes.
- Trazabilidad limitada: los metadatos GGUF no certifican el dataset ni el procedimiento de fine-tuning; no es posible verificar la procedencia de los datos de adaptacion.
- Sesgos: al derivar de un modelo entrenado principalmente en ingles y sin documentacion de datos especificos, puede arrastrar sesgos del base y presentar conocimientos islamicos inconsistentes o incompletos.
- Idiomas: la model card declara `en`; no hay evidencia de soporte de arabe u otros idiomas del ambito islamico, lo que limita casos de uso con textos originales.
- Cuantizacion Q4_K_M: reduce la huella de memoria pero introduce degradacion de calidad frente a pesos en FP16/BF16; no se publican variantes de mayor precision.
- Licencia: el repositorio declara `llama3.2` mientras la model card interna indica `license: other`; la discrepancia obliga a revisar los terminos de la Llama 3.2 Community License antes de uso comercial y, en particular, a respetar las clausulas sobre modelos derivados.
- Contexto extendido: aunque los metadatos indican 131 072 tokens, el autor recomienda 8192; usar el maximo declarado sin verificar el comportamiento puede degradar la coherencia y agotar la memoria.
- No hay benchmarks, evaluaciones de calidad ni informes de red teaming publicados, lo que impide estimar fiabilidad en produccion.
- El proyecto se describe como en desarrollo continuo; el mantenimiento del autor no esta garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Aplicacion Al-Rasheed AI: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
