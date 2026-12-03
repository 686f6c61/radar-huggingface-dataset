# karwin7664/VX-P6-Uncensored-NL3-XXS

## Resumen

VX-P6-Uncensored-NL3-XXS es una cuantización de 3 bits no lineal (tipo personalizado `NL3_32`, 2,96 bpw) del modelo Qwen3.8-Flash-Next-Uncensored, publicada por el usuario karwin7664. Está construida específicamente para el motor de inferencia VoltaXceed (versión >= 0.1.1), un runtime propio orientado a GPUs Volta (V100) que implementa tipos de cuantización no soportados por llama.cpp estándar. El modelo base es una variante "abliterated" (sin censura) de Qwen3.8-Flash-Next, y el autor indica que la cuantización se generó desde cero (cero bytes copiados del modelo base original).

El modelo cuenta con 176.943.899.520 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos densos de gran tamaño o MoE de gran escala. La model card menciona explícitamente arquitectura MoE y "mtp" (multi-token prediction), así como decodificación especulativa mediante un drafter externo (`mtp.vxd`). El repositorio ocupa 77,2 GB, aunque el shard de GPU para el tier de 48 GB es de 46,52 GB, complementado con 28,80 GB de pesos PLE residentes en RAM en formato IQ4_NL.

Su relevancia actual radica en que demuestra una vía poco habitual: servir un modelo de ~177B parámetros en 3× V100-16GB (48 GB de VRAM total) mediante cuantización no lineal agresiva, particionado PP-3 y decodificación especulativa, alcanzando 187,24 tok/s de decodificación. Es un artefacto muy especializado, ligado a un motor concreto y a hardware Volta, no un modelo de propósito general desplegable en stacks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags), transformer con decodificación especulativa y MTP; cuantización no lineal NL3_32 |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documentan pruebas de prefill a 4K, 16K y 32K) |
| Tipos de cuantizacion | NL3_32 (tipo 51, 3 bits no lineal empaquetado L4, 2,96 bpw); PLE en IQ4_NL |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards `-00001-of-00002.gguf`), cuantización personalizada no compatible con llama.cpp estándar |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas: se indica MoE, soporte de multi-token prediction (MTP) y decodificación especulativa mediante un drafter externo (`mtp.vxd`, 1,20 GB en la variante coreana `vx-p6-ko-dflash2-gen3`). El modelo deriva de Qwen3.8-Flash-Next, del que no se aportan datos de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) en la información proporcionada.

La innovación técnica destacable es la cuantización: un esquema de 3 bits no lineal (`NL3_32`, tipo 51) con empaquetado L4 en los pesos de expertos, decodificado nativamente por VoltaXceed. El autor afirma que la cuantización se generó al 100% desde el fuente Q8_0 sin reutilizar bytes del base (`copied_from_base_models_bytes = 0`). Los pesos PLE (probablemente embeddings posicionales o de capa) se mantienen en IQ4_NL residentes en RAM (28,80 GB), lo que permite reducir el shard de GPU a 46,52 GB. La decodificación especulativa con `mtp.vxd` es la que habilita las tasas de decodificación reportadas.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: heredadas del modelo base Qwen3.8-Flash-Next, aunque no se documentan evaluaciones específicas.
- Decodificación especulativa con drafter MTP (`mtp.vxd`), que acelera la generación.
- Multilingüe limitado a inglés, coreano y chino.
- Variante "uncensored"/"abliterated": se ha eliminado total o parcialmente el alineamiento de rechazo del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), aunque el formato GGUF personalizado exige VoltaXceed.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Investigación sobre cuantización extrema: sirve como referencia para estudiar el impacto de esquemas de 3 bits no lineales en modelos de ~177B parámetros, comparando calidad frente al fuente Q8_0.
- Despliegue en infraestructura Volta heredada: organizaciones con clústeres de V100-16GB pueden servir un modelo de gran escala en 48 GB de VRAM con 187,24 tok/s, algo inviable con cuantizaciones estándar de 4 bits.
- Evaluación de decodificación especulativa: el drafter `mtp.vxd` y las métricas de prefill (3.528 tok/s a 32K en 3× V100) permiten estudiar el rendimiento de MTP en hardware antiguo.
- Generación de texto creativo sin restricciones de alineamiento: para equipos que necesitan un modelo sin filtros de rechazo en tareas de escritura, siempre con revisión humana y cumplimiento legal.
- Procesamiento de documentos largos en coreano o chino: las pruebas de prefill a 32K indican capacidad de manejar contextos extensos, útil para resumen y extracción sobre corpus en esos idiomas.
- Benchmarking de motores alternativos: comparar VoltaXceed frente a llama.cpp/vLLM en el mismo hardware para medir la ganancia de los tipos NL3 y del particionado PP/TP/EP.
- Servicio de chat interno en entornos controlados: con `vx serve` y API HTTP en el puerto 8080, se puede exponer el modelo a aplicaciones internas de una organización.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento de inferencia (no de calidad), medidos en V100-SXM2-16GB a 1.053 MHz con 12 prompts de 512 tokens, KV en f16, relax 0.30 y 0 mismatches.

| Hardware y modo | Decodificación (+ mtp.vxd) | Prefill 4K / 16K / 32K |
|---|---:|---:|
| 3× V100-16GB NVLink (48 GB, PP-3, 97,9% VRAM) | 187,24 tok/s (32,75 s) | 1.421,7 / 2.965,2 / 3.528,2 tok/s (9,29 s) |
| 4× V100-16GB NVLink (64 GB, TP-4+EP-4) | 272,70 tok/s (chain7c0.5; c3: 257,67) | 4.511,9 / 5.863,5 / 5.841,5 tok/s (5,61 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 46,52 GB para el shard de GPU, más 28,80 GB de pesos PLE en RAM del sistema; el autor reporta un 97,9% de ocupación de VRAM con MTP en el tier de 48 GB.
- Configuración mínima verificada: 3× V100-16GB con NVLink (48 GB), particionado PP-3.
- Configuración recomendada: 4× V100-16GB con NVLink (64 GB), TP-4 + EP-4, todo en VRAM, con 272,70 tok/s de decodificación.
- GPU consumer: no cabe en ninguna GPU consumer actual (ni RTX 4090 de 24 GB ni similares); requiere un mínimo de 48 GB repartidos en varias GPU.
- Motor de despliegue: exclusivamente VoltaXceed >= 0.1.1 (`vx chat`, `vx serve`). llama.cpp estándar no soporta el tipo NL3_32; vLLM, TGI y Ollama no están soportados según la información disponible.
- Latencia y throughput: decodificación de 187,24 a 272,70 tok/s según configuración; prefill de 1.421 a 5.863 tok/s dependiendo de la longitud de contexto y del número de GPU.
- Verificación de integridad: el repositorio incluye `SHA256SUMS.txt` para comprobar los shards antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-XXS | 176,9B | no disponible | NL3_32 2,96 bpw | Apache-2.0 | Solo VoltaXceed, 48-64 GB VRAM Volta |
| VX-P6-Uncensored-NL3-CNY256 (mismo autor) | 176,9B (base) | no disponible | NL3 3,55 bpw, 55,5 GB | Apache-2.0 | VoltaXceed, 64 GB VRAM |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL (mismo autor) | 176,9B (base) | no disponible | IQ4_XS/IQ4_NL, 4,36 bpw, 70,6-71,3 GB | Apache-2.0 | GGUF estándar, 80 GB VRAM |
| Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | Q8_0 y otras | no disponible | Ecosistema estándar |

La comparación con alternativas fuera de la familia del autor no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el tipo de cuantización NL3_32 no funciona en llama.cpp estándar ni, según la información disponible, en vLLM, TGI u Ollama; requiere VoltaXceed >= 0.1.1.
- Hardware muy específico: diseñado para V100-16GB con NVLink; no se documenta funcionamiento en A100, H100 ni GPUs consumer.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización de 3 bits puede degradar la fidelidad respecto al fuente Q8_0, aunque el autor reporta 0 mismatches en las pruebas de rendimiento (no de calidad).
- Modelo "uncensored"/"abliterated": el alineamiento de seguridad está eliminado o reducido, lo que implica riesgo de generar contenido dañino, ilegal o sesgado; requiere moderación externa en producción.
- Idiomas limitados a inglés, coreano y chino; no se garantiza un rendimiento adecuado en castellano.
- Sin datos publicados de benchmarks de calidad, evaluación de sesgos ni pruebas de seguridad.
- Trazabilidad limitada: autor individual, 507 descargas y 0 likes en el momento de la consulta; conviene verificar los SHA256 y auditar el motor VoltaXceed antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero las restricciones del modelo base Qwen3.8-Flash-Next deben verificarse por separado, ya que no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored intermedia: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante base del mismo tier: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Variante flagship 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante Q4-class estándar GGUF: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante NL4: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Variante Q5: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante Q6: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante Q8_0 completa: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
