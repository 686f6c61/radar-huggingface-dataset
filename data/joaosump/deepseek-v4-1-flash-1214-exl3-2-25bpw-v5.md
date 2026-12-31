# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v5

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v5 es una cuantizacion en formato EXL3 de 2,25 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario joaosump. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de DeepSeek, con 551.880.865.904 parametros totales segun los metadatos del Hub, orientado a tareas de imagen-texto (pipeline image-text-to-text) y con soporte de decodificacion especulativa.

Esta version esta disenada exclusivamente para el motor Luma (1.9.6 o superior, Linux y NVIDIA) e incluye un modelo borrador (draft) en el directorio `dspark/`, derivado de las propias capas DSpark del checkpoint, recortado a 64 de 384 expertos a 2 bits y reentrenado para el muestreo de Luma. La cuantizacion distribuye bits de forma no uniforme entre expertos (1,5 a 3 bits por experto), con el objetivo de que todos los expertos enrutados quepan en 56 GB de VRAM mas 128 GB de RAM a 1M de contexto.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion agresiva (2,25 bpw) sobre un modelo MoE de gran escala, con evaluacion de fidelidad mediante divergencia KL en QuantMark, y con requisitos de hardware especificos (formato EXL3 en layout GGUF de Luma, no compatible con llama.cpp ni ExLlamaV3). Su licencia MIT facilita el uso comercial, aunque las restricciones tecnicas del motor son el principal condicionante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1, segun tags `moe` y `deepseek_v41`) |
| Parametros totales | 551.880.865.904 (metadatos del Hub); 163 GB en el repo cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | EXL3 2,25 bpw (rango de 1,5 a 3 bits por experto); draft model a 2 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors y GGUF (layout propietario de Luma); EXL3 |

Otros datos relevantes: tamano del repo 170,5 GB; 2.268 descargas; 1 like; creado el 2026-12-28 y actualizado el 2026-12-30. Pipeline: `image-text-to-text`. Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 551.880.865.904 parametros totales, enrutado por expertos. La cuantizacion v5 re-cuantizo 13.496 de los 15.360 expertos con anchuras de bits optimizadas: 1.434 expertos quedan a 1,5 bits (frente a 3.810 en la mezcla anterior), y los expertos grandes conservan 2,5 o 3 bits porque concentran codigo y trabajo de agentes segun el autor. La model card indica que este reparto reduce la divergencia KL un 26 % respecto a la mezcla previa (de 0,106 a 0,079 sobre los 70 textos de QuantMark).

La innovacion tecnica principal es doble. Por un lado, el formato EXL3 embebido en el layout GGUF de Luma, que no es legible por ExLlamaV3, TabbyAPI ni llama.cpp. Por otro, la inclusion de un modelo borrador (`dspark/`) con 64 de 384 expertos a 2 bits, reentrenado para el muestreo de Luma, que permite decodificacion especulativa en RTX 50 y, desde Luma 1.9.5, en tarjetas anteriores como la RTX 3090. La calibracion de los 13.496 expertos nuevos excluye solapamiento con QuantMark (se enmascaran tokens en rachas de 13 o mas que aparezcan en sus 210 textos publicos); de los 1.864 expertos antiguos, 762 provienen de un conjunto con 9-10 % de solapamiento en textos de agentes y sesiones. No se han detallado datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en el modelo base DeepSeek V4.1.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text` declarado en el Hub).
- Codigo y trabajo agentico: el autor indica que los expertos grandes conservan mas bits porque concentran codigo y tareas de agentes.
- Decodificacion especulativa mediante draft model incluido (`dspark/`), con verificacion por el modelo principal (calidad sin cambios segun el autor).
- Contexto de hasta 1M tokens (segun la model card).
- Capacidades multilingues: no disponibles de forma explicita, aunque la evaluacion de QuantMark incluye texto multilingue y la model card menciona que v5 es closer en agentic, multilingual text y logs de sistema.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agentes multi-paso: no confirmadas de forma explicita, pero la evaluacion incluye texto agentico.
- Modo thinking / vision / audio: no disponible (salvo la capacidad imagen-texto del pipeline).

## Casos de uso

- Despliegue local de LLM de gran escala en estaciones con 56 GB de VRAM y 128 GB de RAM: el modelo cuantizado a 2,25 bpw cabe en este perfil y permite ejecutar un MoE de 551.880 M de parametros con 1M de contexto usando Luma.
- Atencion al cliente automatizada con conversaciones multi-turno largas: la ventana de 1M tokens permite mantener historicos extensos sin truncado agresivo, y el draft model reduce la latencia de generacion.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite flujos de descripcion, extraccion de informacion o VQA sobre documentos e imagenes en entornos locales.
- Programacion asistida en local: el modelo conserva mas bits en expertos asociados a codigo, lo que resulta adecuado para autocompletado y generacion de codigo con privacidad total (sin salida a la nube).
- Trabajo agentico en medicion de logs y sesiones: la model card indica que v5 es mas cercano al original en texto agentico, multilingue y logs de sistema, lo que encaja con automatizacion de analisis de registros.
- Evaluacion de fidelidad de cuantizaciones como caso de estudio: resulta util para investigadores que analizan estrategias de reparto de bits en MoE (divergencia KL frente al modelo original en QuantMark).
- Integracion experimental en pipelines de decodificacion especulativa: el draft model `dspark/` permite probar tecnicas de especulacion en RTX 50 y RTX 3090.

## Benchmarks y rendimiento

Divergencia KL en los 70 textos publicos de QuantMark (71.874 tokens puntuados; menor es mejor). La medicion de v5 fue realizada por el autor en Luma frente al profesor publicado de QuantMark (media de dos colocaciones de expertos, top-1 agreement 88,7 %); no es una entrada oficial.

| Quant | Tamano | Todos los 70 textos | Media de dominios | Codigo (7 textos) |
|---|---:|---:|---:|---:|
| **v5 (este repo)** | 163 GB | **0,079** | **0,070** | **0,050** |
| EXLR8 K2 | 145 GB | 0,098 | 0,090 | 0,072 |
| Maya-M | 172 GB | 0,102 | 0,095 | 0,077 |
| Unsloth UD-IQ2_XXS | 165 GB | 0,106 | 0,100 | 0,083 |
| Maya-S | 149 GB | 0,146 | 0,135 | 0,111 |
| Xylolabs 256GB | 159 GB | 0,157 | 0,157 | no disponible |

Notas del autor: STQ 2.25 (`florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt`) es un 9 % mas cercano al original en la media de dominios, a tamano similar, pero en otro formato y para otro motor; v5 es mas cercano en texto agentico, multilingue y logs de sistema. La columna de codigo tiene pocos datos (7 textos, 2.284 tokens) y debe leerse como tendencia.

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: 56 GB de VRAM mas 128 GB de RAM para todos los expertos enrutados a 1M de contexto (segun la model card); minimo declarado de 24 GB de VRAM por GPU.
- GPU recomendadas: NVIDIA RTX 50 como primera GPU y una segunda tarjeta de 24 GB; opcion experimental con 3 o 4 tarjetas de 24 GB (`GPUS=3` o `GPUS=4`); RTX 3090 soportada para el draft model desde Luma 1.9.5.
- Tarjetas consumer: si, en perfil multi-GPU (p. ej., dos RTX 4090/3090 de 24 GB) con suficiente RAM del sistema; si la memoria es insuficiente, Luma lee los expertos menos usados desde SSD (mas lento).
- Opciones de despliegue: exclusivamente Luma 1.9.6 o superior (Linux x86-64 con AVX2). No es cargable por llama.cpp, ExLlamaV3 ni TabbyAPI con este layout; para ExLlamaV3 existe la version v3 del autor.
- Almacenamiento: aprox. 170 GB para el repo cuantizado mas 203 GB para las tablas Engram del modelo base, con unos 375 GB de SSD rapido recomendados.
- Latencia y throughput: no disponibles de forma numerica; el autor solo cualifica como "mas lento" el modo con lectura desde SSD.

## Comparativa con modelos similares

| Modelo / cuantizacion | Tamano | KL (70 textos) | Contexto | Licencia | Motor |
|---|---:|---:|---|---|---|
| v5 (este repo) | 163 GB | 0,079 | 1M | MIT | Luma |
| EXLR8 K2 | 145 GB | 0,098 | no disponible | no disponible | no disponible |
| Maya-M | 172 GB | 0,102 | no disponible | no disponible | no disponible |
| Unsloth UD-IQ2_XXS | 165 GB | 0,106 | no disponible | no disponible | llama.cpp (formato GGUF) |
| Maya-S | 149 GB | 0,146 | no disponible | no disponible | no disponible |
| STQ 2.25 (Basalt) | similar | 9 % mas cercano en media de dominios | no disponible | no disponible | otro formato/motor |

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo funcionan en Luma 1.9.6+ (Linux, NVIDIA); ExLlamaV3, TabbyAPI y llama.cpp no pueden cargarlos. Requiere GPU NVIDIA de 24 GB o mas, Linux x86-64 con AVX2, unos 128 GB de RAM y unos 375 GB de SSD.
- Perdida de fidelidad frente al original: aunque la cuantizacion es fiel, la divergencia KL no es cero (0,079) y el top-1 agreement es del 88,7 %; no hay garantia de paridad exacta en tareas sensibles.
- Sesgo del autor y evaluacion no oficial: los resultados de QuantMark no son una entrada oficial y fueron medidos por el propio autor; la comparacion con STQ 2.25 indica que este ultimo es mejor en la media de dominios.
- Columnas con poca muestra: la columna de codigo se basa en 7 textos (2.284 tokens), por lo que la conclusion sobre codigo es debil.
- Solapamiento de calibracion: 762 de los 1.864 expertos antiguos provienen de un conjunto con 9-10 % de solapamiento en textos agentico/sesion, lo que puede introducir sesgo en la evaluacion de esas areas.
- Dependencia de la decodificacion especulativa: el draft model mejora la latencia pero no la calidad; si el draft es pobre, el rendimiento puede degradarse en entornos no soportados.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque es instrinseco a todo LLM.
- Idiomas soportados: no disponibles de forma explicita; se menciona capacidad multilingue en la evaluacion, sin cobertura detallada.
- Uso comercial: la licencia MIT lo permite, pero las restricciones tecnicas de Luma (motor de un autor externo) pueden afectar a produccion; el draft model y los requisitos de memoria implican costes operativos altos.

## Enlaces

- Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v5
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor Luma: https://github.com/joaosump/luma
- Instalacion de Luma: https://github.com/joaosump/luma#install
- Version v3 (layout ExLlamaV3): https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3
- QuantMark: https://github.com/kindlingai/quantmark
- STQ Basalt (comparativa): https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Ko-fi del autor: https://ko-fi.com/joaosump
