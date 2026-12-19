# Akun777/Qwen4-35B-A3B-AMATERASU

## Resumen

Qwen4-35B-A3B-AMATERASU es un paquete de pesos pre-cuantizados para el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, publicado por el usuario Akun777. El repositorio no contiene un modelo nuevo entrenado desde cero, sino conversiones de los pesos originales a formatos propietarios (`.ama`, `.amaple`, `.amamtp`) diseñados para el motor de inferencia AMATERASU, un runtime nativo en C++20 y CUDA optimizado para GPUs NVIDIA de la serie RTX 4000 (`sm_89`, entre 8 y 24 GB de VRAM).

La relevancia del paquete radica en que ofrece una vía de despliegue local de un MoE de 35B en GPUs de consumo, con variantes adaptadas a distintos presupuestos de memoria: una versión mixta FP8/INT4 de 20,85 GiB para RTX 4090, una versión de 3 bits Block-GPTQ de 15,38 GiB para RTX 4060/4070/4080, y una variante DFloat11 sin pérdida de 25,49 GiB que se ejecuta con 0 GB de VRAM. El autor reporta métricas internas de retención de perplejidad frente a BF16 (99,74 %), velocidades de decodificación de hasta 316 tok/s en japonés y 1.105 tok/s en ráfagas de edición de código, además de un drafter MTP de una capa para decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parámetros totales | 35B (según el nombre del modelo base) |
| Parámetros activos | A3B, aproximadamente 3B activos por token (según el nombre del modelo base) |
| Longitud de contexto | no disponible (se menciona una caché de sufijo de 64K en las métricas de edición de código) |
| Tipos de cuantización | Mixta FP8/INT4 (RCO, 20,85 GiB); Block-GPTQ de 3 bits (15,38 GiB); DFloat11 sin pérdida (25,49 GiB); RHT-INT4 para el shortlist MTP |
| Idiomas soportados | no disponible (se reportan métricas específicas para japonés e inglés en código) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ama`, `.amaple`, `.amamtp` (formatos propietarios de AMATERASU); shortlist `.bin`; tabla BPE `.bin` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token. El repositorio AMATERASU no documenta datos de entrenamiento, composición del dataset ni procesos de RLHF o DPO del modelo base, ya que se limita a distribuir conversiones de pesos y artefactos auxiliares para su motor de inferencia.

Las innovaciones técnicas destacables pertenecen al runtime y al proceso de cuantización, no al entrenamiento: asignación de precisión capa por capa (RCO) para retener el 99,74 % de la perplejidad BF16; cuantización DFloat11 sin pérdida con un 33,2 % menos de tamaño frente a FP16 en crudo (38,15 GiB); decodificación especulativa mediante un drafter MTP de una capa (`qwen4-35b-a3b.amamtp`, 0,44 GiB) y un shortlist RHT-INT4 de 20.000 entradas; y un mecanismo de refuerzo de expertos activos en tiempo de inferencia (`--moe-topk 16` combinado con "Watch Your Norms Eq. 4") que, según el autor, mejora la precisión en razonamiento difícil de 3/6 a 5/6 con un 23,4 % menos de tokens generados.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades específicas del base no documentadas en este repositorio).
- Decodificación especulativa con drafter MTP de una capa y shortlist RHT-INT4 para acelerar la generación.
- Edición de código de alta velocidad mediante caché de sufijo de 64K (1.105,8 tok/s en ráfagas de edición, según el autor).
- Refuerzo de expertos activos en tiempo de inferencia para tareas de razonamiento difícil.
- Servidor compatible con la API de OpenAI incluido en el motor AMATERASU.
- Soporte de tokenizador BPE nativo (`bpe_merges.bin`).
- Capacidades multilingües: el autor reporta menos del 0,002 % de fuga entre idiomas en una auditoría de 205.808 caracteres en japonés (0 caracteres chinos simplificados, 0 escrituras extranjeras, 0 prosa en inglés fuera de código).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Despliegue local de un MoE de 35B en RTX 4090: la variante `hq-fast-v3.ama` (20,85 GiB) cabe en 24 GB de VRAM con caché KV en FP8 y ofrece 298-316 tok/s en japonés, adecuada para asistentes locales de baja latencia.
- Inferencia en GPUs de gama media (RTX 4060/4070/4080): la variante `16gb-i3.ama` (15,38 GiB) permite ejecución completamente residente en 16 GB o modo híbrido VRAM/RAM automático en 8 GB, útil para estaciones de trabajo con memoria limitada.
- Edición de código asistida: la caché de sufijo de 64K y las ráfagas de edición a 1.105 tok/s permiten integrar el modelo en flujos de edición de archivos grandes con latencia muy baja.
- Generación de texto en japonés con control de fuga lingüística: la auditoría reportada (<0,002 % de fuga) lo hace adecuado para productos dirigidos al mercado japonés donde la mezcla de idiomas es un problema crítico.
- Razonamiento difícil con presupuesto de tokens reducido: el refuerzo de expertos activos (`--moe-topk 16`) mejora la precisión de 3/6 a 5/6 con un 23,4 % menos de tokens, útil en pipelines de evaluación o agentes con límite de contexto.
- Sustitución de API en servidor compatible con OpenAI: el motor AMATERASU expone un endpoint compatible con OpenAI, lo que permite integrarlo como backend local en aplicaciones existentes sin cambiar el cliente.
- Ejecución sin VRAM: la variante DFloat11 (`df11.amaple`, 25,49 GiB) se ejecuta con 0 GB de VRAM y precisión bit-exacta, útil para entornos sin GPU o para validación de referencia frente a las versiones cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente métricas internas del runtime:

| Métrica | Valor reportado |
|---|---|
| Retención de perplejidad frente a BF16 | 99,74 % (RCO, `hq-fast-v3.ama`) |
| Fuga entre idiomas (auditoría de 205.808 caracteres en japonés) | <0,002 % |
| Velocidad en japonés (Bit-Exact) | 298,3 tok/s |
| Velocidad en japonés (`--drift-guard 1`) | 316,8 tok/s |
| Velocidad en ráfaga de edición de código (caché de sufijo 64K) | 1.105,8 tok/s |
| Velocidad en código | 385+ tok/s |
| Precisión en razonamiento difícil con refuerzo de expertos | 3/6 → 5/6, con 23,4 % menos tokens |
| Tamaño DFloat11 frente a FP16 en crudo | -33,2 % (25,49 GiB frente a 38,15 GiB) |

Estas cifras proceden de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: 20,85 GiB para la variante `hq-fast-v3.ama` (RTX 4090, 24 GB, con caché KV en FP8); 15,38 GiB para `16gb-i3.ama` (residente en 16 GB o híbrido VRAM/RAM en 8 GB); 0 GB de VRAM para `df11.amaple` (25,49 GiB en RAM).
- GPUs recomendadas: RTX 4090 (24 GB) para la variante de máxima calidad; RTX 4060, 4070 y 4080 (8-16 GB) para la variante de 3 bits. El motor está compilado para `sm_89` (serie RTX 4000) con "0B spill".
- Cabe en GPU de consumo: sí, en toda la serie RTX 4000 desde 8 GB (modo híbrido) hasta 24 GB (residente completo).
- Opciones de despliegue: motor AMATERASU (C++20/CUDA), con servidor compatible con OpenAI incluido; los formatos `.ama`/`.amaple`/`.amamtp` son propietarios y no son compatibles con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 298-316 tok/s en japonés, 385+ tok/s en código y 1.105 tok/s en ráfagas de edición con caché de sufijo de 64K, según el autor en RTX 4090.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) ni resultados de benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los formatos de pesos son propietarios (`.ama`, `.amaple`, `.amamtp`) y solo funcionan con el motor AMATERASU; no hay conversión documentada a GGUF, safetensors ni otros formatos estándar.
- El motor está compilado específicamente para `sm_89` (RTX 4000); no se documenta compatibilidad con GPUs anteriores (Ampere, Turing) ni con hardware AMD o Apple.
- Las métricas de rendimiento y retención de perplejidad proceden exclusivamente del autor y no han sido verificadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción comunitaria.
- No se documentan datos de entrenamiento, sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- La longitud de contexto oficial del modelo base no está documentada en este repositorio; la cifra de 64K corresponde a la caché de sufijo del motor, no necesariamente a la ventana de contexto del transformer.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base Qwen/Qwen4-35B-A3B deben verificarse por separado.
- El proceso de instalación depende de un script Python (`qwen4/qwen4_portable.py`) y de compilación manual del motor, lo que añade fricción operativa para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Akun777/Qwen4-35B-A3B-AMATERASU
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor AMATERASU (repositorio GitHub): https://github.com/Akunpan/amaterasu
