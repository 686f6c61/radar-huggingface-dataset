# Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit

## Resumen

minicpm-mermaid-heretic-trial65-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Lucasgitguy-co/minicpm-mermaid-heretic-trial65, un ajuste fino derivado de la familia MiniCPM (la etiqueta de arquitectura del repo es minicpmv4_7). El autor, Lucasgitguy-co, publica esta version optimizada para ejecucion en Apple Silicon mediante la libreria MLX, generada con la herramienta mlx_vlm.convert y el flujo de calibracion lvw-calibrate.

El modelo cuenta con 1.554.476.272 parametros (aproximadamente 1,55 mil millones) y un repositorio de 2,7 GB en formato safetensors. La nomenclatura "mermaid" sugiere un ajuste orientado a la generacion de diagramas Mermaid, mientras que "heretic" hace referencia a la tecnica de abliteration, que elimina las direcciones de rechazo del modelo para reducir sus restricciones de comportamiento.

Su relevancia practica es limitada pero concreta: permite ejecutar localmente en un Mac con Apple Silicon un modelo de ~1,5B en 4 bits, con licencia Apache 2.0, sin necesidad de GPU dedicada. No obstante, se trata de un experimento de autor individual (trial65), sin benchmarks publicados ni validacion externa, por lo que debe tratarse como material de prueba y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta minicpmv4_7; detalles no disponibles) |
| Parametros totales | 1.554.476.272 (~1,55B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el repo base menciona quants dinamicos GGUF en su carpeta calibration |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta minicpmv4_7, que apunta a la familia MiniCPM, basada en transformers densos de pequeno tamano. El modelo es una cuantizacion 4-bit del checkpoint Lucasgitguy-co/minicpm-mermaid-heretic-trial65, realizada con mlx_vlm.convert y el conjunto de herramientas lvw-calibrate, que incluye un conjunto de calibracion, un conjunto de validacion (held-out) y los comandos empleados para generar quants dinamicos GGUF.

La model card indica que el directorio training/ explica como se entreno el modelo y como reajustarlo, pero no se incluye en la informacion proporcionada ningun dato sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni detalles del proceso de abliteration. El prefijo "heretic" sugiere la aplicacion de tecnicas de abliteration sobre el modelo original, aunque no se documenta el metodo exacto.

## Capacidades

- Generacion de texto autoregresiva, segun el ejemplo de prueba incluido en la model card (completado de una pregunta simple).
- Generacion de diagramas Mermaid, segun sugiere el nombre del modelo (no confirmado con ejemplos en la informacion disponible).
- Comportamiento con restricciones reducidas por la tecnica heretic/abliteration (inferido del nombre; no documentado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion local de diagramas Mermaid: el modelo puede integrarse en un editor o pipeline de documentacion para convertir descripciones en texto a sintaxis Mermaid, ejecutandose en un Mac sin GPU dedicada gracias a su tamano de ~1,5B en 4 bits.
- Prototipado rapido en Apple Silicon: sirve para validar flujos de inferencia con MLX y mlx_vlm antes de escalar a modelos mayores, con un coste de memoria bajo (repo de 2,7 GB).
- Experimentacion con abliteration: util para investigadores que quieran estudiar el efecto de la eliminacion de direcciones de rechazo en modelos pequenos, comparando este checkpoint con su base.
- Generacion de texto offline en portatiles: al caber en memoria unificada de un Mac moderno, permite completar tareas de redaccion o autocompletado sin conexion.
- Base para fine-tuning adicional: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para ajustes especificos sobre MLX o convertirse a otros formatos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye conjuntos de calibracion y validacion, lo que permite reproducir y comparar la perdida de calidad del 4-bit frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de funcionamiento es un smoke test con decodificacion greedy y 16 tokens maximos, cuyo resultado es un texto truncado ("Hmm, the user is asking for the capital of France. This is a straightforward").

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,7 GB de pesos en 4 bits, mas overhead de ejecucion; se puede estimar un uso de 3 a 4 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) mediante MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada; en GPUs NVIDIA no es directamente compatible por el formato MLX.
- Opciones de despliegue: mlx_vlm (comando mlx_vlm.generate); para otros entornos seria necesario reconvertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-trial65-MLX-4bit | ~1,55B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Cuantizacion experimental para Apple Silicon |
| Modelo base minicpm-mermaid-heretic-trial65 | no disponible | no disponible | safetensors | Apache 2.0 | Checkpoint original sin cuantizar |
| Familia MiniCPM original | ~1-3B segun variante | no disponible | safetensors/GGUF | variable | Modelos densos pequenos de referencia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo experimental de autor individual (trial65): sin benchmarks, sin validacion externa y con 0 descargas en el momento de la consulta.
- La cuantizacion 4-bit introduce perdida de calidad respecto al checkpoint base; no se documenta la magnitud de esa perdida.
- El ajuste heretic/abliteration reduce los rechazos del modelo, lo que puede aumentar la probabilidad de contenido inapropiado o danino en produccion.
- Riesgo de alucinacion elevado por el tamano reducido (~1,5B) y por la falta de datos de entrenamiento documentados.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o conversaciones largas.
- Formato MLX: no es portable directamente a vLLM, llama.cpp o TGI sin reconversion.
- Aunque la licencia es Apache 2.0, conviene verificar las obligaciones heredadas del modelo base y de los datos de entrenamiento originales antes de un uso comercial.
- El unico ejemplo de salida incluido esta truncado, por lo que no demuestra calidad real de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
