# DiffSynth-Studio/Diffutoon-2

## Resumen

Diffutoon-2 es un modelo de estilizacion de video que convierte grabaciones reales en animacion estilo anime, desarrollado por DiffSynth-Studio. No es un modelo base independiente, sino un conjunto de dos ramas ControlNet (line-art y color) que se montan sobre el modelo de video MiniMax-H3 FL2VA, que aporta el text encoder, el DiT, los VAE de video/audio y el procesador. El metodo es relevante porque mantiene la estructura, el movimiento y la iluminacion del video original mientras el modelo base renderiza el aspecto cel-shaded; las dos ramas ControlNet anaden control estructural y cromatico sobre esa generacion.

Para clips largos, la inferencia utiliza una estrategia de ventana deslizante con un "clean latent pin" de 5 frames / 2 latentes, lo que permite transiciones continuas entre ventanas sin depender de keyframes FL2VA. El repositorio pesa 36,7 GB e incluye los pesos safetensors de ambas ramas, pero el pipeline de despliegue completo demanda ademas MiniMax-H3 FL2VA y un Turbo LoRA de `lightx2v/Minimax-h3-Turbo` para inferencia en 4 pasos a 768p en bf16. El modelo se publica bajo licencia "other" y la informacion disponible no detalla su arquitectura interna ni sus parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet de doble rama (line-art y color) sobre DiT de video MiniMax-H3 FL2VA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante con pin de 5 frames / 2 latentes) |
| Tipos de cuantizacion | no disponible (la model card menciona Turbo LoRA en bf16 y una variante de inferencia para baja VRAM) |
| Idiomas soportados | no disponibles (la accion del modelo es visual, no textual) |
| Licencia | other |
| Formato de pesos | safetensors (`line-art_module.safetensors`, `color_module.safetensors`) |

## Arquitectura y entrenamiento

Diffutoon-2 se compone de dos modulos ControlNet que condicionan al modelo de video MiniMax-H3 FL2VA. La rama line-art preserva la disposicion estructural y los contornos del video fuente; la rama color transfiere color e iluminacion a partir de una copia del video fuente con desenfoque gaussiano. El modelo base, un DiT de video con VAE de video y audio, es el encargado de sintetizar la apariencia de anime cel-shaded, mientras las dos ramas mantienen coherencia de movimiento y layout con la entrada.

Para videos largos, la inferencia aplica una ventana deslizante con clean latent pin (5 frames / 2 latentes), disenada para asegurar transiciones continuas entre ventanas sin usar keyframes FL2VA. El pipeline de ejecucion requiere ademas la tuberia MiniMax-H3 FL2VA completa (text encoder, DiT, VAE de video/audio y procesador) y el Turbo LoRA `minimax_h3_fl2v_turbo_4step_v1.0_768p_bf16.safetensors` del repositorio `lightx2v/Minimax-h3-Turbo`, que habilita inferencia en 4 pasos a resolucion 768p. La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens o imagenes, ni si hubo RLHF/DPO.

## Capacidades

- Estilizacion de video real a anime cel-shaded con coherencia temporal.
- Control estructural mediante line-art ControlNet (layout y contornos del video original).
- Control de color e iluminacion mediante Color ControlNet guiado por desenfoque gaussiano de la fuente.
- Procesamiento de clips largos mediante ventana deslizante con continuidad entre ventanas.
- Inferencia acelerada en 4 pasos a 768p con el Turbo LoRA de MiniMax-H3.
- Variante de inferencia optimizada para entornos con VRAM limitada.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling o agentes: es exclusivamente un modelo de generacion y edicion visual a partir de video.

## Casos de uso

- Postproduccion de cortometrajes y series: aplicar el pipeline sobre clips largos usando la ventana deslizante con clean latent pin, de modo que las transiciones entre tramos no generen saltos visuales.
- Prototipado rapido de secuencias anime a partir de material real de rodaje: usar la rama line-art para conservar encuadres y movimiento de los actores mientras el modelo base reestiliza la imagen.
- Generacion de contenido para redes sociales: procesar videos cortos en 768p con el Turbo LoRA en 4 pasos para reducir el coste de inferencia por clip.
- Investigacion en control de video generativo: comparar el efecto de las ramas line-art y color midiendo la fidelidad estructural y cromatica frente al video fuente.
- Creacion de storyboards estilizados: pasar grabaciones de referencia a traves de las ramas ControlNet para obtener variantes visuales coherentes con la composicion original.
- Desarrollo de herramientas de edicion en tragmento web: la variante `model_inference_low_vram` permite ejecutar el pipeline en entornos con GPU de menor capacidad para pruebas y demostraciones.
- Flujos de trabajo con audio: al montar sobre MiniMax-H3 FL2VA, que incluye VAE de audio, se puede emplear el pipeline completo en escenarios donde el modelo base del video tambien gestiona audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el repositorio ocupa 36,7 GB y la model card ofrece una ruta de inferencia especifica de baja VRAM (`model_inference_low_vram/MiniMax-H3-Diffutoon-2.py`).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; la existencia de una variante de baja VRAM sugiere que la ejecucion estandar puede superar la capacidad de tarjetas consumer, pero no se aporta el dato concreto.
- Opciones de despliegue: DiffSynth-Studio (instalacion desde el repositorio GitHub con `pip install -e .`); no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se indica que el Turbo LoRA permite inferencia en 4 pasos a 768p, lo que reduce el numero de pasos frente a una inferencia estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffutoon-2 | no disponible | Ventana deslizante con pin de 5 frames / 2 latentes | Sin benchmarks publicados | other | Hugging Face, ModelScope |
| Alternativas de estilizacion de video con ControlNet | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia "other" no detalla las condiciones de uso comercial; es necesario revisar el texto completo de la licencia antes de produccion.
- No hay benchmarks publicados, por lo que no se puede cuantificar la fidelidad frente a videos fuente sin pruebas propias.
- El modelo depende de MiniMax-H3 FL2VA y del Turbo LoRA de `lightx2v/Minimax-h3-Turbo`; no es autonomo y cualquier cambio en esos componentes puede afectar al resultado.
- No se documenta la composicion del entrenamiento, por lo que se desconocen sesgos sobre tipo de personas, animales o escenas presentes en el material mostrado.
- No hay informacion sobre severidad de artefactos o alucinacion visual en condiciones de compresion o baja calidad del video fuente.
- Sin documentacion de uso commercial permitida ni de restricciones de atribucion, el uso en produccion requiere verificacion legal.
- No dispone de datos sobre idiomas ni de capacidades textuales: su evaluacion no debe realizarse como modelo multimodal de texto.
- El repositorio de pesos ocupa 36,7 GB, por lo que el almacenamiento y el ancho de banda en despliegue son un requisito real.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/Diffutoon-2
- GitHub (DiffSynth-Studio): https://github.com/modelscope/DiffSynth-Studio
- ModelScope (Diffutoon-2): https://modelscope.cn/models/DiffSynth-Studio/Diffutoon-2
- ModelScope (MiniMax-H3): https://modelscope.cn/models/MiniMax/MiniMax-H3
- Paper: http://arxiv.org/abs/2611.30945
- Turbo LoRA referenciado: `lightx2v/Minimax-h3-Turbo` (`minimax_h3_fl2v_turbo_4step_v1.0_768p_bf16.safetensors`)
