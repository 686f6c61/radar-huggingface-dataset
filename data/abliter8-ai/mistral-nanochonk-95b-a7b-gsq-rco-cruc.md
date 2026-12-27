# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc es un paquete de superposiciones de cuantizacion GSQ-RCO y cabezas de borrador MTP para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, un modelo de mezcla de expertos (MoE) de 95.200 millones de parametros de los cuales se activan aproximadamente 6.700 millones por token. Lo publica el usuario abliter8-ai y esta disenado especificamente para el motor Crucible sobre hardware AMD Strix Halo (arquitectura gfx1151, ROCm).

El repositorio no contiene un modelo completo: son 2.816 archivos grandes (8,26 GiB) que se aplican en tiempo de carga sobre los pesos originales de Mistral. Incluye dos familias de superposiciones (C4, recomendada para servir, y Wave 4, experimental de 3/2 bits hibridos) y cuatro cabezas MTP de profundidad 5 para decodificacion especulativa.

Su relevancia radica en que permite ejecutar un MoE de 95B con ventana de contexto de 1.048.576 tokens y vision multimodal (codificador Pixtral BF16 de 3,11 GiB) en una APU AMD Strix Halo sin redistribuir el checkpoint completo, manteniendo los expertos enrutados en MXFP4 nativo y con decodificacion especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto e imagen), con 512 expertos enrutados por capa, 10 seleccionados por token mas 1 experto compartido |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | Aproximadamente 6.700 millones por token (6,7B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GSQ-RCO (C4 recomendada; Wave 4 experimental 3-bit/2-bit hibrida); expertos enrutados en MXFP4 nativo; cabezas MTP en safetensors |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" de Mistral) |
| Formato de pesos | Safetensors / overlays propietarios de Crucible; superposicion sobre checkpoint base de Mistral |

## Arquitectura y entrenamiento

El modelo base NemoChonk Nano 95B emplea una arquitectura MoE con 512 expertos enrutados en cada capa de expertos, de los que se seleccionan 10 por token, sumados a 1 experto compartido. Acepta entradas de texto e imagen y soporta una ventana de contexto de 1.048.576 tokens. El checkpoint de Mistral incluye su propia cabeza de prediccion multi-token (MTP) capaz de borrar 3 tokens por adelantado sin necesidad de un segundo modelo.

Sobre esa base, este repositorio aporta superposiciones GSQ-RCO y cabezas MTP propias (s125, con hasta 5 tokens de borrado, y s135) entrenadas mediante el script `mtp_train_v2.py`. Las superposiciones solo parchean tensores del tronco de texto y de MTP, de modo que el codificador de vision Pixtral BF16 (30 capas, tamano maximo de imagen 1540, 3,11 GiB) del checkpoint base permanece intacto y se carga con `--vision`. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto con ventana de contexto de hasta 1.048.576 tokens.
- Vision multimodal: entrada de imagen y texto (pipeline `image-text-to-text`) mediante el codificador Pixtral BF16 del modelo base.
- Razonamiento y generacion de codigo (no se aportan benchmarks especificos).
- Decodificacion especulativa integrada con cabezas MTP de profundidad 5 (hasta 5 tokens de borrado) que aceleran la inferencia sin un modelo borrador externo.
- Compatibilidad con el motor Crucible sobre AMD Strix Halo (gfx1151) mediante ROCm.
- Capacidades de agentes y tool calling: no confirmadas explicitamente en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de chat multilingue con contexto muy largo en Strix Halo: la ventana de 1.048.576 tokens permite mantener historicos extensos o documentos completos sin truncado, y las cabezas MTP reducen la latencia de generacion al servir con la superposicion C4.
- Asistentes con vision en local: la carga del codificador Pixtral BF16 con `--vision` permite preguntas y respuestas sobre imagenes (capturas, diagramas, documentos escaneados) sin depender de APIs externas.
- Procesamiento de codigo en pipelines de desarrollo: el modelo base del que hereda capacidades de programacion puede integrarse en flujos de revision o generacion de codigo, aunque la calidad concreta en tareas de codigo no esta documentada.
- Investigacion en kernels MoE sub-4-bit: la superposicion Wave 4 (3/2 bits hibrida) se ofrece como artefacto de investigacion para desarrolladores que trabajen en kernels de cuantizacion de baja precision.
- Despliegue en entornos con privacidad estricta: al ejecutarse en APU local sin enviar datos a la nube, resulta adecuado para analisis de documentos sensibles (legal, medico o financiero) siempre que se respete la licencia.
- Experimentacion con decodificacion especulativa: las cuatro cabezas MTP permiten medir distinto numero de tokens borrados (s125 vs s135) y optimizar el rendimiento de servido.
- Resumen de imagenes y extraccion de informacion visual: aplicable a catalogos, tickets o formularios escaneados combinando el tronco de texto y el codificador Pixtral.

## Benchmarks y rendimiento

Datos medidos por el autor sobre AMD Strix Halo:

| Prueba | C4 | Comparativa (base sin superposicion) |
|---|---|---|
| Panel de 59 prompts | 100,07 tok/s | 97,52 tok/s |
| `orig_prose` | 108,74 tok/s | 79,75 tok/s |
| Todos decodificacion C=8 | 162,02 tok/s | 156,92 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 8,26 GiB en disco (2.816 archivos) y requiere el checkpoint base completo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95,2B en MXFP4) mas las superposiciones en memoria.
- Hardware probado: AMD Strix Halo (gfx1151, ROCm) con 2 ejecuciones registradas (Crucible 0.46.8/0.49.0 y 0.50.0).
- GPU recomendadas: exclusivamente AMD Strix Halo segun la documentacion del autor; no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor Crucible (`abliter8-ai/crucible-strix-halo`, rama `abliter8/gsq-rco-v049`); no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 162,02 tok/s en decodificacion C=8 (C4) y 100,07 tok/s en el panel de 59 prompts; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc (este) | 95,2B totales / ~6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Solo en Hugging Face (0 descargas) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / ~6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral) |
| NemoChonk-Nano-95B-A7B-DFlash2 | No disponible | No disponible | No disponible | Hugging Face (TensorFold) |
| NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | No disponible (copia 8-bit EXL3) | No disponible | No disponible | Hugging Face (abliter8-ai) |

El resto de alternativas cuantizadas de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere `mistralai/NemoChonk-Nano-95B-A7B-Preview` como base; sin el checkpoint completo no funciona.
- Exclusivo para AMD Strix Halo (gfx1151, ROCm) y el motor Crucible; no hay constancia de compatibilidad con CUDA, vLLM u otros motores.
- La superposicion Wave 4 es experimental (3/2 bits) y se recomienda solo para investigacion, no para produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; conviene verificar cobertura multilingue en pruebas propias.
- Licencia `mistral-5-ecosystem-open-weight-license` ("other"): las restricciones de uso comercial dependen de los terminos de Mistral en `LICENSE.md`, que deben revisarse antes de implementar en produccion.
- Repositorio con 0 descargas y 0 likes al redactar la ficha; ecosistema muy temprano y soporte limitado por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc
- Revision de archivos: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc/tree/a2839ba418d062caf93526a34df64126a573b534
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint base (revision): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Crucible: https://github.com/abliter8-ai/crucible-strix-halo/tree/abliter8/gsq-rco-v049
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Drafter alternativo DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8-bit: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Papers referenciados: arxiv:2604.18556 y arxiv:2605.00649 (enlaces directos no proporcionados)
