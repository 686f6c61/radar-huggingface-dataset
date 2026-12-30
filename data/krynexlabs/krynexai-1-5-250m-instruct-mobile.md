# KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile

## Resumen

KrynexAI-1.5-250M-Instruct-Mobile es un modelo de lenguaje causal de 250 millones de parametros publicado por KrynexLabs, distribuido en formato Transformers con pesos safetensors en bfloat16. No es un entrenamiento original: la model card indica explicitamente que se trata de una version cuantizada y espejo del modelo base SupraLabs/Supra2.1-Ultra, sobre el que KrynexLabs ha aplicado un ajuste fino de instrucciones mediante LoRA fusionado en los pesos principales. Su orientacion es la inferencia en dispositivo ("on-device", "edge-ai"), con un tamano que permite ejecucion local en CPU o en GPU de gama media.

El modelo sigue una arquitectura tipo Llama con 32 capas, dimension oculta de 768, 12 cabezas de atencion con GQA de 4 cabezas KV y vocabulario de 49.152 tokens. La ventana de contexto es de 2.048 tokens, una cifra reducida que limita su uso a tareas acotadas. El ajuste de instrucciones se realizo con LoRA de rango 8 sobre las proyecciones de atencion en las 32 capas, con un conjunto sintetico propio de 1.848 ejemplos de chat en ingles y ruso, entrenado con un entrenador LoRA en NumPy sobre CPU durante aproximadamente 4,2 horas.

Su relevancia actual radica en que ocupa el nicho de modelos pequenos, permisivos en licencia (Apache 2.0) y ejecutables sin GPU dedicada, utiles para prototipado rapido de asistentes conversacionales y despliegues embebidos. No obstante, sus resultados en benchmarks de conocimiento general son modestos (HellaSwag 37,18 en acc_norm, ARC-Challenge 26,28), lo que lo sitúa lejos de modelos frontera y lo hace apropiado solo para tareas de baja exigencia cognitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (SwiGLU, RoPE, GQA, embeddings atados) |
| Parametros totales | 250M (segun model card; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bfloat16 en los pesos publicados; las cuantizaciones GGUF previas fueron retiradas del repositorio |
| Idiomas soportados | en, fr, zh (segun metadatos de la ficha); el conjunto de ajuste fino fue en EN/RU; la model card lista en, ru, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); adaptador LoRA separado en PEFT |

Especificaciones adicionales de arquitectura: 32 capas, hidden size 768, intermediate size 1.920, 12 cabezas de atencion con head dim 64, 4 cabezas KV (GQA), vocabulario 49.152, RoPE theta 10.000, activacion SiLU (SwiGLU), embeddings atados, precision bfloat16. Ajuste LoRA: r = 8, alpha = 16 (escala 2,0), modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj` en las 32 capas, 1.310.720 parametros entrenables (~0,5 %). Plantilla de chat: `<|im_start|>role\n...<|im_end|>\n`, con parada en `<|im_end|>` (id 2).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura Llama con normalizacion por capa no especificada en la informacion disponible, MLP SwiGLU, atencion con query grouped attention de 4 cabezas KV frente a 12 de consulta, y embeddings de entrada y salida atados. El modelo base SupraLabs/Supra2.1-Ultra fue entrenado por SupraLabs sobre unos 40,4 mil millones de tokens, segun se indica en la model card, usando datasets publicos como HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/finemath. KrynexLabs no ha entrenado el modelo base, sino que ha partido de sus pesos.

El ajuste de instrucciones se realizo con LoRA sobre las proyecciones de atencion de todas las capas, con un dataset sintetico propio de 1.848 ejemplos de chat en ingles y ruso, generado con un script (`dataset/generator.py`, semilla 20261229) y respuestas verificadas programaticamente; no se usaron datos de instruccion externos. El entrenamiento se llevo a cabo con un entrenador LoRA en NumPy sobre CPU, con 583 pasos de optimizador, 1.167 ejemplos efectivos y 107.188 tokens, alcanzando una perdida de validacion de 0,78 en 8 ejemplos reservados durante aproximadamente 4,2 horas. El adaptador resultante se fusiono en `model.safetensors` y tambien se distribuye por separado en la carpeta `lora/` en formato PEFT. La model card no detalla el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en modo chat con plantilla de roles (`system`, `user`, `assistant`) y parada en etiqueta especial de fin de turno.
- Instrucciones de seguimiento basico: el conjunto de ajuste cubre instruction following, matematicas, logica, manipulacion de cadenas, reescritura, formato JSON/CSV, clasificacion, resumenes, codigo, hechos y QA anclado.
- Conversaciones multi-turno cortas en ingles y ruso segun el conjunto de ajuste fino.
- Capacidad multilingue declarada en cuatro idiomas (en, fr, zh en metadatos; ru y fr en la model card); el entrenamiento de instrucciones solo cubre EN y RU.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento extendido, vision ni audio.

## Casos de uso

- Asistente local de respuestas cortas en aplicaciones de escritorio o moviles: el modelo puede procesar una pregunta y devolver una respuesta concisa con menos de 250 millones de parametros, lo que permite ejecutarlo en CPU en segundos y sin conexion.
- Clasificacion y formateo de texto estructurado: su conjunto de ajuste incluye tareas de conversion a JSON/CSV y clasificacion, por lo que puede integrarse en pipelines que normalizan registros o etiquetan entradas con categorias predefinidas.
- Resumenes breves de documentos de hasta 2.048 tokens: util para generar titulares o sumarios de notas, correos o parrafos, donde la ventana corta no es limitante.
- Prototipado y evaluacion de arquitecturas de bajo coste en investigacion: al ser Apache 2.0 y ligero, sirve como banco de pruebas para estudiar ajuste con LoRA, tecnicas de cuantizacion o comparativas de tokenizadores sin requerir GPU.
- Educacion y demos de inferencia local: su reducido tamano permite ejecutar el ejemplo de chat de la model card en portatiles o en entornos sin CUDA, facilitando talleres y tutoriales de Transformers.
- Asistente embebido en herramientas CLI o bots ligeros de dominio acotado: para tareas de reescritura de frases, normalizacion de cadenas o generacion de respuestas predefinidas en ingles y ruso.
- Tareas de QA anclado de baja complejidad: su entrenamiento con "grounded QA" permite plantear preguntas cuya respuesta aparece en un contexto corto aportado por el desarrollador.

## Benchmarks y rendimiento

| Benchmark | Shots | acc | acc_norm | Random |
|---|---|---|---|---|
| HellaSwag | 0 | 31,64 | 37,18 | 25,0 |
| PIQA | 0 | 65,78 | 64,91 | 50,0 |
| ARC-Easy | 0 | 57,11 | 50,46 | 25,0 |
| ARC-Challenge | 0 | 25,00 | 26,28 | 25,0 |
| Arithmark-v3 | 0 | 38,00 | 38,20 | no disponible |
| Open SLM leaderboard's II | no disponible | 20,64 | no disponible | no disponible |

Nota de la model card: estas cifras corresponden al modelo base (previas al ajuste de instrucciones), por lo que no reflejan el comportamiento del modelo tras el LoRA. No se han publicado resultados de benchmarks del modelo ajustado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 250 millones de parametros en bfloat16 (2 bytes por parametro), el peso ocupa aproximadamente 0,5 GB; sumando activaciones y cache KV para 2.048 tokens con 4 cabezas KV y 32 capas, la huella se mantiene por debajo de 1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, T4, A100 y H100. El modelo base de SupraLabs se entreno en una A100 SXM, pero para inferencia no se requiere esa clase de hardware.
- Cabida en GPU de consumo: si, en cualquier GPU consumer moderna; incluso en iGPU o CPU mediante cuantizacion adicional no incluida en el repositorio.
- Opciones de despliegue: Transformers nativo (ejemplo oficial en la model card), PEFT para cargar el adaptador LoRA separado, text-generation-inference (tag `text-generation-inference`), endpoints compatibles; tambien es probable su ejecucion con llama.cpp/Ollama si se convierte a GGUF, aunque el repositorio ha retirado las cuantizaciones GGUF previas.
- Latencia y throughput estimados: no publicados en la informacion disponible. El entrenamiento LoRA en CPU empleo unas 4,2 horas para 1.167 ejemplos, lo que da una idea del orden de magnitud del coste en CPU, pero no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia |
|---|---|---|---|---|
| KrynexAI-1.5-250M-Instruct-Mobile | 250M | 2.048 | Apache-2.0 | HellaSwag 37,18 (acc_norm), ARC-Challenge 26,28 |
| SupraLabs/Supra2.1-Ultra (modelo base) | 250M | no disponible en la informacion | Apache-2.0 segun la model card | misma familia; los benchmarks listados son del base |
| SmolLM-360M (referencia externa) | 360M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones verificadas de modelos comparables de terceros, por lo que la comparativa con alternativas queda limitada al modelo base de SupraLabs y a referencias externas no verificadas.

## Limitaciones y advertencias

- Capacidad cognitiva baja: los resultados del modelo base (HellaSwag 37,18, ARC-Challenge 26,28, PIQA 64,91) estan cerca de azar en tareas de sentido comun y razonamiento, por lo que no es fiable en tareas de conocimiento complejo.
- Riesgo de alucinacion alto en preguntas factuales, dado el tamano del modelo y el conjunto de ajuste sintetico y muy reducido (1.848 ejemplos).
- Ventana de contexto muy limitada (2.048 tokens): no admite conversaciones largas ni documentos extensos.
- Cobertura multilingue incoherente: los metadatos listan en, fr, zh, mientras que la model card y el ajuste fino cubren en y ru; el frances y el chino no tienen datos de ajuste de instrucciones declarados, y el chino aparece en metadatos pero no en la model card.
- Restriccion de licencia: Apache-2.0 permite uso comercial, pero exige mantener la atribucion; los pesos originales pertenecen a SupraLabs y no deben presentarse como un modelo nuevo.
- Modelo derivado: el repositorio es una cuantizacion y espejo del modelo base SupraLabs/Supra2.1-Ultra con un LoRA fusionado; la model card advierte explicitamente de que no es un entrenamiento original.
- Cuantizaciones GGUF retiradas: el repositorio ya no sirve cuantizaciones GGUF y las previas estaban basadas en pesos anteriores al ajuste fino; los desplegadores que necesiten GGUF deben reconvertir desde safetensors.
- Precision: publicacion solo en bfloat16; para CPU sin soporte de bf16 el desarrollador debera convertir a float16 o float32.
- No hay evidencia de soporte de tool calling, agentes, vision ni razonamiento multi-paso, por lo que no debe usarse como sustituto de modelos mayores en estos escenarios.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir la VRAM; las estimaciones de memoria se basan en el dato de 250M de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile
- Modelo base SupraLabs/Supra2.1-Ultra: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset syntetico de instruct (carpeta `dataset/` del repositorio): https://huggingface.co/KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile/tree/main/dataset
- Adaptador LoRA (formato PEFT, carpeta `lora/`): https://huggingface.co/KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile/tree/main/lora
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
