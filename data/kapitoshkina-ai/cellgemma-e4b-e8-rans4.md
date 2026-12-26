# kapitoshkina-ai/CellGemma-E4B-E8-RANS4

## Resumen

CellGemma-E4B-E8-RANS4 es un ajuste fino (finetune) publicado por kapitoshkina-ai sobre el modelo base google/cellgemma-e4b, un modelo de texto orientado al dominio de célula única (single-cell). El autor lo distribuye como la variante "E8-RANS4" de una familia de hubs denominada Wave 13, con un empaquetado propietario de pesos y codificación entrópica rANS sobre la red de Gosset E8. La arquitectura subyacente es la del modelo base Gemma de Google, aunque la model card no desglosa los detalles del transformer original.

El repo ocupa 10,4 GB y se publica con licencia Apache-2.0, idioma inglés y la etiqueta de librería bespoke-dsv41-cpp17. La model card describe un ecosistema de despliegue muy específico (clúster de GPU AMD MI50, aceleradores Tenstorrent Blackhole P150A, formato de caché .kvblk v3, sellado con NIST FIPS 205) que condiciona seriamente su portabilidad a infraestructura convencional. Con 172 descargas y 1 like, es un artefacto de nicho orientado a un pipeline de ingeniería concreto más que a un uso generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma; la card cita 42 capas + 13 decoders Stage-2 y codificación entrópica E8-RANS) |
| Parámetros totales | No disponible (la nomenclatura "E4B" sugiere ~4B en el base, no confirmado) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens según la card (page leases B=4..8 sobre 256 tokens) |
| Tipos de cuantización | No disponible (existe hermano E8-RANS3 marcado como "quantized") |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tag safetensors; librería bespoke-dsv41-cpp17) |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento ni el dataset utilizado: no se mencionan número de tokens, composición del corpus, ni uso de RLHF/DPO. Lo que sí describe es un empaquetado propio sobre el modelo base: codificación entrópica rANS (E8-RANS4), red de Gosset E8, 42 capas más 13 decoders, "Engram-E8-HiFi8" con 280 B/row y 396.026.528 filas (103,26 GiB canónicos), y un formato de caché KV en superpáginas de 8.192 B (.kvblk v3) con prefijo inmutable. También cita 5 pruebas formales Lean 4 y un sello NIST FIPS 205 SLH-DSA-SHA2-256s.

Técnicamente, la card presenta una concordancia Kolmogorov de 225.113 celdas y un checkpoint de 9,661 GiB. Todo este aparato de empaquetado y verificación es propio del autor y no corresponde a la arquitectura interna del transformer Gemma, de la que la card no aporta detalles.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Inferencia sobre el dominio de célula única (single-cell) heredada del base google/cellgemma-e4b.
- Contexto largo declarado, hasta 1.048.576 tokens mediante page leases 3D.
- Soporte de codificación entrópica E8-RANS y caché .kvblk v3 (capacidad de infraestructura, no funcional del LLM).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitado a inglés según la etiqueta de idioma.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Procesamiento de datos de célula única a gran escala: el contexto declarado de 1.048.576 tokens permite concatenar perfiles de expresión, anotaciones y metadatos de un experimento completo en una sola ventana, útil para resumir y razonar sobre cohortes sin trocear el corpus.
- Asistente de anotación de genes y marcadores: dado un conjunto de identificadores y valores de expresión en inglés, el modelo puede generar descripciones y sugerencias de etiquetado celular.
- Despliegue en entornos aislados (zero-egress): la arquitectura declarada de "facility-first" y cero salida de red encaja en hospitales, laboratorios clínicos o entornos con restricciones de datos personales.
- Validación regulatoria y auditoría: el sellado NIST FIPS 205 y las pruebas Lean 4 pueden integrarse en pipelines de trazabilidad de modelos en contextos ISO 13485 o ISO 42001, aunque su valor real depende de revisar los artefactos.
- Inferencia sobre aceleradores heterogéneos: la card documenta soporte para AMD MI50 (gfx906), Tenstorrent Blackhole P150A, TPU v6e y CUDA 13.0 mediante tres tracks de GitHub, permitiendo desplegar en infraestructura no convencional.
- Reproducción de benchmark de concordancia Kolmogorov: el dato de 225.113 celdas sirve para verificar en pipeline propio la consistencia numérica del empaquetado E8-RANS4 frente a E8-RANS3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita métricas de ingeniería (48/48 mutantes, 26/26 gates, Clopper-Pearson 0.939497, 10/10 iso_release_gate PASS), pero ninguna corresponde a pruebas estándar del tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El checkpoint pesa 9,661 GiB; el repo completo ocupa 10,4 GB. La VRAM real de inferencia no está indicada y depende del formato no estándar bespoke-dsv41-cpp17.
- La configuración documentada por el autor es 5x AMD Instinct MI50 (gfx906, 128 GiB HBM2) + 3x Tenstorrent Blackhole P150A + EPYC 7542. No se detalla VRAM mínima ni requisitos reducidos.
- Compatibilidad con GPU de consumo (RTX 4090, 3090): no disponible; el empaquetado propietario y la librería bespoke-dsv41-cpp17 sin soporte estándar apuntan a que no funciona directamente con llama.cpp, Ollama, vLLM o TGI.
- Motores de despliegue: el autor publica tres árboles GitHub específicos (bare-metal C++17, TPU v6e, CUDA 13.0). No se anuncia integración con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; la card cita 0 ULP de deriva respecto a B=1 y ausencia de solapamiento entre slots en page leases, pero no tiempos.

## Comparativa con modelos similares

| Modelo | Base | Contexto declarado | Licencia | Formato |
|---|---|---|---|---|
| CellGemma-E4B-E8-RANS4 | google/cellgemma-e4b | 1.048.576 tokens | Apache-2.0 | safetensors + empaquetado propietario |
| google/cellgemma-e4b | — | No disponible | Apache-2.0 (según upstream) | safetensors |
| CellGemma-E4B-E8-RANS3 | google/cellgemma-e4b | No disponible | Apache-2.0 | No disponible (marcado "quantized") |

No se dispone de datos de rendimiento comparativos entre las variantes E8-RANS3 y E8-RANS4 ni frente a otros modelos del dominio single-cell, por lo que no es posible realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos: no se documentan; al estar entrenado en inglés y en un dominio muy especializado, no hay evaluación de sesgo ni de robustez general.
- Riesgo de alucinación: no se proporcionan evaluaciones de fidelidad en hechos; no se recomienda su uso en aplicaciones críticas sin validación propia.
- Idioma: solo inglés según la tag de idioma; no se declara soporte de castellano ni multilingüe.
- Licencia: Apache-2.0, aunque la card remite a los términos de la familia Gemma de Google; conviene revisar la compatibilidad del uso comercial con las políticas upstream.
- Portabilidad: el formato bespoke-dsv41-cpp17 y el ecosistema de caché .kvblk v3 implican que no es un checkpoint estándar cargable por llama.cpp, vLLM o similares; requiere los repositorios del autor y compilación C++17.
- Hype y vocabulario no verificable: la card mezcla terminología formal, regulatoria (ISO 13485, ISO 27001, ISO 42001, ISO 5725-2) y crypto (NIST FIPS 205) con afirmaciones de rendimiento; no es posible verificar en tiempo de lectura los artefactos citados.
- Advertencia de atribución: el autor declara explícitamente que no hay afiliación con Google LLC ni con DeepSeek; algunos tags y refundiciones de nombres pueden confundir al lector sobre el origen real del modelo.
- Disponibilidad: 172 descargas y 1 like indican una adopción muy baja; es un artefacto experimental.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
- Hugging Face (hermano cuantizado): https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS3
- GitHub Track 1 (bare-metal): https://github.com/bespokeontology/cellgemma-e4b-e8-rans
- GitHub Track 2 (TPU v6e): https://github.com/bespokeontology/cellgemma-e4b-e8-rans-tpu
- GitHub Track 3 (CUDA 13.0): https://github.com/bespokeontology/cellgemma-e4b-e8-rans-cuda
- Repositorio ancla de flota: https://github.com/bespokeontology/dsv41-flash-1214-e8-rans
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Sitio del autor: https://bespokeontology.com
