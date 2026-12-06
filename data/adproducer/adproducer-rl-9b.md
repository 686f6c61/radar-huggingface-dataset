# AdProducer/AdProducer-RL-9B

## Resumen

AdProducer-RL-9B es un modelo multimodal de tipo image-text-to-text desarrollado por AdProducer, presentado en el articulo *AdProducer: Towards Agentic Advertising Video Generation*. Se trata de la politica final de un pipeline agéntico que transforma un brief creativo corto (tipicamente la URL de un producto) en un storyboard visual fundamentado en el producto real: descubre y verifica informacion del producto, recupera referencias visuales oficiales y redacta un guion plano a plano que despues alimenta a un generador de video congelado (MiniMax H3).

El modelo parte de una base Qwen3.5-9B sometida a un arranque en frio supervisado (AdProducer-SFT-9B) y se entrena despues con aprendizaje por refuerzo agéntico (GRPO) sobre 1.000 briefs intensivos en busqueda. Cuenta con 9.409.813.744 parametros totales en formato safetensors y una ventana de contexto configurada de 65.536 tokens en el ejemplo de despliegue oficial.

Su relevancia radica en que aborda un problema practico del sector publicitario: la fidelidad del producto y de la informacion en pantalla en videos generados. Segun la model card, los storyboards producidos por AdProducer mejoran la precision del producto (forma, colores, logo correctos), la precision informativa, la expresion de argumentos de venta y la calidad visual frente a enviar el brief directamente al generador de video, y son transferibles a otros generadores sin reentrenamiento. Se publica bajo licencia Apache 2.0 junto con los modelos SFT y RL, los datos de entrenamiento, el codigo y el benchmark AdCreation-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), ajustada con SFT y RL agéntico (GRPO) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de despliegue con sglang) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). El entrenamiento se articula en dos fases: primero un arranque en frio supervisado que da lugar a AdProducer-SFT-9B, y despues un ajuste con aprendizaje por refuerzo agéntico mediante GRPO sobre 1.000 briefs intensivos en busqueda. La recompensa combina una recompensa de video (un juez Gemini 3.1 Pro evalua el video MiniMax H3 renderizado a partir del storyboard generado por la politica) y una recompensa de texto.

El comportamiento agéntico esta estructurado por rondas: en cada ronda el modelo razona y llama a una unica herramienta (`search`, `image_search` o `browse`), con un maximo de 8 llamadas y 2 busquedas de imagen, y finalmente responde con un prompt multi-plano de referencia-a-video para MiniMax H3 que cita las imagenes de referencia seleccionadas. El dataset de entrenamiento se publica como AdProducer/AdProducer-Train-Data.

## Capacidades

- Razonamiento multimodal sobre texto e imagenes (comprension de producto a partir de referencias visuales).
- Uso de herramientas (tool calling / function calling) con un esquema de llamada unica por ronda: `search`, `image_search` y `browse`.
- Razonamiento agéntico multi-paso con limite explicito de llamadas (8 herramientas, 2 busquedas de imagen).
- Verificacion de informacion de producto y recuperacion de referencias visuales oficiales.
- Generacion de storyboards multi-plano y de prompts de referencia-a-video para generadores externos (MiniMax H3).
- Citado de las imagenes de referencia seleccionadas dentro del prompt generado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de anuncios de video desde la URL de un producto: el agente recibe el enlace, busca y verifica informacion, recupera imagenes oficiales y produce el storyboard que alimenta al generador de video.
- Creacion de storyboards publicitarios multi-plano: el modelo descompone el brief en planos con argumentos de venta concretos, adecuado para equipos creativos que necesitan borradores rapidos y fundamentados.
- Verificacion de datos en pantalla: gracias a las herramientas de busqueda y navegacion, el modelo contrasta especificaciones y hechos antes de incluirlos en el guion, reduciendo errores informativos en el anuncio final.
- Reutilizacion de storyboards con otros generadores: los guiones generados se transfieren a otros generadores de video sin reentrenamiento, lo que permite cambiar de motor de render sin rehacer el trabajo creativo.
- Automatizacion de pipelines de marketing a escala: integrado como servidor compatible con OpenAI (sglang), puede atender lotes de briefs en produccion.
- Evaluacion y benchmarking de agentes publicitarios: el modelo y AdCreation-Bench (305 briefs en ocho dominios) sirven para medir calidad de storyboards y fidelidad de producto en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras cualitativas en precision del producto, precision informativa, expresion de argumentos de venta, diseno de planos y calidad visual, y remite a AdCreation-Bench y al repositorio oficial para la evaluacion, pero no incluye cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9.409.813.744 parametros, en precision completa (BF16) se requieren aproximadamente 18,8 GB solo para pesos; el repo ocupa 18,8 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, una A100 o H100 son opciones seguras para servicio concurrente; una RTX 4090 (24 GB) queda al limite en BF16 y requeriria cuantizacion para dejar margen al contexto de 65.536 tokens.
- Cabe en GPU de consumo: previsiblemente si, con cuantizacion, aunque los tipos de cuantizacion no estan documentados.
- Opciones de despliegue: el autor usa sglang con `--context-length 65536` y servidor compatible con OpenAI (`endpoints_compatible`); tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria (agentes multimodales para generacion publicitaria). Como referencia estructural, el modelo se basa en Qwen3.5-9B y se compara implicitamente con enviar el brief directamente al generador de video, sin cifras publicadas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; el modelo hereda los del corpus de Qwen3.5-9B y de los datos de entrenamiento AdProducer.
- Riesgo de alucinacion en hechos de producto: aunque dispone de herramientas de busqueda, la verificacion depende de la calidad de las fuentes recuperadas.
- Limites agénticos duros: maximo 8 llamadas a herramientas y 2 busquedas de imagen por episodio, lo que puede ser insuficiente en briefs muy complejos.
- La calidad final del video depende de un generador externo (MiniMax H3) y de un juez externo (Gemini 3.1 Pro) durante el entrenamiento; no es un generador de video por si mismo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias (generador de video, servicios de busqueda) por sus propias condiciones.
- Contexto de 65.536 tokens: briefs o historiales de navegacion muy largos pueden truncarse.
- Modelo de investigacion con pocas descargas (101) y sin likes; madurez de produccion no contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/AdProducer/AdProducer-RL-9B
- Modelo SFT base: https://huggingface.co/AdProducer/AdProducer-SFT-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/AdProducer/AdProducer-Train-Data
- Pagina del proyecto: https://lky-ang.github.io/AdProducer-page/
- Codigo: https://github.com/lky-ang/AdProducer
- Paper: https://arxiv.org/abs/2611.31466
- Demo (imagen): https://github.com/lky-ang/AdProducer/blob/main/assets/demo.webp
