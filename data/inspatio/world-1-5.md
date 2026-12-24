# inspatio/world-1.5

## Resumen

InSpatio-World 1.5 es un modelo generativo de vídeo en el mundo (world model) desarrollado por inspatio, distribuido en Hugging Face como un único checkpoint safetensors (`InSpatio-World-1.5-1.3B.safetensors`) de 5,7 GB. Resuelve la tarea de generación de vídeo condicionada a trayectorias de cámara y controles de profundidad, es decir, sintetizar secuencias visuales coherentes a partir de texto y de la trayectoria deseada de la cámara, con conciencia geométrica del entorno.

La model card es deliberadamente mínima: no detalla arquitectura interna, idiomas ni contexto. Sin embargo, la ruta de integración con Wan2.1-T2V-1.3B y Depth Anything 3 (DA3NESTED-GIANT-LARGE) indica una arquitectura bimodal: un backbone generativo de vídeo (Wan2.1 1.3B de 13 mil millones de parámetros, en formato diffusers) y un estimador de profundidad monocular de terceros que actúa como controlador geométrico. El nombre `1.3B` sugiere un modelo base del orden de 1,3 mil millones de parámetros.

Es relevante ahora por la licencia Apache 2.0 de los pesos y el código, que permite uso comercial con atribución, frente a la mayoría de modelos de vídeo de gran tamaño bajo licencias restrictivas, y por su tamaño reducido (5,7 GB), que abre la inferencia a GPUs de gama alta para consumidores y a setups en la nube de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de vídeo condicionado por profundidad y trayectoria de cámara, sobre Wan2.1-T2V-1.3B (diffusion transformer) y Depth Anything 3 |
| Parametros totales | No disponible con detalle; el nombre del checkpoint indica del orden de 1,3 B (la base Wan2.1-T2V-1.3B se asocia a ~13 B en su denominación comercial, dato no confirmado en la card) |
| Parametros activos | No aplica (no se identifica como MoE) |
| Longitud de contexto | No disponible (modelo espacial, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada de texto depende de Wan2.1; la card no la documenta) |
| Licencia | Apache 2.0 (pesos y código); componentes de terceros bajo sus licencias |
| Formato de pesos | safetensors (archivo único `InSpatio-World-1.5-1.3B.safetensors`) |

## Arquitectura y entrenamiento

No hay información publicada en la model card sobre la arquitectura de red, la composición del dataset ni el proceso de entrenamiento (número de tokens, número de episodios, duración de vídeo, RLHF/DPO, etc.). Lo único deducible de la card es que el modelo combina el generador Wan2.1-T2V-1.3B con el módulo Depth Anything 3, ambos con sus propias licencias, y que la inferencia se ejecuta desde el repositorio de GitHub `inspatio/inspatio-world-v1.5`, no desde la página de Hugging Face.

Por los enlaces suministrados, el modelo se concibe como un world model controlable: acepta una trayectoria de cámara y una representación de profundidad como condicionantes, lo que lo orienta a la síntesis de entornos navegables de forma coherente (cámaras en primera persona, panoramas, vuelos, etc.). No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo condicionada a texto (a través del backbone Wan2.1-T2V-1.3B).
- Control de trayectoria de cámara: permite especificar el movimiento de la cámara para explorar un entorno sintetizado.
- Condicionamiento y estimación de profundidad: integra Depth Anything 3 para mantener coherencia geométrica y de escala.
- Generación de entornos navegables (world modeling): útil para simular vistas de un espacio a partir de un frame o descripción.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (la entrada de texto depende de Wan2.1; no documentado).
- Modo thinking: no disponible.
- Salida de vídeo en formato de píxeles; resolución, duración y fps no documentados en la card.

## Casos de uso

- Creación de vídeo de mundo (world model) para prototipado de entornos: el modelo sintetiza vistas coherentes a partir de una trayectoria de cámara y una señal de profundidad, útil para previsualizar recorridos de una escena 3D antes de construirla.
- Generación de clips cinemáticos con control de cámara: productoras y creadores pueden especificar texturas vía texto y movimientos de cámara vía trayectoria, reduciendo la iteración manual en previsualizaciones.
- Simuladores y gemelo digital: generación de realidad aumentada/entornos sintéticos para entrenar agentes robóticos o de conducción, aprovechando la coherencia de profundidad que aporta Depth Anything 3.
- Sector inmobiliario y turismo virtual: crear recorridos navegables de interiores o lugares a partir de un frame inicial y una ruta de cámara, con bajo coste de renderizado.
- Experimentación académica en world models: el tamaño (5,7 GB) y la licencia Apache 2.0 facilitan el fine-tuning y la comparación frente a modelos propietarios.
- Inferencia de bajo coste: al pesar 5,7 GB, puede servirse en instancias de GPU de una sola tarjeta con 24 GB de VRAM o escalarse en la nube con coste reducido.
- Postproducción y visualefectos: combinación con paneles de imagen para generar planos de cámara de relleno o de previz en pipelines de efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta FVD, PSNR, SSIM ni métricas de calidad perceptual para InSpatio-World 1.5, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP16/BF16: del orden de 6-8 GB para los pesos del checkpoint (5,7 GB) más el street overhead de activaciones, a confirmar con los scripts de inferencia del repositorio.
- Con cuantización a 8 bits: ~3-4 GB; a 4 bits: ~2-3 GB (no documentado oficialmente).
- GPU recomendadas: no disponibles desde la card; por tamaño del checkpoint, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) son suficientes a FP16; un A100 o H100 no son necesarios dado el tamaño, pero pueden usarse para procesamiento por lotes.
- Cabe en GPU de consumidor: sí, por el volumen del checkpoint (5,7 GB), aunque las activaciones del pipeline de vídeo (frames por secuencia) pueden elevar la demanda.
- Opciones de despliegue: inferencia mediante el código del repositorio de GitHub (`inspatio/inspatio-world-v1.5`), que integra Wan2.1-T2V-1.3B (compatible con diffusers) y Depth Anything 3. No hay configuración documentada para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración de vídeo | Licencia | Disponibilidad |
|---|---|---|---|---|
| InSpatio-World 1.5 | ~1,3 B (checkpoint 5,7 GB) | No disponible | Apache 2.0 (pesos y código; terceros con sus licencias) | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B | 1,3 B (nombre comercial; ~13 B base) | No disponible en esta ficha | Apache 2.0 | Hugging Face (Wan-AI) |
| Depth Anything 3 (DA3NESTED-GIANT-LARGE) | No disponible | No aplica (modelo de profundidad) | Licencia propia del proyecto | Hugging Face (depth-anything) |

La comparativa con alternativas de world modeling (por ejemplo, modelos de vídeo mundo de Meta, Google o NVIDIA) no es posible con los datos proporcionados; la card no ofrece datos de rendimiento ni descripción del dataset que permitan contraponerlos.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta idiomas, resolución, duración de las secuencias, fps ni procedimiento de entrenamiento, lo que dificulta reproducir o evaluar el modelo.
- No hay benchmarks publicados: el rendimiento frente a alternativas no puede verificarse con evidencia en este momento.
- Riesgo de alucinación visual (inconsistencias geométricas, colapso de la cámara o deriva de profundidad en secuencias largas): propio de los modelos generativos de vídeo, y no cuantificado por el autor.
- Sesgos: no se informa de la composición del dataset, por lo que no puede descartar sesgos demográficos, culturales o de escena.
- Licencia: los pesos y el código son Apache 2.0 (uso comercial permitido con atribución); sin embargo, Wan2.1 y Depth Anything 3 tienen licencias independientes que hay que revisar antes de distribuir derivados.
- La inferencia no está integrada en la página de Hugging Face: requiere clonar el repositorio de GitHub y gestionar dependencias (modelos de terceros, pesos de Depth Anything 3).
- No hay garantía de que la versión 1.5 sea retrocompatible con scripts de la 1.0; la API no está documentada en la card.

## Enlaces

- Hugging Face: https://huggingface.co/inspatio/world-1.5
- Repositorio GitHub: https://github.com/inspatio/inspatio-world-v1.5
- Licencia: https://huggingface.co/inspatio/world-1.5/blob/main/LICENSE
- Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Depth Anything 3 (DA3NESTED-GIANT-LARGE): https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE
