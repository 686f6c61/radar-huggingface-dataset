# moganai/MoganOCR-TR-1.5

## Resumen
MoganOCR-TR-1.5 es un modelo de visión-lenguaje (VLM) de 2.000 millones de parámetros especializado en OCR y comprensión de documentos en turco, desarrollado por moganai. Recibe la imagen de una página y devuelve su contenido completo en orden de lectura como Markdown, con las tablas en HTML y las fórmulas en LaTeX. Es una actualización de MoganOCR-TR con el mismo tamaño, la misma instrucción y el mismo formato de salida, por lo que funciona como sustituto directo.

La versión 1.5 corrige tres defectos de la anterior: la memoria de texto en páginas en blanco (devolvía pasajes memorizados o entraba en bucles hasta el límite de tokens), la repetición en páginas en blanco y el bajo rendimiento en escaneos. En TurkishOCR-Bench sube de 89,9 a 91,9 puntos, con la métrica de tablas TEDS de 82,5 a 86,9 y los bucles llevados a cero. Es relevante para pipelines de digitalización de documentación turca donde el OCR clásico no reconstruye la estructura de tablas ni fórmulas.

Se apoya en la arquitectura Qwen3.5 (etiqueta `qwen3_5`), entrenado desde MoganOCR-TR con el codificador visual congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5 (etiqueta `qwen3_5`), codificador visual congelado durante el ajuste |
| Parametros totales | 2.000 millones (según model card) |
| Parametros activos | no disponible (no es un modelo MoE según la información提供的) |
| Longitud de contexto | 32.768 tokens (`--max-model-len 32768` en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un VLM multimodal de tipo imagen-texto-a-texto con base Qwen3.5, de 2.000 millones de parámetros, que procesa la imagen de una página con una resolución de hasta 4.194.304 píxeles (límite por defecto del procesador) y genera hasta 8.000 tokens nuevos en decodificación voraz. El prompt es fijo: "Sayfayı markdown olarak yaz." ("Escribe la página como markdown"). La plantilla de chat mantiene el modo de pensamiento desactivado; si se menciona, aparece con las etiquetas *think* dentro del template conversacional.

El ajuste parte de MoganOCR-TR con el codificador visual congelado y consta de tres fases. Primera, GRPO con pérdida DAPO (TRL + vLLM), 125 pasos, 8 páginas × 8 muestras por paso sobre páginas donde el propio modelo mostraba desacuerdo entre muestras; la recompensa combina similitud de texto, F1 de filas y números de tabla, penalización a la salida vacía en páginas en blanco y cero en bucles o salidas truncadas. Segunda, un SFT corto (1 época, 1.086 páginas) con páginas en blanco que el RL no corrigió más las propias salidas de alta puntuación del modelo en páginas de texto para evitar olvido. Tercera, promedio de pesos al 50% entre el modelo RL y el modelo SFT, ya que el SFT aislado omitía alrededor del 5% de las páginas de texto. Se incluye además una cabeza MTP (`mtp.safetensors`) proveniente del modelo base MoganOCR-TR, no reentrenada para 1.5, que puede habilitarse en vLLM con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`; su velocidad no se ha vuelto a medir para esta versión.

## Capacidades
- Conversión de la imagen de una página completa a Markdown respetando el orden de lectura.
- Reconstrucción de tablas en HTML.
- Transcripción de fórmulas en LaTeX.
- Reconocimiento de caracteres turcos específicos: la prueba de caracteres turcos sube a 99,2 puntos en TurkishOCR-Bench.
- Detección de páginas en blanco, devolviendo salida vacía o solo el contenido real (número de página, `<figure/>`, casillas de formularios).
- Procesamiento de páginas escaneadas, con mejora de usabilidad de texto de 71,0 a 78,4.
- Modo conversacional (etiqueta `conversational`) con instrucción en turco.
- Modo de pensamiento desactivable; el uso recomendado es desactivado.
- No se documentan capacidades de tool calling, ejecución de agentes ni entrada de audio.

## Casos de uso
- Digitalización masiva de archivos turcos: alimentar lotes de escaneos con el prompt fijo y obtener Markdown estructurado con tablas y fórmulas convertibles a HTML y LaTeX para indexación posterior.
- Reconstrucción de libros escaneados: soporta páginas de hasta 4.194.304 píxeles y 8.000 tokens de salida, suficiente para transcribir páginas densas de texto corrido e imágenes.
- Extracción de tablas en informes y artículos científicos: la salida HTML de tablas permite alimentar parsers de extracción de datos sin pasar por un motor de tablas adicional.
- Procesamiento de documentos con fórmulas: la puntuación CDM de 97,8 en TurkishOCR-Bench y la salida LaTeX son adecuadas para transcripción de artículos técnicos y científicos.
- Flujos de escaneo con páginas en blanco o discontinuas: la mejora en páginas vacías evita bucles infinitos y pasajes memorizados en pipelines de escaneo por lotes.
- Integración como servicio de OCR vía API OpenAI-compatible: el modelo expone endpoint compatible con el cliente chat completions, pudiendo sustituir un motor OCR en producción sin cambiar interfaces.
- Sistemas de gestión documental para pymes turcas: transcripción de facturas, formularios y documentos de identidad en un modelo de 2B desplegable en una GPU individual.
- Migración sin cambios de código desde MoganOCR-TR: mismo tamaño, prompt y formato de salida.

## Benchmarks y rendimiento

| Métrica | MoganOCR-TR | MoganOCR-TR-1.5 |
|---|---|---|
| Puntuación TurkishOCR-Bench (TOB) | 89,9 | 91,9 |
| Text_TR | 89,4 | 91,0 |
| Table (TEDS) | 82,5 | 86,9 |
| Formula (CDM) | 97,8 | 97,8 |
| Clean pages | 65,8% | 68,3% |
| Unreliable pages | 26,8% | 24,7% |
| Pruebas de caracteres turcos | 97,6 | 99,2 |
| Páginas con bucle hasta el límite de tokens | 2 | 0 |

TurkishOCR-Bench consta de 488 páginas difíciles repartidas en 10 categorías, puntuadas con el pipeline publicado (`oku_puanla.py` + `tob_v3.py`, con CDM incluido). No se han publicado comparaciones con modelos externos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 2.000 millones de parámetros en bfloat16 se estima en torno a 4-5 GB de pesos más activaciones (no confirmado en la información proporcionada).
- GPU recomendadas: no disponibles datos específicos; el ejemplo de despliegue usa `device_map="auto"` y `dtype="bfloat16"`.
- Cabida en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM (con ejemplo de `vllm serve`) y Transformers (`AutoModelForImageTextToText` y `AutoProcessor`).
- Latencia y throughput: no disponibles. La cabeza MTP permitía acelerar con `num_speculative_tokens` 3, pero la ganancia no se ha vuelto a medir para 1.5.
- Límites de recursos: imágenes de hasta 4.194.304 píxeles, 32.768 tokens de contexto y 8.000 tokens nuevos de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| MoganOCR-TR-1.5 | 2.000 M | 32.768 tokens | 91,9 TOB; TEDS 86,9 | Apache 2.0 |
| MoganOCR-TR | 2.000 M | no disponible | 89,9 TOB; TEDS 82,5 | Apache 2.0 |
| Otros modelos de OCR sobre Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con modelos OCR como GOT-OCR, Nougat o Pipax en la información proporcionada.

## Limitaciones y advertencias
- Debe usarse con la plantilla de chat del modelo y la instrucción fija en turco `Sayfayı markdown olarak yaz.`; otras instrucciones pueden empeorar la salida.
- El modo de pensamiento debe mantenerse desactivado y la decodificación debe ser voraz (temperatura 0).
- Mantener el límite de imagen del procesador a 4.194.304 píxeles; los resultados publicados se midieron con ese valor.
- Con el límite de salida de 8.000 tokens, las páginas más largas pueden truncarse.
- Idmomas limitados a turco e inglés; no se garantiza buen rendimiento en otros idiomas.
- El modelo puede alucinar pasajes memorizados en páginas en blanco, aunque la versión 1.5 reduce este fallo con salida vacía; conviene validar el resultado de salida vacía en escaneos defectuosos.
- La métrica de páginas fiables sigue siendo del 75,3%, con un 24,7% de páginas poco fiables; se recomienda revisión humana en documentos críticos.
- La cabeza MTP proviene del modelo base y no está reentrenada para 1.5; su aceleración no está confirmada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía de exactitud.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/moganai/MoganOCR-TR-1.5
- Página del modelo: https://moganai.com/en/models/moganocr-tr-1-5
- Benchmark TurkishOCR-Bench (Space): https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Modelo anterior MoganOCR-TR: https://huggingface.co/moganai/MoganOCR-TR
- Apoyo al proyecto: https://buymeacoffee.com/moganai
