# devoffeed/qwen3.5-4WEB

## Resumen

Qwen3.5-4WEB es un modelo de lenguaje especializado en ingenieria frontend y diseno de interfaces, publicado por el usuario devoffeed en Hugging Face. Se trata de un fine-tuning del modelo base unsloth/Qwen3.5-4B (4.326.350.848 parametros) orientado a la generacion de codigo HTML5, CSS3, Tailwind CSS, JavaScript vanilla y React/TypeScript, con un enfasis explicito en interfaces modernas tipo glassmorphism, modo oscuro y rejillas Bento.

El modelo resuelve el problema de la generacion de prototipos de interfaz de alta calidad con un modelo pequeno que cabe en GPU de consumo. Para ello combina un ajuste fino mediante rsLoRA sobre un contexto de 16.384 tokens con un corpus de 75.000 muestras que incluye razonamiento estructurado destilado de Claude Opus 4.6/4.7, de modo que el modelo planifica la jerarquia del DOM, los tokens de diseno y la logica de estado antes de escribir el codigo.

Es relevante ahora porque demuestra que un modelo de 4B puede especializarse en una tarea vertical concreta mediante destilacion de razonamiento y despliegue local en 6-8 GB de VRAM, ofreciendo una alternativa ligera a modelos generalistas de mayor tamano para tareas de maquetacion y prototipado rapido. La licencia es Apache-2.0 y los pesos se distribuyen en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino con rsLoRA |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (minimo recomendado 8.192) |
| Tipos de cuantizacion | Q8_0, Q6_K; proyector multimodal en BF16 |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-4B, un transformer de 4,33 mil millones de parametros, y se ajusta mediante rsLoRA con rango r=20 y lora_alpha=20, max_seq_length=16.384 y empaquetado de muestras (sample packing) habilitado. El entrenamiento emplea 75.000 muestras que combinan arquitecturas frontend modernas (HTML5, CSS3, Tailwind CSS, JavaScript vanilla, React/TypeScript) con cadenas de razonamiento estructuradas destiladas de Claude Opus 4.6/4.7, empleando etiquetas think para separar el planificacion del codigo final.

Los conjuntos de datos declarados incluyen ccore/CCORE-Web-Designs, smirki/UIGEN-T1.1-TAILWIND, smirki/UI_REASONING_v1.01, glyphsoftware/opus-4.6-frontend-development, angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, Tensoic/FrontendCookbook, cfahlgren1/react-code-instructions, JulianAT/SynthUI-Code-2k-v1, Bespoke-Stratos-17k (subconjunto web) y Evol-Instruct-Code-80k-v1 (subconjunto web). No se detalla el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

La innovacion principal es la destilacion de razonamiento pre-codigo: el modelo genera un bloque de planificacion (jerarquia del DOM, tokens de diseno, gestion de estado y listeners) antes de producir el codigo, lo que mejora la coherencia estructural en proyectos de varias archivos. El repositorio incluye ademas un proyector de vision multimodal opcional en BF16 (BF16-mmproj.gguf, ~644 MB) para configuraciones con vision.

## Capacidades

- Generacion de codigo frontend: HTML5, CSS3, Tailwind CSS, JavaScript vanilla y React/TypeScript.
- Diseno de interfaces: glassmorphism con backdrop-filter: blur, modo oscuro, rejillas Bento, gradientes mesh y docks de control flotantes.
- Razonamiento estructurado pre-codigo mediante etiquetas think: planifica DOM, paleta, identificadores y logica de estado antes de escribir codigo.
- Salida flexible: prototipos autocontenidos en un solo archivo o proyectos separados en index.html, style.css y script.js.
- Componentes interactivos: canvas HTML5, redes de particulas, sliders y logica de eventos de hasta aproximadamente 300 lineas de JavaScript.
- Capacidades multilingues limitadas a ingles y ruso.
- Soporte de vision opcional mediante el proyector BF16-mmproj.gguf.
- Tool calling: deshabilitado de forma explicita en la configuracion recomendada por el autor (optimizado para generacion directa de codigo).

## Casos de uso

- Prototipado rapido de landing pages: el modelo genera una pagina completa con Tailwind y modo oscuro en una sola pasada, aprovechando el contexto de 16.384 tokens para mantener coherencia entre secciones.
- Generacion de dashboards y paneles de administracion: produce rejillas Bento y docks de control con glassmorphism, adecuado para equipos que necesitan maquetas funcionales sin disenador.
- Creacion de componentes interactivos con canvas: redes de particulas, constelaciones y visualizaciones animadas en JavaScript vanilla, tal como demuestra el ejemplo de la model card.
- Separacion de proyectos en multiples archivos: genera index.html, style.css y script.js en bloques separados, integrable en un pipeline de build existente.
- Asistencia en entornos de desarrollo local: con cuantizacion Q6_K (~3,56 GB) se ejecuta en portatiles con GPU de 6-8 GB, permitiendo autocompletado y generacion de UI sin conexion.
- Generacion de maquetas para revision de diseno: el razonamiento pre-codigo documenta las decisiones de jerarquia y paleta, util para justificar propuestas ante stakeholders.
- Conversion de instrucciones en lenguaje natural a React/TypeScript: el corpus incluye react-code-instructions, lo que permite generar componentes tipados a partir de descripciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB para inferencia con contexto de 16K segun el autor; Q8_0 (~4,25 GB) requiere 8 GB o mas, Q6_K (~3,56 GB) es la opcion equilibrada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; A100 y H100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o superiores con las cuantizaciones indicadas.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, KoboldCpp, Text-Generation-WebUI; plantilla de prompt ChatML (<|im_start|> / <|im_end|>).
- Parametros de inferencia recomendados: n_ctx 16.384 (minimo 8.192), max_tokens 12.288-16.384, temperatura 0,6, top-p 0,95, tool calling desactivado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4WEB | 4,33 B | 16.384 | Frontend/UI con razonamiento destilado | Apache-2.0 | GGUF |
| Qwen3.5-4B (base) | 4,33 B | no disponible | Proposito general | Apache-2.0 | safetensors, GGUF |
| Modelos de codigo generalistas de ~7B | ~7 B | variable | Codigo general | variable | safetensors, GGUF |

La comparacion con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base unsloth/Qwen3.5-4B, del que hereda arquitectura y licencia.

## Limitaciones y advertencias

- El autor limita el alcance a interfaces web, landing pages, dashboards, layouts Tailwind y componentes interactivos de hasta aproximadamente 300 lineas de JavaScript.
- Las matematicas 3D complejas desde cero sin WebGL (por ejemplo Three.js) pueden requerir ajustes manuales de variables.
- Idiomas soportados solo ingles y ruso; el rendimiento en castellano no esta documentado.
- Tool calling desactivado en la configuracion recomendada, lo que limita su uso en pipelines de agentes.
- Riesgo de alucinacion en APIs, nombres de clases Tailwind o propiedades CSS no vistas en el corpus de entrenamiento; conviene validar el codigo generado.
- Sesgos no documentados por el autor; al derivar de un corpus con destilacion de Claude Opus, puede heredar sesgos de estilo y de las fuentes originales.
- El repositorio ocupa 19,4 GB y contiene unicamente cuantizaciones GGUF; no se ofrecen pesos en safetensors del fine-tuning.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de destilacion (incluidos los derivados de Opus) antes de un despliegue en produccion.
- Modelo con solo 2 likes y publicado en diciembre de 2026; la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/devoffeed/qwen3.5-4WEB
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset ccore/CCORE-Web-Designs: https://huggingface.co/datasets/ccore/CCORE-Web-Designs
- Dataset smirki/UIGEN-T1.1-TAILWIND: https://huggingface.co/datasets/smirki/UIGEN-T1.1-TAILWIND
- Dataset smirki/UI_REASONING_v1.01: https://huggingface.co/datasets/smirki/UI_REASONING_v1.01
- Dataset glyphsoftware/opus-4.6-frontend-development: https://huggingface.co/datasets/glyphsoftware/opus-4.6-frontend-development
- Dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Dataset Tensoic/FrontendCookbook: https://huggingface.co/datasets/Tensoic/FrontendCookbook
- Dataset cfahlgren1/react-code-instructions: https://huggingface.co/datasets/cfahlgren1/react-code-instructions
- Dataset JulianAT/SynthUI-Code-2k-v1: https://huggingface.co/datasets/JulianAT/SynthUI-Code-2k-v1
- Dataset bespokelabs/Bespoke-Stratos-17k: https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
- Dataset nickrosh/Evol-Instruct-Code-80k-v1: https://huggingface.co/datasets/nickrosh/Evol-Instruct-Code-80k-v1
