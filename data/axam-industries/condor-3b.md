# Axam-industries/Condor-3B

## Resumen

Condor-3B es un ajuste fino del modelo Nanbeige4.3-3B (3B de clase, arquitectura de transformer con bucles, `NanbeigeForCausalLM`) desarrollado por Axam Industries. Se distribuye exclusivamente en formato GGUF cuantizado y esta orientado a ejecucion local en GPUs de consumo, con un enfasis explicito en razonamiento estructurado, matematicas, codigo, generacion de JSON/HTML y respuestas bilingues en ingles y castellano. Su propuesta diferencial es un ajuste fino nativo en BF16 mediante rsLoRA, HybridMuonAdamW y SAM-lite, seguido de un proceso de cuantizacion consciente (Clean-QAD) con matriz de importancia alineada al dominio.

El modelo parte de una arquitectura de transformer con bucles: 22 capas fisicas aplicadas dos veces, lo que da 44 capas efectivas. El repositorio declara 4.169.800.704 parametros totales en safetensors, aunque la nomenclatura comercial lo situa en la clase 3B. Se ofrece en cuatro cuantizaciones (Q8_0, Q4_K_M, IQ4_XS y Q3_K_M) con tamanos de fichero entre 2,0 y 4,2 GB, lo que permite ejecutarlo en GPUs de 4 GB de VRAM en las variantes mas agresivas.

Su relevancia actual radica en dos factores: por un lado, el rendimiento declarado de 82 tok/s en Q4_K_M sobre una RTX 3070 de 8 GB; por otro, la neutralizacion a nivel de pesos de las capacidades de tool calling (filas 166105 y 166106 de `lm_head` puestas a cero y plantilla de chat sin herramientas), lo que lo convierte en un asistente de proposito general sin riesgo de fugas de llamadas a funciones. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (`NanbeigeForCausalLM`), 22 capas fisicas x 2 bucles = 44 capas efectivas |
| Parametros totales | 4.169.800.704 (safetensors); clase comercial 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K recomendado; hasta 16K-32K en Q8_0 o Q4_K_M con GPU de 6-8 GB |
| Tipos de cuantizacion | Q8_0, Q4_K_M (imatrix), IQ4_XS, Q3_K_M |
| Idiomas soportados | Ingles (en) y castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ajuste fino original en BF16, no publicado en safetensors |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, un transformer con bucles que reutiliza 22 capas fisicas en dos pasadas para obtener 44 capas efectivas, una tecnica que aumenta la profundidad efectiva sin incrementar el numero de parametros. El ajuste fino se realizo en BF16 de forma nativa con rsLoRA (rank-stabilized LoRA), el optimizador HybridMuonAdamW y una variante ligera de SAM (Sharpness-Aware Minimization). Posteriormente se aplico Clean-QAD, un procedimiento de cuantizacion consciente que combina estimacion de error con STE en bloques de INT4 de tamano 32, divergencia KL bidireccional y regularizacion de tipo reticular optico, y se generaron los GGUF con una imatrix alineada al dominio de uso.

La innovacion mas destacable es la neutralizacion estructural del tool calling: las filas 166105 y 166106 de la matriz `lm_head` se han puesto a cero, eliminando la probabilidad de emitir las etiquetas de llamada a herramientas, y la plantilla de chat incluida no expone esquema de herramientas. El autor declara cero fugas de tool calling en todas las cuantizaciones. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional bilingue en ingles y castellano, con respuestas concisas y sin relleno verboso.
- Razonamiento aritmetico, razonamiento sobre tarifas y logica deductiva.
- Generacion de codigo Python para algoritmos y generacion de HTML/CSS.
- Salida estructurada estricta en JSON.
- Razonamiento y explicaciones en castellano.
- Resistencia a prompts adversarios de tipo zero-tool (sin invocar herramientas).
- Tool calling y function calling deshabilitados por diseno, tanto en pesos como en plantilla.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente local de escritorio: con Q4_K_M (2,4 GB) cabe en GPUs de 4 GB y permite un asistente conversacional bilingue sin conexion, con 82 tok/s en una RTX 3070.
- Generacion de JSON para pipelines: el modelo produce salida estructurada estricta, lo que lo hace util para extraccion de datos, formateo de respuestas de API o generacion de configuraciones en entornos donde no se quiere dependencia de la nube.
- Ensenanza y tutoria en castellano: sus explicaciones concisas y su capacidad de razonamiento deductivo encajan en escenarios de refuerzo educativo o generacion de explicaciones paso a paso.
- Generacion de codigo Python de algoritmos: util para prototipado rapido y para completar funciones en editores locales, con la ventaja de no requerir tool calling.
- Maquetacion HTML/CSS: puede generar estructuras de pagina y estilos a partir de descripciones, adecuado para herramientas de prototipado web ligero.
- Agentes sin herramientas: en flujos donde se necesita un modelo que nunca emita llamadas a funciones (por ejemplo, sistemas con plantillas rigidas o evaluaciones controladas), la neutralizacion de `lm_head` y la plantilla sin herramientas eliminan ese riesgo.
- Procesamiento por lotes en CPU: las variantes Q3_K_M (2,0 GB) y IQ4_XS (2,2 GB) permiten ejecucion solo con CPU en maquinas con 3,5-4 GB de RAM, util para tareas de clasificacion o generacion offline.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre la suite local Axam Unified 8-Task Suite, ejecutada en una RTX 3070:

| Metrica | Cuantizacion | Valor |
|---|---|---|
| Precision en suite de 8 tareas | Q4_K_M | 100,0 % (8/8) |
| Precision en suite de 8 tareas | Q8_0 | 100,0 % (8/8) |
| Precision en suite de 8 tareas | IQ4_XS | 87,5 % (7/8) |
| Precision en suite de 8 tareas | Q3_K_M | 87,5 % (7/8) |
| Velocidad de generacion | Q4_K_M | 82,0 tok/s |
| Velocidad de generacion | Q8_0 | 51,1 tok/s |
| Velocidad de generacion | IQ4_XS | 85,9 tok/s |
| Velocidad de generacion | Q3_K_M | 86,1 tok/s |
| Procesamiento de prompt | Q4_K_M | 2.682,4 tok/s |
| Fugas de tool calling | Todas | 0 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (contexto 8K): 6 GB+ para Q8_0 (4.503 MiB modelo + KV), 4 GB+ para Q4_K_M (2.973 MiB), 4 GB para IQ4_XS (2.800 MiB) y 4 GB para Q3_K_M (2.647 MiB).
- RAM minima en modo solo CPU: 6 GB para Q8_0, 4 GB para Q4_K_M e IQ4_XS, 3,5 GB para Q3_K_M.
- GPUs recomendadas: RTX 3070 (8 GB) como referencia declarada; cualquier GPU con 4 GB o mas para las variantes Q4_K_M, IQ4_XS y Q3_K_M con `-ngl 99` y `-c 8192`. Con 6-8 GB se puede subir a 16K-32K de contexto en Q8_0 o Q4_K_M.
- Cabe en GPUs de consumo: si, desde 4 GB de VRAM en las cuantizaciones agresivas.
- Despliegue: llama.cpp y llama-server (comando de referencia incluido en la model card), con soporte de endpoints compatibles con OpenAI. No se declara soporte para vLLM ni TGI.
- Rendimiento: 82 tok/s de generacion y 2.682,4 tok/s de procesamiento de prompt en Q4_K_M sobre RTX 3070.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Condor-3B | 4,17B | 8K (hasta 32K) | Apache 2.0 | GGUF | Tool calling neutralizado; 82 tok/s en RTX 3070 |
| Nanbeige4.3-3B (base) | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base sin el ajuste fino ni la neutralizacion de herramientas |
| Otros asistentes 3B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; la suite es propia y de solo 8 tareas, por lo que su valor comparativo es limitado.
- El modelo solo se distribuye en GGUF; no hay pesos en safetensors para reentrenamiento o ajuste fino adicional.
- La ventana de contexto recomendada es de 8K; ampliarla a 16K-32K exige GPUs de 6-8 GB y puede degradar la calidad.
- El soporte linguistico se limita a ingles y castellano; no se declaran otros idiomas.
- El tool calling esta deshabilitado a nivel de pesos y plantilla: no es posible reactivarlo sin modificar el modelo, lo que lo inhabilita para flujos de agentes con funciones.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan evaluaciones de factualidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Nanbeige/Nanbeige4.3-3B y a Axam Industries.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axam-industries/Condor-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Ficheros GGUF en el repositorio: `condor_3b-Q8_0.gguf`, `condor_3b-Q4_K_M.gguf`, `condor_3b-IQ4_XS.gguf`, `condor_3b-Q3_K_M.gguf`
- Plantilla de chat: `chat_template.jinja` (en el repositorio)
- Configuracion de tokenizer: `tokenizer_config.json` (en el repositorio)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio)
