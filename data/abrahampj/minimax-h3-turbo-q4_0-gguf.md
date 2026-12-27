# AbrahamPJ/minimax-h3-turbo-q4_0-gguf

## Resumen

AbrahamPJ/minimax-h3-turbo-q4_0-gguf es una conversión cuantizada en GGUF Q4_0 del modelo de vídeo MiniMax H3, con el LoRA turbo de 4 pasos de lightx2v (v1.3) fusionado en los pesos. Lo publica el desarrollador AbrahamPJ para alimentar la ruta Hexagon NPU de Nightmare Mobile, una aplicación de generación de imagen y vídeo en dispositivo para Android. El modelo produce clips con audio a partir de texto o de una imagen inicial, siguiendo la pipeline image-to-video declarada en Hugging Face.

El fichero pesa 11.564.176.320 bytes (unos 11,56 GB) e incluye un único GGUF, `h3_turbo_4step_v13_q4_0.gguf`, en el que las 208 matrices grandes de las capas de atención y MLP se guardan en Q4_0 y el resto de tensores en F32. No es un lanzamiento upstream: se construye a partir del checkpoint podado en bf16 de Comfy-Org/MiniMax-H3 y del LoRA de lightx2v, fusionado con alpha 8 y rango 128.

Es relevante porque demuestra que un modelo de vídeo con audio de escala industrial puede reducirse a un tamaño manejable para NPUs de móviles, a costa de perder calidad y de una licencia restrictiva: la MiniMax H3 Community License excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMax H3 (modelo de vídeo con audio); detalles internos no disponibles |
| Parámetros totales | no disponible (el GGUF ocupa 11.564.176.320 bytes) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 en 208 matrices de atención y MLP; resto de tensores en F32 |
| Idiomas soportados | no disponibles (el prompt estructurado de ejemplo incluye voz en inglés) |
| Licencia | minimax-h3-community (MiniMax H3 Community License Agreement) |
| Formato de pesos | GGUF (`h3_turbo_4step_v13_q4_0.gguf`) |
| Librería declarada | minimax-h3 |
| Pipeline | image-to-video (también texto a vídeo con audio) |
| Modelo base | MiniMaxAI/MiniMax-H3, lightx2v/Minimax-h3-Turbo |
| Tamaño del fichero | 11.564.176.320 B |
| SHA-256 | `43b79aea0b24087b420ff2def959d723334bc9edf05a3c27d532a572c62c2571` |
| Pasos de muestreo recomendados | 4 |
| Sampler | Euler |
| CFG | 1 |
| Video shift | 6 (obligatorio; el 12 habitual de MiniMax H3 no es correcto) |
| Sound shift | 3 |

## Arquitectura y entrenamiento

La ficha del autor no documenta la arquitectura interna de MiniMax H3 (dimensiones, profundidad, mecanismos de atención, codificadores de vídeo y audio). Lo que sí se detalla es el proceso de construcción de este fichero concreto: parte de `minimax_h3_fl2va_pruned_bf16.safetensors` de Comfy-Org/MiniMax-H3 (revisión `7361244d`), le fusiona el LoRA `minimax_h3_fl2v_turbo_4step_v1.3_768p_comfyui_bf16.safetensors` de lightx2v/Minimax-h3-Turbo (revisión `ff0edf44`) con su propia fuerza (alpha 8, rango 128) y cuantiza a Q4_0 las 208 matrices grandes de atención y MLP, dejando el resto en F32.

El LoRA turbo reduce la generación a 4 pasos con CFG 1, lo que abarata mucho tanto el coste computacional como la latencia, algo crítico en ejecución sobre NPU móvil. Para el codificador de texto, la aplicación usa Qwen3-VL-4B con la proyección ClipProj de NicoLab28 en lugar del codificador de 32B de H3, y el modelo requiere los VAE de vídeo y de audio propios de H3. No hay datos públicos sobre tokens de entrenamiento, composición del dataset, RLHF o DPO, ni sobre innovaciones de decodificación especulativa.

## Capacidades

- Generación de texto a vídeo con audio integrado (sonido, voz y música).
- Generación de vídeo a partir de una imagen inicial (pipeline image-to-video declarada).
- Síntesis de voz dentro del vídeo mediante el prompt estructurado, con diálogo anotado como `<d>[English] ...</d>`.
- Generación de paisaje sonoro y pista musical a partir del prompt.
- Salida de vídeo y audio en una sola pasada con 4 pasos de muestreo y CFG 1.
- Ejecución optimizada para la ruta Hexagon NPU de Android a través de la app Nightmare Mobile.
- Prompt estructurado (definiciones de sujeto, resumen, descripción detallada, paisaje sonoro, música) como formato esperado.

## Casos de uso

- Generación de anuncios cortos para móvil: con 4 pasos y CFG 1 el modelo puede producir clips con voz y música directamente en el dispositivo, útil para prototipado rápido de creatividades sin depender de la nube.
- Edición de imagen a vídeo para redes sociales: a partir de una foto de producto o paisaje, se genera un clip animado con sonido, escenario típico de aplicaciones de edición para consumidores.
- Prototipado de previsualizaciones de guion: el prompt estructurado permite describir sujetos, escenas, sonido y música, de modo que un guion breve se convierte en una escena de vídeo con audio para revisión interna.
- Pruebas de concepto de aplicaciones Android on-device: sirve como banco de pruebas para desarrolladores que quieran integrar generación de vídeo con audio en apps sin backends en la nube, siempre dentro del territorio permitido por la licencia.
- Creación de escenas de animación para juegos o prototipos interactivos: genera clips breves con diálogo y ambiente a partir de una imagen de referencia del personaje o del entorno.
- Evaluación de cuantización para modelos multimodales de vídeo: el Q4_0 sirve para medir el impacto de la cuantización agresiva frente al bf16 original de Comfy-Org, en términos de fidelidad de rostros, sincronía de audio y coherencia temporal.
- Demos educativas de generación multimedia en dispositivos de gama alta: muestra el estado de la inferencia local de modelos de vídeo y audio en NPUs móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF pesa 11,56 GB, así que la inferencia completa requiere en torno a 12-13 GB de memoria de vídeo o memoria unificada, más los VAE de vídeo y audio y el codificador de texto Qwen3-VL-4B con la proyección ClipProj.
- GPU recomendadas: no hay datos aportados por el autor. Por tamaño, encaja en GPUs de 24 GB o más (RTX 4090, RTX 3090), y en tarjetas profesionales como A100 o H100 si se busca mayor throughput.
- GPU de consumo: puede caber en consumer GPU de gama alta con 16-24 GB (RTX 4080, RTX 4090, RTX 3090), siempre que el runtime GGUF soporte el modelo. No cabe en GPUs de menos de 12 GB.
- Despliegue: el destino principal es la ruta Hexagon NPU de Nightmare Mobile (Android). El runtime GGUF concreto no está especificado en la ficha, por lo que no se puede confirmar compatibilidad directa con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles. El uso de 4 pasos y CFG 1 reduce el coste frente a los 12 pasos típicos de H3, pero no hay mediciones publicadas.
- Dependencias obligatorias: VAE de vídeo y de audio de H3, y codificador de texto (Qwen3-VL-4B + ClipProj en la app).

## Comparativa con modelos similares

| Modelo | Formato y tamaño | Pasos / licencia | Disponibilidad |
|---|---|---|---|
| AbrahamPJ/minimax-h3-turbo-q4_0-gguf | GGUF Q4_0, 11,56 GB, LoRA turbo fusionado | 4 pasos, CFG 1, licencia minimax-h3-community | Hugging Face, uso restringido por territorio |
| MiniMaxAI/MiniMax-H3 | Pesos upstream, tamaño no disponible | No disponible | Hugging Face, licencia minimax-h3-community |
| lightx2v/Minimax-h3-Turbo | LoRA bf16 (adaptador, no modelo completo) | 4 pasos (v1.3, 768p) | Hugging Face, misma familia de licencia |
| Comfy-Org/MiniMax-H3 | Safetensors bf16 podado (`fl2va_pruned_bf16`) | No disponible | Hugging Face, formato pensado para ComfyUI |

No hay benchmarks públicos comparativos entre estas variantes en la información disponible. La diferencia principal entre la versión de AbrahamPJ y el upstream es el formato (GGUF Q4_0 frente a safetensors bf16), el tamaño reducido y la fusión del LoRA turbo, orientada a ejecución móvil.

## Limitaciones y advertencias

- Restricción territorial grave: la licencia no cubre la Unión Europea, el Reino Unido, Corea del Sur ni Estados Unidos; el autor pide explícitamente no descargar ni usar el fichero en esos territorios. Para lectores en España, el uso en producción no está permitido.
- Restricciones de uso adicionales: el contenido compartido públicamente debe marcarse como generado por máquina y las salidas no pueden usarse para mejorar otros modelos de IA (secciones V y Exhibit A de la licencia).
- Limitación de calidad conocida: los rostros muy pequeños, como en una calle concurrida, a menudo salen mal.
- La cuantización Q4_0 en 208 matrices introduce pérdida de calidad frente al bf16 original; no hay mediciones publicadas del impacto.
- El ajuste de parámetros es delicado: con video shift 6 (no 12), sound shift 3, Euler, 4 pasos y CFG 1. Usar los valores habituales de H3 degrada el resultado.
- Requiere el prompt estructurado específico de H3 y los VAE de vídeo y audio de H3; no funciona como un text-to-video genérico sin esas piezas.
- El codificador de texto de la app (Qwen3-VL-4B + ClipProj) sustituye al de 32B de H3, lo que puede degradar la fidelidad al prompt en casos complejos.
- El idioma de la voz de ejemplo es inglés; no hay información sobre soporte de español u otros idiomas.
- Riesgo de alucinación visual y de audio inherente a modelos generativos: artefactos, rostros deformes, sincronía imperfecta entre voz y labios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no hay aval de MiniMax, lightx2v ni Comfy-Org.
- No hay datos de seguridad, filtrado de contenido ni evaluación de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbrahamPJ/minimax-h3-turbo-q4_0-gguf
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA lightx2v/Minimax-h3-Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Checkpoint Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Proyección ClipProj de NicoLab28: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Aplicación Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face (MiniMax H3 Community License Agreement)
