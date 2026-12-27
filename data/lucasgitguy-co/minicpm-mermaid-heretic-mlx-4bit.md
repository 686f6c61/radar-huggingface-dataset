# Lucasgitguy-co/minicpm-mermaid-heretic-MLX-4bit

## Resumen

minicpm-mermaid-heretic-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Lucasgitguy-co/minicpm-mermaid-heretic, que a su vez se construye sobre la arquitectura MiniCPM-V 4.7 (etiqueta `minicpmv4_7` en los metadatos) para la tarea de image-text-to-text. El repositorio lo publica el usuario Lucasgitguy-co y esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-vlm`, generada con la herramienta `mlx_vlm.convert` y el flujo de calibracion `lvw-calibrate`.

El interes practico del modelo radica en que comprime el modelo base BF16 a 4 bits manteniendo un grado de fidelidad medido: la divergencia KL media frente al modelo BF16 es de 0,1083 (percentil 99 de 0,765) sobre el texto reservado de calibracion, con un 84,4 % de coincidencia en el token mas probable y una velocidad de 86,0 tokens/s en un Apple M4 de 16 GB. El repositorio ocupa 2,7 GB.

Se trata de un modelo orientado a conversacion multimodal (imagen y texto como entrada, texto como salida), con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su valor principal es habilitar inferencia local en hardware de consumo Apple con un componente visual, aunque no se han publicado evaluaciones especificas de lectura de diagramas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniCPM-V 4.7 (etiqueta `minicpmv4_7`), multimodal image-text-to-text; detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado y no se infiere del tamaño del repositorio) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit MLX; el repositorio base ofrece tambien MLX 8bit y GGUF (y cuantizaciones dinámicas para GGUF) |
| Idiomas soportados | ingles (`language: en` en los metadatos); no disponibles otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion directa del modelo base `Lucasgitguy-co/minicpm-mermaid-heretic`, que pertenece a la familia MiniCPM-V 4.7 y procesa imagen y texto para generar texto. Según la model card, la conversion a 4 bits MLX se realizo con `mlx_vlm.convert` y el conjunto de herramientas `lvw-calibrate`. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo original, el numero de tokens vistos ni si se aplicaron etapas de RLHF o DPO.

La model card describe un proceso de calibracion independiente: el directorio `calibration/` contiene el conjunto de calibracion, el conjunto reservado (`calibration/heldout.txt`), resultados y comandos para las cuantizaciones dinamicas GGUF, mientras que `training/` explica como se entreno el modelo y como reajustarlo. La evaluacion de la cuantizacion mide la divergencia KL frente a la ejecucion BF16 en PyTorch del commit `285e17a` del modelo base, sobre 32 fragmentos de 512 tokens puntuando la segunda mitad de cada uno (8.160 tokens en total), con el criterio empleado por llama-perplexity para GGUF.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text, tagged como conversacional).
- Conversacion multiturno, segun la etiqueta `conversational`.
- Comprension de imagenes: la model card indica explicitamente que la calidad de lectura de diagramas en imagenes no se midio en el benchmark presentado.
- Idiomas: ingles, segun los metadatos del repositorio.
- Ejecucion local en Apple Silicon mediante `mlx-vlm`.
- Decodificacion codiciosa (greedy) verificada en el smoke test incluido en la model card.
- Soporte de tool calling, agentes, modo thinking o capacidades de audio: no disponible.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta con `mlx_vlm.generate` en Apple Silicon y sirve para prototipos de chat multimodal sin salida a la nube, con 4 bits y 2,7 GB de repo.
- Descripcion de imagenes y pregunta-respuesta visual: al ser un modelo image-text-to-text, puede recibir una imagen y responder preguntas sobre su contenido; adecuado para clasificar o etiquetar paneles y capturas en aplicaciones de escritorio.
- Experimentacion con cuantizacion y calibracion: el repositorio documenta KLD frente a BF16, lo que permite a investigadores reproducir y comparar variantes (MLX 8bit, MLX 4bit, GGUF Q4_K_M y dinamicas) sobre el mismo texto reservado.
- Base para fine-tuning en dominios especificos: la carpeta `training/` incluye instrucciones para reajustar el modelo, por lo que puede partirse de este checkpoint para tareas concretas con etiquetas propias.
- Evaluacion de pipelines MLX frente a llama.cpp: los datos comparativos publicados permiten decidir entre un despliegue MLX (86 tok/s en M4) y GGUF (Q4_K_M con KLD 0,0961 frente a 0,1083 del MLX 4bit), util en equipos que mezclan Mac y GPUs.
- Integracion en herramientas de productividad para aprender/editar sintaxis Mermaid en Mac: el nombre del modelo sugiere un enfoque a diagramas Mermaid, aunque la model card no documenta evaluacion especifica de esa tarea.
- Chat interno sin datos salientes: con licencia Apache 2.0 y ejecucion local, puede emplearse en entornos con requisitos de privacidad sobre las imagenes procesadas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de fidelidad de cuantizacion y velocidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0017 | 0,011 | 97,6 % | 76,4 |
| MLX 4bit (este repo) | 0,1083 | 0,765 | 84,4 % | 86,0 |
| GGUF Q4_K_M (referencia, llama.cpp) | 0,0961 | no disponible | no disponible | no disponible |
| GGUF Q4_K_M dinamica (referencia, llama.cpp) | 0,0451 | no disponible | no disponible | no disponible |

Mediciones del 2026-12-08: 128 tokens nuevos, decodificacion greedy, Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU en la comparacion). El test es solo de texto a traves del modelo de lenguaje con `mlx-vlm`; no mide la lectura de diagramas en imagenes.

## Requisitos de hardware

- VRAM/tamano: el repositorio ocupa 2,7 GB, lo que da una referencia practica de memoria necesaria para los pesos en 4 bits; no se proporcionan numeros de VRAM adicionales para el cache KV.
- Hardware medido: Apple M4 con 16 GB, ejecutando MLX en la GPU, a 86,0 tokens/s con 128 tokens generados en decodificacion greedy.
- Otros procesadores Apple Silicon: no se han publicado mediciones; la libreria `mlx` esta orientada a chips de Apple.
- Suficiencia en GPU de consumo: si cabe dentro de un presupuesto de 16 GB en Apple Silicon; no se publican datos para GPU NVIDIA o AMD (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: `mlx-vlm` (comando `mlx_vlm.generate`) es el metodo documentado. Para llama.cpp, el autor publica variantes GGUF en un repositorio separado, no este checkpoint MLX.
- Latencia y throughput: 86,0 tok/s en M4 16 GB para esta variante; 76,4 tok/s para la variante MLX 8bit en el mismo entorno.

## Comparativa con modelos similares

No se dispone de modelos comparables de forma directa en la informacion proporcionada. Comparativa interna con las variantes del mismo modelo base a continuacion.

| Variante | Formato | Cuantizacion | KLD media | Velocidad | Tarea |
|---|---|---|---:|---:|---|
| Este repo | safe tensors MLX | 4-bit | 0,1083 | 86,0 tok/s (M4 16 GB) | image-text-to-text |
| Lucasgitguy-co/minicpm-mermaid-heretic (base) | BF16 PyTorch | 16-bit | 0 (referencia) | no disponible | image-text-to-text |
| Variante MLX 8bit | genera MLX | 8-bit | 0,0017 | 76,4 tok/s (M4 16 GB) | image-text-to-text |
| Variante GGUF Q4_K_M | GGUF | 4-bit (K-quant) | 0,0961 | no disponible | image-text-to-text |
| Variante GGUF Q4_K_M dinamica | GGUF | 4-bit dinamica | 0,0451 | no disponible | image-text-to-text |

## Limitaciones y advertencias

- El benchmark publicado solo evalúa el modelo de lenguaje con texto; la capacidad de leer diagramas o imagenes no fue medida, pese a la etiqueta image-text-to-text.
- La cuantizacion a 4 bits introduce una divergencia notable frente a BF16: KLD media 0,1083 y percentil 99 de 0,765, con solo un 84,4 % de acierto en el token mas probable. En tareas sensibles a tokens exactos puede degradarse respecto a la variante 8bit (KLD 0,0017).
- La model card muestra un smoke test con salida truncada ("To provide the capital of France, I need to identify the city that serves as"), lo que indica baja calidad aparente en prompts muy cortos con solo 16 tokens; conviene validar con prompts reales.
- Idioma: los metadatos declaran unicamente ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Numero de descargas bajo (79) y 0 likes en el momento del registro, sin revision de terceros documentada.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- Caveats de licencia: Apache 2.0 permite uso comercial, pero el repositorio no documenta auditorias de sesgos del modelo base MiniCPM-V 4.7 dentro de esta ficha.
- Riesgo de alucinacion en descripciones visuales dado que no se reportan evaluaciones especificas de grounded genera.

## Enlaces

- Repository: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark (KLD): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
