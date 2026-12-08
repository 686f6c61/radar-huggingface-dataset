# master-is-six/Web-Qwen4-35B-A3B

## Resumen

Web-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six. Está especializado en generación de código frontend de una sola pasada: HTML, WebGL, Three.js, SVG, visualización de datos y diseño de interfaz con criterio estético. El modelo parte de una arquitectura MoE (mezcla de expertos) con 35B parámetros nominales y unos 56B totales en los pesos publicados, y conserva la torre visual del modelo base para flujos de "screenshot-to-code".

La propuesta diferencial del autor es una "abliteración de baja distorsión" combinada con un post-entrenamiento multi-etapa: SFT sobre ficheros HTML/WebGL/SVG verificables, RL con comprobación de ejecución y una alineación "anti-slop" para evitar interfaces genéricas. Según la model card, esto eleva la tasa de finalización correcta del documento HTML y reduce los truncamientos a la hora de generar aplicaciones web completas en un solo disparo.

El modelo se distribuye en BF16 (safetensors, ~113 GB según el autor, repo de 184,7 GB) bajo licencia Apache 2.0, con cuantizaciones GGUF publicadas en un repositorio hermano. Es relevante para equipos que necesitan generar prototipos web ejecutables y visualmente cuidadosos sin depender de APIs cerradas, y que quieran además un modelo sin restricciones de contenido (uncensored).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), tipo qwen4_moe |
| Parametros totales | 55.964.637.040 (~56B en safetensors); denominacion comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (el entrenamiento usa max_len=6144 para ficheros frontend) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M y Q8_0 en repo hermano |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal del Qwen4-35B-A3B base, con torre visual intacta ("VLM Vision 100% INTACT" según el autor). Sobre esa base, master-is-six aplica un pipeline propio de post-entrenamiento en varias etapas: primero una "abliteración de baja distorsión" (eliminación de direcciones de rechazo con pérdida mínima de capacidades, reportando KL-Div 0.00579), después un SFT con 2.041 muestras de frontend/Three.js/Canvas/DataViz de hasta 6.144 tokens para evitar truncamientos, y finalmente un RL con verificación de ejecución y un ajuste SimPO sobre 1.536 pares de preferencia visual (renderizado Playwright en escritorio 1280 px y móvil 375 px, juzgado por un VLM con margen visual de +36,0). Los pesos finales se obtienen mediante un Model Soup 0.65/0.35.

La innovación destacable es el bucle cerrado de estética visual: el modelo se optimiza contra renders reales en Chromium sin activos externos ni errores de JavaScript, lo que según la model card dispara la tasa de cierre correcto de `</html>` del 6,7% al 80,0% en la suite `web_hard_30`. Las recetas de entrenamiento son propietarias, aunque el autor afirma que las trazas de evaluación son auditables públicamente.

## Capacidades

- Generación de texto y razonamiento general, con resultados reportados de ARC 97,0%, GSM8K 96,0% y HumanEval 90,0%.
- Generación de código frontend de una sola pasada: HTML completo, CSS, JavaScript, SVG, Canvas y visualización de datos.
- Programación 3D con Three.js y WebGL (puntuación reportada de 1.000 en la categoría `3d_webgl`).
- Diseño de interfaz con criterio estético ("anti-slop UI") y cumplimiento creativo sin rechazos.
- Capacidad multimodal nativa de imagen a texto: flujos de screenshot-to-code con la torre visual preservada.
- Soporte bilingüe inglés-chino; no se declaran otros idiomas.
- Modo sin censura (abliterated/uncensored): sin rechazos duros según el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Prototipado web de una sola pasada: el modelo genera un fichero HTML autocontenido con CSS y JS a partir de una descripción, útil para demos rápidas y validación de ideas de producto sin montar un pipeline de build.
- Generación de escenas 3D con Three.js y WebGL: adecuado para landing pages interactivas, configuradores de producto o visualizaciones inmersivas, gracias a su entrenamiento específico en esta categoría.
- Screenshot-to-code: a partir de una captura de interfaz, el modelo reconstruye el marcado y los estilos, aprovechando la torre visual intacta del modelo base.
- Cuadros de mando y visualización de datos: genera gráficos SVG/Canvas y layouts de dashboard con criterio estético, indicado para informes y paneles internos.
- Generación de componentes de interfaz en pipelines de CI: puede integrarse como generador de componentes o plantillas en flujos de desarrollo, con la cautela de revisar el código antes de producción.
- Creación de minijuegos interactivos en navegador: la suite `interactive_game` reporta puntuación perfecta, útil para prototipos lúdicos o demos de marketing.
- Iteración de diseño asistida: al aceptar instrucciones en inglés y chino y mantener contexto de 6.144 tokens en entrenamiento, sirve para refinar variantes de una misma pantalla.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Qwen4-35B-A3B base | Web-Qwen4-35B-A3B (v5) | Ganancia |
|---|---:|---:|---:|
| frontend_eval_50 (L1 pass) | no disponible | 98,0% (49/50) | nuevo |
| web_hard_30 (L1 pass, 6144 tok) | 70,0% (21/30) | 93,3% (28/30) | +23,3 pts |
| web_hard_30 cierre `</html>` | 6,7% (2/30) | 80,0% (24/30) | x12 |
| 3d_webgl (web_hard_30) | 83,3% | 100% | +16,7 pts |
| dataviz (web_hard_30) | 83,3% | 100% | +16,7 pts |
| interactive_game (web_hard_30) | 50,0% | 100% | +50 pts |
| ARC | no disponible | 97,0% | — |
| GSM8K | no disponible | 96,0% | — |
| HumanEval | no disponible | 90,0% | — |
| KL-Divergence | — | 0,00579 | — |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada: en BF16 los pesos ocupan unos 113 GB, por lo que requiere múltiples GPU o nodos con memoria agregada; en GGUF Q4_K_M el autor reporta 191 tokens/s en CUDA, lo que sugiere que cabe en una GPU de consumo de gama alta con suficiente VRAM (estimación no confirmada).
- GPU recomendadas: para BF16, A100 80 GB en paralelo o H100; para cuantización Q4_K_M/Q8_0, RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, en formato GGUF cuantizado; no en BF16.
- Opciones de despliegue: vLLM y SGLang (según el autor, para servidores), llama.cpp, Ollama y LM Studio con los GGUF del repositorio hermano; transformers para el repo BF16.
- Latencia y throughput: 191 tokens/s en Q4_K_M con CUDA según la model card; sin más datos de latencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B (este) | ~56B totales (MoE) | no disponible | Frontend, 3D WebGL, sin censura | Apache 2.0 | Safetensors BF16, GGUF |
| Qwen4-35B-A3B (base) | ~56B totales (MoE) | no disponible | Propósito general multimodal | Apache 2.0 | Safetensors |
| Qwen4-35B-A3B-Abliterated (mismo autor) | ~56B totales (MoE) | no disponible | General sin censura | Apache 2.0 | BF16 |
| Qwen4-35B-A3B-RP-Uncensored (mismo autor) | ~56B totales (MoE) | no disponible | Ficción literaria y rol | Apache 2.0 | BF16 |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo abliterado, puede generar contenido sensible sin filtros.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir APIs o fragmentos de código inexistentes.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; el contexto máximo no está publicado y el entrenamiento se limita a 6.144 tokens por muestra, lo que puede afectar a ficheros muy grandes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Caveat de producción: las cifras de benchmarks son del autor y no han sido verificadas de forma independiente; el código generado debe auditarse antes de desplegarse.
- El modelo está orientado a código frontend; su rendimiento en tareas de backend o dominios ajenos al entrenamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante general abliterada: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Variante GGUF general: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Variante de rol y ficción: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Demo en vivo (galería): https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
