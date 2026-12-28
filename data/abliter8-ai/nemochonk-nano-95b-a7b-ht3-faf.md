# abliter8-ai/NemoChonk-Nano-95B-A7B-HT3-FAF

## Resumen

NemoChonk Nano 95B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral, publicado en su version base como `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Cuenta con 95.200 millones de parametros totales, de los cuales aproximadamente 6.700 millones se activan por token, y acepta tanto texto como imagenes como entrada. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo situa en la categoria de modelos de contexto muy largo.

Este repositorio concreto, mantenido por `abliter8-ai`, no contiene el modelo original en precision completa, sino una cuantizacion HT3/HT4 hibrida a 3,00 bits por peso (bpw) empaquetada en el formato `.faf` v7 del motor `faf`, orientado especificamente a hardware AMD Strix Halo (gfx1151) con ROCm. El paquete reduce el modelo a 37,74 GiB por archivo, lo que permite ejecutar un modelo de 95B en una maquina con 128 GB de memoria unificada como la Radeon 8060S.

Su relevancia actual reside en que demuestra la viabilidad de servir modelos MoE de gran escala en hardware de consumo o semi-profesional mediante cuantizacion agresiva, decodificacion especulativa con cabezas MTP (multi-token prediction) y un motor especializado. Es un artefacto experimental y de nicho, con muy pocas ejecuciones registradas, pero tecnicamente interesante para quienes investigan despliegue local de modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con 512 expertos enrutados por capa y 10 seleccionados por token mas 1 experto compartido; capas densas y de "thinking"; cabeza MTP propia |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | Aproximadamente 6.700 millones (6,7B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HT3/HT4 hibrida a 3,00 bpw (expertos enrutados en HT3, capas densas y de thinking en HT4); formato `.faf` v7 |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia de pesos abiertos del ecosistema Mistral 5) |
| Formato de pesos | `.faf` v7 (dos paquetes alternativos de 37,74 GiB cada uno mas `vision.faf` de 3,11 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 512 expertos enrutados por capa, de los que se activan 10 por token, mas un experto compartido. Incluye capas densas y capas de razonamiento ("thinking"). El checkpoint original de Mistral incorpora su propia cabeza de multi-token prediction (MTP) que predice 3 tokens por adelantado, lo que permite decodificacion especulativa sin un modelo borrador externo. Este repositorio conserva una cabeza MTP de profundidad 3 (`mtp.0`).

Sobre el entrenamiento original no se dispone de datos en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). Lo que si documenta el autor del repositorio es que entreno su propia cabeza MTP, denominada `s125`, capaz de predecir hasta 5 tokens, con un script de entrenamiento publico. Ademas, una de las dos variantes del paquete sustituye las capas densas y de thinking por "BreadChonk v4.0", una modificacion orientada a reducir los bucles de razonamiento en tareas agenticas largas. Existe tambien un borrador externo opcional, DFlash2, y una copia EXL3 de 8 bits del mismo.

## Capacidades

- Generacion de texto y razonamiento en contexto muy largo (hasta 1.048.576 tokens).
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`), mediante el componente `vision.faf`.
- Razonamiento multi-paso con capas de "thinking" y modo de razonamiento extendido.
- Decodificacion especulativa nativa mediante cabeza MTP (profundidad 3 en este paquete; hasta 5 en la cabeza `s125` entrenada por el autor).
- Soporte de tareas agenticas y de codigo, evidenciado por la evaluacion en `SWE-bench Pro V2 HARD-51`.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- **Agentes de codigo sobre repositorios grandes**: con 1M de tokens de contexto y evaluacion en SWE-bench Pro, el modelo puede cargar ficheros y trazas de un repositorio completo para resolver issues o generar parches en pipelines de integracion.
- **Analisis de documentos extensos con imagenes**: la combinacion de contexto de 1M tokens y entrada de imagen permite procesar informes, facturas o articulos cientificos con figuras en una sola pasada, sin trocear el contenido.
- **Despliegue local en estaciones Strix Halo**: en una maquina con 128 GB de memoria unificada y ROCm, el paquete de 37,74 GiB permite servir un modelo de 95B sin GPU dedicada de datacenter, util para prototipado y entornos de desarrollo aislados.
- **Investigacion en cuantizacion extrema**: el repositorio sirve como referencia reproducible de cuantizacion HT3/HT4 a 3,00 bpw sobre un MoE de 95B, con dos variantes comparables (Plain HT3 y BreadChonk v4) para estudiar el impacto en calidad.
- **Razonamiento agentico con control de bucles**: la variante BreadChonk v4 esta pensada para tareas largas donde el modelo entra en bucles de pensamiento; segun el autor, recupera 3 de 8 fallos base con 0 timeouts en una prueba dirigida.
- **Atencion al cliente o asistentes con historial muy largo**: el contexto de 1M tokens permite mantener conversaciones multi-turno con memoria practicamente ilimitada de interacciones previas y documentacion de soporte adjunta.
- **Generacion de codigo asistida con decodificacion especulativa**: la cabeza MTP integrada acelera la generacion token a token en el motor `faf`, reduciendo la latencia en tareas de autocompletado y generacion de codigo.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son del autor del repositorio, sobre `SWE-bench Pro V2 HARD-51`:

| Variante | Resultado SWE-bench Pro V2 HARD-51 | Notas |
|---|---|---|
| Plain HT3 (`weights_64gb_ht3.faf`) | 43/51 = 84,3% | 1 ejecucion registrada en Radeon 8060S |
| BreadChonk v4 HT3/HT4 | 3/8 fallos base recuperados, 0/8 timeouts (prueba dirigida) | Suite completa de 51 tareas no re-ejecutada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria**: cada paquete `.faf` ocupa 37,74 GiB; con `vision.faf` (3,11 GiB) el total ronda 41 GiB. El repo completo son 78,62 GiB, pero solo se necesita un paquete.
- **GPU recomendadas**: AMD Radeon 8060S (Strix Halo, gfx1151) con 128 GB de memoria unificada es el unico dispositivo con ejecuciones registradas. Otras GPU no estan probadas, no necesariamente no soportadas.
- **GPU de consumo**: si, cabe en hardware Strix Halo con memoria unificada; en GPU dedicadas de consumo (RTX 4090, 24 GB) no cabe el paquete completo.
- **Opciones de despliegue**: motor `faf` (build `faf-ht3-ababdc9`) sobre Linux x86_64 con ROCm. vLLM, llama.cpp, Ollama o TGI no estan soportados para el formato `.faf` segun la informacion disponible.
- **Latencia y throughput**: no disponible (no se publican cifras de tokens por segundo).
- **Contexto en ejecucion**: las ejecuciones registradas usaron 262.144 tokens de contexto, no el maximo de 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B (este, HT3/HT4 3,00 bpw) | 95,2B | ~6,7B | 1.048.576 | Mistral 5 ecosystem open weight | Paquete `.faf` para Strix Halo |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B | ~6,7B | 1.048.576 | Mistral 5 ecosystem open weight | Pesos originales en Hugging Face |
| `abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw` | 95,2B | ~6,7B | 1.048.576 | Mistral 5 ecosystem open weight | Copia EXL3 de 8 bits con borrador DFlash2 |
| `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` | no disponible | no disponible | no disponible | no disponible | Borrador externo opcional |

Las alternativas directas son las otras variantes del mismo modelo base (preview original, EXL3 de 8 bits y borradores DFlash2), no modelos de otros fabricantes; no se proporcionan comparativas con modelos de terceros.

## Limitaciones y advertencias

- **Licencia**: la `mistral-5-ecosystem-open-weight-license` es una licencia "other" con condiciones propias; hay que revisar el texto antes de uso comercial.
- **Nicho de hardware**: el formato `.faf` v7 solo funciona con el motor `faf` en AMD Strix Halo con ROCm; no es portable a vLLM, llama.cpp ni GPU NVIDIA sin reconversion.
- **Madurez**: 0 descargas y 1 like en el momento de la consulta, con solo 2 ejecuciones registradas; es un artefacto experimental, no un modelo listo para produccion.
- **Cuantizacion agresiva**: 3,00 bpw introduce perdida de calidad frente al modelo base; el unico benchmark publicado es SWE-bench Pro, sin evaluaciones de conocimiento general ni multilingues.
- **Riesgo de alucinacion**: no disponible (no se publican evaluaciones de factualidad o sesgo).
- **Idiomas**: no se especifican los idiomas soportados; no asumir cobertura multilingue sin verificar.
- **Contexto real**: las pruebas se hicieron con 262.144 tokens, no con el maximo de 1.048.576; el comportamiento a 1M no esta verificado en este paquete.
- **Bucles de razonamiento**: el autor reconoce que el modelo base entra en bucles de pensamiento en tareas dificiles, motivo de la variante BreadChonk v4; la suite completa de 51 tareas no se re-ejecuto para esa variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-HT3-FAF
- Revision concreta: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-HT3-FAF/tree/264e98eb0a1fee05dc270f32802f877826d6ee19
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor faf: https://github.com/Cheblan/faf
- Pull request del motor faf: https://github.com/Cheblan/faf/pull/57
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Borrador DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Fichero de parametros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
