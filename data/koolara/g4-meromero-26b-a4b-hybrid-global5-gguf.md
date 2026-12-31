# koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF

## Resumen

G4-MeroMero-26B-A4B Hybrid-Global5 GGUF es una cuantización híbrida del modelo zerofata/G4-MeroMero-26B-A4B, publicado por el usuario koolara y derivado del Gemma 4 26B-A4B de Google DeepMind. El modelo base es un MoE de 25.233.142.046 parámetros totales (~26B) con, según la model card, 4B de parámetros activos, orientado a roleplay, escritura creativa, narrativa y conversación con baja tasa de rechazo.

La distribución cuantizada aplica el método Hybrid-Global5 de Sunny: mantiene en 6/8 bits los tensores críticos para la calidad (atención, embedding, FFN compartida, routers, normas y los expertos enrutados de las 5 capas globales) y reduce a 4 bits únicamente los expertos enrutados de las 25 capas de ventana deslizante. El resultado ocupa 14,71 GiB, frente a 21,08 GiB de la fuente Q6_K, y permite ejecutar el modelo con contexto de 64K y caché KV en f16 en una GPU de portátil con 8 GB de VRAM.

El archivo es un GGUF v3 de un único fichero, sin re-cuantización adicional: los bloques de tensores se copian byte a byte de dos GGUF del mismo modelo base y se verifican por SHA-256. Está pensado para llama.cpp y se acompaña de un `mmproj` Q8_0 opcional para mantener la visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido derivado de Gemma 4 26B-A4B; 30 bloques de atención (25 de ventana deslizante y 5 globales), expertos enrutados y FFN compartida |
| Parámetros totales | 25.233.142.046 (~26B) |
| Parámetros activos | A4B, activos (~4B, según la nomenclatura del modelo) |
| Longitud de contexto | 64K tokens (con caché KV en f16) |
| Tipos de cuantización | Mezcla de Q6_K (181 tensores), Q8_0 (35 tensores), IQ4_XS e IQ4_NL (expertos enrutados de las 25 capas de ventana deslizante) y F32 (escalas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3, 658 tensores, alineación 32 |

## Arquitectura y entrenamiento

El modelo base es un MoE de Gemma 4 con 30 bloques de atención: 25 capas internas de atención de ventana deslizante (1.024 tokens) y 5 capas globales con atención completa. La FFN combina pesos compartidos con expertos enrutados, y el embedding está compartido con la salida (tied output embedding). Según la model card, el modelo base MeroMero proviene de una fusión con `ApocalypseParty/G4-26B-SFT-6` sobre el modelo Gemma 4 26B-A4B de Google DeepMind; la model card de origen lista los datasets empleados, aunque la información proporcionada no detalla el número de tokens de entrenamiento.

La innovación técnica de esta publicación no está en el entrenamiento sino en la cuantización: el método Hybrid-Global5, desarrollado por Sunny, separa las capas globales (que sostienen la atención más allá de la ventana de 1.024 tokens) de las capas de ventana deslizante. Los expertos enrutados de las 25 capas de ventana deslizante pasan a IQ4_XS/IQ4_NL (tomados de la fuente IQ4_XS de zerofata), mientras que todos los demás tensores —incluidos los expertos de las 5 capas globales— permanecen en Q6_K/Q8_0/F32 de la fuente Q6_K. No hay una segunda pasada de cuantización: los tensores se injertan byte a byte, con verificación SHA-256 de los 64 KiB iniciales y finales de cada tensor, lo que hace el resultado determinista y auditable.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (hasta 64K).
- Escritura creativa, narrativa y roleplay de personaje, con especialización declarada en conversación y baja tasa de rechazo.
- Capacidades multimodales: visión opcional mediante el `mmproj` Q8_0 estándar de Gemma 4 26B-A4B, cargado en CPU con `--mmproj` y `--no-mmproj-offload`.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Gemma 4; no se han publicado benchmarks en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.
- No se documenta tool calling, function calling ni integración con agentes en la information disponible.

## Casos de uso

- Roleplay de personaje y asistencia conversacional: el modelo está específicamente ajustado para roleplay y RP de personaje, y el formato GGUF con 64K de contexto permite mantener sesiones largas con historial extenso en una GPU de consumo.
- Escritura creativa y narrativa: la especialización en storytelling y la baja tasa de rechazo lo hacen adecuado para generar ficción y continuar historias sin filtros excesivos.
- Chat local en portátil con 8 GB de VRAM: con 14,71 GiB de pesos, una caché MoE y el modelo descargado en RAM, puede ejecutarse con llama.cpp en GPUs de portátil (se cita una RTX 3070 Laptop 8 GB con ~62-64 tok/s de decodificación a 512 tokens y contexto de 64K).
- Análisis de imágenes con chat (visión): usando el `mmproj` Q8_0 de Gemma 4 en CPU se puede añadir descripción de imágenes junto con el chat de texto, útil para enriquecer sesiones de RP con referencias visuales.
- Prototipado de aplicaciones conversacionales: para desarrolladores que quieren probar el comportamiento de un MoE de 26B en local antes de pasar a despliegue en servidor, sin depender de APIs.
- Generación creativa con privacidad total: al ejecutarse completamente en local, es adecuado para contenido sensible o para usuarios que no quieren enviar conversaciones a servicios en la nube.
- Evaluación comparativa de técnicas de cuantización: el archivo, con hashes verificados y separación clara de fuentes, sirve como material para investigar el impacto de cuantizar solo los expertos enrutados de capas de ventana deslizante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido que aparece en la model card es la velocidad de decodificación: ~62-64 tokens/s en generaciones de 512 tokens con contexto de 64K en una RTX 3070 Laptop con 8 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 14,71 GiB (15.798.899.008 bytes). Con caché KV en f16 a 64K, el consumo completo no cabe en GPU de 8 GB; el autor indica que el modelo más una `--moe-cache-mib` útil cabe en 8 GB de VRAM (presumiblemente con parte de los pesos en RAM y offload selectivo de capas o expertos).
- GPU recomendadas: no se indica ninguna como oficial; según el autor, funciona en una RTX 3070 Laptop con 8 GB con caché MoE. Para carga completa de pesos con contexto largo se necesita al menos 16-24 GB de VRAM (A100, H100, RTX 4090, RTX 3090).
- GPU de consumo: cabe en GPUs de 8 GB (portátiles o de escritorio) con la configuración de caché recomendada; en GPUs de 24 GB cabe con los pesos completos en VRAM, aunque no se ha publicado una medición concreta.
- Opciones de despliegue: llama.cpp (el formato está pensado para ello), `--moe-cache-mib`, `--cache-type-k f16 --cache-type-v f16`, y `--mmproj` para visión.
- Latencia y throughput: ~62-64 tok/s de decodificación a 512 tokens con 64K de contexto en RTX 3070 Laptop 8 GB. No se documenta latencia de prefill ni throughput con otras GPUs.
- Advertencia del autor sobre caché KV: cuantificar el KV a q8_0 elimina la mayor parte de la ganancia de calidad de los 6 bits y apenas ahorra memoria, por lo que recomienda f16 a 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF | 26B totales, 4B activos | 64K | Mezcla Q6_K/Q8_0/IQ4_XS-IQ4_NL, 14,71 GiB | Apache 2.0 | Cuantización híbrida de MeroMero; pensada para 8 GB VRAM |
| zerofata/G4-MeroMero-26B-A4B-gguf (Q6_K) | 26B totales, 4B activos | 64K | Q6_K, 21,08 GiB | Apache 2.0 | Fuente de alta precisión usada en este híbrido |
| zerofata/G4-MeroMero-26B-A4B-gguf (IQ4_XS) | 26B totales, 4B activos | 64K | IQ4_XS, 12,96 GiB | Apache 2.0 | Fuente de baja precisión; menor huella pero más pérdida de calidad |
| Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF | 26B-A4B (según nombre) | no disponible | Hybrid (método de Sunny) | no disponible | Híbrido de referencia del autor del método, aplicado a otro modelo |

No se han proporcionado datos de benchmarks para comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo con contenido NSFW y de baja tasa de rechazo declarada: puede generar contenido para adultos, y la falta de filtros puede hacerlo inadecuado para entornos sin moderación o supervisión.
- No es la variante `G4-MeroMero-26B-A4B-it-uncensored-heretic`; es el modelo `zerofata/G4-MeroMero-26B-A4B` estándar.
- Riesgo de alucinación: inherente a un modelo de 26B/4B activos; no hay benchmarks que cuantifiquen su fiabilidad en tareas factuales ni en código.
- Idiomas soportados no disponibles: la model card no documenta cobertura multilingüe; el uso fuera de inglés no está garantizado.
- Restricciones de licencia: Apache 2.0 en el modelo y en la cuantización, pero el método Hybrid-Global5 y el toolkit pertenecen a Sunny y el autor pide mantener la atribución y enlazar su repositorio al compartir el archivo o construir sobre él.
- La cuantización IQ4 en los expertos enrutados de 25 de las 30 capas introduce pérdida de precisión frente al Q6_K completo; no se han publicado evaluaciones que cuantifiquen esa degradación.
- No cabe en 8 GB de VRAM con todos los pesos; requiere configurar offload o caché MoE en RAM, lo que puede degradar el rendimiento frente a una GPU de 24 GB.
- El KV cache debe mantenerse en f16 para no perder la ganancia de los 6 bits, con el consiguiente consumo de memoria a 64K de contexto.
- No se documenta soporte de tool calling, function calling ni uso en agentes; no debe asumirse sin pruebas específicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF
- Archivo GGUF: https://huggingface.co/koolara/G4-MeroMero-26B-A4B-Hybrid-Global5-GGUF/blob/main/G4-MeroMero-26B-A4B.Hybrid-Global5-Q6Dense-IQ4MoE.gguf
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B
- GGUFs de origen Q6_K e IQ4_XS: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B-gguf
- Repositorio del método Hybrid-Global5 (Sunny): https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil de Sunny en Hugging Face: https://huggingface.co/Sunny6938
- Híbridos de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
- Modelo de fusión citado: ApocalypseParty/G4-26B-SFT-6 (no se proporciona enlace directo en la información disponible)
