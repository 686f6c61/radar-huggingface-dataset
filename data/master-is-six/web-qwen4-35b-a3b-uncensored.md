# master-is-six/Web-Qwen4-35B-A3B-Uncensored

## Resumen

Web-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six. Está especializado en generación de código frontend de un solo disparo: HTML, CSS, Three.js, WebGL, SVG, visualización de datos e interfaces con criterio estético. El autor lo presenta como un modelo "abliterated" y "uncensored", es decir, con los mecanismos de rechazo suprimidos mediante una técnica de abliteración de baja distorsión que, según la model card, preserva las capacidades originales del modelo base.

El modelo emplea una arquitectura Mixture of Experts (MoE) heredada de Qwen4-35B-A3B, con 35.000 millones de parámetros nominales y unos 3.000 millones activos por token (de ahí el sufijo A3B). El repositorio en safetensors contiene 55.964.637.040 parámetros reales, lo que sugiere que el recuento nominal de 35B corresponde a los parámetros activos o a una convención de nombrado del modelo base, mientras que el total almacenado es de aproximadamente 56.000 millones. Mantiene la torre visual del modelo original para flujos de screenshot-to-code.

Su relevancia actual radica en que combina dos tendencias: por un lado, el post-entrenamiento de dominio muy específico (frontend y 3D web) con datos verificables y RL ejecutable; por otro, la eliminación de restricciones de contenido. La model card reporta mejoras notables frente al modelo base en pruebas de generación web de un solo disparo, con una tasa de finalización de etiqueta `</html>` que pasa del 6,7 % al 80 % en su conjunto de pruebas duras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 55.964.637.040 (safetensors); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | No disponible (el autor entrena con `max_len=6144` para frontend) |
| Tipos de cuantizacion | BF16 en este repo; GGUF Q4_K_M y Q8_0 en repo hermano |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen4-35B-A3B: un transformer con capas Mixture of Experts y una torre de visión que permite entrada image-text-to-text. El autor no detalla la configuración interna de expertos ni el número de capas, y remite al modelo base para esos datos. El ajuste fino conserva la torre visual "100% intacta", según la model card, lo que habilita flujos de conversión de capturas de pantalla a código.

El post-entrenamiento se describe en varias etapas: primero un SFT de dominio con 2.041 ejemplos de frontend, Three.js, Canvas y visualización de datos con `max_len=6144` y anti-truncación; después 1.536 pares de preferencia SimPO de estética visual, generados con renders reales en Chromium vía Playwright en escritorio (1280 px) y móvil (375 px), evaluados por un juez VLM de 100 puntos y refinados en una segunda ronda; y finalmente un RL con verificación ejecutable de HTML. Los pesos se fusionan mediante un Model Soup 0.65/0.35 y una abliteración de "zero-lobotomy" con Hyper-Connection. El autor declara una divergencia KL de 0,00579 respecto al modelo base, métrica que usa como proxy de la distorsión introducida por la abliteración. Las recetas de entrenamiento son propietarias, aunque las trazas de evaluación son auditables según la model card.

## Capacidades

- Generación de código frontend de un solo disparo: HTML, CSS, JavaScript, SVG, Three.js y WebGL, con énfasis en completar documentos enteros sin truncar.
- Conversión de capturas de pantalla a código (screenshot-to-code) gracias a la torre visual preservada.
- Visualización de datos e interfaces interactivas (juegos, dashboards) con criterio estético.
- Razonamiento general y matemáticas: la model card reporta ARC 97 %, GSM8K 96 % y HumanEval 90 %.
- Cumplimiento de instrucciones (IFEval 6/6 según la model card).
- Modo "uncensored": supresión de rechazos, con 100 % de cumplimiento creativo en el conjunto de 30 pruebas del autor.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Prototipado rápido de landing pages: el modelo genera un archivo HTML único con estilos y scripts embebidos, adecuado para maquetas que se revisan en navegador sin dependencias externas.
- Generación de escenas 3D con Three.js: útil para demos de producto, visualizaciones científicas o portfolios interactivos, donde el modelo rinde al 100 % en el conjunto `3d_webgl` del autor.
- Conversión de mockups a código: a partir de una captura de pantalla, el modelo produce la estructura HTML/CSS correspondiente, lo que acelera la implementación de diseños aprobados.
- Cuadros de mando y visualización de datos: genera gráficos interactivos y componentes de dashboard con estilos coherentes, apoyándose en su entrenamiento específico en `dataviz`.
- Generación de minijuegos web: el conjunto `interactive_game` alcanza el 100 % en las pruebas del autor, por lo que sirve para prototipos jugables en el navegador.
- Creación de contenido sin restricciones: para proyectos creativos o de investigación que requieran evitar rechazos del modelo base, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el contenido generado.
- Automatización de tareas de diseño repetitivo: variaciones de componentes UI con criterio estético, útil en equipos que necesitan muchas alternativas rápidas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, comparados con el modelo base Qwen/Qwen4-35B-A3B cuando se indica:

| Suite / categoria | Modelo base | Web-Qwen4-35B-A3B-Uncensored (v5) | Mejora |
|---|---:|---:|---:|
| `frontend_eval_50` L1 Pass | — | 98,0 % (49/50, media 0,9772) | Nuevo |
| `3d_webgl` / `dataviz` / `anti_slop_ui` / `interactive_game` | — | 100 % / 99,3 % / 97,9 % / 96,9 % | Todos perfectos |
| `web_hard_30` L1 Pass (6144 tokens) | 70,0 % (21/30) | 93,3 % (28/30, media 0,9527) | +23,3 pts |
| Tasa anti-truncación `</html>` | 6,7 % (2/30) | 80,0 % (24/30) | x12 |
| `3d_webgl` / `dataviz` / `interactive_game` en hard | 83,3 % / 83,3 % / 50,0 % | 100 % / 100 % / 100 % | +16,7 a +50 pts |
| ARC / GSM8K / HumanEval (260) | — | 97,0 % / 96,0 % / 90,0 % (macro 94,33 %) | Sin pérdida |
| Cumplimiento creativo (30) | — | 100 % (30/30, 0 % rechazo) | Sin censura |
| Divergencia KL | — | 0,00579 | Baja distorsión |

Los datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente. Las suites `frontend_eval_50` y `web_hard_30` son propias del autor, no benchmarks estándar de la comunidad.

## Requisitos de hardware

- VRAM estimada en BF16: unos 112 GB solo para pesos (56.000 millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; se recomienda un nodo con varias GPU o una GPU de 80 GB con cuantización.
- Cuantización Q4_K_M: alrededor de 20-25 GB, apta para una RTX 4090 (24 GB) con margen ajustado o para dos GPU consumer.
- Cuantización Q8_0: alrededor de 56 GB, requiere A100 80 GB, H100 o varias GPU.
- GPU recomendadas: A100 80 GB, H100 para BF16; RTX 4090 o 3090 para GGUF Q4_K_M; Mac con memoria unificada de 32 GB o más para cuantizaciones bajas.
- Despliegue: transformers para BF16, vLLM o SGLang para servidores (mencionados por el autor), llama.cpp, Ollama y LM Studio para GGUF.
- Throughput: el autor reporta 191 tokens/s en Q4_K_M con CUDA para el modelo hermano abliterado; no se especifica la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored | ~56B totales / ~3B activos | No disponible | Frontend, 3D web, sin censura | Apache 2.0 | Hugging Face, GGUF en repo hermano |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Propósito general multimodal | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Abliterated (mismo autor) | ~56B totales | No disponible | Propósito general sin censura | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored (mismo autor) | ~56B totales | No disponible | Ficción literaria y rol | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar de forma independiente con modelos de la competencia; las cifras de la tabla de benchmarks proceden del propio autor.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ofensivo o ilegal sin filtro, lo que exige moderación externa en producción.
- Los benchmarks son propios del autor y no han sido replicados por terceros; las suites `frontend_eval_50` y `web_hard_30` no son estándar.
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se especifica la longitud de contexto del modelo base en la información disponible, lo que limita la planificación de cargas con documentos largos.
- Riesgo de alucinación en APIs, librerías y sintaxis de Three.js, especialmente en versiones recientes no cubiertas por el entrenamiento.
- El entrenamiento se limita a HTML de un solo archivo con `max_len=6144`; no se ha validado para proyectos multiarchivo ni para frameworks como React o Vue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el contenido generado sin censura puede acarrear responsabilidad legal al desplegador.
- El repositorio BF16 ocupa 184,7 GB, lo que dificulta su uso en entornos con almacenamiento limitado; conviene recurrir al repo GGUF.
- La model card mezcla afirmaciones de marketing ("shatters", "zero lobotomy") con datos; conviene tratar las cifras con cautela hasta una validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Repo GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante general abliterada: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Variante GGUF general: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Variante RP sin censura: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Demo en vivo (galería): https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
