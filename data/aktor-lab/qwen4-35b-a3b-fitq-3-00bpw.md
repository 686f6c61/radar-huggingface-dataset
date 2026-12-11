# aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-3.00bpw es una cuantización de bajo bit del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el colectivo aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai) bajo licencia Apache-2.0. Se trata de una variante FITQ (trellis, con transformadas Hadamard por bloques) empaquetada en formato `model.fitq` de 35,82 GB y pensada específicamente para servir el modelo en GPUs NVIDIA Blackwell de 16 GB (sm_120, RTX 5060 Ti y RTX 5070 Ti) mediante el motor TensorFold. El objetivo es hacer viable un modelo MoE de 35B parámetros totales en tarjetas de consumo, manteniendo solo 13,15 GiB del tronco de texto en VRAM y delegando la tabla PLE (int8row, 20,8 GB) a memoria del sistema.

El modelo base es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token (sufijo A3B), lo que permite una velocidad de decodificación muy superior a la de un denso de tamaño equivalente. Esta cuantización concreta se sitúa como el "tier presupuesto" de 16 GB, por debajo de las variantes de 3,50 y 4,00 bpw del mismo autor, y prioriza caber en VRAM sobre la fidelidad multilingüe.

La relevancia actual radica en que demuestra un patrón de despliegue de MoE grandes en hardware de consumo con offloading selectivo de expertos (Cold-Expert Offload) y decodificación especulativa DFlash2, con métricas de fidelidad publicadas (KL 0,092133 nats/token frente a BF16, 90,04 % top-1, 99,19 % top-5, PPL 3,801 frente a 3,810) y velocidades verificadas de 92,51 tok/s en contexto corto y 90,56 tok/s en 6,5K sobre una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4, familia qwen4_moe), con hyper-connections; cuantización FITQ trellis con bloques Hadamard ≤ 4.096 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | 8K verificado en 16 GB; techo de 16K con `TF_FLASHNEXT_CHUNK=128`; preset `rtx-16gb` con 128K usando Cold-Expert Offload (requiere ≥32 GB de RAM) |
| Tipos de cuantizacion | FITQ 3,00 bpw (trellis); tabla PLE en `int8row`; encoder de visión en `int8`; escalas FP16 |
| Idiomas soportados | No disponible en la información proporcionada (el autor advierte que el multilingüe es notablemente más débil a 3,00 bpw: KL 0,248597, top-1 78,04 %) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (35.815.336.640 B), librería `tensorfold`; ficheros complementarios `config.json`, `tokenizer.json`, `chat_template.jinja`, `tokenizer_config.json`, `tiktoken.model`, `generation_config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de pesos grande. La model card de esta cuantización menciona tensores de "hyper-connection read-out" (83 tensores con bloques Hadamard recortados de 8.192 a 4.096), lo que sugiere mecanismos de conexión entre capas o estados más allá del transformer estándar, aunque no se detalla la composición exacta de la arquitectura en la información disponible.

El proceso de cuantización FITQ aplica una transformada Hadamard por bloques de entrada (pack `r4096`) y codificación trellis a 3,00 bits por peso, con escalas FP16 verificadas (194.287.600 escalas finitas, 0 errores sobre 33.166 tensores). No se documentan en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO). La innovación técnica destacable de esta release es el soporte de decodificación especulativa DFlash2 con verificación de árbol podada por confianza (`c=1`) y el Cold-Expert Offload por fases (DMA asíncrono en fase 1), que permite mantener expertos fríos en RAM del host y traerlos bajo demanda, con no regresión de KL verificada en 12/12 configuraciones.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo (hasta 128K con el preset `rtx-16gb` y offloading).
- Razonamiento de múltiples pasos y decodificación especulativa DFlash2 (árbol de borradores verificado).
- Capacidades de visión soportadas por el motor TensorFold (`--vision`, imágenes simples y múltiples, paridad de texto `640/640` con KL=0,0), aunque el preset de 16 GB sirve solo texto por defecto para preservar VRAM.
- Soporte multilingüe del modelo base, aunque degradado a 3,00 bpw según el propio autor.
- Compatibilidad con plantilla de chat (`chat_template.jinja`) y tokenizador tiktoken.
- No se documenta en la información disponible soporte explícito de tool calling o function calling; debe verificarse contra la model card del modelo base Qwen4-35B-A3B.

## Casos de uso

- Despliegue local en RTX 5060 Ti o RTX 5070 Ti de 16 GB: el preset `rtx-16gb` permite servir el modelo a 92,51 tok/s en contexto corto y 90,56 tok/s en 6,5K, adecuado para asistentes personales y prototipos en hardware de consumo.
- Asistente conversacional de contexto largo: con el preset de 128K y Cold-Expert Offload (requiere ≥32 GB de RAM) se pueden mantener conversaciones multi-turno con documentos extensos, aunque con latencia mayor (175,61/122,33 tok/s reportados).
- Generación de código y razonamiento en local: el modelo base Qwen4 está orientado a tareas de código y matemáticas; esta cuantización permite ejecutarlo en una sola GPU consumer para autocompletado y revisión en el editor.
- Investigación en cuantización de bajo bit: los receipts publicados (KL, top-1, top-5, PPL) permiten reproducir y comparar el impacto de FITQ 3,00 bpw frente a 3,50 y 4,00 bpw en tareas de lenguaje.
- Servicio de inferencia por HTTP en entornos con RAM limitada: el preset `rtx-16gb-no-offload` con `--no-drafts` y contexto 16K sirve para hosts de 16 GB de RAM en pruebas de integración.
- Procesamiento de imágenes en pipelines internos: con la build `c2211054` y `--vision` se pueden enviar imágenes simples y múltiples por HTTP, útil para clasificación y descripción en entornos con presupuesto de VRAM ajustado.
- Evaluación comparativa de motores de inferencia: TensorFold frente a otras alternativas en sm_120, con métricas de prefill (+0,92 % a 4K, +0,72 % a 16K) y decodificación neutra.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Forward KL vs BF16 | 0,092133 nats/token |
| Top-1 agreement | 90,04 % |
| Top-5 agreement | 99,19 % |
| Perplejidad (FITQ) | 3,801 |
| Perplejidad (BF16) | 3,810 |
| Velocidad decodificación (corto, greedy) | 92,51 tok/s (RTX 5060 Ti 16 GB) |
| Velocidad decodificación (6,5K, greedy) | 90,56 tok/s |
| Velocidad con preset rtx-16gb (128K + DFlash2) | 175,61 / 122,33 tok/s |
| Velocidad preset rtx-16gb-quality (4,00 bpw) | 126,67 / 98,96 tok/s (L=128); 154,32 / 122,53 tok/s (L=136) |
| Multilingüe a 3,00 bpw | KL 0,248597, top-1 78,04 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad de cuantización y rendimiento de serving.

## Requisitos de hardware

- VRAM: 13,15 GiB de pesos de texto residentes en GPU más 20,8 GB de PLE en RAM del host; consumo medido de 14.578/16.311 MiB a 8K y 14.484/16.311 MiB a 16K en RTX 5060 Ti de 16 GB.
- RAM del sistema: ≥32 GB para el preset `rtx-16gb` con 128K y Cold-Expert Offload; 16 GB para el preset `rtx-16gb-no-offload` limitado a 16K.
- GPUs recomendadas: RTX 5060 Ti 16 GB y RTX 5070 Ti 16 GB (sm_120); también verificadas RTX PRO 4500 32 GB (sm_120) y DGX Spark GB10 (sm_121, con limitaciones: Cold-Expert Offload rechazado por gate sm_120-only).
- Cabe en GPU consumer: sí, en Blackwell de 16 GB; no se documenta soporte para generaciones anteriores (Ampere, Ada) en la información disponible.
- Despliegue: motor TensorFold (commit pinneado `ce031fa2`, verificado en `376c1fd8d`), servido por HTTP; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 92,51 tok/s (corto) y 90,56 tok/s (6,5K) en RTX 5060 Ti; 175,61/122,33 tok/s con DFlash2 y offloading; `parallel=4/8` y 32K no caben bajo la reserva por defecto de 1,0 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.00bpw | 35B (3B activos) | 8K–16K verificado; 128K con offload | `model.fitq` (TensorFold) | Apache-2.0 | Blackwell 16 GB |
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B (3B activos) | 128K con preset quality | `model.fitq` (TensorFold) | Apache-2.0 | Blackwell 16 GB con ≥32 GB RAM |
| Qwen4-35B-A3B (BF16) | 35B (3B activos) | No disponible | safetensors | Apache-2.0 | GPUs de datacenter (A100/H100) |

La comparativa con alternativas de otros fabricantes (por ejemplo, MoE de tamaño similar) no está disponible en la información proporcionada. El propio autor sitúa la variante de 3,00 bpw por debajo de 3,50 y 4,00 bpw en calidad, especialmente en multilingüe.

## Limitaciones y advertencias

- Cuantización de bajo bit: es el tier de presupuesto de 16 GB; el multilingüe es notablemente más débil (KL 0,248597, top-1 78,04 %) y se recomienda 4,00 bpw si hay RAM suficiente.
- La evaluación `fitq eval` excluye el error de cuantización de la tabla PLE (`int8row`) y del encoder de visión (`int8`), por lo que las métricas de fidelidad no cubren esas partes.
- El offloading de expertos (Cold-Expert Offload) solo está habilitado en sm_120; en DGX Spark GB10 (sm_121) se rechaza con `rc=1`.
- `parallel=4/8` y contexto de 32K no caben bajo la reserva por defecto de 1,0 GiB en 16 GB.
- La visión requiere la build `c2211054`; en el preset de 16 GB está desactivada por defecto para preservar VRAM.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y el cumplimiento de las condiciones de TensorFold para despliegue en producción.
- Dependencia de un motor no estándar (TensorFold, pinneado a commits concretos); la reproducibilidad exige fijar la versión del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4,00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit pinneado de TensorFold: https://github.com/aktor-lab/TensorFold/commit/ce031fa2f7de1328e130b5156f2ced8bc6040b49
- Receipt de serving en 16 GB: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-3p00-df298e22-16gb-serve-20261208/README.md
- Receipt de visión en Blackwell: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-vision-ce031fa2f-dualarch-20261209/README.md
- Receipt de release gate: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-rc-c2211054-qmmf-offload-p2-20261210/README.md
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
