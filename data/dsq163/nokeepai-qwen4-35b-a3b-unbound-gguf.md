# dsq163/nokeepai-Qwen4-35B-A3B-Unbound-GGUF

## Resumen

`dsq163/nokeepai-Qwen4-35B-A3B-Unbound-GGUF` es una conversión a formato GGUF del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0), un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) con capacidad image-text-to-text, derivado de la familia Qwen4. El repositorio lo publica el usuario `dsq163` como cuantización del checkpoint BF16 verificado de nokeep labs, e incluye 20 cuantizaciones GGUF (13 Base y 7 variantes `-Paired` con gate/up fusionados), calibradas con una importance matrix propia de 2.528 tensores.

El modelo está orientado a casos de uso conversacionales y multimodales, con soporte declarado de inglés, chino y multilingüe, y se distribuye bajo licencia Apache 2.0. Su relevancia ahora radica en que permite desplegar un MoE de aproximadamente 56.376 millones de parámetros totales en hardware de consumo mediante cuantización agresiva (hasta `IQ2_M` en 23,77 GiB) y offload de embeddings por capa (PLE) a CPU, algo poco habitual en modelos de esta escala.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio; no se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), transformer; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XXS, RCO-IQ3_S, RCO-IQ3_XXS, IQ2_M, y variantes `-Paired` (Q6_K-Paired, Q5_K_M-Paired, Q4_K_M-Paired, IQ3_M-Paired, Q3_K_M-Paired, IQ3_XXS-Paired, IQ2_M-Paired) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 (+ NOTICE) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo MoE (etiquetas `qwen4_moe`, `moe`) con capacidad multimodal image-text-to-text, derivado de la familia Qwen4. El repositorio GGUF incluye un proyector de visión (`mmproj-BF16.gguf` de 0,84 GiB y `mmproj-Q8_0.gguf` de 0,57 GiB), lo que confirma soporte de entrada de imágenes. También incluye un módulo MTP (`MTP/`, 1,87 GiB) para decodificación especulativa y tablas de embeddings por capa intercambiables (`engram/`, de Q2 a Q8), una innovación que permite descargar los embeddings por capa (PLE) a CPU y reducir la VRAM necesaria.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona una importance matrix propia calibrada sobre 2.528 tensores para las cuantizaciones, y que la conversión se realizó directamente desde los pesos BF16 verificados de la versión v2.0. El modelo base se describe como "uncensored", es decir, sin capas de rechazo de seguridad.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj`.
- Razonamiento y matemáticas: no confirmado explícitamente en la información disponible.
- Generación de código: no confirmado explícitamente en la información disponible.
- Soporte multilingüe: inglés, chino y otros idiomas (etiqueta `multilingual`).
- Decodificación especulativa mediante el módulo MTP incluido.
- Embeddings por capa intercambiables (PLE / engram) para ajuste de memoria.
- Modo conversacional con preset de SillyTavern incluido.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- **Asistente conversacional multimodal en local**: el modelo acepta imágenes y texto, por lo que puede usarse para describir imágenes, responder preguntas sobre capturas o documentos escaneados, y mantener conversaciones multi-turno. La cuantización `Q4_K_M` (34,75 GiB) permite ejecutarlo en una GPU de 24 GB con offload de PLE a CPU.
- **Despliegue en hardware de consumo con llama.cpp**: las cuantizaciones `IQ2_M` (23,77 GiB) e `IQ3_XXS` (26,00 GiB) están pensadas para GPUs de 16-24 GB, lo que facilita ejecutar un MoE de ~56B en equipos de gama alta para desarrollo y pruebas.
- **Generación de texto sin restricciones de contenido**: al ser un modelo "uncensored" que responde a instrucciones sensibles sin rechazos, es adecuado para investigación sobre seguridad, red-teaming y evaluación de filtros de moderación, siempre con moderación independiente en producción.
- **Servicio de API con decodificación especulativa**: el módulo MTP incluido permite acelerar la generación mediante speculative decoding en `llama-server`, útil para reducir latencia en servicios de inferencia.
- **Ajuste de memoria por capas (PLE)**: las tablas `engram/` de Q2 a Q8 permiten intercambiar la precisión de los embeddings por capa, lo que facilita adaptar el consumo de VRAM a distintos presupuestos de hardware sin cambiar el resto del modelo.
- **Integración en aplicaciones de chat con SillyTavern**: el repositorio incluye un preset de SillyTavern (`sillytavern_qwen4_unbound_v2_0.json`), lo que simplifica el despliegue en entornos de rol y conversación personalizada.
- **Investigación sobre cuantización de MoE**: las 20 variantes GGUF (Base y `-Paired` con gate/up fusionados) y la importance matrix publicada permiten estudiar el impacto de la cuantización en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo BF16 principal (`nokeepai/Qwen4-35B-A3B-Unbound`) para 16 benchmarks emparejados, tablas de chat en 10 idiomas y el desglose por categorías de `unboundBench v3`, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada según cuantización** (tamaños totales de la escalera GGUF):
  - `Q8_0`: 55,87 GiB (64 GB+ VRAM/RAM).
  - `Q6_K`: 49,68 GiB (56 GB+ VRAM/RAM).
  - `Q5_K_M`: 40,19 GiB (48 GB+ VRAM/RAM).
  - `Q4_K_M`: 34,75 GiB (24 GB GPU + CPU PLE / 48 GB RAM); recomendado como "daily driver".
  - `Q4_K_S`: 33,34 GiB (24 GB GPU + CPU PLE / 40 GB RAM).
  - `IQ4_XS`: 30,01 GiB (24 GB GPU + CPU PLE / 36 GB RAM).
  - `IQ3_M`: 29,30 GiB (24 GB GPU + CPU PLE / 36 GB RAM).
  - `Q3_K_M`: 27,67 GiB (24 GB GPU + CPU PLE / 36 GB RAM).
  - `IQ3_XXS`: 26,00 GiB (16-24 GB GPU + CPU PLE).
  - `IQ2_M`: 23,77 GiB (16-24 GB GPU + CPU PLE); la más pequeña.
- **GPU recomendadas**: la model card sugiere hardware de 16-24 GB para las cuantizaciones pequeñas con offload de PLE; 48-64 GB de VRAM/RAM para las de mayor precisión. No se especifican modelos concretos (A100, H100, RTX 4090), aunque una RTX 4090 de 24 GB encaja en el tramo de 24 GB GPU + CPU PLE.
- **¿Cabe en consumer GPU?**: sí, en GPUs de 24 GB (por ejemplo, RTX 4090) con cuantizaciones de 4 bits o menores y offload de PLE a CPU; en 16 GB solo con las cuantizaciones más agresivas (`IQ2_M`, `IQ3_XXS`) y offload.
- **Opciones de despliegue**: `llama.cpp` / `llama-server` (verificado en la model card), con soporte de MTP para speculative decoding y proyector de visión `mmproj`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar este modelo con alternativas concretas (parámetros activos, contexto, benchmarks o licencia de modelos comparables). La model card únicamente lo sitúa dentro de la familia Qwen4 y como versión cuantizada del checkpoint `nokeepai/Qwen4-35B-A3B-Unbound`. No disponible.

## Limitaciones y advertencias

- **Modelo "uncensored"**: la model card advierte explícitamente de que el modelo sigue instrucciones dañinas y responde a prompts sensibles sin rechazos de seguridad. Es imprescindible mantener moderación y controles de aprobación independientes antes de exponerlo a usuarios finales o conectar herramientas.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad o alucinación en la información disponible; al ser un modelo conversacional de gran escala, el riesgo existe y debe mitigarse con verificación externa.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Limitaciones de contexto e idioma**: la longitud de contexto no está disponible; el soporte multilingüe se declara para inglés, chino y "multilingual", sin detalle de cobertura por idioma.
- **Restricciones de licencia**: Apache 2.0 con obligación de conservar el archivo `NOTICE` (Apache-2.0 §4(d)). Se permite uso comercial, redistribución y servicio alojado; se agradece atribución a "Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)".
- **Caveats de producción**: el repositorio ocupa 618,6 GB y contiene 50 archivos de pesos y acompañantes (764,46 GiB según la model card); conviene descargar solo la cuantización necesaria. Las cuantizaciones de 2-3 bits (`IQ2_M`, `IQ3_XXS`, `Q3_K_S`) pueden degradar la calidad respecto a `Q4_K_M` o superiores. El offload de PLE a CPU introduce dependencia de la RAM del sistema y puede afectar la latencia.
- **Verificación**: la model card indica que las 13 cuantizaciones Base y las 7 `-Paired` pasaron verificación en vivo con `llama-server` y `llama.cpp`; no se dispone de verificación independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dsq163/nokeepai-Qwen4-35B-A3B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep labs: https://nokeep.ai/
- API de nokeep (referencia de la model card): https://nokeep.ai/qwen4-35b-private-uncensored-api
