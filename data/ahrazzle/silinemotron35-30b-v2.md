# ahrazzle/silinemotron35-30b-v2

## Resumen

`ahrazzle/silinemotron35-30b-v2` es una copia cuantizada del modelo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, empaquetada en un unico archivo binario `.slqw v5` de 8,2218 GiB. Su objetivo es ejecutar un modelo hibrido de clase 30B en una GPU de 8 GiB de VRAM con 31 GiB de RAM de sistema, algo que el checkpoint original en BF16 no permite. El autor es `ahrazzle`, un empaquetador independiente, y la ficha del modelo indica explicitamente que el rendimiento real, la velocidad y la precision extremo a extremo no estan verificados.

La arquitectura subyacente es un transformer hibrido con 52 capas: 23 capas Mamba-2 de espacio de estados, 23 capas de mezcla de expertos con 128 expertos y top-6 activos, y 6 capas de atencion con query grouping (GQA). La ventana de contexto objetivo es de 65536 tokens, aunque el propio autor la marca como no verificada. La relevancia de esta publicacion radica en la tecnica de compresion: codecs de reticulado `E8_H64` y `D4_SHIFT256_H64` que reducen los pesos a tasas de 2,125 y 4,125 bits por peso, con tensores sensibles conservados en `FP32_RAW`.

El modelo es solo de texto: los 270 tensores de prediccion multi-token (mtp) del modelo original fueron eliminados durante el empaquetado, por lo que no conserva capacidades multimodales. La licencia heredada es `openmdw-1.1`, con el texto completo incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 capas Mamba-2 + 23 capas MoE (ReLU^2) + 6 capas GQA |
| Parametros totales | 30B (clase 30B-A3B, segun el modelo base) |
| Parametros activos | 6 de 128 expertos por token (top-6); cifra exacta de parametros activos no disponible |
| Longitud de contexto | 65536 tokens (objetivo, no verificado) |
| Tipos de cuantizacion | `.slqw v5` con codecs `D4_SHIFT256_H64` (2,125 bpw), `E8_H64` (4,125 bpw), `D4_4D4STAR_H64` (1,5625 bpw), `MXFP8_G32` (8,25 bpw) y `FP32_RAW` |
| Idiomas soportados | no disponible |
| Licencia | `other` / `openmdw-1.1` (heredada de NVIDIA) |
| Formato de pesos | Archivo binario `.slqw v5` (8.828.064.384 bytes) con runtime CUDA personalizado |

Datos adicionales del archivo: geometria de cabecera 52 capas / 2688 ocultos / vocabulario 131072; 6243 tensores empaquetados y 270 eliminados (mtp); histograma de codecs activos: `D4_SHIFT256_H64` 5934, `E8_H64` 95, `FP32_RAW` 214. SHA-256 del archivo: `2d0beb8688abfe9beef598209b29632ab045340c260fea59300caffb50b1cae1`.

## Arquitectura y entrenamiento

El modelo base es un hibrido que combina tres tipos de capa en una pila de 52 capas. Las capas Mamba-2 son capas de espacio de estados que recorren la secuencia en una sola pasada en lugar de comparar cada token con todos los demas, lo que reduce el coste en entradas largas. Las capas MoE contienen 128 expertos con activaciones ReLU^2, de los cuales solo 6 se activan por token, de modo que la mayor parte de los pesos comprimidos permanece inactiva durante la inferencia. Las 6 capas de atencion emplean query grouping (GQA), compartiendo cabezas de clave y valor entre varias cabezas de consulta para ahorrar memoria. La dimension oculta es de 2688 y el vocabulario de 131072 tokens.

El empaquetado aplica dos codecs de reticulado: `E8_H64` y `D4_SHIFT256_H64`, que redondean grupos de numeros a reticulos E8 y D4 y almacenan el indice del punto de reticulado elegido mas un byte de escala. Las capas de atencion y los tensores sensibles conservan mayor precision que los pesos MLP y de expertos. Ademas, 214 tensores pequenos o sensibles (como las normalizaciones) se mantienen exactos en `FP32_RAW`. El autor no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en esta ficha. La innovacion principal de esta publicacion es la compresion, no el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt, en modo texto exclusivamente.
- Razonamiento y continuacion de secuencias con ventana objetivo de 65536 tokens (no verificada).
- Capacidad multilingue: no disponible, la ficha no declara idiomas soportados.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio, imagen): no disponibles; los tensores mtp fueron eliminados y el modelo es solo texto.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.

## Casos de uso

- Inferencia de un modelo de clase 30B en equipos con GPU de 8 GiB: el archivo de 8,2218 GiB y la envolvente declarada de 8 GiB de VRAM y 31 GiB de RAM permiten, en teoria, ejecutar un modelo que en BF16 no cabria en ese hardware. Es el caso de uso principal declarado por el autor.
- Experimentacion en portatiles o estaciones con GPU Ampere de gama media: el autor menciona explicitamente hardware Ampere de 8 GiB como objetivo de evaluacion pendiente, por lo que sirve para pruebas de viabilidad en ese perfil.
- Investigacion sobre cuantizacion por reticulos: los codecs `E8_H64` y `D4_SHIFT256_H64` y las metricas SQNR publicadas (minimo 9,9361 dB, media 15,2314 dB en modo solo cuantizado) convierten el artefacto en material de estudio para comparar tecnicas de compresion de pesos.
- Prototipado de pipelines de generacion de texto con contexto largo: la arquitectura Mamba-2 reduce el coste de secuencias largas frente a atencion densa, util para probar cargas con prompts extensos, siempre que se valide antes el comportamiento real del KV cache.
- Evaluacion comparativa de calidad tras compresion agresiva: util para medir la perdida de perplejidad y precision frente al checkpoint BF16 original antes de decidir si un despliegue es viable.
- Docencia y demostraciones de arquitecturas hibridas SSM/MoE: el archivo permite mostrar en un solo binario los tres tipos de capa y sus codecs asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de verificacion del empaquetado:

| Metrica | Resultado |
|---|---|
| SQNR minimo tras desquantizacion zero-shot | 9,9361 dB |
| SQNR medio (solo cuantizado) | 15,2314 dB |
| Perplejidad del modelo completo | no verificada |
| Precision extremo a extremo | no verificada |
| Velocidad de decodificacion | no registrada |
| Consumo energetico / tokens por julio | no registrado (telemetria NVML ausente) |

## Requisitos de hardware

- VRAM objetivo: 8 GiB, segun la envolvente declarada por el autor (no verificada en ejecucion real).
- RAM de sistema: 31 GiB.
- GPU recomendadas: el autor apunta a hardware Ampere de 8 GiB; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en teoria, en tarjetas Ampere de 8 GiB, aunque el ajuste real de VRAM, el comportamiento del KV cache y el throughput quedan pendientes de evaluacion en etapa 3.
- Opciones de despliegue: requiere un runtime CUDA personalizado que entienda el formato `.slqw v5` y los tres tipos de capa (Mamba-2, GQA y MoE). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se registraron mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ahrazzle/silinemotron35-30b-v2` | 30B (MoE top-6 de 128) | 65536 (no verificado) | `.slqw v5`, 8,2218 GiB | openmdw-1.1 | Hugging Face, 169 descargas |
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` | 30B (MoE top-6 de 128) | no disponible en la informacion | BF16 | openmdw-1.1 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | openmdw-1.1 | no disponible |

La unica comparativa documentada es frente al checkpoint BF16 del que deriva: misma arquitectura y licencia, pero el archivo `.slqw v5` reduce el peso a 8,2218 GiB a costa de perdida de precision (SQNR minimo de 9,9361 dB) y de eliminar los tensores mtp. No hay datos de benchmarks que permitan comparar calidad con el original ni con otras alternativas.

## Limitaciones y advertencias

- Precision degradada: el SQNR minimo tras desquantizacion zero-shot es de 9,9361 dB, un valor bajo que anticipa perdida de calidad; la perplejidad y la precision del modelo completo no se han verificado.
- Rendimiento no verificado: el ajuste en 8 GiB de VRAM, el comportamiento del KV cache, el throughput de decodificacion y la precision extremo a extremo en hardware Ampere de 8 GiB estan pendientes de evaluacion en etapa 3.
- Contexto no verificado: los 65536 tokens son un objetivo de diseno, no una capacidad medida.
- Solo texto: los 270 tensores mtp fueron eliminados, por lo que no hay capacidades multimodales ni de prediccion multi-token.
- Dependencia de runtime propietario: requiere un runtime CUDA personalizado para el formato `.slqw v5`; no hay soporte documentado en frameworks estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita su integracion en produccion.
- Idiomas no declarados: la ficha no especifica que idiomas soporta el modelo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo de generacion de texto sin evaluacion publicada, deben asumirse los riesgos habituales.
- Licencia: `openmdw-1.1` heredada de NVIDIA; el texto completo esta en `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt`, y deben revisarse las condiciones de uso comercial antes de desplegar.
- Telemetria energetica ausente: no hay mediciones de consumo ni de tokens por julio; el autor marca el estado como `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.
- Repositorio con 0 likes y 169 descargas: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/silinemotron35-30b-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia upstream (commit fijado): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/blob/a9904d24bcc1d289a1950fa9d2b978c47cf903b9/LICENSE
- Repositorio alternativo citado en la model card: https://huggingface.co/ahrazzle/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16-SLQW-v5-8GB-mlabs
