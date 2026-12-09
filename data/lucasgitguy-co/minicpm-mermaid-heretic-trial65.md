# Lucasgitguy-co/minicpm-mermaid-heretic-trial65

## Resumen

MiniCPM-V 4.7 1B Mermaid Heretic — Trial 65 BF16 es un ajuste fino (fine-tune) del modelo vision-language MiniCPM-V 4.7 de 1B de parametros, publicado por el usuario Lucasgitguy-co. El modelo esta especializado en la conversion de diagramas e imagenes a codigo Mermaid, una sintaxis de texto para generar diagramas de flujo, secuencias, clases y Gantt. Se distribuye en formato Safetensors BF16 y tambien en variantes GGUF y MLX cuantizadas.

El modelo parte de la arquitectura MiniCPM-V 4.7 (clase `MiniCPMV4_7ForConditionalGeneration`), un transformer multimodal que procesa entradas imagen-texto y genera texto. Con 1.554 millones de parametros y un tamano de repositorio de 3,1 GB, esta pensado para ejecutarse en hardware modesto, incluyendo GPUs de consumo. Su licencia Apache 2.0 facilita el uso comercial, aunque la model card advierte que la atribucion upstream y los avisos de terceros deben conservarse.

La relevancia de este checkpoint radica en su especializacion: no es un modelo generalista, sino una prueba (trial 65) orientada a la generacion de diagramas Mermaid a partir de imagenes. La model card no documenta datos de entrenamiento, procedimiento ni resultados de benchmarks, por lo que su calidad debe validarse empiricamente antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (clase `MiniCPMV4_7ForConditionalGeneration`) |
| Parametros totales | 1.554.476.272 (aprox. 1,55B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF (variante publicada); MLX 4-bit y 8-bit (variantes publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MiniCPM-V 4.7, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje para tareas de image-text-to-text. La configuracion declara BF16 como precision de los pesos y requiere Transformers 5.18.0 o una version que incluya la arquitectura `MiniCPMV4_7ForConditionalGeneration`, junto con su processor y chat template correspondientes.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica explicitamente que "detailed training data, training procedure, and benchmark results are not documented in the inspected artifacts". El nombre "Heretic" sugiere el uso de la herramienta Heretic en el proceso de ajuste, pero la card aclara que la licencia de dicha herramienta es independiente de la de los artefactos del modelo. El repositorio incluye un directorio `training/` que explica como se entreno el modelo y como reajustarlo, y un directorio `calibration/` con el conjunto de calibracion para las cuantizaciones GGUF dinamicas.

## Capacidades

- Generacion de texto a partir de entradas imagen-texto (pipeline `image-text-to-text`).
- Conversion de diagramas e imagenes a codigo Mermaid (caso de uso principal declarado en la card).
- Comprension de imagenes y descripcion visual dentro de un contexto conversacional.
- Soporte de conversacion multi-turno mediante chat template incluido en el repositorio.
- Capacidades multilingues limitadas al ingles segun el campo `language: en`.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision avanzada o audio: no documentado.

## Casos de uso

- Generacion de diagramas Mermaid desde capturas de pizarra o esquemas: el modelo recibe una imagen de un diagrama dibujado a mano y genera el codigo Mermaid equivalente, que luego se valida antes de su uso. Es el caso de uso central del checkpoint.
- Documentacion tecnica automatizada: a partir de diagramas de arquitectura en imagenes, el modelo produce bloques Mermaid insertables en READMEs y wikis, reduciendo el trabajo manual de transcripcion.
- Migracion de diagramas legacy: convertir diagramas exportados como imagenes (Visio, draw.io, capturas) a Mermaid versionable en Git, lo que facilita el control de cambios en la documentacion.
- Prototipado rapido de diagramas de secuencia y flujo: el modelo puede generar borradores de diagramas de secuencia o de clases a partir de bocetos, que el equipo refina despues en un editor Mermaid.
- Asistencia en educacion: generar diagramas de flujo o de estados a partir de figuras de apuntes o libros de texto para material didactico en formato texto.
- Integracion en pipelines de documentacion: al ser un modelo de 1,55B en BF16 (3,1 GB), puede desplegarse en un servicio interno que reciba imagenes y devuelva Mermaid, con validacion sintactica posterior en CI.
- Pruebas de concepto en hardware de consumo: su tamano reducido permite evaluar la viabilidad de la conversion imagen-a-Mermaid en portatiles con GPU modesta o incluso en Apple Silicon mediante las variantes MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion no estan documentados en los artefactos inspeccionados y que los ejemplos de carga son orientativos, no una afirmacion de calidad medida.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB solo para los pesos, mas overhead de activaciones y del codificador visual; en la practica se recomienda reservar entre 4 y 6 GB de VRAM para inferencia.
- VRAM estimada con cuantizacion GGUF o MLX 4-bit: entorno a 1-1,5 GB para los pesos, lo que permite ejecucion en GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para cuantizaciones 4-bit, GPUs con 2-4 GB pueden ser suficientes.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas de consumo, especialmente con las variantes GGUF y MLX.
- Opciones de despliegue: Transformers (version que incluya `MiniCPMV4_7ForConditionalGeneration`), llama.cpp u Ollama mediante la variante GGUF, y MLX para Apple Silicon mediante las variantes MLX 4-bit y 8-bit. vLLM y TGI no estan documentados para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Especializacion |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid Heretic (este) | 1,55B | no disponible | Apache 2.0 | safetensors, GGUF, MLX | Diagramas a Mermaid |
| MiniCPM-V base (upstream) | no disponible en esta ficha | no disponible | no disponible | no disponible | Vision-language general |
| Otros modelos vision-language de ~1-2B | no disponible | no disponible | no disponible | no disponible | Vision-language general |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de los modelos upstream o alternativos, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, procedimiento ni evaluacion; la calidad del modelo no esta respaldada por benchmarks publicados.
- El codigo Mermaid generado debe validarse sintacticamente antes de usarse; la propia card lo recomienda.
- El modelo solo declara soporte de ingles (`language: en`), lo que limita su uso en castellano u otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar conversaciones o imagenes de gran tamano con garantias.
- Es un "trial 65", lo que sugiere un checkpoint experimental dentro de una serie de pruebas, no una version estable de produccion.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir sintaxis Mermaid invalida o diagramas que no reflejen fielmente la imagen de entrada.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse la atribucion upstream y los avisos de terceros (NOTICE); la licencia de la herramienta Heretic es independiente.
- No hay informacion sobre sesgos conocidos ni sobre el impacto de la herramienta Heretic en el comportamiento del modelo.
- El requisito de Transformers 5.18.0 o superior puede limitar la compatibilidad con stacks de despliegue mas antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-gguf
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-8bit
- Coleccion de modelos Mermaid: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Dataset de diagramas texto-imagen: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset de texto ingles/holandes: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Informe tecnico (ruta relativa en el repo): docs/paper.md
- Instrucciones de uso (ruta relativa en el repo): docs/USAGE.md
