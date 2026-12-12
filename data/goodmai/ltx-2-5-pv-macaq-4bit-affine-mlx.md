# goodmai/LTX-2.5-PV-MACaQ-4bit-Affine-MLX

## Resumen

LTX-2.5-PV-MACaQ-4bit-Affine-MLX es una cuantización de 4 bits del transformer de difusión audio-visual LTX-2.5 (22B), publicada por el usuario goodmai y empaquetada específicamente para el stack MLX de Apple Silicon bajo el runtime Basalt. El modelo base es `unsloth/LTX-2.5-FP8`, un checkpoint en FP8 del sistema text-to-video LTX-2.5, que combina generación de vídeo y audio en una única arquitectura de difusión.

La aportación principal de este repositorio no es el modelo en sí, sino el esquema de cuantización propietario PV-MACaQ (4-bit affine con grupos de 64 y 32, pre-escalado Walsh-Hadamard y un paso de pulido V-step PV), que reduce el peso del transformer de 35,37 GB en BF16 a 10,01 GB, con una compresión global de 3,01x y una mejora de SQNR de +1,53 dB respecto a la cuantización RTN ingenua de 4 bits. El paquete completo, incluyendo VAE de vídeo, VAE de audio, vocoder y upsampler latente, ocupa 12,63 GB en 6 shards.

Es relevante para desarrolladores que quieran ejecutar generación de vídeo con audio en Macs con Apple Silicon sin recurrir a GPUs NVIDIA, aunque el ecosistema es muy específico (MLX + Basalt) y la documentación pública sobre el modelo base es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer audio-visual (LTX-2.5 AV) |
| Parámetros totales | 18.992.832.000 (~19B según safetensors; el autor declara 22B) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PV-MACaQ 4-bit Affine (g64/g32, pre-escalado Walsh-Hadamard, V-step PV-polish); módulos protegidos en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, 6 shards) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) audio-visual de la familia LTX-2.5, con `model_type` `ltx_2_5_av` en Basalt. Genera vídeo y audio de forma conjunta a partir de prompts de texto, apoyándose en módulos auxiliares empaquetados: VAE de vídeo, VAE de audio, vocoder y upsampler latente. El checkpoint de origen es la versión FP8 publicada por Unsloth.

El proceso de cuantización se aplica shard a shard desde BF16: 1372 módulos se convierten a PV-MACaQ 4-bit affine, mientras que 2719 tensores (embeddings, normas, convoluciones y cabezas) se mantienen en BF16/F32 para preservar calidad. El esquema combina grupos de 64 y 32, un pre-escalado Walsh-Hadamard y un paso de pulido V-step PV, que eleva el SQNR medio de pesos de 20,23 dB (RTN 4-bit) a 21,76 dB y reduce el MSE un 29,7 % frente a RTN. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación audio-visual conjunta gracias al VAE de audio y vocoder empaquetados.
- Upscaling latente mediante el módulo `latent_upsampler` incluido.
- Ejecución en Apple Silicon vía MLX y el runtime Basalt.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Prototipado de vídeo generativo en Mac: permite generar clips con audio en equipos Apple Silicon sin GPU NVIDIA, usando MLX y Basalt con el paquete de 12,63 GB.
- Generación de clips cortos para redes sociales: el modelo produce vídeo con pista de audio integrada a partir de un prompt, útil para pruebas de concepto rápidas en local.
- Iteración de prompts en local: la reducción de 35,37 GB a 10,01 GB del transformer facilita mantener el modelo en memoria en Macs con 32-64 GB de RAM unificada y repetir generaciones sin recargar.
- Investigación en cuantización: el repositorio incluye `sqnr_report.md` con la tabla SQNR por capa, lo que lo convierte en un caso de estudio para evaluar esquemas PV-MACaQ frente a RTN.
- Integración en pipelines de creación de contenido: el upsampler latente permite generar primero en baja resolución y escalar, reduciendo coste computacional en flujos por etapas.
- Evaluación de audio-vídeo sincronizado: útil para experimentar con generación conjunta de imagen y sonido en entornos de investigación sin infraestructura de datacenter.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| SQNR medio de pesos (RTN 4-bit) | 20,23 dB |
| SQNR medio de pesos (PV-MACaQ 4-bit) | 21,76 dB (+1,53 dB; pulido +0,20 dB) |
| Reducción de MSE vs RTN 4-bit | -29,7 % |
| Compresión del transformer | 35,37 GB → 10,01 GB (3,01x global) |
| Huella del paquete | 12,63 GB (6 shards) |

No se han publicado resultados de benchmarks de calidad de generación (FVD, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- RAM unificada estimada: al menos 16-20 GB libres para cargar el paquete de 12,63 GB más overhead de MLX; se recomienda 32 GB o más para margen.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4, especialmente variantes Pro/Max/Ultra).
- GPU NVIDIA: no aplica; el formato es MLX, no compatible directamente con CUDA.
- Despliegue: runtime Basalt sobre MLX; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| LTX-2.5-PV-MACaQ-4bit-Affine-MLX | ~19B (declarado 22B) | no disponible | MLX safetensors 4-bit | no disponible | Apple Silicon |
| unsloth/LTX-2.5-FP8 (base) | ~19B | no disponible | safetensors FP8 | no disponible | GPU |
| LTX-2.5 BF16 (origen) | ~19B | no disponible | safetensors BF16 | no disponible | GPU |

No se dispone de datos de rendimiento comparativo con otros modelos text-to-video (p. ej. Wan, HunyuanVideo, CogVideoX) en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; verificar los términos del modelo base `unsloth/LTX-2.5-FP8` antes de cualquier uso comercial.
- Ecosistema muy restringido: requiere MLX y Basalt, sin soporte para CUDA, vLLM ni otras herramientas estándar.
- La cuantización a 4 bits introduce pérdida de calidad respecto al BF16 original (SQNR medio de 21,76 dB), aunque mitigada frente a RTN.
- El modelo base es un checkpoint FP8 de Unsloth; no se documentan sesgos, idiomas ni datos de entrenamiento.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión; no hay métricas de calidad publicadas.
- Repositorio con 25 descargas y 0 likes: poca validación comunitaria, sin garantías de mantenimiento.
- No hay información sobre longitud de contexto, resolución de vídeo soportada ni duración máxima de clip.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/LTX-2.5-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/unsloth/LTX-2.5-FP8
- Informe SQNR por capa: https://huggingface.co/goodmai/LTX-2.5-PV-MACaQ-4bit-Affine-MLX/blob/main/sqnr_report.md
