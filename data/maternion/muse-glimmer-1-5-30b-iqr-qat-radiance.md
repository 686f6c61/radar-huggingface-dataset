# maternion/Muse-Glimmer-1.5-30B-IQR-QAT-Radiance

## Resumen

Muse Glimmer 1.5 30B IQR QAT Radiance es una conversión comunitaria del modelo multimodal Muse Glimmer 1.5 30B en su variante INT4 QAT, empaquetada en contenedores `.rad` para el runtime Radiance. El modelo original pertenece a Meta Superintelligence Labs; la conversión la firma el usuario `maternion` y no es un lanzamiento oficial de Meta. La arquitectura es un transformer multimodal de 30.000 millones de parámetros con torre de visión en BF16 y pipeline `image-text-to-text`, pensado para tareas de visión y lenguaje.

El paquete ofrece dos contenedores: un IQ8R de 34,03 GiB como referencia casi sin pérdidas y un IQ4R-V4 de 22,24 GiB como objetivo de despliegue. Ambos incluyen tokenizador, plantilla de chat parcheada y un asistente DFlash2 integrado para decodificación especulativa. La relevancia práctica está en que IQ4R-V4 coloca los 14,42 GiB de pesos estáticos en una GPU AMD Radeon RX 9060 XT de 16 GB, con pérdida medida frente a la referencia IQ8R de KLD medio 0,015835 y concordancia top-1 del 95,393 % sobre 38.639 posiciones evaluadas.

La ficha describe una conversión en trabajo en curso: la calibración de las proyecciones de atención con Hessian está pendiente y sustituirá al archivo IQ4R una vez validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión BF16; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (max-model-len en la configuracion de ejemplo) |
| Tipos de cuantizacion | IQ8R (int8, group=256, rotacion FWHT) e IQ4R-V4 (trellis computado, tcq=16, rotacion FWHT de 128); origen INT4 QAT, group size 256 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con la politica de uso de Meta aplicable |
| Formato de pesos | Contenedores `.rad` para Radiance (IQ8R: 34,03 GiB; IQ4R-V4: 22,24 GiB); origen GGUF `UD-Q4_K_XL` de Unsloth |

## Arquitectura y entrenamiento

El modelo parte de Muse Glimmer 1.5 30B en BF16 (Meta Superintelligence Labs) y pasa por un checkpoint INT4 QAT con pesos empaquetados en 4 bits y group size 256. Sobre ese checkpoint se generó un GGUF dinámico `UD-Q4_K_XL` de Unsloth, que es la fuente de importación de los contenedores Radiance. La torre de visión se mantiene en BF16 y el tokenizador y la plantilla de chat están integrados en el mismo contenedor.

La cuantización de los contenedores no es uniforme. IQ8R usa proyecciones del transformer en int8 con rotación FWHT, cabeza de salida int8 sin rotar, proyecciones DFlash2 en IQ8R y una cabeza draft de 2 bits. IQ4R-V4 aplica U4 a `attn_q`, `attn_gate`, `attn_k` y `attn_v`, U5 a `attn_output`, U4 a `ffn_gate_up` y `ffn_down`, trellis computado con `tcq=16` y rotación FWHT de 128, y cabeza de salida en BF16. La calibración GPTQ de IQ4R se hizo con Hessian de activación registrados desde la referencia IQ8R sobre 49 documentos (642.892 tokens), cubriendo las 52 capas de `ffn_gate_up` y `ffn_down`; la calibración de atención está en curso.

## Capacidades

- Generación de texto y razonamiento en un modelo de 30B de parámetros, con ventana de 262.144 tokens configurable en Radiance.
- Comprensión de imagen y texto (`image-text-to-text`) mediante торre de visión en BF16; el límite de parches multimodales en la configuración de ejemplo es `mm-max-patches: 16384`.
- Decodificación especulativa mediante el asistente DFlash2 integrado, con `num-speculative-tokens: 15` en la configuración de referencia.
- Soporte de tool calling: la evaluación incluye un conjunto `hermes-fc-json` de 11.881 posiciones, lo que apunta a formato de function calling tipo Hermes.
- Uso multilingüe: el conjunto de evaluación incluye 7.850 posiciones de `multilingual`, aunque la lista de idiomas no está disponible.
- Modo de pensamiento o etiquetas think: no disponible en la información proporcionada.
- Capacidad de audio: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y mantener conversaciones largas gracias a la ventana de 262.144 tokens configurada en Radiance.
- Extracción de información de documentos escaneados: combinando visión y generación de texto, puede transcribir y estructurar datos de facturas o formularios, y el conjunto `hermes-fc-json` sugiere salida en JSON apta para integración.
- Agente con llamadas a herramientas: el soporte de function calling en formato Hermes permite construir agentes que consulten APIs y encadenen pasos; la concordancia top-1 del 94,23 % en `hermes-fc-json` es el punto débil a vigilar en ese formato.
- Generación de código asistida: el conjunto `code` obtuvo 97,53 % de concordancia top-1 frente a IQ8R, el mejor resultado por fuente del modelo, lo que lo hace adecuado para autocompletado y revisión de código.
- Razonamiento matemático y resolución de ejercicios: el conjunto `math` registra un KLD medio de 0,00560 y 97,06 % de concordancia top-1, los mejores valores globales, útil para tutores o validadores de cálculos.
- Despliegue en estaciones de trabajo con GPU AMD: el archivo IQ4R-V4 cabe en 16 GB de VRAM (14,42 GiB de pesos estáticos) en una RX 9060 XT, lo que permite inferencia local sin offload para prototipos y entornos de desarrollo.
- Validación de cuantizaciones: los contenedores IQ8R e IQ4R permiten medir divergencia KL sobre el mismo checkpoint QAT, útil para equipos que comparan esquemas de cuantización antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye una evaluación de divergencia KL entre la referencia IQ8R y el objetivo IQ4R-V4, sobre 38.639 posiciones de siguiente token en 149 documentos reservados, con prefill i8 KV y sin decodificación especulativa ni medios:

| Metrica | IQ8R (referencia) | IQ4R-V4 |
|---|---:|---:|
| KLD media | 0 | 0,015835 |
| KLD mediana | 0 | 0,003318 |
| KLD p90 | 0 | 0,036997 |
| KLD p95 | 0 | 0,065710 |
| KLD p99 | 0 | 0,182816 |
| KLD p99,9 | 0 | 0,6542 |
| KLD p99,99 | 0 | 1,7796 |
| KLD maxima | 0 | 2,7391 |
| Concordancia top-1 | 100 % | 95,393 % |
| Perplejidad | 6,1954 | 6,2044 (x1,0015) |

Desglose por fuente para IQ4R-V4:

| Fuente | Posiciones | KLD media | Mediana | p99 | p99,9 | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| code | 8.513 | 0,01117 | 0,000282 | 0,1625 | 0,4983 | 97,53 % |
| hermes-fc-json | 11.881 | 0,02399 | 0,004337 | 0,2606 | 1,1489 | 94,23 % |
| math | 5.236 | 0,00560 | 0,001957 | 0,0465 | 0,1244 | 97,06 % |
| multilingual | 7.850 | 0,01456 | 0,006424 | 0,1401 | 0,3378 | 94,50 % |
| prose | 5.159 | 0,01705 | 0,006300 | 0,1946 | 0,6366 | 94,22 % |

La cola agrupada puede subestimar la divergencia sobre el vocabulario completo; las cifras describen únicamente este conjunto de evaluación y no miden precisión en tareas.

## Requisitos de hardware

- IQ4R-V4: 22,24 GiB en disco, 14,42 GiB de pesos estáticos; probado en AMD Radeon RX 9060 XT de 16 GB (`gfx1200`) con Radiance 2.13.0 y el plugin `museglimmer`.
- IQ8R: 34,03 GiB en disco; puede requerir offload a host o varias tarjetas según la VRAM disponible.
- GPUs recomendadas: no disponible; el único hardware validado documentado es AMD RX 9060 XT 16 GB. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, IQ4R en 16 GB de VRAM; no se especifican otros modelos.
- Opciones de despliegue: Radiance 2.13.0 con plugin `museglimmer`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuración de referencia: `tp: 1`, `max-model-len: 262144`, `max-num-seqs: 8`, `max-num-batched-tokens: 2048`, `kv-cache-dtype: i8`, `num-speculative-tokens: 15`, `prefix-cache-mib: 4096`, `checkpoint-slots: 32`, `mm-max-patches: 16384`, `temp: 1.0`, `top-p: 0.95`, `top-k: 64`.
- Latencia y throughput: no disponibles; la card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de comparativas oficiales con otros modelos de 30B multimodales. La única comparación publicada es interna, entre los dos contenedores del mismo checkpoint QAT:

| Aspecto | IQ8R | IQ4R-V4 | BF16 original |
|---|---|---|---|
| Tamaño del contenedor | 34,03 GiB | 22,24 GiB | no disponible |
| Pesos estáticos en VRAM | no disponible | 14,42 GiB | no disponible |
| Proyecciones de atención | IQ8R (int8, group=256) | U4 en q, gate, k, v; U5 en output | BF16 |
| FFN | IQ8R | U4 con trellis tcq=16 y FWHT 128 | BF16 |
| Cabeza de salida | int8 sin rotar | BF16 | BF16 |
| KLD media frente a IQ8R | 0 | 0,015835 | no comparable (el QAT divergen del BF16) |
| Concordancia top-1 | 100 % | 95,393 % | no disponible |
| Uso previsto | Referencia y calibración | Objetivo de despliegue | Modelo de referencia de arquitectura |

Advertencia metodológica: la comparación IQ4R frente a IQ8R aísla el error añadido por pasar de 8 a 4 bits en Radiance; no mide la distancia entre el checkpoint QAT y el modelo BF16 original, que incluiría además la diferencia introducida por el propio QAT.

## Limitaciones y advertencias

- Es una conversión comunitaria independiente, no una publicación de Meta; la arquitectura y los pesos originales son de Meta Superintelligence Labs.
- Estado en trabajo en curso: el archivo IQ4R-V4 será reemplazado por una versión con calibración de atención y la tabla de KLD se actualizará al terminar la validación.
- La evaluación publicada mide divergencia KL, no precisión en tareas; no hay resultados de benchmarks estándar.
- La cola agrupada de tokens top-512 más cola combinada puede subestimar la divergencia real sobre el vocabulario completo.
- Fuente con peor degradación: `hermes-fc-json`, con 94,23 % de concordancia top-1 y p99,9 de 1,1489, lo que afecta a fiabilidad de function calling.
- Lista de idiomas no disponible; el soporte multilingüe solo está caracterizado por 7.850 posiciones en el conjunto de evaluación.
- Licencia Apache 2.0, pero con la política de uso de Meta aplicable, lo que puede restringir usos comerciales según sus términos.
- Despliegue dependiente del runtime Radiance y del plugin `museglimmer`; solo hay pruebas documentadas en una GPU AMD concreta (RX 9060 XT 16 GB), sin datos de rendimiento en otras arquitecturas.
- Las etiquetas `dflash` y `speculative-decoding` indican asistente especulativo integrado, pero no se reporta ninguna cifra de aceleración medida.
- La divergencia entre el checkpoint QAT y el modelo BF16 original no se midió, por lo que no debe inferirse la calidad frente a la versión no cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/maternion/Muse-Glimmer-1.5-30B-IQR-QAT-Radiance
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
