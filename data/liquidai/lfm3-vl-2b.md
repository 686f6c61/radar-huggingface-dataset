# LiquidAI/LFM3-VL-2B

## Resumen

LFM3-VL-2B es un modelo vision-lenguaje (VLM) desarrollado por Liquid AI, disenado especificamente para comprension visual en dispositivos edge. Combina el modelo de lenguaje LFM3-1.7B (una arquitectura hibrida con convoluciones y atencion) con un codificador visual propio de 164M de parametros y un proyector de 25M, sumando un total de 1.920 millones de parametros. El modelo acepta texto, imagenes y video como entrada, y genera texto.

La relevancia de este modelo radica en su enfoque hacia la eficiencia computacional: al mantener un tamano reducido (1.92B parametros) y una arquitectura optimizada para inferencia en hardware limitado, permite desplegar capacidades multimodales en entornos donde modelos mas grandes no caben. Incorpora novedades respecto a generaciones anteriores de la familia LFM, como la comprension de video y un modo de razonamiento paso a paso ("thinking") que mejora el rendimiento en tareas visuales complejas como matematicas con graficos o problemas de multiples pasos.

El modelo soporta 16 idiomas (incluido el espanol) y esta publicado bajo licencia LFM 1.0, con acceso abierto en Hugging Face. Su enfoque en razonamiento espacial y embodied lo posiciona como una base para aplicaciones roboticas y de analisis visual en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (convoluciones + atencion) con codificador visual |
| Parametros totales | 1.918.181.888 (1.73B LM + 164M vision encoder + 25M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco |
| Licencia | LFM 1.0 (lfm1.0) |
| Formato de pesos | Safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo de lenguaje LFM3 subyacente emplea una arquitectura hibrida de 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante (sliding-window attention) y 6 capas de atencion global. Esta mezcla busca reducir el coste computacional de la atencion tradicional manteniendo la capacidad de modelar dependencias de largo alcance. El codificador visual, de nueva creacion por Liquid AI, consta de 14 capas con convoluciones con compuerta, y se conecta al modelo de lenguaje mediante un proyector de 25M de parametros.

El modelo parte del checkpoint LiquidAI/LFM3-1.7B-Base y ha sido post-entrenado para tareas vision-lenguaje. La model card menciona que incorpora capacidades de razonamiento paso a paso ("thinking") y comprension de video, aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El tag `arxiv:2612.00514` sugiere la existencia de un articulo tecnico asociado, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de texto e imagen para responder preguntas, describir escenas y razonar sobre contenido visual.
- Comprension de video: primer modelo de la familia LFM que acepta video como entrada, permitiendo formular preguntas sobre grabaciones, clases o clips de camara.
- Modo de razonamiento ("thinking"): razona paso a paso antes de responder, lo que mejora el rendimiento en preguntas visuales complejas como matematicas, graficos y problemas de multiples pasos.
- Razonamiento espacial y embodied: localiza objetos y razona sobre sus relaciones espaciales, orientado a aplicaciones roboticas.
- Soporte multilingue: 16 idiomas, incluidos espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Conversacion multi-turno: etiquetado como "conversational", adecuado para dialogos con historial.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: el modo thinking habilita razonamiento multi-paso, aunque no se detalla soporte especifico para agentes.

## Casos de uso

- Asistencia visual en dispositivos moviles: el modelo puede analizar fotos tomadas con el movil y responder preguntas sobre ellas directamente en el dispositivo, sin depender de la nube, gracias a su tamano de 1.92B parametros y su orientacion edge.
- Analisis de video para educacion: un estudiante puede subir una grabacion de una clase o tutorial y formular preguntas sobre el contenido, aprovechando la capacidad de comprension de video del modelo.
- Robotica y navegacion asistida: el razonamiento espacial y embodied permite al modelo identificar objetos y sus relaciones posicionales en imagenes de camaras, sirviendo como componente de percepcion en sistemas roboticos.
- Accesibilidad para personas con discapacidad visual: descripcion de escenas, lectura de graficos y respuesta a preguntas sobre el entorno capturado por la camara del dispositivo.
- Verificacion de documentos y graficos: el modo thinking mejora la interpretacion de tablas, diagramas y problemas matematicos presentes en imagenes, util en tareas de auditoria o analisis financiero.
- Atencion al cliente con soporte visual: integracion en chats donde el usuario envia capturas de pantalla o fotos de productos para resolver incidencias, con conversaciones multi-turno en espanol u otros idiomas soportados.
- Inspeccion visual en campo: tecnicos que fotografian equipos o instalaciones y consultan al modelo sobre posibles fallos o elementos visibles, en entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.92B parametros, en precision FP16 requiere aproximadamente 3.8 GB de VRAM; en cuantizacion de 8 bits, unos 2 GB; en 4 bits, alrededor de 1 GB (estimaciones teoricas basadas en el numero de parametros, no confirmadas en la informacion disponible).
- GPU recomendadas: el modelo esta disenado para edge, por lo que deberia ejecutarse en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, asi como en hardware integrado o movil. Para servidor, A100 o H100 no serian necesarias pero podrian usarse.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en FP16, y en configuraciones de 2-3 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), con posibilidad de vLLM, llama.cpp u Ollama si se generan pesos GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Video | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| LFM3-VL-2B | 1.92B | No disponible | Si | Si | LFM 1.0 | 16 |
| Modelos comparables de 2B con vision | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos directamente comparables en la documentacion proporcionada. La comparativa con alternativas como PaliGemma, Qwen2-VL-2B o SmolVLM requeriria datos que no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible, pero al ser un modelo entrenado con datos web es probable que herede sesgos presentes en ellos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en tareas visuales ambiguas o con imagenes de baja calidad.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; aunque soporta 16 idiomas, el rendimiento puede variar entre ellos y el ingles suele ser el idioma mejor representado.
- Restricciones de licencia: la licencia LFM 1.0 es una licencia "other" que puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- Caveats para produccion: el modelo requiere `trust_remote_code=True` en transformers debido a su `custom_code`; la comprension de video puede implicar un coste computacional adicional significativo; no se han publicado benchmarks que permitan validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Blog de lanzamiento: https://www.liquid.ai/blog/lfm3
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Articulo (referencia arXiv): arxiv:2612.00514
- Coleccion LFM3: https://huggingface.co/collections/LiquidAI/lfm3
