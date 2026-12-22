# heyanzhuo/qwen-audiobook-director-lora

## Resumen

`heyanzhuo/qwen-audiobook-director-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario heyanzhuo, que predice la direccion vocal a nivel de frase para audiolibros en el formato `<mood> | <cue>`, disenado para el sistema de sintesis de voz Fish Audio Drama 3 (fishaudio/drama-3).

El adaptador resuelve un problema concreto de la produccion de audiolibros: asignar de forma automatica una emocion (de un conjunto cerrado de 12 clases) y una indicacion de interpretacion de 3 a 8 palabras a cada frase de una novela, de modo que un TTS pueda modular la entrega vocal sin intervencion manual. Se entrena sobre el dataset heyanzhuo/dorian-gray-emotion-director, derivado de El retrato de Dorian Gray, con 5792 frases de entrenamiento y 494 de validacion aisladas por capitulo.

Es relevante porque demuestra un caso de uso muy especifico de adaptacion ligera (LoRA r=16, alpha=32) sobre un modelo de 2B, con una tasa de formato valido del 100 % y una precision de 0,5466 en la clasificacion de 12 emociones, lo que lo hace adecuado como componente de un pipeline de direccion vocal mas que como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B (transformer) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango r=16, alpha=32 y dropout=0.05 aplicado sobre las proyecciones `down_proj`, `gate_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `k_proj`, `o_proj`, `out_proj`, `q_proj`, `up_proj` y `v_proj` del modelo base Qwen/Qwen3.5-2B. La presencia de proyecciones `in_proj_*` sugiere que el modelo base incorpora componentes de atencion lineal o hibridos, aunque la model card no detalla la arquitectura interna del base.

El entrenamiento se realizo con PyTorch nativo y PEFT en precision bf16, durante 3 epocas, con learning rate 0,0002 y batch efectivo de 32. El dataset de entrenamiento es heyanzhuo/dorian-gray-emotion-director (5792 frases de entrenamiento y 494 de validacion aisladas por capitulo, capitulos XIX-XX). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de emocion a nivel de frase en 12 clases: neutral, observational, warm, playful, tender, dry, firm, uneasy, tense, somber, angry, fearful.
- Generacion de indicaciones de interpretacion vocal (3-8 palabras) en formato `<mood> | <cue>` para TTS.
- Uso de contexto circundante de la novela para condicionar la prediccion.
- Salida con formato estricto (tasa de formato valido de 1,0 en validacion).
- Soporte de chat mediante plantilla de chat del modelo base (apply_chat_template con enable_thinking=False).
- Capacidad multilingue limitada al ingles (language: en).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Direccion vocal automatizada de audiolibros: el adaptador recibe una frase objetivo y su contexto y devuelve una etiqueta de emocion mas una indicacion de interpretacion que se pasa directamente a Fish Audio Drama 3 para modular la sintesis.
- Preprocesado de corpus literarios para TTS: permite anotar miles de frases de una novela con emocion y cue de forma automatica antes de la sintesis, reduciendo el trabajo manual de direccion.
- Etiquetado de datasets de emocion: puede usarse para generar etiquetas de emocion a nivel de frase sobre textos literarios nuevos, como paso previo a entrenar otros modelos de TTS expresivo.
- Control de calidad en produccion de audiolibros: al comparar las etiquetas generadas con las de un director humano se pueden detectar frases mal clasificadas o con cues inconsistentes.
- Prototipado de narracion expresiva: con un modelo base de 2B y un adaptador de 0,1 GB, se puede integrar en prototipos de bajo coste que generen guiones de voz para demos o pruebas de concepto.
- Investigacion sobre direccion vocal con LLM: sirve como referencia reproducible (dataset, hiperparametros y metricas publicadas) para estudiar la prediccion de emocion y cue en textos narrativos.

## Benchmarks y rendimiento

Metricas de validacion publicadas en la model card (capitulos XIX-XX, 494 frases):

| Metrica | Valor |
|---|---:|
| Val Loss | 1,2832 |
| Format Valid Rate (`<mood> \| <cue>`) | 1,0 |
| 12-Class Mood Accuracy | 0,5466 |
| 12-Class Macro-F1 | 0,5119 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB y el modelo base Qwen3.5-2B en bf16 requiere aproximadamente 4-5 GB de VRAM, aunque la model card no lo confirma.
- GPU recomendadas: no disponible; por tamano del base, cabria en GPUs consumer con 8 GB o mas, pero no hay datos publicados.
- Cabe en consumer GPU: previsiblemente si, en GPUs con al menos 8 GB de VRAM, aunque no se especifica.
- Opciones de despliegue: PEFT + transformers (uso mostrado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para direccion vocal de audiolibros).

## Limitaciones y advertencias

- Precision de clasificacion moderada: 0,5466 de accuracy y 0,5119 de Macro-F1 en 12 clases, lo que implica errores frecuentes en la emocion predicha.
- Entrenado solo con el dataset de El retrato de Dorian Gray; el dominio es una novela victoriana en ingles, por lo que la generalizacion a otros generos o autores es incierta.
- Solo soporta ingles (language: en).
- El formato de salida esta restringido a `<mood> | <cue>` y depende de la plantilla de chat del modelo base con enable_thinking=False.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B y del TTS Fish Audio Drama 3 por separado.
- Riesgo de alucinacion en las cues: las indicaciones de 3-8 palabras pueden ser incoherentes con la emocion o con el contexto, aunque el formato sea valido.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- El adaptador no se ha publicado con pipeline definido (pipeline: no disponible) y tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/heyanzhuo/qwen-audiobook-director-lora
- Dataset: https://huggingface.co/datasets/heyanzhuo/dorian-gray-emotion-director
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- TTS objetivo: https://huggingface.co/fishaudio/drama-3
