# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw es una cuantización extrema de 1,9 bits por peso (bpw) del modeloMixtral NemoChonk Nano 95B-A7B-Preview, desarrollado por abliter8-ai. El modelo base es una mezcla de expertos (MoE) híbrida Mamba-2 + DSA + Latent MoE de 95.200 millones de parámetros, de los cuales aproximadamente 6.700 millones se activan por token, con una ventana de contexto de 1.048.576 tokens y capacidad multimodal texto-imagen.

La cuantización utiliza FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con una tasa mixta de 1,8907 bpw, logrando un peso total de 26,95 GB que reduce la perplejidad de 1,8399 a 1,7674 y el KLD mediano un 31,9% respecto al control EXL3 de 1,94 bpw. Está pensada para ejecutar un MoE de 95B en hardware de consumo y sistemas de memoria unificada, e incluye un cabezal MTP (multi-token prediction) calibrado `s125` que permite decodificación especulativa sin un segundo modelo.

El modelo se distribuye en formato safetensors compatible con ExLlamaV3 y está diseñado como checkpoint padre del que se construyen paquetes específicos por motor (CUDA, Metal, NAX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba-2 + DSA + Latent MoE, 40 bloques, 512 expertos enrutados por capa (10 seleccionados por token + 1 compartido) |
| Parametros totales | 95.200 millones |
| Parametros activos | Aproximadamente 6.700 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 (Fewest-Instruction Trellis Quantisation), 1,8907 bpw tasa mixta; formato EXL3 como alternativa |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (biblioteca exllamav3), compatible con ExLlamaV3 CUDA, constructores nativos y runtimes Apple Metal / NAX |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de 40 bloques que combina capas Mamba-2 (SSM), DSA (atención dispersa) y Latent MoE con 512 expertos enrutados por capa, de los que se seleccionan 10 por token más un experto compartido. Tiene 95.200 millones de parámetros totales y activa aproximadamente 6.700 millones por token. Acepta texto e imagen como entrada y dispone de una ventana de contexto de 1.048.576 tokens. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni técnicas de alineación (RLHF/DPO) en la información proporcionada.

La cuantización FITQ 2.0 emplea una asignación de tasas mixta con trellis de instrucción mínima que reduce la precisión a 1,8907 bpw manteniendo el payload de pesos en 26,95 GB. Incluye un cabezal MTP propio (`s125`) entrenado por abliter8-ai que redacta hasta 5 tokens por ronda, con una tasa de aceptación del 54,40% y 2,09 tokens por ronda. También se ofrece compatibilidad con el cabezal MTP de Mistral que redacta 3 tokens. Según la model card, la cuantización logra PPL 1,7674 frente a 1,8399 del control EXL3 de 1,94 bpw, KLD mediano de 0,02572 (un 31,9% inferior) y KLD medio de 0,13307 (un 19,6% inferior).

## Capacidades

- Generación de texto conversacional multirronda con contexto de 1.048.576 tokens.
- Comprensión multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento matemático y lógico (según datos de STRATA-HIP: MATH 9/10, MMLU 10/10).
- Generación de código (LCB 5/10 según STRATA-HIP).
- Seguimiento de instrucciones (IFEval 10/10 según STRATA-HIP).
- Decodificación especulativa mediante cabezal MTP integrado (`s125`, hasta 5 tokens de borrador).
- Capacidades de agente y razonamiento multi-paso, según las etiquetas del modelo y la documentación de agentes.
- Idiomas soportados no disponibles; no se confirma cobertura multilingüe.

## Casos de uso

- Ejecución local de un MoE de 95B en GPU de consumo: la cuantización de 1,9 bpw reduce el peso a 26,95 GB, lo que permite desplegar el modelo en tarjetas de 32-48 GB (por ejemplo, Radeon 8060S en Strix Halo o GPU con 32 GB) con velocidades medidas de 37,6-38,6 tok/s en STRATA-HIP y 1.543 pp/s en Strix Halo.
- Atención al cliente multirronda: los 1.048.576 tokens de contexto permiten mantener historiales muy largos de clientes y documentación de referencia en una sola sesión sin truncado.
- Análisis de documentos y capturas: el pipeline de imagen-texto permite procesar entradas visuales (capturas, diagramas, tablas) conjuntamente con texto para extracción o resumen.
- Generación de código asistida en entornos con presupuesto de VRAM reducido: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE locales donde una GPU de consumo es la única opción.
- Investigación sobre cuantización sub-2-bit: el checkpoint sirve como referencia canónica para evaluar el impacto de FITQ 2.0 frente a EXL3 en métricas de KLD y perplejidad.
- Inferencia en Apple Silicon y sistemas de memoria unificada: los paquetes para Metal y NAX permiten ejecutar el modelo en Mac y en plataformas UMA como Strix Halo, con orquestación mediante ExLlamaV3.
- Razonamiento y resolución matemática en entornos aislados: los resultados STRATA-HIP (MATH 9/10) lo hacen adecuado para tareas de cálculo simbólico y verificación en local sin acceso a la nube.

## Benchmarks y rendimiento

| Metrica | Valor FITQ 2.0 1,9 bpw | Control EXL3 1,94 bpw |
|---|---|---|
| Perplejidad (PPL) | 1,7674 | 1,8399 |
| KLD mediano | 0,02572 | no disponible (-31,9% respecto al control) |
| KLD medio | 0,13307 | 0,16549 (-19,6%) |
| MTP-2 tasa de aceptación | 54,40% (2,09 tok/ronda) | no disponible |
| STRATA-HIP (post-fix, 4x10) | 85,0% (34/40), 0,0% rechazo | no disponible |
| MATH | 9/10 | no disponible |
| MMLU | 10/10 | no disponible |
| IFEval | 10/10 | no disponible |
| LCB | 5/10 | no disponible |
| STRATA (consumo) | 37,6 / 38,6 | no disponible |
| STRATA-HIP Radeon 8060S | 37,6/38,6 tok/s reales | no disponible |
| Rendimiento Strix Halo (Uniform 4K) | 1.543 pp/s (B=16 176,3) | no disponible |

Según la model card, no hay ejecuciones registradas en el registro del autor para este repositorio concreto; las cifras proceden de la revisión anterior de la tarjeta.

## Requisitos de hardware

- Peso total del payload: 26,95 GB (25,10 GiB) en safetensors, distribuido en 15 archivos grandes (25,17 GiB en total, 32 archivos).
- El tamaño del repositorio completo es de 270,9 GB, por lo que se recomienda descargar solo los archivos de la revisión indicada.
- VRAM estimada para inferencia: aproximadamente 27-30 GB considerando pesos y sobrecarga; no se proporciona una cifra oficial y el recuento de parámetros no está verificado.
- Cabe en GPU de consumo de 32 GB o superior (por ejemplo, NVIDIA RTX 5090/4090 de 32/24 GB con descarga parcial; en sistemas UMA como Strix Halo o NVIDIA Spark GB10 el ancho de banda medido es de 1.283,0 GB/s en 5070 Ti y 495,9 GB/s en Spark GB10 con `opt2`, 0 spills).
- GPU recomendadas: NVIDIA RTX 5070 Ti, sistemas Apple Silicon con Metal/NAX, Radeon 8060S (Strix Halo). Para hardware de gama alta con más VRAM (A100 80GB, H100 80GB) no se dan cifras específicas, aunque el modelo cabe con holgura.
- Opciones de despliegue: ExLlamaV3 (CUDA), constructores nativos, Apple Metal / NAX; los paquetes por motor están pensados para simplificar la ejecución en un único motor.
- Velocidad estimada: 37,6/38,6 tok/s en Radeon 8060S STRATA-HIP; 1.543 pp/s en Strix Halo (Uniform 4K, B=16: 176,3); 52,6/81,0/133,5 B=1.
- No hay dispositivo y motor registrados oficialmente para este repositorio en el registro del autor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion / payload | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw (este) | 95,2B / 6,7B | 1.048.576 | FITQ 2.0 1,89 bpw, 26,95 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, exllamav3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1.048.576 | BF16 original, no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| EXL3 1,94 bpw (control) | 95,2B / 6,7B | 1.048.576 | EXL3 1,94 bpw, PPL 1,8399 | no disponible | no disponible |
| NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2B / 6,7B | 1.048.576 | EXL3 8 bpw (8-bit, más grande) | no disponible | Hugging Face (TensorFold o abliter8-ai) |

No se dispone de datos de modelos Comparables de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización sub-2-bit (1,89 bpw) introduce degradación de precisión: PPL 1,7674 frente al modelo BF16 original (no disponible como referencia directa), con KLD medio de 0,13307. No es equivalente al modelo sin cuantizar.
- Existe riesgo de alucinación y errores en tareas de razonamiento o código, especialmente por la agresividad de la cuantización (LCB 5/10 en STRATA-HIP).
- El cabezal MTP `s125` no es un archivo separado en este repositorio, aunque la tarjeta anterior indica que los archivos lo incluyen.
- No hay ejecuciones registradas en el registro del autor para este repositorio; todas las cifras de rendimiento proceden de revisions anteriores y deben considerarse no verificadas.
- Los idiomas soportados no están documentados; no se garantiza cobertura multilingüe.
- La licencia es "mistral-5-ecosystem-open-weight-license" (licencia "other"); es necesario revisar sus términos para uso comercial y redistribución en https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md.
- El tamaño del repositorio (270,9 GB) incluye archivos que no forman parte del payload de inferencia; descargar el repositorio completo sin filtrar puede consumir más espacio del necesario.
- El recuento de parámetros no está verificado según la información de Hugging Face; no se deben inferir tamaños de VRAM a partir de ese dato.
- La compatibilidad depende del motor: ExLlamaV3 CUDA, Metal/NAX o constructores nativos; otros motores (llama.cpp, Ollama, vLLM, TGI) no aparecen mencionados en la documentación disponible.
- Requiere un runtime con soporte de MoE híbrido Mamba + DSA, que no está disponible en la mayoría de herramientas de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Parametros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Coleccion FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Archivos de la revision: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw/tree/3e4d7e380d9d66f1bafcec0a342125ed9720c3ab
- Borrador alternativo DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Version EXL3 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Repositorio base de cuantizacion: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Instrucciones de agentes: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw/blob/main/AGENTS.md
