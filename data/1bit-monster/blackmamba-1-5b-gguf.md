# 1bit-MONSTER/BlackMamba-1.5B-GGUF

## Resumen

BlackMamba-1.5B-GGUF es la conversión a formato GGUF del modelo Zyphra/BlackMamba-1.5B, publicada por el usuario 1bit-MONSTER para su motor de inferencia (1bit engine). El modelo original, desarrollado por Zyphra, emplea una arquitectura híbrida Mamba/MoE (mezcla de expertos) con 1.458.462.072 parámetros, orientada a generación de texto con eficiencia computacional gracias a la atención selectiva del estado SSM.

La relevancia de esta ficha radica en que BlackMamba no estaba soportado previamente por llama.cpp: 1bit-MONSTER ha añadido un nuevo `src/models/blackmamba.cpp` a su fork y ha validado la conversión con 96/96 coincidencias de tokens en teacher-forcing frente a la implementación de referencia en PyTorch. El repositorio ofrece 21 cuantizaciones distintas (desde BF16 hasta IQ1_M) con métricas medidas de KLD, top-1 y perplejidad.

La licencia Apache 2.0 y su tamaño compacto lo hacen adecuado para despliegue en hardware modesto, aunque el modelo pierde precisión de forma notable por debajo de Q5_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba/MoE (state-space model con mezcla de expertos) |
| Parametros totales | 1.458.462.072 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

BlackMamba-1.5B es un modelo híbrido que combina capas de espacio de estados (Mamba/SSM) con mezcla de expertos (MoE). La model card de la conversión señala que la configuración declara `swiglu` como activación, pero la implementación real emplea gated erf-GELU (`F.gelu`). El router de la capa MoE tiene sesgo en su `Linear`, la normalización final es una `LayerNorm` con sesgo (no RMSNorm) y el checkpoint usa la clave `embedding.word_embeddings.weight` para los embeddings. El `config.json` original ni siquiera declara el campo `architectures`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó desde la revisión `116873c0` del repositorio Zyphra/BlackMamba-1.5B mediante el conversor del fork de llama.cpp de 1bit-MONSTER (`53ddec80`). Cada cuantización se generó a partir del BF16 usando una importance matrix (`llama-quantize --imatrix` con 64 x 512 tokens de calibración). La validación se realizó con 96/96 coincidencias de tokens en teacher-forcing contra la referencia en PyTorch.

## Capacidades

- Generación de texto autoregresiva basada en arquitectura Mamba con capas MoE.
- Razonamiento básico y respuesta a prompts de conocimiento general (validado con prompts de capitales, secuencias numéricas y días de la semana).
- Capacidad multilingüe: no disponible (los idiomas no están declarados en los metadatos).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

- Prototipado y evaluación de arquitecturas híbridas Mamba/MoE: el repositorio permite probar BlackMamba-1.5B en entornos con llama.cpp personalizado (fork de 1bit-MONSTER) sin necesidad de infraestructura GPU significativa, gracias a las cuantizaciones de 0,66 a 2,72 GiB.
- Inferencia en CPU o GPU de gama baja: con Q8_0 (1,45 GiB) o Q6_K (1,34 GiB) el modelo cabe en GPUs consumer de 4-6 GB de VRAM y mantiene una calidad cercana al BF16 (0,0049 y 0,0084 de KLD medio, respectivamente).
- Benchmarking de cuantizaciones: el repositorio publica métricas completas de KLD, top-1 y perplejidad para 21 cuantizaciones sobre wikitext-2, lo que lo convierte en un banco de pruebas útil para estudios de compresión de modelos MoE.
- Experimentación académica con modelos de espacio de estados: investigadores que necesiten reproducir resultados de BlackMamba en formato GGUF pueden usar estos ficheros como punto de partida validado (96/96 coincidencias con la referencia).
- Evaluación de rendimiento en hardware específico: la model card incluye mediciones de `llama-bench` en AMD Ryzen AI Max+ 395 con Radeon 8060S (prefill pp512: 4.474 ± 534 tok/s; decode tg128: 241 ± 15,4 tok/s), útiles para planificar despliegues en plataformas similares.
- Generación de texto de propósito general con requisitos de memoria mínimos: la cuantización Q4_K_M (0,95 GiB) ofrece un equilibrio razonable (0,0259 KLD, 90,9 % de coincidencia top-1) para aplicaciones donde el espacio de memoria es la restricción principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,66 GiB (IQ1_M) y 2,72 GiB (BF16) según la cuantización. La opción recomendada Q6_K ocupa 1,34 GiB y Q8_0 ocupa 1,45 GiB.
- GPU recomendadas: no disponibles de forma específica. El modelo cabe en cualquier GPU consumer con al menos 3-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) usando cuantizaciones de 4 bits o superiores.
- Cabe en consumer GPU: sí, desde cuantizaciones de 4 bits en adelante (Q4_K_M: 0,95 GiB).
- Opciones de despliegue: llama.cpp (fork de 1bit-MONSTER con soporte específico para BlackMamba) y el motor 1bit engine. vLLM, Ollama y TGI no están confirmados para esta arquitectura.
- Latencia y throughput estimados: medidos en AMD Ryzen AI Max+ 395 (Radeon 8060S) con Q8_0: prefill pp512 de 4.474 ± 534 tok/s y decode tg128 de 241 ± 15,4 tok/s. Para el resto de cuantizaciones no se han publicado mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackMamba-1.5B-GGUF | 1.458 M | No disponible | PPL 18,26 (BF16, wikitext-2) | Apache 2.0 | GGUF (21 cuantizaciones) |
| No disponible | - | - | - | - | - |

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de degradación severa en cuantizaciones bajas: desde Q5_K_M hacia abajo, la coincidencia top-1 cae por debajo del 95 %; desde Q4_1, el KLD medio supera 0,03; las cuantizaciones de 2 y 3 bits predicen el siguiente token de forma distinta al BF16 entre un 15 % y un 34 % de las veces.
- IQ1_M no superó la comprobación de respuestas conocidas y no se publica como válido.
- El modelo base no declara idiomas soportados; no hay garantía de rendimiento multilingüe.
- No se dispone de información sobre sesgos, alucinaciones ni limitaciones de contexto del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías (cláusula estándar de Apache 2.0).
- El soporte de llama.cpp para esta arquitectura es específico del fork de 1bit-MONSTER; el llama.cpp principal no la soporta.
- La conversión requirió correcciones no triviales respecto a la configuración declarada (activación, sesgos, normalización), lo que implica que otras herramientas de conversión podrían producir resultados incorrectos.
- No hay información sobre el rendimiento en tareas de razonamiento, código o matemáticas.
- El tamaño del repositorio (21,6 GB) se debe a la acumulación de 21 cuantizaciones; descargar el repo completo no es necesario si solo se usa una variante.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/BlackMamba-1.5B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-1.5B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia 1bit: https://huggingface.co/1bit-MONSTER#families
