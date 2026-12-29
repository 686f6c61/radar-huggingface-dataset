# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 es un retrofit del modelo multimodal de Meta Superintelligence Labs `Muse-Glimmer-1.5-30B-INT4` publicado por 4ltena (Altena Works). Mantiene los pesos del backbone INT4 sin modificar bit a bit (SHA-256 idéntico al modelo base) y añade encima la arquitectura de memoria jerárquica Noesis-Halo v2, un adaptador de 2,14 millones de parámetros que gestiona el contexto largo con memoria de tamaño constante.

El modelo resuelve el problema del coste de la ventana de contexto en modelos de 30.000 millones de parámetros: en lugar de escalar la caché KV con la longitud de la secuencia, fija un escritorio de GPU de 101,20 MiB para las 13 capas Global NoPE y un banco en RAM de 301,46 MiB, con crecimiento cero de 4K a 1M+ tokens. Esto permite ejecutar un modelo de 30B en INT4 con contexto de hasta un millón de tokens en una única GPU de consumo de 16 GB.

Es relevante ahora porque combina tres tendencias: cuantización INT4 nativa con QAT, arquitecturas híbridas de atención local/global (39 capas SWA-2048 y 13 capas Global NoPE) y técnicas de memoria externa jerárquica que evitan el coste cuadrático de la atención en contextos muy largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso + codificador de percepción ViT-G/14; 52 capas (39 SWA-2048 locales + 13 Global NoPE en capas 3, 7, ..., 51); GQA 32Q/2KV, d_h=128, d_model=6656 |
| Parametros totales | ~29,6B (backbone) + 2.146.305 (adaptador topic gist) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M+ tokens con memoria O(1) de 101,20 MiB en GPU y 301,46 MiB en RAM (sin crecimiento de 4K a 1M+) |
| Tipos de cuantizacion | INT4 nativo fraccional (group_size=256, escalas/ceros FP16); GGUF Q4_1 disponible en repo separado |
| Idiomas soportados | Inglés, japonés y multilingüe |
| Licencia | MITNC-1.0 para las adiciones Noesis-Halo; pesos base bajo Apache-2.0 con USAGE_POLICY.md |
| Formato de pesos | safetensors (4 shards, 14,4 GB total); GGUF Q4_1 en repo separado |

## Arquitectura y entrenamiento

El backbone es un transformer causal denso de 52 capas con un patrón híbrido: 39 capas de atención local con ventana deslizante de 2048 tokens y 13 capas Global NoPE (sin positional encoding) situadas en las capas 3, 7, ..., 51. Usa GQA con 32 cabezas de query y 2 de key/value (d_h=128) sobre un d_model de 6656, e incorpora un codificador ViT-G/14 para entrada de imagen. El backbone está cuantizado en INT4 nativo con group_size=256 y escalas/ceros en FP16.

Noesis-Halo v2 añade un adaptador de topic gist (`noesis_halo.safetensors`, 8,21 MiB, 2.146.305 parámetros, d_gist=256) entrenado exclusivamente con texto general (WikiText-2 más texto web/técnico) sobre estados ocultos al 70% de profundidad, sin datos de diálogo ni de benchmarks de QA. La memoria se organiza en dos niveles: Tier-0 en GPU con 101,20 MiB fijos (97,56 MiB KV + 3,63 MiB de máscara scratch compartida; estructura Sink(4) | Recall(512) | RecentRing(1024)) y Tier-1/2/2.5 en RAM con 301,46 MiB fijos (2.048 bloques, diccionario de 16.384 claves, 256 episodios). Las mejoras de v2 sobre v1 incluyen abstención por contradicción en lenguaje natural, protección de código obsoleto, cuantización jerárquica INT8 asimétrica por canal para claves y por token para valores, coarsening de RoPE FP32 alineado por fase y preservación exacta de multiplicidad con +log(m_r) post-softcap. No se documenta el número de tokens de entrenamiento del backbone ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text mediante ViT-G/14).
- Memoria jerárquica de contexto largo con crecimiento cero hasta 1M+ tokens.
- Recuperación multi-sesión y durabilidad de diálogo temporal >100 MiB.
- Protección de código obsoleto y abstención ante contradicciones en lenguaje natural.
- Capacidad multilingüe con soporte principal de inglés y japonés.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Asistentes de código en repositorios extensos: la memoria O(1) permite mantener en contexto miles de líneas sin CRECIMIENTO de VRAM, con protección de código obsoleto y abstención ante contradicciones.
- Análisis de documentos largos con imágenes: el pipeline image-text-to-text y el contexto de 1M+ tokens permiten procesar informes con gráficos y texto en una sola pasada.
- Atención al cliente multi-sesión: la durabilidad temporal >100 MiB y el banco de 256 episodios permiten recordar conversaciones anteriores en un único modelo de 30B.
- Investigación en japonés-inglés: soporte nativo de ambos idiomas con un modelo cuantizado que cabe en GPU de consumo.
- Evaluación de técnicas de memoria jerárquica: el retrofit con backbone congelado permite comparar Noesis-Halo v1 y v2 sin reentrenar pesos base.
- Despliegue en estación de trabajo con 16 GB VRAM: verificado end-to-end en una RTX 5070 Ti con 12,528 GiB de pico en modo híbrido (34 de 52 capas en GPU).
- Procesamiento de registros o transcripciones de larga duración: contexto de un millón de tokens con latencia estable por el coste O(1) de la memoria.

## Benchmarks y rendimiento

La model card remite los benchmarks completos a `Altena-Works/Noesis-Halo/docs/technical_report.md` (en japonés), pero no se incluyen resultados numéricos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en GPU: 12,528 GiB de pico verificados en modo híbrido (34 de 52 capas en GPU) sobre una RTX 5070 Ti de 16 GB.
- Escritorio Tier-0 en GPU: 101,20 MiB fijos para la caché KV de las 13 capas Global NoPE.
- RAM de host: 301,46 MiB fijos para el banco jerárquico, sin spill a disco.
- GPU recomendadas: RTX 5070 Ti (verificada), GPUs consumer de 16 GB o más; no se documentan recomendaciones para A100/H100.
- Cabe en GPU consumer: sí, en una única tarjeta de 16 GB con el offload híbrido de Noesis-Halo.
- Opciones de despliegue: transformers (librería declarada), GGUF Q4_1 vía llama.cpp-noesis (motor C++17/CUDA opcional de Altena Works), endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 | ~29,6B denso | 1M+ tokens, O(1) | 101,20 MiB GPU + 301,46 MiB RAM fijos | MITNC-1.0 (adiciones) + Apache-2.0 (base) | Hugging Face, 102 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base) | ~29,6B denso | Limitado por KV estándar (13,0 GiB BF16 Global KV @ 1M) | Escala con la secuencia | Apache-2.0 + USAGE_POLICY.md | Hugging Face |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo (v1) | ~29,6B denso | 1M+ con Noesis-Halo v1 | Similar, pero sin mejoras de cuantización INT8 jerárquica ni abstención | MITNC-1.0 | Hugging Face |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF | ~29,6B denso | Igual que v2 | Igual que v2 | MITNC-1.0 | Hugging Face, formato GGUF Q4_1 |

La ventaja principal frente al base es la compresión de 132× en la caché KV global (101,20 MiB frente a 13,0 GiB BF16 a 1M) y la capacidad de caber en 16 GB VRAM.

## Limitaciones y advertencias

- Licencia dual: las adiciones Noesis-Halo usan MITNC-1.0, con términos no estándar que conviene revisar antes de uso comercial; los pesos base siguen bajo Apache-2.0 con un USAGE_POLICY.md adicional.
- El adaptador topic gist se entrenó sin datos de diálogo ni de QA, por lo que su generalización a dominios especializados no está verificada.
- Los benchmarks completos solo están disponibles en el informe técnico en japonés y no se han reproducido numéricamente en la información proporcionada.
- Riesgo de alucinación inherente a un modelo de 30B sin datos publicados de RLHF/DPO; la abstención por contradicción mitiga pero no elimina este riesgo.
- El soporte multilingüe se centra en inglés y japonés; otros idiomas no están verificados.
- La cuantización INT4 nativa implica pérdida de precisión frente a BF16, aunque el QAT está declarado.
- El despliegue en GPU de 16 GB requiere el modo híbrido offload de Noesis-Halo; sin él, el modelo completo (14,4 GB en disco) puede no caber junto con la caché KV.
- Uso de las etiquetas think no documentado; no asumir modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Versión GGUF: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF
- Versión anterior v1: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Implementación oficial: https://github.com/Altena-Works/Noesis-Halo
- Informe técnico: https://github.com/Altena-Works/Noesis-Halo/blob/main/docs/technical_report.md
- Motor de inferencia llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/LICENSE
- Licencia Apache-2.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/LICENSE-APACHE-2.0
- Política de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/USAGE_POLICY.md
- Verificación de integridad: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/noesis_halo_verification.json
