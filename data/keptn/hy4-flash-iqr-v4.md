# keptn/hy4-flash-iqr-v4

## Resumen

Hy4-flash-iqr-v4 es una cuantización de precisión mixta del modelo multimodal tencent/Hy4-flash, publicada por el usuario keptn bajo el identificador keptn/hy4-flash-iqr-v4. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada para el motor de inferencia radiance sobre GPUs AMD RDNA 4, empaquetada en cuatro ficheros con formato propietario `.rad` de entre 120,89 y 146,84 GiB. El modelo base es un transformer de mezcla de expertos (MoE) con 41 capas enrutadas y 512 expertos por capa, según detalla la model card, y una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de cuantización especializada para hardware AMD: usa pesos EXL3-V3 (trellis) con codebook `mad` y precisión mixta entre 2,0 y 6,0 bits por peso, además de decodificación especulativa con un drafter `DFly2` (IQ8R) y N-gram prompt lookup. Está pensada para desplegarse en 2 o 4 tarjetas Radeon AI PRO R9700 de 32 GB, un escenario poco cubierto por las herramientas habituales (vLLM, llama.cpp) centradas en CUDA.

El pipeline declarado es image-text-to-text, de modo que el modelo acepta texto, imagen y vídeo (con matices: la versión stock 2.4.1 de radiance requiere `mm-max-patches: 0` hasta que se fusione el procesador de visión de Hy4). La licencia es `tencent-hy-license`, no estándar y con posibles restricciones de uso comercial que deben revisarse en el fichero LICENSE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen, vídeo); 41 capas MoE enrutadas con 512 expertos por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, pero la model card no indica el número de expertos activos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 (trellis, codebook `mad`), precisión mixta 2,0-6,0 bpw por capa; trunk compartido en `u5` trellis e `i8` para atención y expertos compartidos; tablas Engram en E4M3 nativo; torre de visión y vídeo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia `other`, no estándar) |
| Formato de pesos | `.rad` (formato propietario del motor radiance), cuatro variantes: m300, m350, m410, m450; fichero auxiliar `expert-profile.json` |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer de mezcla de expertos con 41 capas enrutadas y 512 expertos por capa, según la información de la model card. Esta publicación no entrena el modelo, sino que lo recuantiza: cada capa MoE se representa con pesos EXL3-V3 en formato trellis con codebook `mad`, y la precisión varía por capa entre 2,0 y 6,0 bits por peso (las capas L01-L05 tienen un suelo de 2,5 a 3,0+ bpw). El trunk compartido (68,6 GiB) usa trellis `u5` para los pesos generales e `i8` para atención y expertos compartidos, con tablas Engram en E4M3 nativo y torre de visión/vídeo en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta cuantización no lo detalla. La innovación técnica destacable de esta publicación es la combinación de cuantización trellis de precisión mixta con decodificación especulativa: un drafter `DFly2` en IQ8R más N-gram prompt lookup, con 5 tokens de borrador, `draft-coupling: on` y ventana de borrador fija o adaptativa. También incluye un fichero `expert-profile.json` que permite fijar en VRAM un porcentaje de expertos (`expert-pin-top: 0.72` en la variante m300) para equilibrar calidad y memoria en configuraciones de 2 tarjetas.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto, imagen y vídeo (pipeline image-text-to-text).
- Modo de razonamiento configurable: la model card menciona `reasoning-effort: none` y pruebas con "thinking on and off", es decir, etiquetas think activables o desactivables.
- Llamadas a herramientas (tool calls): verificado en las pruebas de la model card ("tool calls").
- Razonamiento multi-paso y agentes: soportado mediante el modo de razonamiento y la ventana de contexto larga.
- Contexto largo: 262.144 tokens, con pruebas de aguja en pajar de 27k tokens.
- Capacidades multilingües: no disponible (la model card no especifica idiomas).
- Procesamiento de vídeo: probado con 3 fotogramas en el modelo `RadianceHy4Flash`.
- Decodificación especulativa integrada: drafter DFly2 más N-gram prompt lookup, con 5 tokens de borrador.

## Casos de uso

- Despliegue de inferencia multimodal en hardware AMD: el modelo está empaquetado específicamente para radiance sobre RDNA 4, por lo que encaja en entornos con Radeon AI PRO R9700 donde las pilas CUDA (vLLM, TGI) no son viables. Se usaría con 2 o 4 tarjetas y el plugin radiance-ktq.
- Asistentes con contexto largo: gracias a los 262.144 tokens de ventana, puede gestionar conversaciones multi-turno extensas o documentos completos sin truncar, con pruebas de aguja en pajar de 27k tokens ya verificadas.
- Generación de código en producción: la model card reporta 143,5 t/s en categoría `code` con 2 tarjetas y 254,4 t/s con 4, lo que permite integrarlo en pipelines de generación o revisión de código con latencia interactiva.
- Extracción de JSON estructurado: la categoría `json` alcanza 174,2 t/s en 2 tarjetas y 308,2 t/s en 4, adecuado para pipelines de extracción de datos o function calling con salida estructurada.
- Razonamiento matemático asistido: la categoría `math` rinde 163,5 t/s en 2 tarjetas y 261,1 t/s en 4, útil para tutores o verificadores de cálculos con tool calling a una calculadora externa.
- Procesamiento de imagen y vídeo: al ser image-text-to-text, puede describir imágenes o analizar secuencias cortas de vídeo (probado con 3 fotogramas), por ejemplo para moderación de contenido visual o generación de descripciones accesibles.
- Servicio concurrente de baja/media carga: con `max-num-seqs: 8`, el rendimiento agregado llega a 441,0 t/s en 4 tarjetas con concurrencia c8, suficiente para un servicio interno de chat o automatización.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de calidad de cuantización (KL frente a la referencia BF16) y de velocidad (BetterBench 0.6.1 FULL, 300 W, Radeon AI PRO R9700).

Calidad de cuantización (KL frente a BF16, 160 documentos, 40.443 posiciones, PPL de referencia 1,9761):

| Fichero | bpw expertos | Tamano total | KL medio | Mediana | p99 | p99.9 | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| m450 | 4,50 | 146,84 GiB | 0,00589 | 0,000175 | 0,0804 | 0,2581 | 97,86% | 1,0020 |
| m410 | 4,10 | 139,88 GiB | 0,00730 | 0,000223 | 0,1011 | 0,3030 | 97,55% | 1,0020 |
| m350 | 3,50 | 129,54 GiB | 0,01278 | 0,000390 | 0,1783 | 0,5327 | 96,67% | 1,0050 |
| m300 | 3,00 | 120,89 GiB | 0,02393 | 0,000757 | 0,3309 | 0,8980 | 95,60% | 1,0071 |
| iqr-v4-u3 (base previa) | 3,39 | 128,61 GiB | 0,01777 | 0,000491 | 0,2608 | 0,7967 | 96,37% | 1,0049 |

Velocidad (tokens por segundo, mediana):

| Métrica | 2 tarjetas (m350, KV i8) | 4 tarjetas (m350, KV i8) | 4 tarjetas (m410, KV bf16) |
|---|---:|---:|---:|
| Decode mono-stream combinado | 129,9 t/s | 225,0 t/s | 212,2 t/s |
| `code` (mediana) | 143,5 t/s | 254,4 t/s | - |
| `json` (mediana) | 174,2 t/s | 308,2 t/s | - |
| `math` (mediana) | 163,5 t/s | 261,1 t/s | - |
| Concurrencia c4 (48 req, agregado) | 124,8 t/s | 322,9 t/s | - |
| Concurrencia c8 (48 req, agregado) | 131,0 t/s | 441,0 t/s | - |
| Prefill 2k | 3.222 t/s | 5.389 t/s | 5.674 t/s |
| Prefill 64k | 3.071 t/s | 4.165 t/s | 4.582 t/s |

## Requisitos de hardware

- VRAM estimada: los ficheros ocupan entre 120,89 GiB (m300) y 146,84 GiB (m450), por lo que se necesita un mínimo de 2 tarjetas de 32 GB para las variantes m300 y m350, y 4 tarjetas de 32 GB para m410 y m450 en configuración `all_vram`.
- GPU recomendadas: Radeon AI PRO R9700 de 32 GB (probadas en 2x y 4x). No se mencionan GPUs NVIDIA ni otras AMD en la model card.
- ¿Cabe en GPU de consumo? No disponible; el tamaño mínimo (120,89 GiB) excede la VRAM de cualquier GPU de consumo actual, por lo que se requieren varias tarjetas profesionales.
- Opciones de despliegue: exclusivamente el motor radiance (versión 2.4.1 o superior) con el plugin radiance-ktq. No se soportan vLLM, llama.cpp, Ollama ni TGI con este formato `.rad`.
- Memoria de host: la configuración de 2 tarjetas usa `host-pool-mib: 18500`; con poca RAM de host (`-59 GiB`) se puede usar `ngram-placement: disk` a cambio de menor velocidad.
- Latencia y throughput: ver tabla de benchmarks; el decode mono-stream va de 129,9 t/s (2 tarjetas) a 225,0 t/s (4 tarjetas), y el prefill de 2k alcanza 5.389-5.674 t/s en 4 tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Calidad (KL) | Disponibilidad |
|---|---|---|---|---|---|---|
| keptn/hy4-flash-iqr-v4 (m350) | MoE 41 capas, 512 expertos/capa | 262.144 | tencent-hy-license | `.rad`, AMD RDNA 4 (radiance) | 0,01278 KL medio | Hugging Face, 783 descargas |
| keptn/hy4-flash-iqr-v4-u3 (base previa) | MoE, misma arquitectura | 262.144 | tencent-hy-license | `.rad`, AMD RDNA 4 | 0,01777 KL medio | Referencia interna de la model card |
| tencent/Hy4-flash (BF16) | MoE, misma arquitectura | no disponible | tencent-hy-license | BF16, hardware genérico | Referencia (PPL 1,9761) | Hugging Face (modelo base) |

No se dispone de información sobre otras cuantizaciones comparables (GGUF, AWQ, GPTQ) del mismo modelo base en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware y software muy específicos: solo funciona con el motor radiance 2.4.1+ y el plugin radiance-ktq sobre GPUs AMD RDNA 4; no es portable a CUDA ni a otras pilas de inferencia.
- Licencia `tencent-hy-license`: es una licencia no estándar (`other`); es imprescindible revisar el fichero LICENSE del repositorio antes de cualquier uso comercial, ya que puede imponer restricciones.
- Idiomas no especificados: la model card no indica qué idiomas soporta el modelo, lo que impide garantizar calidad multilingüe.
- Visión limitada en la versión stock 2.4.1: hasta que se fusione el procesador de visión de Hy4 en radiance, hay que usar `mm-max-patches: 0` y el modelo funciona solo con texto.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere verificación en producción.
- Sesgos: no documentados en la model card.
- Pérdida de calidad por cuantización: la variante m300 tiene un KL medio de 0,02393 y un top-1 del 95,60%, frente al 97,86% de m450; para tareas sensibles conviene usar las variantes de mayor precisión.
- Requisito de memoria de host: la configuración de 2 tarjetas necesita 18,5 GiB de pool de host; con menos RAM hay que recurrir a `ngram-placement: disk`, que es más lento.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/hy4-flash-iqr-v4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq/releases
