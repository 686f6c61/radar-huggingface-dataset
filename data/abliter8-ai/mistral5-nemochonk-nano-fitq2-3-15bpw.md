# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw es una cuantización de 3,15 bits por peso (bpw) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por abliter8-ai. El modelo original es un mixture-of-experts (MoE) de 95,2 mil millones de parámetros totales que activa aproximadamente 6,7 mil millones por token, con una ventana de contexto de 1.048.576 tokens (1M), y admite entradas de texto e imagen (pipeline image-text-to-text). Esta versión emplea FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con una asignación de tasas mixta de 3,1452 bpw.

La relevancia de este checkpoint estriba en que comprime el modelo original (que en precisión completa ocuparía cientos de GB) en un payload de pesos de 42,11 GB (39,22 GiB), distribuido en 17 archivos grandes (39,30 GiB totales en el repositorio), haciendo viable su ejecución en hardware de consumo y memoria unificada. El autor reporta que supera al control EXL3 de 3,16 bpw en perplejidad (1,5882 frente a 1,5896), KLD mediana (0,00406 frente a 0,00414) y KLD media (0,02574 frente a 0,02707).

Quédate claro que este repositorio es el "parent checkpoint" del que se derivan los engine packs de la familia FITQ 2.0; para ejecutar solo en un motor concreto, el autor recomienda descargar el pack específico de ese motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + DSA + Latent MoE, 40 bloques, 512 expertos enrutados por capa (10 seleccionados por token más 1 experto compartido) |
| Parametros totales | 95,2 mil millones (modelo base) |
| Parametros activos | ~6,7 mil millones por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | FITQ 2.0 (Trellis) a 3,15 bpw (asignación mixta de 3,1452 bpw) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (cargador exllamav3; shards compatibles con ExLlamaV3 CUDA, builders nativos y runtimes Apple Metal / NAX) |

Como aviso del propio autor, el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Arquitectura y entrenamiento

El modelo base combina Mamba-2 con DSA (atención dispersa/linear) y una capa Latent MoE de 512 expertos enrutados, con 10 expertos seleccionados por token más un experto compartido, en 40 bloques. Incluye de serie una cabeza de predicción multi-token (MTP) que genera 3 tokens por adelantado, lo que permite decodificación especulativa sin un segundo modelo. El autor de la cuantización ha entrenado además una MTP propia llamada `s125` que genera hasta 5 tokens; dicho archivo no se incluye como archivo separado en este repositorio, según la model card.

Sobre el proceso de cuantización: se aplicó FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con asignación mixta de tasas a 3,1452 bpw, partiendo del checkpoint de Mistral. El archivo safetensors portable incluye además una LoRA de rango 3 y un cargador `mistral5_fitq2_loader.py`. No se dispone en la información proporcionada de detalles sobre el dataset de cuantización, número de tokens, ni proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Ventana de contexto de 1.048.576 tokens, apta para tareas de reasoning extenso y NIAH (needle-in-a-haystack) de largo alcance.
- Capacidades MoE de alta eficiencia computacional: solo ~6,7B parámetros activos por token.
- Decodificación especulativa mediante cabezas MTP (3 tokens con la cabeza de Mistral; hasta 5 con la `s125` del autor).
- Soporte de cuantización FITQ 2.0 y compatible con motores exllamav3, builders nativos y runtimes Apple Metal / NAX.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con 1M tokens de contexto permiten incluir manuales completos y el historial de conversación sin truncar, y la entrada de imagen permite adjuntar capturas o documentos.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar informes completos, expedientes jurídicos o papers científicos en una sola pasada sin chunking.
- Generación de código en contextos extensos: el modelo puede mantener archivos de proyecto completos en contexto y usarse en pipelines de CI/CD o asistentes de IDE.
- Inferencia en hardware de consumo o memoria unificada: con 42,11 GB de payload cuantizado, puede ejecutarse en GPU de gama alta (serie RTX 5000) o plataformas UMA como Strix Halo (iGPU) o GB10.
- Aplicaciones multimodales de lectura de imágenes: extracción de información de capturas, diagramas o documentos escaneados, integrando texto e imagen.
- Evaluación de cuantización en investigación: el checkpoint sirve como referencia de calidad para reproducir los resultados de PPL y KLD reportados y para experimentar con motores EXL3, STRATA y FITQ2.
- Agentes y pipelines con decodificación especulativa: el MTP integrado permite throughput elevado en servidores de inferencia (reportado 176,3 tokens/s B=16 en Strix Halo).

## Benchmarks y rendimiento

Datos reportados por el autor en la model card para este checkpoint:

| Metrica | FITQ2 3.15 bpw | EXL3 control 3.16 bpw |
|---|---|---|
| Perplejidad | 1,5882 | 1,5896 |
| KLD mediana | 0,00406 | 0,00414 |
| KLD media | 0,02574 | 0,02707 |

Otras métricas reportadas:

| Metrica | Valor |
|---|---|
| MTP-2 accept rate | 56,96% (2,14 tokens/ronda) |
| Uniform 4K (FITQ2 puro .faf) | 95,0% (38/40) |
| Uniform 4K B=16 | 176,3 |
| B=1 throughput (Strix Halo) | 52,5/81,0 tokens/s |
| B=16 throughput (Strix Halo) | 176,3 tokens/s |
| Prompt processing | 1.543 pp/s |
| 32K NIAH | PASS |
| STRATA-HIP | 82,5% (33/40) |
| Judge refusal | 2,5% |
| STRATA | 33,9 / 37,3 tok/s |

No se han publicado en la información disponible resultados estándar de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Payload de pesos: 42,11 GB (39,22 GiB) en 17 archivos grandes (39,30 GiB totales, 38 archivos). Se recomienda al menos ~48 GB de VRAM/memoria para carga completa con overhead, según el tamaño del payload.
- Probado por el autor en AMD Radeon 8060S (Strix Halo, gfx1151) bajo Linux x86_64 con ROCm y el engine `faf-fitq2-26af963dd4`; 1 sola ejecución registrada.
- También evaluado en RTX 5070 Ti (1.283,0 GB/s) y Spark GB10 (495,9 GB/s, `opt2`, 0 spills).
- No cabe en GPU de consumo con 24 GB de VRAM a 3,15 bpw (payload > 24 GB); sí en plataformas UMA con memoria unificada suficiente (Strix Halo, GB10) o en GPU de gama alta de 48 GB o más.
- Opciones de despliegue: exllamav3 (CUDA y ROCm), builders nativos, runtimes Apple Metal / NAX, packs `.faf` FITQ2 puros, workflows EXL3/STRATA.
- Throughput reportado en Strix Halo: 52,5/81,0 tokens/s a B=1, 176,3 tokens/s a B=16, 1.543 pp/s de prompt processing.

Los valores de VRAM son estimaciones basadas en el tamaño del payload; el autor advierte que el recuento de parámetros no está verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw (este) | 95,2B totales / ~6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | HF, 208 descargas, 1 like |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / ~6,7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | HF |
| Control EXL3 3.16 bpw (referenciado por el autor) | 95,2B / ~6,7B | 1.048.576 | no disponible | no disponible |
| NemoChonk-Nano-95B-A7B-DFlash2 (drafter, EXL3 8bpw) | no disponible | no disponible | no disponible | HF |

En comparación directa con el control EXL3 de tasa similar, FITQ2 obtiene mejor perplejidad y KLD (tabla de benchmarks). No hay en la información disponible modelos de la misma categoría con benchmarks estándar publicados para comparar más allá de estas referencias.

## Limitaciones y advertencias

- Es un checkpoint de cuantización agresiva (3,15 bpw): se produce degradación de calidad frente al modelo base en precisión completa, cuantificada por los valores de PPL y KLD reportados.
- La licencia mistral-5-ecosystem-open-weight-license puede imponer restricciones para uso comercial; revisar los términos en el LICENSE del modelo base antes de producción.
- Solo se ha registrado 1 ejecución de prueba en 1 dispositivo (Radeon 8060S); la evidencia de rendimiento en otros entornos es limitada.
- El recuento de parámetros no está verificado por la plataforma; no usar como base fiable para planificación de VRAM.
- Los idiomas soportados no están documentados en la información disponible.
- Este repositorio es un parent checkpoint; puede requerir herramientas específicas (exllamav3, `mistral5_fitq2_loader.py`) para cargar los pesos y no es un descarga directa plug-and-play para todos los motores.
- La MTP propia `s125` se menciona como integrada, pero la model card indica que no es un archivo separado en este repositorio; puede confundirse con la promesa de hasta 5 tokens de borrador.
- Riesgo de alucinación típico de modelos de lenguaje; no hay datos de evaluación estándar (MMLU, HumanEval, etc.) en la información disponible.
- Sesgos no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio de engine: https://github.com/abliter8-ai/faf
- Colección FITQ2 · Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Repo de entrenamiento MTP `s125`: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Drafter DFash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Versión EXL3 8bpw del drafter: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Parámetros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Árbol de archivos (revisión): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw/tree/9b2ad1aadaa855d8fe4b3fd5a962570e30430289
- AGENTS.md: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw/blob/main/AGENTS.md
- card.json: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw/blob/main/card.json
