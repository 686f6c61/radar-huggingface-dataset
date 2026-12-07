# Lucasgitguy-co/minicpm-mermaid-heretic-MLX-4bit

## Resumen

minicpm-mermaid-heretic-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Lucasgitguy-co/minicpm-mermaid-heretic, un fine-tune de la familia MiniCPM (arquitectura identificada en los tags como `minicpmv4_7`) orientado a la generacion de diagramas Mermaid. El autor de la cuantizacion y del modelo base es Lucasgitguy-co, y la conversion se ha realizado con la herramienta `mlx_vlm.convert` del proyecto lvw-calibrate, del mismo autor. El repositorio se publico en diciembre de 2026 y, en el momento de redactar esta ficha, no acumula descargas.

El modelo pesa 1.554.476.272 parametros (aproximadamente 1,55 mil millones) y el repositorio ocupa 2,7 GB en formato safetensors cuantizado a 4 bits. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El tag `minicpmv4_7` sugiere una variante multimodal de MiniCPM-V, aunque la model card no detalla las capacidades de vision.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion derivado, sin benchmarks publicados ni documentacion tecnica extensa. Resulta util para quienes quieran ejecutar el fine-tune de Mermaid en hardware Apple Silicon con MLX y consumo de memoria reducido, pero no debe confundirse con el modelo MiniCPM original ni tomarse como referencia de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM (tag `minicpmv4_7`); no se detalla si es transformer denso o hibrido |
| Parametros totales | 1.554.476.272 (aprox. 1,55 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base dispone de cuantizaciones GGUF dinamicas segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los tags indican `minicpmv4_7`, lo que apunta a la familia MiniCPM-V version 4.7 de OpenBMB, pero el autor no confirma la arquitectura exacta ni el numero de capas, dimensiones o mecanismo de atencion. Tampoco se documenta el proceso de entrenamiento del fine-tune: no hay informacion sobre el dataset de Mermaid utilizado, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: la conversion a 4 bits se realizo con `mlx_vlm.convert` del proyecto lvw-calibrate. La model card menciona que el directorio `calibration/` contiene el conjunto de calibracion, el conjunto de validacion, los resultados y los comandos para las cuantizaciones GGUF dinamicas, y que `training/` explica como se entreno el modelo y como hacer fine-tuning adicional. No se aportan esos datos en el texto del README.

## Capacidades

- Generacion de texto autoregresiva en formato MLX, segun el ejemplo de la model card (`mlx_vlm.generate`).
- Generacion de diagramas Mermaid, segun el nombre del modelo base (`mermaid` en el identificador).
- Posible soporte multimodal por la referencia a `minicpmv4_7` y al prefijo `mlx_vlm` (vision-language model), aunque no confirmado en la documentacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de diagramas Mermaid en local: el modelo puede producir codigo Mermaid a partir de descripciones textuales, lo que permite integrarlo en editores de Markdown o herramientas de documentacion que rendericen diagramas sin salir del equipo.
- Asistencia en documentacion tecnica: dado su tamano reducido y su naturaleza de fine-tune, encaja en flujos que convierten especificaciones o notas en diagramas de flujo, secuencia o clases dentro de un pipeline de docs-as-code.
- Prototipado en Apple Silicon: al estar en formato MLX 4-bit, permite experimentar con generacion de diagramas en Macs con memoria unificada sin GPU dedicada.
- Automatizacion de diagramas en CI: puede invocarse desde scripts para regenerar diagramas a partir de fuentes versionadas, aunque requiere validacion humana por el riesgo de alucinacion en la sintaxis Mermaid.
- Educacion y demostraciones: util para mostrar en talleres como un modelo pequeno cuantizado puede resolver tareas de generacion estructurada en hardware de consumo.
- Base para fine-tuning adicional: la model card indica que el directorio `training/` documenta como reentrenar, por lo que sirve como punto de partida para adaptar el modelo a dominios especificos de diagramacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una prueba de humo (smoke test) con decodificacion greedy y un prompt trivial ("The capital of France is"), cuya salida queda truncada y no aporta una medida de calidad.

## Requisitos de hardware

- VRAM estimada: al tratarse de 1,55 B parametros en 4 bits, el peso de los pesos ronda los 0,8-1 GB; con overhead de MLX y cache KV, el consumo tipico se situa en el entorno de 1,5-2,5 GB de memoria unificada.
- GPU recomendadas: no disponible; el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4), no para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; en GPUs NVIDIA no es el formato nativo.
- Opciones de despliegue: `mlx_vlm.generate` (documentado en la model card); otras herramientas MLX como `mlx_lm` si el modelo es solo texto; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-MLX-4bit | 1,55 B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| minicpm-mermaid-heretic (base) | 1,55 B (mismo tamano) | no disponible | safetensors / GGUF | Apache 2.0 | Hugging Face |
| MiniCPM-V 4.x (familia original OpenBMB) | no disponible en esta ficha | no disponible | safetensors | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce la calidad real del fine-tune de Mermaid y del proceso de cuantizacion a 4 bits.
- La cuantizacion a 4 bits puede degradar la precision en tareas de generacion estructurada como Mermaid, donde un solo token incorrecto rompe el diagrama.
- Riesgo de alucinacion en la sintaxis Mermaid: el modelo puede inventar tipos de diagrama o palabras clave no validas; se recomienda validar la salida con un parser de Mermaid.
- La model card no documenta sesgos, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en produccion ni comunidad de soporte.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base MiniCPM original de OpenBMB, ya que el fine-tune hereda sus condiciones.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a servidores con GPU NVIDIA sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Herramienta de calibracion y cuantizacion: https://github.com/Gitguy268/lvw-calibrate
