# AirrickD/Qwen4-35B-A3B-Uncensored-STQ-2.000bpw-6GB-8GB-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-STQ-2.000bpw-6GB-8GB-Basalt es un paquete cuantizado de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de Qwen4-35B-A3B, en su variante sin censura de spellbreak, redistribuido por AirrickD para el runtime Basalt. El modelo original tiene 35.000 millones de parametros totales con 3.000 millones activos por token (de ahi el sufijo A3B), e incluye capacidades de vision, tarjeta que lo declara con el pipeline `image-text-to-text`.

La relevancia de esta version es el formato de compresion STQ PAIR1 (Trellis quantization con rotacion de Hadamard y asignacion de bits por experto), que permite ejecutar un modelo MoE de 35.000 millones de parametros en GPUs consumer de 6-8 GB de VRAM. El archivo incluye la tabla de embeddings PLE de 10,73 GiB, que Basalt transmite desde NVMe sin ocupar RAM ni VRAM; solo los expertos enrutados (7,65 GiB) y el backbone necesitan residir en GPU.

El paquete contiene 100 tensores de atencion modificados para eliminar rechazos, sustituidos sobre los packs originales de florian862-art, con controles de integridad que verifican todos los checksums de seccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aprox.) |
| Parametros activos | 3.000 millones (aprox.) |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona estabilidad en bucles de 16k tokens) |
| Tipos de cuantizacion | STQ PAIR1, trellis quantization, 2,000 bpw (el archivo principal es 2.500 bpw, 8 GB) |
| Idiomas soportados | Ingles, aleman, frances, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propio del runtime Basalt, single-file) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B en su version sin censura de spellbreak, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos. La cuantizacion aplicada es STQ PAIR1, que combina trellis coding estructurado sobre tiles de pesos rotados con Hadamard, asignacion de tasas de bits mixtas por experto (mayor precision en expertos de alto impacto, menor en los frios) y compensacion de error consciente de activaciones.

La construccion del paquete partio de los packs stock de florian862-art, sustituyendo unicamente los 100 tensores de proyecciones de atencion que spellbreak modifico para eliminar censura; los expertos enrutados no se recuantizaron. El control de calidad reprodujo los 100 tensores byte a byte con las tensores originales, y solo las secciones `dense_i8` y `meta` difieren de los packs fuente, con verificacion de todos los checksums. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en modelo MoE con activacion esparsa.
- Capacidades de vision segun el pipeline `image-text-to-text` declarado.
- Soporte multilingue: ingles, aleman, frances, chino y otros idiomas.
- Modo sin censura: los 100 tensores de atencion modificados eliminan rechazos en prompts que el modelo base rechazaria.
- Decodificacion especulativa mediante dos drafters incluidos en el paquete.
- Compatibilidad con entorno Basalt v0.7.3 o superior (funcionalidad `qwen4exp` STQ-Trellis).

## Casos de uso

- Inferencia en GPUs de gama baja: ejecutar un MoE de 35.000 millones en tarjetas de 6-8 GB VRAM (RTX 4060 Laptop, GTX 1660, RTX 3050), donde un modelo de este tamano en formato BF16 seria inviable.
- Generacion de codigo en produccion: con 3.000 millones de parametros activos y decodificacion especulativa, apto para asistencia de codigo en entornos con poca VRAM; el autor reporta 51 tok/s en prompts de codigo sobre RTX 4060 Laptop.
- Procesamiento de imagenes y texto: gracias al soporte `image-text-to-text`, puede usarse para descripcion de imagenes y analisis multimodal en entornos consumer.
- Investigacion sobre cuantizacion extrema: util como referencia practica de compresion STQ PAIR1 y estudio de trade-offs calidad-velocidad en MoE.
- Chat multilingue sin restricciones: para aplicaciones donde se necesita un asistente sin filtros de rechazo en ingles, aleman, frances o chino.
- Despliegue en portatiles y estaciones con 16 GB DDR5: la streaming de la tabla PLE desde NVMe permite ejecutar el modelo en equipos con RAM limitada, segun los datos del autor (38-50 tok/s en codigo).

## Benchmarks y rendimiento

| Metrica | Este pack (2.000 bpw) | Pack 2.500 bpw 8 GB | Pack 2.25 bpw Abliterated |
|---|---|---|---|
| BF16 KLD (417 conversaciones) | 0,268 | 0,173 | 0,310 |
| Top-1 | No disponible | No disponible | No disponible |
| Tok/s prompt simple (RTX 4060 Laptop 8GB/16GB DDR5) | 68 | 49 | No disponible |
| Tok/s codigo (mismo equipo) | 51 | 38 | No disponible |

Datos adicionales del autor para comparar formatos: el pack STQ 4.000bpw-24GB es 1,7 GiB menor que el pack NVFP4 de Basalt con KLD BF16 un 13,0% menor (0,0628 frente a 0,0721) y Top-1 de 94,03% frente a 93,71%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB para el archivo principal (expertos enrutados 7,65 GiB); la tabla PLE de 10,73 GiB se transmite desde NVMe sin consumir RAM ni VRAM.
- GPU objetivo: NVIDIA Blackwell (RTX 50xx) con Basalt oficial v0.7.3+; NVIDIA Ada (RTX 40xx) con Basalt-Ada v0.7.3-ada.1+; NVIDIA Ampere con Basalt-Ampere v0.10.0-ampere.1+.
- Cabe en GPU consumer: si, en tarjetas de 6-8 GB como RTX 4060 Laptop (medida por el autor: 68 tok/s en prompt simple, 51 tok/s en codigo, con 16 GB DDR5).
- Opciones de despliegue: exclusivamente Basalt (y sus forks Ada y Ampere). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se requiere SSD NVMe para el streaming directo de la tabla PLE (`--ple-io direct`); el archivo ocupa 22,8 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | KLD BF16 | Velocidad (RTX 4060 Laptop) | Licencia |
|---|---|---|---|---|---|
| Este pack (STQ 2.000bpw) | 35B totales / 3B activos | `.basalt` | 0,268 | 68 / 51 tok/s | Apache 2.0 |
| Qwen4-35B-A3B-Uncensored-STQ-2.500bpw-8GB | 35B / 3B | `.basalt` | 0,173 | 49 / 38 tok/s | Apache 2.0 |
| Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB | 35B / 3B | `.basalt` | 0,310 | No disponible | Apache 2.0 |
| Qwen4-35B-A3B-STQ-Basalt (stock, florian862-art) | 35B / 3B | `.basalt` | No disponible | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- El KLD BF16 de 0,268 es notablemente superior al del pack de 2.500 bpw (0,173): este paquete prioriza velocidad y bajo uso de VRAM frente a calidad.
- La variante "uncensored" elimina filtros de rechazo mediante 100 tensores de atencion modificados; el contenido generado puede ser inapropiado y requiere responsabilidad del operador.
- Dependencia exclusiva del runtime Basalt v0.7.3 o superior: no es compatible con herramientas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- El modelo base es Qwen4-35B-A3B, cuyos detalles de entrenamiento, contexto exacto y sesgos no se documentan en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo cuantizado a 2 bpw con KLD elevado.
- Requiere SSD NVMe para el streaming de la tabla PLE; en discos lentos el rendimiento se degrada.
- La compatibilidad por generacion de GPU exige forks comunitarios para Ada y Ampere; en Blackwell se usa la version oficial.

## Enlaces

- Hugging Face: https://huggingface.co/AirrickD/Qwen4-35B-A3B-Uncensored-STQ-2.000bpw-6GB-8GB-Basalt
- Modelo base: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Packs stock: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Pack alternativo 2.500 bpw: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Pack Abliterated 2.25 bpw: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Fork Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/releases?page=2#release-v0.7.3-ada.1
- Fork Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere/releases#release-v0.10.0-ampere.1
- Herramientas de construccion: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt/tree/main/tools
