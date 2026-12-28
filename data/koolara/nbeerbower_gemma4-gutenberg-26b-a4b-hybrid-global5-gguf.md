# koolara/nbeerbower_Gemma4-Gutenberg-26B-A4B-Hybrid-Global5-GGUF

## Resumen

`koolara/nbeerbower_Gemma4-Gutenberg-26B-A4B-Hybrid-Global5-GGUF` es una cuantización GGUF híbrida de un fine-tune de escritura creativa sobre Gemma 4 26B-A4B. El modelo subyacente es Gemma4-Gutenberg 26B-A4B, un ajuste ORPO de nbeerbower (entrenado con Merlina sobre `schneewolflabs/Alembic-DPO`) orientado a ficción y narrativa, que zeroxjason200 fusionó en `google/gemma-4-26B-A4B-it` y convirtió a GGUF en Q8_0 y Q4_K_M.

Este repositorio no re-cuantiza: aplica el método Hybrid-Global5 de Sunny (tensor splicing byte a byte) para combinar los tensores densos del Q8_0 con los expertos enrutados de las 25 capas de ventana deslizante del Q4_K_M. El resultado pesa 17,69 GiB frente a los 25,02 GiB del Q8_0 completo, manteniendo atención, FFN compartida, embedding y expertos de las capas globales en Q8_0.

Es relevante porque permite ejecutar un MoE de 26B con contexto de 64K y caché KV en f16 en una GPU de portátil de 8 GB, con una velocidad medida de ~49,6–50,5 tok/s en decodificación. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la Gemma 4 License de Google, lo que conviene verificar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gemma 4 26B-A4B): 30 bloques de atención, 25 capas de ventana deslizante y 5 capas globales de atención completa (`blk.5, 11, 17, 23, 29`) con V=K atado |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (A4B, segun la nomenclatura del modelo base) |
| Longitud de contexto | 64K (recomendado con caché KV en f16, sin cuantizar) |
| Tipos de cuantizacion | Híbrida: Q8_0 (216 tensores) y F32 (392) para atención, FFN compartida, embedding atado, routers, normas y expertos de capas globales; Q4_K para `ffn_gate_up_exps` y Q5_0/Q8_0 mixto para `ffn_down_exps` de las 25 capas de ventana deslizante |
| Idiomas soportados | No disponible (los metadatos del Hub indican "no disponibles") |
| Licencia | Apache 2.0 (con enlace a la Gemma 4 License de Google; verificar condiciones) |
| Formato de pesos | GGUF v3, 658 tensores, alineación 32; archivo único de 18.993.442.304 bytes (17,69 GiB), SHA-256 `f4242638e1be21e06d08425b20ec9fe74c054c49944189bec32633eb407fb11b` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it, un transformer Mixture-of-Experts de Google DeepMind con 25,2B parámetros totales y ~4B activos. Su particularidad es la mezcla de capas: 25 bloques con atención de ventana deslizante y 5 bloques de atención completa global (índices 5, 11, 17, 23 y 29), con V y K atados en estas últimas. Sobre esa base, nbeerbower entrenó un LoRA ORPO específicamente orientado a escritura creativa y ficción, con el dataset Gutenberg y `schneewolflabs/Alembic-DPO` como referencia de preferencias, y zeroxjason200 lo fusionó en los pesos completos.

La cuantización de este repositorio no sigue el proceso habitual de re-cuantizar los pesos: aplica el método Hybrid-Global5 de Sunny, que empalma los bytes de dos GGUFs de las mismas ponderaciones (Q8_0 y Q4_K_M de zeroxjason200) verificando el head y tail de 64 KiB de cada tensor por SHA-256. Los 608 tensores densos del Q8_0 se conservan íntegros y los 50 tensores de expertos enrutados de las capas de ventana deslizante provienen del Q4_K_M. No se ha producido una segunda pasada de cuantización, por lo que no hay pérdida generacional adicional.

## Capacidades

- Generación de texto con orientación narrativa: ficción, relato, diálogo y prosa literaria derivada del ajuste ORPO con dataset Gutenberg.
- Conversación multi-turno con plantilla de chat copiada del Q8_0 de origen.
- Procesamiento de contexto largo: ventana de 64K tokens con capas de ventana deslizante combinadas con 5 capas de atención global.
- Razonamiento y conocimiento general heredados de Gemma 4 26B-A4B-it, aunque el ajuste prioriza estilo creativo sobre precisión factual.
- Capacidades multilingües: no disponibles en los metadatos; no confirmadas para este fine-tune.
- Tool calling, agentes, visión y audio: no documentados en la información disponible para este repositorio.

## Casos de uso

- **Generación de ficción y relato largo**: el ajuste ORPO sobre Gutenberg y el contexto de 64K permiten mantener arcos narrativos y coherencia de personajes en capítulos completos sin truncar el contexto.
- **Escritura asistida en local**: con 17,69 GiB y ~50 tok/s en una RTX 3070 Laptop de 8 GB, el modelo encaja en un portátil para sesiones de escritura interactiva sin depender de la nube.
- **Prototipado de personajes y guiones**: la plantilla de chat y la naturaleza conversacional del modelo facilitan diálogos multi-turno con una voz narrativa consistente.
- **Experimentación con arquitecturas MoE híbridas**: el GGUF sirve como referencia reproducible del método Hybrid-Global5 para investigar el equilibrio entre precisión densa (Q8_0) y cuantización selectiva de expertos (Q4_K).
- **Servicio con llama.cpp en hardware modesto**: la combinación de contexto 64K con caché KV en f16 y el mayor porcentaje de tensores en Q8_0 lo hacen adecuado para despliegues de bajo consumo en los que prima la calidad de prosa sobre el throughput máximo.
- **Evaluación comparativa de cuantizaciones**: el archivo permite comparar frente al Q8_0 completo (25,02 GiB) y al Q4_K_M (15,64 GiB) el impacto de la precisión de los tensores densos y de los expertos globales en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la velocidad de decodificación medida en su entorno de pruebas: entre 49,6 y 50,5 tok/s en generaciones de 512 tokens con contexto de 64K, sobre una RTX 3070 Laptop con 8 GB de VRAM.

## Requisitos de hardware

- **VRAM estimada**: ~18 GB para los pesos; con caché KV en f16 a 64K y una caché de expertos `--moe-cache-mib` razonable, el autor indica que el conjunto cabe en 8 GB de VRAM (los expertos fuera de caché se descargan a RAM o disco segun configuración).
- **GPU recomendadas**: RTX 3070 Laptop 8 GB (medido por el autor a ~50 tok/s); GPUs con 24 GB o más (RTX 4090, A100, H100) pueden mantener el modelo completo en VRAM con mayor throughput.
- **Consumer GPU**: sí, siempre que el runtime de llama.cpp pueda gestionar carga dinámica de expertos; el autor reporta buen comportamiento en 8 GB.
- **Opciones de despliegue**: llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, Kaggle como "endpoints_compatible"); no se documenta soporte para vLLM o TGI con este archivo.
- **Latencia y throughput**: ~49,6–50,5 tok/s en decodificación de 512 tokens a 64K en RTX 3070 Laptop 8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `koolara/nbeerbower_Gemma4-Gutenberg-26B-A4B-Hybrid-Global5-GGUF` | 25,2B (~4B activos) | 64K | GGUF híbrido Q8_0/Q4_K_M, 17,69 GiB | Apache 2.0 / Gemma 4 License | Hugging Face (este repo) |
| `zeroxjason200/nbeerbower_Gemma4-Gutenberg-26B-A4B-GGUF` (Q8_0) | 25,2B (~4B activos) | 64K | GGUF Q8_0, 25,02 GiB | Apache 2.0 / Gemma 4 License | Hugging Face |
| `zeroxjason200/nbeerbower_Gemma4-Gutenberg-26B-A4B-GGUF` (Q4_K_M) | 25,2B (~4B activos) | 64K | GGUF Q4_K_M, 15,64 GiB | Apache 2.0 / Gemma 4 License | Hugging Face |
| `Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF` | 26B A4B (según nomenclatura) | No disponible | GGUF híbrido (referencia del método) | No disponible | Hugging Face |

Frente al Q8_0 completo, el Hybrid-Global5 ahorra ~7,3 GiB manteniendo atención, FFN compartida, embedding y expertos globales en Q8_0; frente al Q4_K_M, gana precisión densa a costa de ~2 GiB adicionales. El detalle de contexto, licencia y rendimiento del repositorio de Sunny no está disponible en los metadatos consultados.

## Limitaciones y advertencias

- **Riesgo de alucinación**: el ajuste prioriza estilo creativo sobre precisión factual; no conviene usarlo para tareas que exijan citas, cifras o hechos verificados.
- **Sesgos conocidos**: no documentados por el autor; los sesgos del base (Gemma 4) y del dataset Gutenberg (literatura de dominio público con sesgos históricos) pueden trasladarse al modelo.
- **Idiomas soportados**: no disponibles en los metadatos; el fine-tune se apoya en Gutenberg, mayoritariamente en inglés, por lo que conviene validar calidad en otros idiomas.
- **Licencia**: el campo declara Apache 2.0 pero el `license_link` remite a la Gemma 4 License de Google; para uso comercial en producción hay que obtener una confirmación clara de qué términos aplican.
- **Contexto**: los 64K recomendados asumen caché KV en f16 sin cuantizar; activar quantización de KV reduce memoria pero no ha sido medida por el autor.
- **Calidad de la cuantización**: los expertos enrutados de las 25 capas de ventana deslizante provienen de Q4_K_M (Q4_K para gate_up y Q5_0/Q8_0 mixto para down); la degradación frente al Q8_0 completo no se ha cuantificado con benchmarks.
- **Credibilidad del método**: el proceso se apoya en verificación SHA-256 de head y tail de cada tensor, pero no se publican pruebas de regresión funcionales del modelo empalmado.
- **Adopción**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una disponibilidad experimental sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koolara/nbeerbower_Gemma4-Gutenberg-26B-A4B-Hybrid-Global5-GGUF
- Modelo base en el Hub: https://huggingface.co/zeroxjason200/nbeerbower_Gemma4-Gutenberg-26B-A4B
- GGUFs de origen (Q8_0 y Q4_K_M): https://huggingface.co/zeroxjason200/nbeerbower_Gemma4-Gutenberg-26B-A4B-GGUF
- LoRA original de nbeerbower: https://huggingface.co/nbeerbower/Gemma4-Gutenberg-26B-A4B-lora
- Modelo hermano Gemma4-Gutenberg-31B: https://huggingface.co/nbeerbower/Gemma4-Gutenberg-31B
- Repositorio del método Hybrid-Global5 (Sunny6938): https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil del autor del método: https://huggingface.co/Sunny6938
- Híbridos de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
