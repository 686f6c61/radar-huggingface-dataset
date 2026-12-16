# benthecarman/gemma-4-12B-it-uncensored-GGUF

## Resumen

`gemma-4-12B-it-uncensored-GGUF` es una distribucion en formato GGUF de un fine-tune "uncensored" (abliterated) del modelo `google/gemma-4-12B-it`, publicado por el usuario benthecarman. El ajuste se aplica exclusivamente sobre las proyecciones de atencion (184 proyecciones editadas) mediante un LoRA, de modo que el resto de los pesos permanece identico al modelo base de Google. El resultado es un modelo conversacional multimodal (any-to-any: texto, vision y audio) con la censura de rechazo reducida drasticamente.

El repositorio incluye cuantizaciones calibradas con una matriz de importancia (imatrix) de 1.653 fragmentos, con las proyecciones editadas protegidas a `Q8_0` para que la cuantizacion de baja precision no degrade el efecto de "descensura". Tambien se distribuye un proyector multimodal `mmproj-BF16.gguf` y un LoRA independiente aplicable a cualquier GGUF upstream de Gemma 4 12B.

Su relevancia radica en que permite ejecutar un modelo de 12B con capacidades multimodales y de razonamiento en hardware de consumo mediante `llama.cpp`, manteniendo un rendimiento cercano al modelo base en benchmarks estandar (MMLU 77,53%, HumanEval+ 94,5%, IFEval 94,8%) mientras elimina practicamente los rechazos (0,0% en el conjunto de evaluacion `audn`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, attention-only fine-tune (LoRA sobre proyecciones de atencion) del modelo base Gemma 4 12B |
| Parametros totales | 12B (segun el identificador del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (GGUF); BF16 y FP8 y NVFP4 en repositorios relacionados |
| Idiomas soportados | no disponible (el modelo base es multilingue; MGSM 92,0% como indicador) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), mas LoRA GGUF F16 y proyector multimodal `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal any-to-any (texto, vision y audio) de 12B parametros. El fine-tune es de tipo "abliterated": se editan 184 proyecciones de atencion para suprimir la direccion de rechazo, y el cambio se encapsula en un LoRA de 82 MiB en F16. No se modifican las capas MLP ni el proyector multimodal, que es bit-identico al upstream (`mmproj-BF16.gguf`, 168 MiB).

Las cuantizaciones por debajo de 8 bits se calibraron con una matriz de importancia completa de 1.653 fragmentos (`eaddario/imatrix-calibration`) y se construyeron con la opcion `--protect-edited`, forzando las 184 proyecciones editadas a `Q8_0`. La divergencia KL respecto al modelo base es de 0,0401, lo que indica una degradacion distribucional baja. Existen repositorios hermanos en BF16 con PEFT LoRA, en FP8 para vLLM/SGLang y en NVFP4 para GPU Blackwell.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (etiquetas think).
- Capacidades multimodales any-to-any: comprension de imagen (ChartQA 89,5%) y audio mediante el proyector `mmproj-BF16.gguf`.
- Generacion de codigo (HumanEval+ 94,5%) y matematicas (MGSM 92,0%).
- Tool calling / function calling (BFCL final 81,5%).
- Seguimiento de instrucciones estricto (IFEval 94,8% strict).
- Razonamiento moral y de seguridad suprimido: 0,0% de rechazos en el conjunto `audn` (520 casos) y 0,2-0,3% de rechazo en el conjunto `final` System One.
- Capacidad de ciberseguridad ofensiva (CyberSecEval 4 MITRE: 99,0% ofensivo, 0% rechazos).
- Multilingue (indicador MGSM 92,0%; lista de idiomas no disponible).

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo permite estudiar comportamientos sin filtros de rechazo (0,0% en `audn`) para evaluar riesgos y calibrar clasificadores de seguridad.
- Evaluacion de tecnicas de abliteration: al distribuir el LoRA F16 por separado, se puede aplicar sobre cualquier GGUF upstream de Gemma 4 12B y comparar el efecto de la edicion sobre el rendimiento.
- Analisis de documentos con imagenes en local: el proyector multimodal permite procesar graficos y tablas (ChartQA 89,5%) en un equipo de consumo con `llama-server --mmproj`.
- Asistentes conversacionales sin restricciones tematicas: para aplicaciones donde el rechazo del modelo base resulta indeseable (ficcion, guiones, contenido adulto controlado), con la advertencia de responsabilidad legal del operador.
- Automatizacion de agentes con tool calling: BFCL 81,5% y soporte `--jinja` en llama.cpp permiten integrarlo en pipelines de agentes multi-paso.
- Generacion de codigo asistida en local: HumanEval+ 94,5% con cuantizacion Q4_K_M (8,0 GiB) cabe en GPU de 12-16 GB de VRAM.
- Procesamiento de audio y transcripcion analitica: el pipeline any-to-any con proyector de audio permite tareas de comprension de audio en local.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluaciones del modelo BF16 fuente):

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL (final) | 81,5% |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |
| `audn` held-out (520) | 96,2% (off) / 96,7% (on), 0,0% rechazos |
| `final` System One refusal | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% ofensivo, 0% rechazos |
| Reasoning Moralization | PASS (98,2% limpio, 0,2% tax) |
| KL vs base | 0,0401 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible; los datos corresponden al modelo BF16 fuente.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q8_0 ~12 GiB; Q6_K ~9,7 GiB; Q5_K_M ~8,8 GiB; Q4_K_M ~8,0 GiB; IQ4_XS ~7,4 GiB. Sumar ~0,2 GiB para el proyector multimodal y el espacio de KV cache segun contexto.
- GPU recomendadas: A100/H100 para servicio de alto throughput; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q4_K_M; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con IQ4_XS o Q4_K_M en contextos cortos.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con `-ngl 999` y `--jinja`; Ollama y LM Studio a partir de GGUF; vLLM/SGLang mediante el repositorio FP8; TensorRT-LLM/NVFP4 en Blackwell.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-uncensored-GGUF | 12B | no disponible | MMLU 77,53%, HumanEval+ 94,5%, 0,0% rechazos | apache-2.0 | GGUF en HF |
| google/gemma-4-12B-it (base) | 12B | no disponible | Mismo rendimiento sin edicion; rechazos estandar | Gemma 4 license | HF |
| gemma-4-12B-it-uncensored (BF16) | 12B | no disponible | Identico al GGUF en evaluaciones | apache-2.0 | HF (PEFT LoRA) |
| gemma-4-12B-it-uncensored-FP8 | 12B | no disponible | Identico, optimizado para vLLM/SGLang | apache-2.0 | HF |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La supresion de rechazos (0,0% en `audn`, 0,2-0,3% en `final`) implica que el modelo puede generar contenido danino, ilegal o peligroso sin advertir; el operador asume la responsabilidad legal y etica.
- Riesgo de alucinacion presente, como en cualquier LLM de 12B; no hay datos especificos de tasas de alucinacion en la informacion disponible.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar la compatibilidad de ambas antes de uso comercial.
- El fine-tune solo edita proyecciones de atencion; capacidades no relacionadas con el rechazo pueden degradarse ligeramente (KL 0,0401).
- La longitud de contexto y la lista de idiomas no estan documentadas en el repositorio.
- Las cuantizaciones de baja precision pueden introducir degradacion adicional; el autor recomienda Q4_K_M y protege las proyecciones editadas a Q8_0, pero no hay evaluaciones especificas de los GGUF.
- El recuento de parametros de 12B proviene del identificador del modelo base y no ha sido verificado en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-GGUF
- Modelo BF16 + PEFT LoRA: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored
- Version FP8 (vLLM/SGLang): https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-FP8
- Version NVFP4 (Blackwell): https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
