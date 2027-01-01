# LiquidAI/LFM3-VL-2B

## Resumen
LFM3-VL-2B es un modelo de vision-lenguaje (VLM) desarrollado por LiquidAI, disenado para comprension visual en dispositivo (edge). Acepta texto, imagenes y video como entrada, y combina el modelo de lenguaje LFM3-1.7B-Base con un codificador visual propio de 164M parametros y un proyector de 25M, para un total de 1,92B parametros. Su propuesta central es ofrecer razonamiento visual paso a paso (thinking) y comprension de video en un tamano que cabe en hardware de consumo.

El modelo se construye sobre una arquitectura hibrida: el backbone de lenguaje combina 24 capas formadas por 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, lo que reduce el coste computacional frente a un transformer puramente atencional. Es relevante porque incorpora, por primera vez en la familia LFM, entrada de video y razonamiento espacial/encarnado, orientado a robotica y analisis de escenas.

Se publico en octubre de 2026 y se actualizo a finales de diciembre de 2026, con 62.434 descargas y 329 "likes" en el Hub. Soporta 16 idiomas, entre ellos espanol, y se distribuye bajo licencia LFM 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: LM con 13 convoluciones cortas con compuerta + 5 atencion de ventana deslizante + 6 atencion global; codificador visual de 14 capas con convoluciones 2D depthwise con compuerta; proyector de 25M |
| Parametros totales | 1,92B (1,73B LM + 164M vision encoder + 25M proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM 1.0 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El backbone de lenguaje LFM3 tiene 24 capas que alternan tres mecanismos distintos: 13 capas de convolucion corta con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla persigue un coste subcuadratico en las capas locales y reserva la atencion global para capturar dependencias de largo alcance. El codificador visual, de nueva creacion por LiquidAI, tiene 14 capas con convoluciones 2D depthwise con compuerta, y se conecta al LM mediante un proyector de 25M parametros.

El modelo base del LM es LiquidAI/LFM3-1.7B-Base, sobre el que se aplico un post-entrenamiento de tipo vision-lenguaje. La model card indica que es un checkpoint post-entrenado, pero no detalla el numero de tokens, la composicion del dataset ni si se emplearon RLHF o DPO. Tampoco se aportan detalles del preentrenamiento del codificador visual.

## Capacidades
- Entrada multimodal: texto, imagenes y video.
- Razonamiento visual paso a paso (modo thinking): especialmente indicado para matematicas visuales, graficos y problemas de varios pasos.
- Comprension de video: responder preguntas sobre una clase grabada, un recorrido filmado con el movil o un clip de camara.
- Razonamiento espacial y encarnado: localiza objetos y razona sobre su posicion relativa, orientado a robotica.
- Generacion de texto conversacional en modo chat.
- 16 idiomas soportados, incluido el espanol.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible como dato especifico; el modo thinking habilita razonamiento multi-paso.

## Casos de uso
- Analisis de video en dispositivo: transcripcion y resumen de clases o reuniones grabadas en el movil, ejecutado localmente sin enviar el material a la nube.
- Robotica de bajo coste: deteccion de objetos y estimacion de relaciones espaciales para guiado de manipuladores o robots moviles en el edge.
- Asistentes de accesibilidad: descripcion de escenas o lectura de documentos e imagenes en tiempo real en portatiles y dispositivos sin GPU dedicada.
- Analisis de graficos y facturas: extraccion de cifras de graficos o informes escaneados aprovechando el modo thinking para problemas de varios pasos.
- Soporte al cliente multimodal: conversaciones donde el usuario adjunta capturas de pantalla o fotos de un producto, con 16 idiomas para una base internacional.
- Revision de camaras industriales: clasificacion de clips de camara para deteccion de anomalias, con inferencia local que evita subir video a servicios externos.
- Tutoria educativa: generacion de explicaciones sobre figuras, diagramas o problemas matematicos con razonamiento visible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp16: unos 3,8 GB solo para pesos; con cache de KV y overhead de vision, en torno a 5-6 GB.
- En int8: aproximadamente 2 GB de pesos.
- En int4: aproximadamente 1-1,2 GB de pesos.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; en tarjetas de 8 GB probablemente con cuantizacion.
- GPU de datacenter recomendadas para servicio: A100, H100, L40S.
- Opciones de despliegue: transformers (biblioteca declarada). vLLM, llama.cpp, Ollama o TGI: no confirmado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye datos de modelos comparables en la franja de 2B parametros con vision y video.

## Limitaciones y advertencias
- La longitud de contexto no esta publicada, lo que dificulta dimensionar entradas de video largo.
- Riesgo de alucinacion en descripciones visuales y en modos de razonamiento multistep; se recomienda verificacion en tareas criticas.
- El codificador visual es propio y de reciente aparicion, con menos evidencia publica de robustez que alternativas consolidadas.
- Licencia LFM 1.0 "other": revisar condiciones de uso comercial antes de integrarlo en producto.
- No se detallan datos de entrenamiento, por lo que no se pueden evaluar sesgos ni composicion del dataset.
- El soporte de tool calling no esta documentado.
- Cobertura multilingue declarada de 16 idiomas, pero sin metricas publicadas por idioma.

## Enlaces
- Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Blog de lanzamiento: https://www.liquid.ai/blog/lfm3
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
- Paper (arXiv): arxiv:2612.00514
- Coleccion LFM3: https://huggingface.co/collections/LiquidAI/lfm3
