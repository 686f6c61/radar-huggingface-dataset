# mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un ajuste fino (fine-tune) de `google/gemma-4-26B-A4B-it` publicado por el usuario mr-andrey-isachenko dentro de la familia Tenet v2. El modelo parte de la arquitectura Gemma 4 en configuracion MoE (26B parametros totales, 4B activos por token) y sobre ella aplica un proceso que el autor denomina "Lancet" de de-rechazo quirurgico y eliminacion de "slop" (texto generico o de relleno), finalizado con un entrenamiento GRPO con compuertas ("gated unslop GRPO") y exportado como checkpoint FP8 (E4M3) listo para proveedores.

Su relevancia practica es que se distribuye sin codigo personalizado, sin `trust_remote_code` ni `auto_map`, de modo que el repositorio se puede cargar directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. La licencia declarada es Apache-2.0, lo que facilita su uso comercial, aunque conviene verificar la compatibilidad con la licencia del modelo base Gemma, que tiene sus propios terminos.

El modelo se presenta como orientado a casos agenticos, uso de herramientas (tool calling), programacion y conversacion multilingue (ingles, chino y ruso), con una ventana de contexto y cuantizaciones cuyo detalle no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), heredada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | 25.805.936.206 (26B) |
| Parametros activos | 4B (segun el sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; el autor menciona disponibilidad de GGUF y MLX, sin detallar niveles |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 (verificar terminos del modelo base Gemma) |
| Formato de pesos | safetensors (transformers); GGUF y MLX mencionados como formatos de exportacion |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 en configuracion Mixture-of-Experts: 26B parametros totales con 4B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El modelo es multimodal en origen (tag `image-text-to-text`), aunque la ficha se publica con pipeline `text-generation`.

El entrenamiento de este fine-tune se articula en tres fases segun la model card: primero un proceso "Lancet" de de-rechazo quirurgico y eliminacion de "slop"; despues un entrenamiento GRPO con compuertas ("gated unslop GRPO"); y finalmente exportacion a FP8 (E4M3). El autor referencia tres datasets propios: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO adicional. El autor menciona un informe tecnico y un paper v4 con DOI en Zenodo.

## Capacidades

- Generacion de texto y conversacion multilingue en ingles, chino y ruso.
- Razonamiento y resolucion de problemas matematicos (segun los benchmarks declarados).
- Programacion y tareas de codigo (tag `coding`).
- Uso de herramientas y function calling (tags `tool-use`, `agentic`).
- Razonamiento multi-paso orientado a agentes.
- Capacidad multimodal heredada del modelo base (tag `image-text-to-text`), aunque el pipeline publicado es `text-generation`.
- Modo de pensamiento ("thinking") segun la descripcion de la familia Tenet v2.
- Exportacion lista para vLLM, OpenRouter, GGUF y MLX sin codigo personalizado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos; la ventana de contexto no esta publicada, por lo que conviene medirla antes de desplegar.
- Generacion de codigo en produccion: con soporte de function calling y tags de agentic/coding, se puede integrar en pipelines de CI/CD para sugerir parches o generar tests, con revision humana obligatoria.
- Agentes de automatizacion de incidencias: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento especifico para consultas SQL en contextos de incidentes, util para asistentes de operaciones que diagnostican fallos sobre bases de datos.
- Asistentes de analisis matematico: los resultados en MATH-500 (0,87) lo hacen adecuado para tutoria o resolucion asistida de problemas de nivel escolar y universitario.
- Procesamiento multilingue en ingles, chino y ruso: util para soporte o documentacion en entornos con esos tres idiomas, con cautela en otros idiomas no declarados.
- Despliegue en proveedores gestionados: al no requerir `trust_remote_code` ni `auto_map`, se puede servir directamente en vLLM o en proveedores de OpenRouter para equipos que no quieren gestionar infraestructura propia.
- Evaluacion de comportamiento "sin rechazo": el ajuste de de-rechazo puede interesar en aplicaciones donde el modelo base rechaza peticiones legitimas, siempre con filtros de seguridad propios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los valores de GSM8K y MMLU-Pro son notablemente bajos en relacion con los de MATH-500 e IFEval, lo que sugiere que el ajuste puede haber degradado el rendimiento en razonamiento general y matematicas escolares; conviene validar en el caso de uso concreto antes de adoptarlo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de 26B parametros totales requiere del orden de 26-30 GB de VRAM para pesos, mas overhead de activaciones y KV cache; no se publica una cifra oficial.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o similares con al menos 40 GB para FP8 sin cuantizacion adicional.
- Cabe en GPU de consumo: no en su forma FP8 completa; las versiones GGUF mencionadas por el autor (familia Tenet v4 con variantes Q4_K_M) apuntan a equipos de 4-16 GB, pero no se detalla el nivel de cuantizacion de este modelo concreto.
- Opciones de despliegue: vLLM (soportado de forma nativa), OpenRouter, llama.cpp/GGUF, MLX. El autor indica que no requiere `trust_remote_code`.
- Latencia y throughput: no disponibles. Al ser MoE con 4B activos, el throughput esperado es superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 26B totales / 4B activos (MoE) | no disponible | apache-2.0 | Fine-tune de Gemma 4 con de-rechazo y GRPO; checkpoint FP8 |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | no disponible | terminos Gemma | Modelo base oficial; referencia obligada |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B (MoE) | no disponible | Apache-2.0 | Variante mas pequena del mismo autor, en GGUF (~9,66 GiB) |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | no disponible | no disponible | Apache-2.0 | Variante edge (~4,97 GiB) del mismo autor |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados (`verified: false`) y proceden del propio autor; conviene reproducirlos.
- Los resultados en GSM8K (0,46) y MMLU-Pro (0,25) son bajos y sugieren posible degradacion del razonamiento general tras el ajuste.
- El ajuste de de-rechazo ("de-refusal") puede aumentar la probabilidad de respuestas a peticiones sensibles; es imprescindible anadir filtros de seguridad propios en produccion.
- La licencia declarada es Apache-2.0, pero el modelo base Gemma tiene terminos propios; verificar compatibilidad antes de uso comercial.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta publicada, lo que dificulta planificar despliegues con conversaciones largas.
- El repositorio ocupa 154,9 GB, muy por encima de los pesos FP8 esperados; revisar que artefactos se descargan antes de desplegar.
- Riesgo de alucinacion no cuantificado; aplicar validacion en dominios criticos (SQL, codigo, matematicas).

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Coleccion Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Space de auditoria: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
