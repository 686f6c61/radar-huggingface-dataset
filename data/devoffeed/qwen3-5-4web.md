# devoffeed/qwen3.5-4WEB

## Resumen

Qwen3.5-4WEB es un ajuste fino (fine-tune) del modelo base unsloth/Qwen3.5-4B, desarrollado por el usuario devoffeed y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo especializado en ingenieria frontend y diseno de interfaces UI/UX, entrenado para generar codigo HTML5, CSS3, Tailwind CSS, JavaScript vanilla y React/TypeScript, con un modo de razonamiento estructurado previo a la generacion de codigo.

El modelo parte de una arquitectura transformer de 4.000 millones de parametros (hereda las caracteristicas del Qwen3.5-4B original) y ha sido ajustado mediante rsLoRA con r=20 y alpha=20 usando Unsloth, con una longitud de secuencia maxima de 16.384 tokens y sample packing activado. El entrenamiento emplea una mezcla curada de 75.000 muestras que combina datasets de diseno web con razonamiento Chain-of-Thought destilado de Claude Opus 4.6/4.7.

Su relevancia actual radica en que ofrece un modelo compacto (cabe en 6-8 GB de VRAM) capaz de producir interfaces modernas con efectos como glassmorphism, rejillas Bento y gradientes mesh, ademas de planificar la jerarquia DOM, los design tokens y la logica de estado antes de escribir el codigo. La distribucion se realiza en formato GGUF, pensada para ejecucion local con llama.cpp, LM Studio, KoboldCpp o Text-Generation-WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B), ajuste fino con rsLoRA |
| Parametros totales | 4B (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenamiento); minimo recomendado 8.192 |
| Tipos de cuantizacion | Q8_0, Q6_K (imatrix calibrado), BF16 (proyector multimodal mmproj) |
| Idiomas soportados | en, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del Qwen3.5-4B de Unsloth. El ajuste se realizo mediante rsLoRA con rango r=20 y lora_alpha=20, con una longitud de secuencia maxima de 16.384 tokens y sample packing habilitado. El entrenamiento emplea una mezcla de 75.000 muestras que combina datasets de diseno web (ccore/CCORE-Web-Designs, smirki/UIGEN-T1.1-TAILWIND, smirki/UI_REASONING_v1.01, Tensoic/FrontendCookbook, cfahlgren1/react-code-instructions, JulianAT/SynthUI-Code-2k-v1) con datos de razonamiento destilado de Claude Opus 4.6/4.7 (glyphsoftware/opus-4.6-frontend-development, angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k) y subconjuntos web de bespokelabs/Bespoke-Stratos-17k y nickrosh/Evol-Instruct-Code-80k-v1.

La innovacion principal es la incorporacion de un modo de razonamiento estructurado previo a la generacion de codigo: el modelo planifica la jerarquia DOM, los design tokens CSS, la gestion de estado y los event listeners dentro de etiquetas think antes de emitir el codigo final. Tambien soporta dos modos de salida: prototipos autocontenidos en un solo archivo o proyectos multi-archivo separados (index.html, style.css, script.js). El repositorio incluye un proyector multimodal opcional en BF16 (mmproj) para configuraciones con vision, aunque el modelo base es de texto.

## Capacidades

- Generacion de codigo frontend: HTML5, CSS3, Tailwind CSS, JavaScript vanilla y React/TypeScript.
- Diseno de interfaces modernas: glassmorphism (backdrop-filter: blur), rejillas Bento, gradientes mesh cosmicos, modo oscuro.
- Razonamiento estructurado previo al codigo mediante etiquetas think: planificacion de DOM, tokens de diseno, estado y eventos.
- Salida flexible: prototipos de un solo archivo o proyectos multi-archivo separados.
- Generacion de componentes interactivos con Canvas HTML5 y JavaScript vanilla (redes de particulas, constelaciones, docks de control).
- Soporte multilingue limitado a ingles y ruso.
- Tool calling / function calling: deshabilitado por diseno (el autor recomienda no usar plugins de herramientas externas).
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita; el razonamiento se limita al plan previo de codigo.
- Vision: disponible solo si se carga el proyector multimodal BF16-mmproj opcional.

## Casos de uso

- Prototipado rapido de landing pages: el modelo genera paginas completas con Tailwind y modo oscuro a partir de una descripcion, ideal para validar conceptos visuales antes de invertir en desarrollo manual.
- Generacion de dashboards y paneles de administracion: produce rejillas Bento y docks de control con glassmorphism, adecuado para maquetas funcionales de herramientas internas.
- Componentes interactivos con Canvas: puede crear visualizaciones como redes de particulas o constelaciones neuronales en JavaScript vanilla, util para demos y portfolios.
- Refactorizacion de UI a multi-archivo: a partir de un prototipo monolito, el modelo separa la salida en index.html, style.css y script.js, facilitando la integracion en proyectos estructurados.
- Generacion de codigo React/TypeScript para componentes: entrenado con react-code-instructions, puede producir componentes de interfaz con logica de estado, apropiado para equipos que trabajan con ese stack.
- Asistente local de diseno en estaciones de trabajo con GPU de consumo: al caber en 6-8 GB de VRAM, permite iterar sobre disenos sin conexion ni costes de API, util para entornos con requisitos de privacidad.
- Educacion y aprendizaje de frontend: el modo de razonamiento previo muestra el proceso de planificacion de DOM y CSS, lo que lo hace util como herramienta didactica para explicar decisiones de diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB con cuantizacion Q6_K o Q8_0, con margen para contexto de 16K tokens.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ambito profesional, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (Q6_K ~3,56 GB, Q8_0 ~4,25 GB).
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, KoboldCpp, Text-Generation-WebUI.
- Plantilla de prompt: ChatML (etiquetas im_start / im_end).
- Parametros de inferencia recomendados: n_ctx 16384, max_tokens 12288-16384, temperature 0.6, top-p 0.95, tool calling desactivado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4WEB | 4B | 16.384 | Frontend / UI-UX | Apache-2.0 | GGUF |
| Qwen3.5-4B (base) | 4B | no disponible | Proposito general | Apache-2.0 | safetensors / GGUF |
| Modelos de codigo de 7B (genericos) | ~7B | variable | Codigo general | variable | variable |

La comparacion con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; los datos de rendimiento comparativo no se han publicado.

## Limitaciones y advertencias

- Optimizado principalmente para interfaces web, landing pages, dashboards, layouts Tailwind y componentes interactivos de hasta aproximadamente 300 lineas de JavaScript.
- Matematicas 3D complejas desde cero sin librerias WebGL (como Three.js) pueden requerir ajustes manuales de variables.
- Tool calling deshabilitado por diseno; no es adecuado para flujos de agente con herramientas externas.
- Soporte de idiomas limitado a ingles y ruso; el castellano no esta declarado como idioma soportado.
- Riesgo de alucinacion en APIs o librerias no representadas en el dataset de entrenamiento.
- Sesgos: no documentados en la model card; al derivar de datos destilados de Claude Opus, puede heredar sesgos de estilo y de las fuentes de datos web.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes citados en el entrenamiento.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas al momento de la consulta, lo que sugiere un modelo recien publicado y sin validacion comunitaria.
- La fecha de creacion (2026-12-06) indica una publicacion muy reciente; la robustez en produccion no esta contrastada.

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
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
