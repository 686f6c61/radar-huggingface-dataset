# Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit

## Resumen

minicpm-mermaid-heretic-trial65-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo minicpm-mermaid-heretic-trial65, publicado por el usuario Lucasgitguy-co. Se trata de un modelo derivado de la familia MiniCPM (la etiqueta de arquitectura del repo es minicpmv4_7), orientado a generacion de texto y, por el nombre del proyecto base, con interes en la generacion de diagramas Mermaid. El autor lo distribuye como un checkpoint ligero pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo cuenta con 1.554.476.272 parametros (aproximadamente 1,55 mil millones) y un repositorio de 2,7 GB. La cuantizacion se realizo con `mlx_vlm.convert`, herramienta del ecosistema mlx-vlm, y el autor aporta una medicion de divergencia KL frente al modelo BF16 original sobre un conjunto de texto reservado, lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

Su relevancia es practica: ofrece una version de 4 bits ejecutable en un Mac con 16 GB de memoria unificada, con un rendimiento medido de 86,2 tokens por segundo en un Apple M4. Esta pensado para experimentacion local, prototipado y despliegue en entornos sin GPU dedicada, no como sustituto de una version completa en BF16 para produccion critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de MiniCPM (etiqueta de arquitectura minicpmv4_7), segun metadatos del repo |
| Parametros totales | 1.554.476.272 (aprox. 1,55 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien una variante MLX 8-bit y variantes GGUF (Q4_K_M y dinamica) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta minicpmv4_7 y del nombre del modelo base, que sugiere un derivado de MiniCPM orientado a tareas de generacion de diagramas Mermaid. El checkpoint es una cuantizacion, no un entrenamiento nuevo: se genero con `mlx_vlm.convert` a partir del modelo BF16 minicpm-mermaid-heretic-trial65 (commit 4a6f0b4). El termino "heretic" en el nombre base sugiere un proceso de abliteration o ajuste para reducir rechazos, pero esto no se confirma en la informacion proporcionada.

El autor documenta el proceso de calibracion: el directorio `calibration/` contiene el conjunto de calibracion, el conjunto reservado (`heldout.txt`), los resultados y los comandos para las cuantizaciones GGUF dinamicas. El directorio `training/` explica como se entreno el modelo y como ajustarlo finamente. La herramienta empleada es lvw-calibrate, del mismo autor. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva, segun el smoke test incluido en la model card.
- Generacion de diagramas Mermaid, por la denominacion y el proposito del proyecto base.
- Procesamiento de imagenes: el modelo se ejecuta mediante mlx-vlm y la etiqueta de arquitectura corresponde a una variante de MiniCPM-V, lo que sugiere capacidad multimodal, aunque el autor indica explicitamente que la lectura de diagramas en imagenes no se midio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar el modelo con mlx-vlm en un Mac con 16 GB para validar prompts y flujos de generacion de texto antes de pasar a un modelo mayor o a un despliegue en servidor.
- Generacion de diagramas Mermaid en documentacion tecnica: dado un texto descriptivo, producir codigo Mermaid para incrustar en README, wikis o documentacion de arquitectura, aprovechando el proposito declarado del proyecto base.
- Asistente de edicion en herramientas de desarrollo: integrar el modelo en un plugin o CLI local que traduzca descripciones en lenguaje natural a diagramas de flujo o de clases, con latencia baja (86 tok/s en M4).
- Pruebas de cuantizacion y evaluacion de calidad: usar las mediciones de divergencia KL del autor como referencia para comparar variantes 4-bit y 8-bit en pipelines de investigacion sobre compresion de modelos.
- Fine-tuning ligero sobre el checkpoint: el directorio `training/` del repo base documenta como ajustar el modelo, lo que permite especializarlo en dominios concretos (por ejemplo, sintaxis Mermaid de una organizacion) partiendo de una base de 1,55 B parametros.
- Educacion e investigacion: estudiar el efecto de la cuantizacion 4-bit en un modelo pequeno con un conjunto de evaluacion reproducible publicado por el autor.
- Despliegue en entornos sin GPU: servir el modelo en un Mac mini o portatil Apple como backend de tareas auxiliares de generacion de texto y diagramas donde no hay acelerador dedicado.

## Benchmarks y rendimiento

El autor publica una comparacion de divergencia KL frente al modelo BF16 sobre el texto reservado de `calibration/heldout.txt` (32 fragmentos de 512 tokens, se puntua la segunda mitad de cada uno, 8.160 tokens). Menor es mejor. La velocidad se mide con 128 tokens nuevos, decodificacion greedy, en un Apple M4 con 16 GB.

| Variante | KLD media | Percentil 99 | Mismo token superior | tok/s |
|---|---:|---:|---:|---:|
| MLX 8-bit | 0,0014 | 0,009 | 98,1 % | 75,7 |
| MLX 4-bit (este repo) | 0,0818 | 0,637 | 87,2 % | 86,2 |

Como referencia, el autor cita la tabla GGUF medida con llama.cpp sobre el mismo texto: Q4_K_M 0,0714 en modo simple y 0,0339 en modo dinamico. La cuantizacion dinamica GGUF supera en fidelidad a esta version MLX 4-bit, mientras que esta ultima es mas rapida en el hardware medido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 2,7 GB; en la practica se necesita algo mas para el contexto y el runtime. Cabe holgadamente en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M). El autor mide en un Apple M4 con 16 GB. No hay datos para A100, H100 o RTX 4090, ya que el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no es directamente compatible con CUDA sin conversion a otro formato (por ejemplo, GGUF).
- Opciones de despliegue: mlx-vlm (libreria indicada en la model card); para otras plataformas habria que usar las variantes GGUF del mismo autor con llama.cpp u Ollama.
- Latencia y throughput: 86,2 tok/s en decodificacion greedy con 128 tokens nuevos en un Apple M4 de 16 GB; la variante 8-bit alcanza 75,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-trial65 MLX 4-bit (este) | 1,55 B | no disponible | MLX safetensors | apache-2.0 | KLD 0,0818; 86,2 tok/s en M4 |
| minicpm-mermaid-heretic-trial65 MLX 8-bit | 1,55 B | no disponible | MLX safetensors | apache-2.0 | KLD 0,0014; 75,7 tok/s en M4 |
| minicpm-mermaid-heretic-trial65 GGUF Q4_K_M | 1,55 B | no disponible | GGUF | apache-2.0 | KLD 0,0714 simple / 0,0339 dinamica con llama.cpp |
| minicpm-mermaid-heretic-trial65 (BF16) | 1,55 B | no disponible | safetensors | apache-2.0 | Modelo de referencia; KLD 0 por definicion |

No se dispone de datos para comparar con modelos de otros autores de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia KL media de 0,0818 y un percentil 99 de 0,637 frente al BF16; el 12,8 % de las predicciones no coinciden en el token mas probable. No es adecuada para tareas donde la fidelidad exacta sea critica.
- El autor no midio la calidad de lectura de diagramas en imagenes; la capacidad multimodal no esta validada en esta variante.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento de alucinacion; al ser un modelo pequeno (1,55 B), el riesgo de alucinacion en tareas factuales es previsiblemente alto.
- El nombre "heretic" sugiere un ajuste para reducir rechazos, lo que puede implicar menor alineacion de seguridad; no se detalla en la informacion disponible.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia y los terminos del modelo base y de los datos de entrenamiento originales.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF.
- Modelo de autor individual con 39 descargas y 0 likes; no hay garantias de mantenimiento ni soporte.
- No se especifica la longitud de contexto soportada, lo que impide planificar cargas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-4bit
- Modelo base BF16: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
