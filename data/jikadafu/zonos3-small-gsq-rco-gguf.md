# jikadafu/ZONOS3-Small-GSQ-RCO-GGUF

## Resumen

ZONOS3-Small GSQ-RCO GGUF es una conversión no oficial a formato GGML/GGUF del modelo Zyphra/ZONOS3-Small, un modelo de texto a voz (TTS) de arquitectura MoE en espacio latente. Lo publica el usuario jikadafu en Hugging Face con licencia Apache 2.0. El modelo base, desarrollado por Zyphra, suma 61.000 millones de parámetros totales y activa aproximadamente 3.900 millones en inferencia, con 48 capas: la primera es densa y las 47 restantes son MoE con 256 expertos y selección top-8.

El objetivo de esta conversión es permitir la ejecución en GPU de consumo y semiprofesionales (desde 16 GB de VRAM) mediante cuantización selectiva de los expertos enrutados (Q8_0-GSQ, NVFP4, Q3_K, Q2_K, IQ2_XXS), poda de expertos y reajuste de las proyecciones latentes. La síntesis admite voz clonada en modo zero-shot, etiquetas en el texto e instrucciones de estilo. El repositorio ocupa 185,4 GB e incluye cinco variantes de backbone (Q8_0, 48 GB, 32 GB, 24 GB y 16 GB) junto con los componentes auxiliares (decodificador de audio, codificador de onda y compresor de referencia).

El modelo soporta japonés e inglés y se ejecuta con audio.cpp, un motor C++ con backend CUDA. La relevancia actual radica en que democratiza un TTS MoE de gran escala sobre hardware muy acotado, a cambio de compromisos documentados en fidelidad de pronunciación y timbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en espacio latente: 48 capas, primera capa densa, 47 capas MoE con 256 expertos y top-8 |
| Parametros totales | 61.000 millones (aproximado, segun model card); 33.212.307.004 registrados en metadatos del Hub para los pesos |
| Parametros activos | ~3.900 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0-GSQ, NVFP4, Q3_K, Q2_K, IQ3_XXS, IQ2_XXS; componentes auxiliares en F16/F32 y BF16 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone + `zac.gguf` / `zac-keep2.gguf` + `refcomp.gguf` + `wave-encoder.gguf`) |

## Arquitectura y entrenamiento

El backbone sigue un diseño híbrido con atención estándar, capas GDN (Gated Delta Network, un mecanismo de atención lineal) y un bloque MoE de 47 capas con 256 expertos y selección top-8. Los expertos enrutados (141 tensores: up, gate y down por capa) son el único componente cuantizado o podado; el resto (embeddings, proyecciones de atención, normalizaciones, router y cabezas de salida) se mantiene en BF16 o F32 para preservar la calidad.

El proceso de conversión de jikadafu se apoya en un corpus de calibración y validación con 24 hablantes sintéticos (16 de calibración y 8 en el conjunto de verificación), 88 series y 19.967 posiciones de token en total, sin solapamiento entre ambos conjuntos. La selección de expertos retenidos combina el peso de enrutado y la contribución a la salida, con suavizado de Fisher y programación dinámica por capa. El router no se reentrena. Las proyecciones latentes `ffn_latent_up` se reajustan mediante regresión ridge en etapas seleccionadas (35/47 en el modelo de 48 GB; 47/47 en el de 32 GB). No hay destilación adicional. El modelo base Zyphra/ZONOS3-Small conserva las capacidades originales de síntesis y clonación zero-shot; el detalle de su entrenamiento (RLHF, DPO, número de tokens) no está disponible en la información proporcionada.

## Capacidades

- Sintesis de voz texto a voz en japones e ingles.
- Clonacion zero-shot de voz a partir de audio de referencia, con procesado mediante `wave-encoder.gguf` y `refcomp.gguf`.
- Etiquetas inline en el texto (por ejemplo, marcas de risa o respiracion en ingles) y control del estilo mediante instrucciones de texto.
- Salida de audio en bruto compatible con el decodificador de audio incluido (`zac.gguf` o `zac-keep2.gguf`).
- Capacidad de ASR (`--task asr`) solo en variantes de 24 GB o mas, cuando se retiene `output_text.weight`; las versiones de 16 GB y la variante Q8_0 con `output_text.weight` omitido no lo permiten.
- La generacion de musica y efectos de sonido no es soportada por audio.cpp en este momento, segun la model card.
- No ofrece tool calling, function calling ni razonamiento multi-paso por tratarse de un modelo de sintesis de voz.

## Casos de uso

- Narracion de contenido en japones o ingles con voz consistente: mediante cloning zero-shot se fija un hablante y se sintetizan articulos, noticias o guiones largos con la misma voz en todas las piezas. La cuantizacion 32 GB o superior mantiene mayor fidelidad de timbre.
- Aplicaciones de lectura de noticias y articulos con voz personalizable: la latencia de audio.cpp con backend CUDA permite generar cadenas de parrafos de forma casi inmediata en GPU de 32 GB o mas, con salida en streaming si se usa `--mode streaming`.
- Doblaje o audiolibros con cambio de estilo: las instrucciones en texto permiten alternar susurro, enfasis y ritmo entre segmentos, algo util para producciones audiovisuales en las que la misma voz debe adaptarse a dialogos y narracion.
- Prototipado de asistentes de voz con respuesta en tiempo real: el modelo ofrece salida de habla natural en japones e ingles, y la variante 24 GB cabe en una GPU de consumo como RTX 4090 si se permite offload parcial a CPU (`--moe-cpu-expert-layers 16`).
- Generacion de datos sinteticos de voz para entrenar modelos ASR: la variante 24 GB con `output_text.weight` retenido permite transcribir el propio audio generado y verificar consistencia con el texto de entrada.
- Audiolocalizacion japones/ingles en dispositivos embebidos o estaciones de trabajo modestas: la variante 16 GB, pensada para una unica GPU de 16 GB, permite razonablemente generar narraciones no criticas donde el riesgo de errores de lectura es tolerable, como boletines internos o avisos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si informa de metricas internas de fidelidad frente al modelo original:

| Metrica | Q8_0 | 24 GB | 16 GB (prune) |
|---|---|---|---|
| VAL_KL (fidelidad de distribucion de voz) | 0,000 | 0,034677 | 0,139422 |
| Similitud ECAPA media con el original (japones) | 0,9241 | 0,8776 | no disponible |
| Gate weights conservados (hablante desconocido) | 100% | 97,00% | 88,55% |
| Peso del router retenido (Etiquetas) | 100% | 90,5% | 74,2% |

## Requisitos de hardware

- VRAM estimada por variante (cifras de la model card, tras la preparacion el modelo ocupa en VRAM lo siguiente; la cifra de sintesis muestra picos de generacion):
  - Q8_0: 64,79 GiB en preparacion; 65,43 GiB tras sintesis.
  - 48 GB: 45,84 GiB (decodificador estandar) o 44,22 GiB (ligero); 46,47 / 44,63 GiB tras sintesis.
  - 32 GB: 29,77 GiB en preparacion; 30,20 GiB tras sintesis; requiere aplicar el parche `zonos3-small-audiocpp.patch`.
  - 24 GB: 21,98 GiB en preparacion; 22,39 GiB tras sintesis; requiere parche.
  - 16 GB: 14,58 GiB en preparacion; 15,00 GiB tras sintesis; requiere parche; version restringida solo para sintesis.
- GPU recomendadas: RTX PRO 6000 (96 GB) para las variantes superiores, H100 o A100 para servidores; para consumidores, la variante 24 GB cabe en una RTX 4090 (24 GB) si se acepta offload a CPU; la 16 GB cabe en RTX 4080, RTX 4090 o tarjetas de 16 GB en general, con limitaciones descritas.
- Las medidas de VRAM se hicieron con una unica RTX PRO 6000 (96 GB), con `wave_encoder` y `refcomp` en CPU; no se han validado en tarjeta con el tamano estrictamente objetivo.
- Opciones de despliegue: `audio.cpp` (repositorio `0xShug0/audio.cpp`, commit `37e97235e48f538bc4f19aeefdc39195dd4e8a7c` verificado), con backend CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Estrategias de memoria: para GPU de 16 GB, usar `--mode streaming`, limitar `max_tokens` o aplicar `--moe-cpu-expert-layers 4`; con 32 GB de RAM del sistema se recomienda el modelo 24 GB con `--moe-cpu-expert-layers 16`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento / notas |
|---|---|---|---|---|---|
| ZONOS3-Small GSQ-RCO GGUF (este) | 61B totales, ~3,9B activos | no disponible | Apache 2.0 | GGUF, audio.cpp | Metricas internas de fidelidad (VAL_KL, ECAPA) descritas arriba |
| Zyphra/ZONOS3-Small (original) | 61B totales, ~3,9B activos | no disponible | Apache 2.0 | Safetensors/BF16, 122,25 GB | Referencia de fidelidad maxima, requiere 96+ GB de VRAM |
| Zyphra `gguf/backbone-q8_0.gguf` | 61B totales | no disponible | Apache 2.0 | GGUF, 60,68 GiB | Cuantiza tambien matrices no-expertas; menor fidelidad que Q8_0-GSQ segun la model card |

No hay otros modelos en la informacion proporcionada que sirvan como comparativa directa para los demas tamanos de la serie (48 GB, 32 GB, 24 GB y 16 GB).

## Limitaciones y advertencias

- La conversion es no oficial y no cuenta con apoyo ni recomendacion de Zyphra.
- Las variantes de 16 GB y 24 GB reducen el router a un porcentaje de los expertos retenidos; la model card advierte explicitamente de errores de pronunciacion en palabras con lectura contextual (por ejemplo, toponimos japoneses) y menor fidelidad de timbre (VAL_KL de 0,139 en el modelo 16 GB frente a 0,035 en 24 GB).
- El modelo 16 GB tiene apenas margen en tarjetas de 16 GB: 15,00 GiB tras sintesis; en entornos WDDM (Windows) puede requerir streaming o offload a CPU.
- Se omiten `output_text.weight` en la variante 16 GB y se desactiva la tarea ASR (`--task asr`), por lo que no sirve para transcripcion.
- La generacion de musica y efectos de sonido no esta soportada por audio.cpp; solo TTS y clonacion.
- Requiere aplicar el parche `zonos3-small-audiocpp.patch` en versiones de 32 GB o menos y en variantes especificas; sin el, la ejecucion falla.
- El modelo base y este GGUF estan bajo Apache 2.0; no hay restricciones explicitas de uso comercial en la informacion disponible, pero al ser un modelo TTS con clonacion de voz, conviene tener en cuenta normativa de derecho de imagen y consentimiento del hablante en aplicaciones reales.
- Los benchmarks estandarizados y las metricas de latencia no estan publicados, lo que dificulta evaluar su idoneidad para produccion en tiempo real.
- La model card menciona un "Sesgo" no cuantificado; no hay datos adicionales sobre sesgos linguisticos o de hablante en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jikadafu/ZONOS3-Small-GSQ-RCO-GGUF
- Modelo base Zyphra/ZONOS3-Small: https://huggingface.co/Zyphra/ZONOS3-Small
- Repositorio audio.cpp (commit verificado): https://github.com/0xShug0/audio.cpp/tree/37e97235e48f538bc4f19aeefdc39195dd4e8a7c
- Documentacion de mapas de enrutado (dentro del repo): `routing_map/README.md`
- Ejemplos de audio comparativos: `examples/` (archivos `clon_*_16GB-Prune-GSQ-RCO.wav` y `clon_*_24GB-Prune-GSQ-RCO.wav`)
