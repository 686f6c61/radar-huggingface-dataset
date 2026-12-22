# geoffsym/spellbreak_Qwen4-35B-A3B-uncensored-basalt

## Resumen

`geoffsym/spellbreak_Qwen4-35B-A3B-uncensored-basalt` es un paquete cuantizado en formato Basalt del modelo `spellbreak/Qwen4-35B-A3B-uncensored`, un fine-tune sin censura de `Qwen/Qwen4-35B-A3B`. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, con soporte multimodal de imagen y texto (`image-text-to-text`) y una ventana de contexto que el autor configura hasta 1.048.576 tokens en sus ejemplos de servicio.

El paquete lo publica el usuario `geoffsym` y su aportación principal no es el entrenamiento, sino la conversión a dos formatos de precisión reducida para el motor Basalt: `NVFP4` (31,90 GiB) y `MXFP8` (57,50 GiB), ambos con el drafter DFlash 2 y la capa MTP del checkpoint original. Es relevante porque permite ejecutar un MoE multimodal de 35B en una única GPU NVIDIA Blackwell, incluida una tarjeta de 16 GB con streaming de expertos desde RAM del sistema.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 96,0 GB. El modelo se publicó el 21 de diciembre de 2026 y cuenta con 204 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de atencion, GDN, expertos compartidos, hiperconexiones y vision; no se detalla la arquitectura completa en la informacion disponible |
| Parametros totales | 35B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion de ejemplo del autor; benchmarks tambien con 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos en FP4, escalas por minimos cuadrados) y MXFP8 (expertos MXFP8 tipo 46, proyecciones densas Q8_0, hiperconexiones hc8 int8 con escala fp16, cabeza de salida int8, tabla n-gram Q8_0); KV cache fp16 o int8 |
| Idiomas soportados | No disponible (el modelo base Qwen suele ser multilingue, pero la model card no lo especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), con dos packs: NVFP4 y MXFP8 |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un MoE de 35B parametros totales con aproximadamente 3B activos por token, que incluye atencion, capas GDN (probablemente gated delta network o similar, aunque la sigla no se desarrolla en la informacion disponible), expertos compartidos, hiperconexiones y un modulo de vision que permite la tarea `image-text-to-text`. El checkpoint incluye una capa MTP (multi-token prediction) y el paquete anade un drafter DFlash 2 para decodificacion especulativa, lo que explica las tasas de aceptacion de borradores del 56-59 % reportadas en los benchmarks.

Sobre el entrenamiento del modelo base no hay datos en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: el pack NVFP4 se construyo con Basalt `0.10.0.253.ge77f16cd9` usando `--ple-q iq4_nl`, `--dense-i8 only`, `--head-i8` y el drafter DFlash 2; los expertos enrutados se redondearon con escalas por minimos cuadrados en lugar de la calibracion oficial `--expert-stats`, lo que segun el autor anade unos 0,007 KLD (0,4 % top-1) respecto al pack calibrado. El pack MXFP8 usa `--experts-mxfp8 0-39`, `--dense-q8-0`, `--ple-q q8_0` y `--head-i8`. Los pesos MTP se verificaron byte a byte contra `jesdga/Qwen4-35B-A3B-Basalt`.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B parametros activos por token.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con vision dinamica activada mediante `--vision dynamic`.
- Contexto muy largo: hasta 1.048.576 tokens en la configuracion de servicio recomendada, con KV cache en int8.
- Decodificacion especulativa con drafter DFlash 2 y capa MTP, con tasas de aceptacion de borradores del 56,8-58,7 %.
- Variante "uncensored": el fine-tune elimina o relaja los filtros de rechazo del modelo base, aunque la model card no detalla el metodo de entrenamiento.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento con etiquetas think.

## Casos de uso

- Procesamiento de documentos largos con vision: el modelo acepta imagenes y texto y soporta hasta 1.048.576 tokens de contexto, por lo que puede analizar contratos, informes o libros completos con figuras en una sola pasada sin troceado.
- Atencion al cliente multi-turno: la ventana de contexto de 1M tokens permite mantener historiales extensos y adjuntar capturas o imagenes del usuario, con KV cache int8 para contener el consumo de memoria.
- Inferencia en estaciones de trabajo con una sola GPU Blackwell: el pack NVFP4 de 31,90 GiB cabe en tarjetas de 32-48 GB y, con streaming de expertos desde RAM, incluso en una RTX 5060 Ti de 16 GB con 64 GB de RAM de sistema.
- Generacion de codigo y analisis tecnico: el modelo base Qwen4-35B-A3B es de proposito general y el fine-tune mantiene esas capacidades; el contexto largo permite incluir repositorios o ficheros completos en el prompt.
- Investigacion sobre modelos sin censura: util para estudiar comportamiento de modelos con filtros relajados en entornos controlados, comparando contra el modelo base con la misma cuantizacion.
- Servicio de alto rendimiento con decodificacion especulativa: con el drafter DFlash 2 se alcanzan 192,2 t/s de decodificacion en NVFP4 a contexto de 1M en una RTX 5060 Ti, adecuado para aplicaciones interactivas.
- Evaluacion de precision de cuantizacion: los dos packs (NVFP4 y MXFP8) permiten comparar el impacto de la precision en calidad y velocidad sobre el mismo checkpoint.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.10.0.253.ge77f16cd9`:

| Pack | Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de borrador | VRAM (GiB) | RAM (GiB) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| NVFP4 | 262.144 | fp16 | 2.048 | 1971,0 | 159,6 | 56,8 % | 13,99 | 21,80 |
| NVFP4 | 1.048.576 | int8 | 2.048 | 2117,4 | 192,2 | 57,1 % | 13,99 | 21,81 |
| MXFP8 | 262.144 | fp16 | 2.048 | 677,1 | 94,9 | 58,7 % | 13,94 | 34,41 |
| MXFP8 | 1.048.576 | int8 | 2.048 | 719,1 | 95,3 | 58,1 % | 13,94 | 35,93 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad es la degradacion estimada del pack NVFP4 sin calibracion oficial: unos 0,007 KLD (0,4 % top-1) frente al pack calibrado.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 ocupa 31,90 GiB en disco y el MXFP8 57,50 GiB; en ejecucion con streaming de expertos, el autor reporta 13,99 GiB de VRAM para NVFP4 y 13,94 GiB para MXFP8 en una tarjeta de 16 GB.
- RAM del sistema: 21,80-21,81 GiB para NVFP4 y 34,41-35,93 GiB para MXFP8 en los benchmarks; el autor indica que en tarjetas de 16 GB los expertos se transmiten desde RAM del sistema sin spill a SSD con 64 GB de RAM de host.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) exclusivamente; el ejemplo de servicio usa una RTX 5060 Ti de 16 GB. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Blackwell de 16 GB con streaming de expertos; en tarjetas Blackwell de 32 GB o mas el pack NVFP4 cabe completo.
- Opciones de despliegue: motor Basalt 0.7.0+ para NVFP4 y 0.7.2+ para MXFP8, mediante `basalt-inference serve`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Restriccion importante: los packs MXFP8 de Basalt solo funcionan en una unica GPU Blackwell; los modos multi-GPU peer y layer-split se rechazan al arrancar.
- Latencia y throughput: ver tabla de benchmarks (hasta 2117,4 t/s de prefill y 192,2 t/s de decode en NVFP4 con contexto de 1M y KV int8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/spellbreak_Qwen4-35B-A3B-uncensored-basalt | 35B totales, ~3B activos | Hasta 1.048.576 tokens (configuracion de ejemplo) | Basalt (NVFP4, MXFP8) | Apache 2.0 | Hugging Face, requiere Basalt y GPU Blackwell |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B totales, ~3B activos | No disponible | Checkpoint original (no especificado) | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales, ~3B activos | No disponible | Basalt | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de calidad para ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El pack NVFP4 no usa la calibracion oficial de expertos (`--expert-stats`): los expertos enrutados se redondearon con escalas por minimos cuadrados, lo que introduce una degradacion estimada de 0,007 KLD (0,4 % top-1) frente al pack calibrado.
- Dependencia fuerte de hardware: requiere NVIDIA Blackwell (`sm_120`) y el motor Basalt 0.7.0+ (0.7.2+ para MXFP8); no hay soporte documentado para otras GPU ni para motores estandar como vLLM o llama.cpp.
- Los packs MXFP8 solo funcionan en una unica GPU Blackwell; los modos multi-GPU peer y layer-split se rechazan al arrancar.
- En tarjetas de 16 GB el rendimiento depende del streaming de expertos desde RAM del sistema; se necesitan al menos 64 GB de RAM de host para evitar spill a SSD.
- El modelo es un fine-tune "uncensored": los filtros de seguridad del modelo base estan relajados, lo que implica mayor riesgo de generar contenido inapropiado o danino y responsabilidad adicional para quien lo despliega en produccion.
- No se documentan los idiomas soportados ni la composicion del dataset de entrenamiento, por lo que no se puede garantizar el rendimiento multilingue.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune intermedio deben verificarse por separado si se redistribuye.
- El repositorio ocupa 96,0 GB, lo que exige espacio de almacenamiento considerable para descargar ambos packs.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/spellbreak_Qwen4-35B-A3B-uncensored-basalt
- Modelo base del fine-tune: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
- Licencia Apache 2.0: https://huggingface.co/geoffsym/spellbreak_Qwen4-35B-A3B-uncensored-basalt/blob/main/LICENSE
