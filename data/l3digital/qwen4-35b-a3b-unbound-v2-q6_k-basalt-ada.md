# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada

## Resumen

Qwen4-35B-A3B-Unbound v2.0 Q6_K Basalt-Ada es un pack de inferencia para el modelo Qwen4-35B-A3B-Unbound v2.0, una edición sin censura de Qwen4-35B-A3B: un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, capacidad de lectura de texto e imágenes y una ventana de contexto de 262.144 tokens. Lo desarrolla el autor de Hugging Face L3Digital a partir de los pesos publicados por nokeep, y está empaquetado en un único archivo `.basalt` para el motor Basalt-Ada, un fork de Basalt orientado a las tarjetas NVIDIA RTX 40.

El pack integra en un solo archivo los pesos cuantizados (Q6_K con capas en Q8_0), el codificador de visión y dos borradores de decodificación especulativa (DFlash 2 y MTP). Su relevancia inmediata es práctica: permite ejecutar un modelo multimodal MoE de 35B en una GPU de 16 GB (medido en una RTX 4080 SUPER) siempre que se acompañe de 64 GB de RAM, manteniendo los expertos que no caben en la tarjeta en memoria del sistema. Por su naturaleza de derivado comunitario, no cuenta con respaldo del equipo Qwen, de nokeep ni de los autores de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y conexiones hiperconexión; 40 capas con 256 expertos cada una; codificador de visión; cabezal MTP y borrador DFlash 2 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (prompt más largo probado: 257.858) |
| Tipos de cuantizacion | Q6_K, Q8_0, Q2_0 (expertos del MTP), NVFP4 (borrador DFlash 2), BF16, FP32, INT8 (copias de hiperconexión) |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (un único archivo de 56.392.246.017 bytes, 52,5 GiB); fuente GGUF Q6_K-Paired de nokeep |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, del que se activan 3B de los 35B parámetros totales por token. La arquitectura combina atención estándar con capas de atención lineal, conexiones de tipo hiperconexión, un n-gram table de embeddings por capa y un codificador de visión con proyector, lo que le permite procesar entradas de texto e imagen.

La variante "Unbound" v2.0 es una edición sin censura realizada por nokeep sobre el modelo base, de la que no se especifican los datos de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO. La conversión a Basalt se hizo sin re-cuantizar: los pesos provienen del GGUF Q6_K-Paired de nokeep (generado con su matriz de importancia) y de sus 911 tensores solo se modificó uno —la proyección down de la capa 9, `blk.9.ffn_down_exps.weight`, pasada a Q8_0 desde los pesos BF16 originales— para habilitar la ruta rápida del motor en Basalt-Ada. El pack añade la decodificación especulativa con dos borradores: MTP y DFlash 2 (por defecto en el motor).

## Capacidades

- Generación de texto en inglés, chino y otros idiomas multilingües.
- Procesamiento de imágenes (pipeline `image-text-to-text`) con codificador de visión y proyector incluidos.
- Modo de razonamiento "thinking" activable y desactivable.
- Llamada a herramientas/funciones (tool calling) verificada; puntuación de 93,0/100 en tres ejecuciones.
- Razonamiento matemático (GSM8K) y generación de código (HumanEval).
- Razonamiento científico de nivel doctorado (GPQA Diamond).
- Decodificación especulativa con cabezal MTP y borrador DFlash 2.
- Contexto largo: ventana de 262.144 tokens con prompts de hasta 257.858 tokens probados.
- Vídeo: no probado según la model card.

## Casos de uso

- **Atención al cliente multimodal con historial largo**: conversaciones de varios turnos con imágenes de producto, capturas de error o documentos adjuntos, apoyándose en los 262.144 tokens de contexto para retener todo el historial sin truncar.
- **Análisis de documentos extensos y facturas**: extracción de datos con OCR implícito mediante el codificador de visión sobre imágenes de facturas, contratos o formularios, combinando la lectura de imagen con el contexto largo para documentos de cientos de páginas.
- **Asistentes de código con llamada a herramientas**: generación y revisión de código (93,3% en HumanEval sin thinking) integrada en pipelines que ejecutan herramientas externas, ejecutan tests o consultan APIs mediante function calling.
- **Agentes de investigación con razonamiento multi-paso**: activando el modo thinking para descomponer problemas complejos (GPQA Diamond 84,8%) y encadenar llamadas a herramientas en flujos autónomos.
- **Copilotos de desarrollador en local sin restricciones de contenido**: la edición "uncensored" evita rechazos en tareas legítimas sensibles (análisis de seguridad, redacción literaria, ciberseguridad), con solo 2-3 rechazos sobre 100 en las pruebas con think activado.
- **Prototipado y evaluación de modelos MoE en hardware de consumo**: gracias a mantener los expertos no residentes en RAM, equipos con una RTX 4080/4090 y 64 GB de RAM pueden probar un modelo de 35B multimodal, útil para investigación sin acceso a clústeres.
- **Razonamiento silencioso en producción**: el modo thinking off mantiene precisiones equivalentes (96,0% GSM8K primeros 200, 93,3% HumanEval) con menor coste de generación, adecuado para servicios de baja latencia.

## Benchmarks y rendimiento

Datos medidos en una RTX 4080 SUPER (16 GB) con 64 GB de RAM, comparados con el motor Strata en la misma máquina cuando está disponible:

| Benchmark | Basalt-Ada (este pack) | Strata (referencia misma máquina) |
|---|---|---|
| GPQA Diamond | 84,8% | 86,9% |
| Tool calling (ToolEval) | 93,0 / 100 (media de 3 ejecuciones) | 93,7 / 100 |
| GSM8K (primeros 200, thinking off) | 96,0% | 96,0% |
| HumanEval (thinking off) | 93,3% | 92,1% |
| Rechazos sobre 100 peticiones (thinking on) | 3 y 0 (dos jueces) | 2 y 2 |
| Rechazos sobre 100 peticiones (thinking off) | 13 y 11 | 12 y 11 |

La model card señala que no hay diferencias medibles en precisión entre motores en GSM8K, HumanEval y tool calling; en GPQA Diamond la diferencia de 2,1 puntos no se concluye significativa con una sola ejecución.

## Requisitos de hardware

- VRAM: cabe en 16 GB de una RTX 4080 SUPER, con al menos 586 MiB libres; el resto de expertos reside en RAM (hasta unos 37,5 GiB en uso).
- Memoria del sistema: 64 GB de RAM recomendados, ya que los expertos no residentes se cargan desde RAM.
- GPU recomendadas: tarjetas NVIDIA RTX 40 (RTX 4080 SUPER validada). Para RTX 50/Blackwell existen packs Q8_0 (L3Digital) y MXFP8/NVFP4 (nokeep).
- Motor obligatorio: Basalt-Ada v0.10.0-ada.2 (fork comunitario de Basalt); el Basalt original no funciona con este pack.
- Opciones alternativas: no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI para este pack; para tarjetas de 8-16 GB la documentación de Basalt-Ada lista packs comunitarios más pequeños.
- Latencia y throughput: no se proporcionan cifras concretas de tokens por segundo en la información disponible; el pack activa decodificación especulativa (DFlash 2 por defecto, MTP disponible).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión destacada | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2 Q6_K Basalt-Ada (este) | 35B / 3B activos | 262.144 | GPQA 84,8%, HumanEval 93,3% (thinking off) | Apache-2.0 | `.basalt` para RTX 40 |
| Qwen4-35B-A3B-Unbound v2 Q8_0 Basalt (L3Digital) | 35B / 3B activos | 262.144 (heredado) | No disponible | Apache-2.0 | `.basalt` para Blackwell |
| Qwen4-35B-A3B-Unbound Basalt de nokeep (MXFP8/NVFP4) | 35B / 3B activos | 262.144 (heredado) | No disponible | Apache-2.0 | `.basalt` para Blackwell |
| Qwen4-35B-A3B base (versión original sin editar) | 35B / 3B activos | 262.144 | No disponible en la información | Apache-2.0 (según este pack) | GGUF comunitario para 8-16 GB |

## Limitaciones y advertencias

- La edición "uncensored" reduce los rechazos pero no los elimina: entre 13 y 11 rechazos sobre 100 con thinking off, y 3-0 con thinking on, según dos modelos jueces.
- Riesgo de alucinación estándar en modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo o toxicidad en la información disponible.
- Sesgos conocidos: no disponibles.
- Contexto: soporta 262.144 tokens, pero no se documentan comportamientos de degradación en los extremos del contexto salvo la prueba funcional a 257.858 tokens.
- Idioma: la model card lista en, zh y multilingüe; el rendimiento en idiomas distintos de inglés y chino no está evaluado en la información.
- Compatibilidad de motor restrictiva: requiere Basalt-Ada v0.10.0-ada.2; el motor Basalt original no carga este pack. Basalt-Ada es un proyecto comunitario cuyos autores de este pack no han revisado por completo.
- Herramienta de conversión comunitaria: conversión independiente de L3Digital, no avalada por el equipo Qwen, nokeep, RadixArk ni los autores de Basalt o Basalt-Ada.
- Solo se han validado dos borradores (MTP y DFlash 2) y no se ha probado vídeo; los datos de rendimiento provienen de una sola GPU y una sola ejecución por prueba (excepto tool calling).
- Licencia Apache-2.0 en la model card, sin restricciones comerciales declaradas; verificar el `NOTICE` y `LICENSE` incluidos en el pack para atribuciones de componentes derivados.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada
- Modelo base nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Web de nokeep: https://nokeep.ai
- Motor Basalt-Ada (KurrynDev13): https://github.com/KurrynDev13/Basalt-Ada
- Release Basalt-Ada v0.10.0-ada.2: https://github.com/KurrynDev13/Basalt-Ada/releases/tag/v0.10.0-ada.2
- Documentación de modelos en Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/blob/v0.10.0-ada.2/docs/models/qwen4-35b-a3b.md
- Motor Basalt original: https://github.com/jesdga95/basalt
- Packs MXFP8/NVFP4 de nokeep para Blackwell: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack Q8_0 de L3Digital para Blackwell: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Colección Basalt Model Packs de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil de L3Digital: https://huggingface.co/L3Digital
