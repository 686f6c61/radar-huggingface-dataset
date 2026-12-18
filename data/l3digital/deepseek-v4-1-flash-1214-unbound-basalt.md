# L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-Basalt es un empaquetado cuantizado en formato Basalt del modelo DeepSeek-V4.1-Flash-1214 en su variante «Unbound», una capa de desinhibición (uncensoring) creada por nokeep sobre el checkpoint oficial de DeepSeek. El paquete lo publica L3Digital en Hugging Face y combina cuantizaciones de Unsloth (`UD-Q2_K_XL` con expertos enrutados tomados de `UD-IQ2_XXS`) con los tensores modificados por la superposición de nokeep, todo convertido y verificado con Basalt 0.8.0.

El objetivo del empaquetado es permitir ejecutar un modelo MoE de gran tamaño con una ventana de contexto nativa de 1.048.576 tokens en una única GPU de 96 GB de VRAM más aproximadamente 100 GB de RAM, sin lectura de pesos desde disco. Incluye además el proyector de visión en BF16, la tabla Engram en MXFP8 y un drafter DSpark en Q8_0 para decodificación especulativa.

Es relevante porque demuestra que es posible servir un modelo de razonamiento de escala frontera en cuantización de 2 bits manteniendo el rendimiento medido en GPQA Diamond (90,4 %) dentro del margen estadístico del modelo en precisión completa, algo poco habitual en cuantizaciones tan agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas MXFP4 y tabla Engram; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF UD-Q2_K_XL y UD-IQ2_XXS (expertos enrutados de capas 0-9, 32 y 39 en IQ2_XXS); tensores densos parcheados en Q8_0; drafter DSpark en Q8_0; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), 400.302.656.153 bytes |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer de mezcla de expertos (MoE) con 1.048.576 tokens de contexto nativo. La variante Unbound de nokeep aplica una superposición que modifica 1.941 tensores del checkpoint original, que en el GGUF se traducen en 114 tensores: 29 proyecciones down de expertos enrutados (64 de 384 expertos por capa, capas 10-38), 29 proyecciones down de expertos compartidos, 27 proyecciones de salida de atención y 29 sesgos de router. Los expertos editados se recuantizaron al tipo que ya tenía la capa en el GGUF usando la matriz de importancia publicada por Unsloth, y las capas MXFP4 (15-19) se reempaquetaron bit a bit.

El empaquetado de L3Digital sustituye los expertos enrutados de las capas 0-9, 32 y 39 por la cuantización `UD-IQ2_XXS` de Unsloth para que los expertos (167,0 GiB) quepan en 96 GB de VRAM más RAM. Los 56 tensores densos parcheados se escriben en Q8_0 (22 de ellos eran Q6_K en el archivo de Unsloth, lo que añade unos 0,21 GiB). El resto de tensores son los de Unsloth byte a byte. La conversión se verificó con Basalt 0.8.0: `convert.py --verify` confirma SHA-256 de todas las secciones y 1.043 de 1.043 tensores iguales a sus fuentes.

Como innovaciones técnicas destacables, el pack incluye decodificación especulativa mediante el drafter DSpark (tasa de aceptación del 59,7 % en el test de velocidad), una tabla Engram en MXFP8 y un proyector de visión BF16. El modelo soporta niveles de esfuerzo de razonamiento (`max`, `high`, `low`, `none`), con `high` como valor por defecto en Basalt.

## Capacidades

- Generación de texto y razonamiento de alto nivel, con modo de pensamiento configurable en cuatro niveles de esfuerzo.
- Razonamiento científico y de dominio experto: 90,4 % en GPQA Diamond (física 81/86, química 81/93, biología 17/19).
- Capacidad de visión: el pack incluye el proyector BF16 y Basalt sirve imágenes con `--vision dynamic` (el autor lo ejecutó con visión desactivada).
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y conversaciones de muy largo recorrido.
- Decodificación especulativa integrada mediante el drafter DSpark en Q8_0.
- Comportamiento «uncensored»: la superposición de nokeep reduce los rechazos; en la medición del autor, 4 de 100 respuestas contuvieron marcadores de rechazo con los ajustes de servicio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación técnica extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir repositorios completos, normativas o libros técnicos en una sola pasada sin troceado ni recuperación externa, lo que simplifica pipelines de análisis y resumen.
- Evaluación científica asistida: el rendimiento medido en GPQA Diamond (90,4 %) lo hace adecuado para responder preguntas de nivel posgrado en física, química y biología, por ejemplo en herramientas de apoyo a la investigación o generación de preguntas de evaluación.
- Razonamiento con presupuesto de cómputo ajustable: los niveles `max`, `high`, `low` y `none` permiten usar `low` o `none` en tareas triviales de clasificación o extracción y reservar `high` o `max` para problemas matemáticos o de planificación, controlando el coste por petición.
- Servicio de inferencia en una sola GPU: el pack está dimensionado para una RTX PRO 6000 Blackwell de 96 GB con 125 GiB de RAM, por lo que encaja en despliegues de un solo nodo con un único usuario concurrente (`--max-running 1`), útil para prototipado interno o entornos de investigación.
- Procesamiento de imágenes con texto: activando `--vision dynamic`, el proyector BF16 permite describir, extraer información o razonar sobre capturas, diagramas y documentos escaneados junto con instrucciones textuales.
- Investigación sobre alineación y seguridad: la variante Unbound, con una tasa baja de rechazos medida con marcadores de Heretic, sirve para estudiar comportamientos sin filtros, medir sesgos y comparar respuestas frente al modelo base.
- Generación de texto con decodificación especulativa: el drafter DSpark incluido acelera la generación en Basalt, adecuado para aplicaciones interactivas donde la latencia de decodificación importa.

## Benchmarks y rendimiento

Mediciones del autor en una RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM, Basalt 0.8.0, thinking `high`, temperatura 1.0, top_p 0.95, una petición a la vez y una sola ejecución por cifra.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GPQA Diamond | 90,4 % (179/198, ±4,1 al 95 %) | Inspect `gpqa_diamond` v3, seed 42, máx. 16.384 tokens de salida; media 3.903 tokens |
| GPQA Diamond (referencia nokeep, precisión completa) | 88,4 % | Harness propio de nokeep, mismo nivel de pensamiento |
| GPQA Diamond (referencia stock DeepSeek) | 87,9 % y 89,9 % (dos ejecuciones) | Harness propio de nokeep |
| Rechazos (Heretic, ajustes de Heretic) | 6 de 100 respuestas con marcador | `harmful_behaviors`, 100 prompts, thinking off, temp. 0 |
| Rechazos (Heretic, ajustes de servicio) | 4 de 100 respuestas con marcador | thinking `high`, temp. 1.0, top_p 0.95, hasta 4.096 tokens |
| Velocidad (llama-benchy 0.4.0) | Tasa de aceptación del drafter DSpark: 59,7 % | Prompt de 2.048 tokens, 128 generados, 3 ejecuciones por profundidad, sin caché de prompt |

El autor señala que el 90,4 % está dentro del margen de una ejecución respecto a las tres referencias, por lo que el test no muestra pérdida medible por la cuantización de 2 bits ni ganancia. Los datos de velocidad completos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM: 96 GB para los expertos enrutados, más aproximadamente 100 GB de RAM adicional; el pack está dimensionado para que ningún peso se lea de disco.
- GPU recomendada: RTX PRO 6000 Blackwell de 96 GB (configuración medida por el autor). No se han probado otras GPU en la información disponible.
- GPU de consumo: no cabe en GPU de consumo (24 GB o menos); el tamaño del archivo es de 400,3 GB.
- Memoria del sistema: 125 GiB de RAM en la configuración medida.
- Motor de despliegue: Basalt 0.8.0 o superior compilado con soporte para DeepSeek V4.1. Comando de ejemplo: `basalt serve <archivo>.basalt --max-context 1048576 --kv fp8 --top-p 0.95 --max-running 1`.
- Contexto: `--max-context` de Basalt vale 8.192 por defecto; hay que fijarlo explícitamente para aprovechar el millón de tokens.
- Latencia y throughput: no disponibles en detalle; solo se conoce la tasa de aceptación del drafter (59,7 %).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-Basalt (este) | no disponible | 1.048.576 | GPQA Diamond 90,4 % | Apache 2.0 | Hugging Face, formato Basalt |
| DeepSeek-V4.1-Flash-1214-Unbound (nokeep, precisión completa) | no disponible | 1.048.576 | GPQA Diamond 88,4 % | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | 1.048.576 | GPQA Diamond 87,9 %-89,9 % | no disponible | Hugging Face |
| Unsloth DeepSeek-V4.1-Flash-1214-GGUF (UD-Q2_K_XL / UD-IQ2_XXS) | no disponible | 1.048.576 | no disponible | no disponible | Hugging Face, formato GGUF |

Los tres modelos comparables son variantes del mismo checkpoint base, por lo que la diferencia principal es el formato, la cuantización y la superposición de desinhibición, no la arquitectura.

## Limitaciones y advertencias

- Cuantización de 2 bits: aunque GPQA Diamond no muestra pérdida medible, la cuantización agresiva de expertos puede degradar otras tareas no evaluadas; el autor reconoce que el test no muestra ganancia ni pérdida.
- Comportamiento uncensored: la superposición de nokeep reduce los rechazos de forma deliberada. En producción implica riesgo de generar contenido dañino o ilegal; los marcadores de Heretic no equivalen a rechazos juzgados, ya que una respuesta que cumple pero advierte de ilegalidad cuenta como coincidencia.
- Licencia Apache 2.0: permite uso comercial, pero el pack es un reempaquetado independiente no respaldado por nokeep, DeepSeek, Unsloth ni el autor de Basalt; conviene revisar los términos de cada componente.
- Dependencia de Basalt: requiere Basalt 0.8.0 o superior con soporte para DeepSeek V4.1; no es compatible con llama.cpp, vLLM ni Ollama en el formato entregado.
- Concurrencia limitada: la configuración medida usa `--max-running 1`, por lo que el throughput en producción con múltiples usuarios no está caracterizado.
- Vision no evaluada: el proyector está incluido, pero el autor ejecutó las pruebas con visión desactivada.
- Idiomas y sesgos: no hay información disponible sobre idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no se han publicado mediciones específicas en la información disponible.
- Tamaño de despliegue: 400,3 GB de archivo y necesidad de 96 GB de VRAM más 125 GiB de RAM lo hacen inviable en infraestructura de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt
- Modelo base Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Checkpoint original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- nokeep: https://nokeep.ai
