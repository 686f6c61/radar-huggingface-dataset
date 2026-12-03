# ml-resources/Diffutoon-2

## Resumen

Diffutoon-2 es un modelo de estilización de vídeo que transforma grabaciones reales en animación con acabado anime (cel-shading). No es un modelo de lenguaje ni un generador de vídeo desde cero: es un conjunto de dos módulos ControlNet que se montan sobre el modelo base de vídeo MiniMax-H3 (FL2VA) para conservar la estructura y el color del metraje original mientras el modelo base renderiza la apariencia anime. Lo desarrolla DiffSynth-Studio (ModelScope); el repositorio de Hugging Face es un espejo no oficial de la publicación original en ModelScope.

Técnicamente emplea dos ramas ControlNet complementarias: un módulo de line-art que preserva el trazado y la disposición estructural del vídeo fuente, y un módulo de color que transfiere tonos e iluminación a partir de una copia desenfocada gaussianamente del original. Para clips largos se usa una estrategia de ventana deslizante con un "clean latent pin" de 5 fotogramas (2 latentes), lo que mantiene transiciones continuas entre ventanas sin depender de keyframes FL2VA.

Es relevante ahora porque ofrece una vía de estilización vídeo-a-vídeo con licencia Apache-2.0 y pesos safetensors, integrada en el ecosistema DiffSynth-Studio, lo que facilita su uso en pipelines de producción de animación y posproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet dual (line-art + color) sobre modelo base de vídeo MiniMax-H3 FL2VA (DiT con VAE de vídeo/audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa vídeo por ventanas deslizantes de 5 fotogramas / 2 latentes) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (el LoRA Turbo se ofrece en bf16) |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`line-art_module.safetensors`, `color_module.safetensors`) |

## Arquitectura y entrenamiento

Diffutoon-2 se compone de dos módulos ControlNet que condicionan el modelo base MiniMax-H3 FL2VA. El módulo de line-art inyecta la guía estructural (contornos y layout) del vídeo de entrada, mientras que el módulo de color aporta la información cromática y de iluminación extraída de una versión desenfocada gaussianamente del mismo vídeo. El modelo base, un DiT con VAE de vídeo y audio, es el encargado de generar el aspecto cel-shaded anime. El conjunto requiere además el codificador de texto, el DiT y el VAE de MiniMax-H3, junto con el Turbo LoRA `lightx2v/Minimax-h3-Turbo` (`minimax_h3_fl2v_turbo_4step_v1.0_768p_bf16.safetensors`), que permite inferencia en 4 pasos a 768p.

Para clips largos, la inferencia usa ventana deslizante con un "clean latent pin" de 5 fotogramas (2 latentes), que garantiza continuidad en las fronteras entre ventanas sin recurrir a keyframes FL2VA. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO; esos datos figuran como no disponibles.

## Capacidades

- Estilización vídeo-a-vídeo: convierte metraje real en animación con acabado anime cel-shaded.
- Preservación de estructura: el módulo de line-art mantiene el trazado y la disposición del original.
- Transferencia de color e iluminación: el módulo de color toma las pistas cromáticas de una copia desenfocada del vídeo fuente.
- Consistencia temporal en clips largos mediante ventana deslizante con clean latent pin (5 fotogramas / 2 latentes).
- Inferencia rápida con el Turbo LoRA de 4 pasos a 768p.
- Escenarios demostrados: personas (personajes tipo cat-girl, cochecito de bebé) y animales (koala, mascota).
- No es un modelo de texto: no soporta tool calling, function calling ni razonamiento multi-step.
- Capacidades multilingües y de audio: no disponibles en la información proporcionada.

## Casos de uso

- Producción de animación: estilizar metraje de referencia rodado con actores reales para generar un animatic o previo en estilo anime, aprovechando la preservación de layout del módulo de line-art.
- Posproducción de series y cortos: aplicar un look anime coherente a clips largos mediante la ventana deslizante, que evita saltos entre tramos.
- Publicidad y contenido para redes: convertir vídeo corporativo o de producto en una versión animada atractiva con el módulo de color para mantener la identidad cromática de marca.
- Videojuegos e intermedios: generar cinemáticas o transiciones con estética anime a partir de capturas de movimiento reales.
- Educación y divulgación: transformar grabaciones de clase o demostraciones en piezas animadas más ligeras y llamativas, conservando la estructura visual del original.
- Prototipado creativo: iterar rápidamente sobre estilo con el Turbo LoRA de 4 pasos a 768p para evaluar direcciones artísticas antes de una producción completa.
- Restauración estilizada de archivo: reconvertir material histórico o de baja calidad en una versión anime manteniendo el encuadre y el color original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; el repositorio ocupa 36,7 GB y requiere además el modelo base MiniMax-H3 completo (codificador de texto, DiT, VAE de vídeo/audio y procesador) más el Turbo LoRA.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del conjunto se espera necesario un acelerador de gama alta (A100/H100) para la ruta estándar.
- Existe un script específico para entornos con VRAM limitada: `examples/minimax_h3/model_inference_low_vram/MiniMax-H3-Diffutoon-2.py`.
- Cabe en GPU de consumo: no disponible; la ruta de bajo VRAM puede hacerlo viable en algunas GPUs de consumo, pero no se especifican modelos ni cifras.
- Opciones de despliegue: DiffSynth-Studio (instalación desde rama o pull request con soporte Diffutoon-2), ejecutando `examples/minimax_h3/model_inference/MiniMax-H3-Diffutoon-2.py`.
- Latencia y throughput: no disponibles; el Turbo LoRA permite 4 pasos a 768p, pero no se publican tiempos.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de estilización vídeo-a-vídeo que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un espejo no oficial: el repositorio de Hugging Face no es una publicación oficial de DiffSynth-Studio/ModelScope; los pesos no se modifican y la licencia se mantiene (Apache-2.0).
- Dependencia del modelo base: requiere MiniMax-H3 FL2VA y el Turbo LoRA de lightx2v, lo que eleva el coste de despliegue y el espacio en disco.
- Soporte de inferencia en evolución: el código de DiffSynth-Studio debe instalarse desde una rama o pull request que incluya Diffutoon-2, por lo que la API puede cambiar.
- Sin datos de sesgos, alucinación o robustez: no disponibles en la información proporcionada.
- Limitaciones de idioma: no aplica como modelo de texto, pero no se documentan restricciones idiomáticas.
- Uso comercial: permitido por Apache-2.0, aunque conviene revisar la licencia del modelo base MiniMax-H3 y del Turbo LoRA, que pueden tener condiciones propias.
- Calidad dependiente del metraje: la fidelidad estructural y cromática depende de la calidad del vídeo de entrada y del desenfoque gaussiano usado para la guía de color.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ml-resources/Diffutoon-2
- ModelScope (original): https://modelscope.cn/models/DiffSynth-Studio/Diffutoon-2
- GitHub DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Paper (arXiv): http://arxiv.org/abs/2611.30945
- Modelo base MiniMax-H3: https://modelscope.cn/models/MiniMax/MiniMax-H3
- Turbo LoRA: `lightx2v/Minimax-h3-Turbo` (`minimax_h3_fl2v_turbo_4step_v1.0_768p_bf16.safetensors`)
