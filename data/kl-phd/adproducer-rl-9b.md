# KL-PHD/AdProducer-RL-9B

## Resumen

AdProducer-RL-9B es el modelo de politica final del sistema AdProducer, presentado en el articulo *AdProducer: Towards Agentic Advertising Video Generation* (arXiv:2611.31466) por Kunyang Li, Chaoyang Wang, Mubarak Shah y Yuzhang Shang. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5-9B, afinado primero con un arranque en frio supervisado (AdProducer-SFT-9B) y despues con aprendizaje por refuerzo agentico mediante GRPO sobre 1.000 briefs creativos intensivos en busqueda.

El modelo resuelve un problema concreto: convertir un brief publicitario breve en una historia visual fundamentada en el producto. Para ello descubre y verifica informacion real del producto, recupera referencias visuales oficiales y construye un storyboard plano a plano que despues consume un generador de video congelado (MiniMax H3) para producir el anuncio final. Frente a enviar el brief directamente al generador de video, los storyboards de AdProducer mejoran la precision del producto (forma, colores, logotipo), la exactitud de la informacion en pantalla, la expresion de argumentos de venta, el diseno de planos y la calidad visual.

Con 9.409.813.744 parametros y un contexto de servicio de 65.536 tokens, el modelo es relevante porque demuestra un pipeline agentico completo (busqueda web, busqueda de imagenes, navegacion) acoplado a un reward multimodal que evalua el video renderizado, y porque libera junto al modelo los datos de entrenamiento, el codigo y el benchmark AdCreation-Bench con 305 briefs publicitarios en ocho dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de servicio con sglang) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre esa base se aplica un arranque en frio supervisado que da lugar a AdProducer-SFT-9B, y despues un entrenamiento con aprendizaje por refuerzo agentico usando GRPO sobre 1.000 briefs intensivos en busqueda. La recompensa combina un reward de video, donde Gemini 3.1 Pro juzga el video MiniMax H3 renderizado a partir del storyboard generado por la politica, y un reward de texto.

En cada ronda el modelo razona y llama a una unica herramienta (`search`, `image_search` o `browse`), con un maximo de 8 llamadas y 2 busquedas de imagen, y finalmente responde con un prompt multi-plano de reference-to-video para MiniMax H3 que cita las imagenes de referencia seleccionadas. Una propiedad destacable es que los mismos storyboards se transfieren a otros generadores de video sin reentrenamiento. El conjunto de datos de entrenamiento se publica como AdProducer/AdProducer-Train-Data.

## Capacidades

- Generacion de texto y razonamiento agentico multi-paso con bucle de pensamiento y llamada a herramienta.
- Llamada a herramientas integrada: `search` (busqueda web), `image_search` (busqueda de imagenes) y `browse` (navegacion), con limites de 8 llamadas y 2 busquedas de imagen por ronda.
- Comprension de imagen y texto (pipeline image-text-to-text) para verificar referencias visuales del producto.
- Descubrimiento y verificacion de informacion real de producto a partir de un brief o URL.
- Generacion de storyboards publicitarios plano a plano con citacion de las imagenes de referencia elegidas.
- Produccion de prompts multi-plano para generadores de video reference-to-video (MiniMax H3 en el pipeline original).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think) durante el bucle de agente.

## Casos de uso

- Generacion automatica de anuncios en video desde una URL de producto: el agente recibe la URL, busca informacion verificada del producto, recupera imagenes oficiales y emite un storyboard que un generador de video convierte en anuncio, reduciendo el trabajo manual de guion y direccion de arte.
- Creacion de storyboards para equipos creativos: el modelo produce descripciones plano a plano con referencias visuales citadas, utiles como punto de partida revisable por un director creativo antes del render final.
- Verificacion de datos en pantalla: gracias a las llamadas de busqueda y navegacion, el modelo contrasta especificaciones y caracteristicas antes de incluirlas en el anuncio, lo que reduce errores factuales en piezas publicitarias reguladas.
- Reutilizacion de storyboards en distintos generadores: como los storyboards se transfieren sin reentrenamiento, un mismo resultado puede alimentar MiniMax H3 u otros generadores reference-to-video segun coste o calidad deseada.
- Evaluacion comparativa de pipelines publicitarios: con AdCreation-Bench (305 briefs en ocho dominios) se puede medir la precision de producto, la exactitud informativa y la calidad visual de distintos sistemas de generacion de anuncios.
- Automatizacion de catalogos de e-commerce: procesar lotes de fichas de producto para generar borradores de video publicitario de forma desatendida, apoyandose en el servidor compatible con OpenAI para orquestar el agente.
- Investigacion en RL agentico multimodal: el modelo y sus datos sirven como referencia para estudiar recompensas basadas en juicios de modelos sobre artefactos generados (video) combinadas con recompensas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona el benchmark AdCreation-Bench (305 briefs publicitarios en ocho dominios) y afirma mejoras cualitativas en precision de producto, exactitud informativa, expresion de argumentos de venta, diseno de planos y calidad visual frente a enviar el brief directamente al generador de video, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.409.813.744 parametros, en precision completa (fp16/bf16) se situaria en torno a 18-19 GB solo para pesos, mas memoria para KV cache y procesamiento de imagen.
- GPU recomendadas: no especificadas por el autor; por tamano, una A100 40/80 GB o H100 son opciones holgadas para servicio con contexto largo, y una RTX 4090 (24 GB) seria el limite practico en consumer para bf16 sin cuantizar.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 con bf16 ajustado o cuantizacion, aunque no se publican recetas de cuantizacion.
- Opciones de despliegue: el autor usa sglang (`python -m sglang.launch_server --model-path AdProducer/AdProducer-RL-9B --served-model-name adproducer --context-length 65536`) y cualquier servidor compatible con la API de OpenAI; el agente se ejecuta desde el repositorio de GitHub con `python -m adproducer run "<product url>"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. Como referencia estructural, el modelo se construye sobre Qwen3.5-9B (misma familia y tamano), pero no se aportan cifras comparativas de rendimiento, contexto o licencia frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AdProducer-RL-9B | 9.409.813.744 | 65.536 | Apache 2.0 | Agente publicitario con RL (GRPO) |
| AdProducer-SFT-9B | no disponible | no disponible | no disponible | Modelo base del RL, tras arranque en frio supervisado |
| Qwen3.5-9B | no disponible | no disponible | no disponible | Base sobre la que se construye AdProducer |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al depender de busqueda web y navegacion, puede heredar sesgos y errores de las fuentes consultadas.
- Riesgo de alucinacion: aunque el diseno busca verificar informacion de producto, el modelo sigue siendo generativo y puede producir especificaciones o caracteristicas incorrectas si las fuentes fallan o no se contrastan.
- Limites operativos del agente: maximo de 8 llamadas a herramientas y 2 busquedas de imagen por ronda, lo que puede restringir briefs que requieran exploracion extensa.
- Dependencia de terceros: el pipeline original usa MiniMax H3 para el video y Gemini 3.1 Pro para el reward de video; el rendimiento final del anuncio depende de esos sistemas externos.
- Contexto e idioma: el contexto de servicio documentado es de 65.536 tokens; no se detallan idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias y terminos de los modelos base y de los servicios externos utilizados en el pipeline.
- Madurez: el repositorio tiene 101 descargas y 0 likes en el momento de la consulta, con publicacion reciente (noviembre de 2026); no hay evidencia de validacion en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KL-PHD/AdProducer-RL-9B
- Modelo SFT base: https://huggingface.co/AdProducer/AdProducer-SFT-9B
- Pagina del proyecto: https://lky-ang.github.io/AdProducer-page/
- Codigo: https://github.com/lky-ang/AdProducer
- Paper: https://arxiv.org/abs/2611.31466
- Dataset de entrenamiento: AdProducer/AdProducer-Train-Data (referenciado en la model card)
