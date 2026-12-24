# mr-andrey-isachenko/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA es un adaptador LoRA de tipo PEFT publicado por mr-andrey-isachenko sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es reducir el relleno conversacional y los preámbulos aduladores del modelo base, manteniendo la integridad de las etiquetas think y la alineación de las cabezas V del módulo GatedDeltaNet (ssm_out). Se distribuye como adaptador de 9,5 MB en safetensors, más una versión GGUF LoRA de 10,1 MB para llama.cpp y una receta Lancet reproducible.

El adaptador está calibrado con el método Atom-Column (H23) y presenta un drift KL de 0,01525, un 13,2 % menos que el control de proyección uniforme, con un 95,8 % de integridad en las etiquetas think. Está orientado a despliegues en portátiles y equipos Apple Silicon con 4–6 GB de VRAM o memoria unificada, con estimaciones del autor de 50–65 tokens por segundo. Por su tamaño reducido y licencia Apache-2.0, resulta relevante para quienes quieren ajustar el estilo y la concisión de Qwen3.5-4B sin reentrenar el modelo completo ni perder capacidades multimodales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; el modelo base usa GatedDeltaNet (SSM) en las capas afectadas |
| Parámetros totales | No disponible para el adaptador; el modelo base es Qwen/Qwen3.5-4B (tamaño aproximado de 4B) |
| Parámetros activos | No aplica (adaptador denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de llama-server usa 16384 tokens |
| Tipos de cuantización | GGUF LoRA F16; PEFT safetensors; el base puede cuantizarse (ejemplo Q4_K_M) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF LoRA (F16) |
| Rango LoRA | rank=2, capas 16..23 |
| Tamaño del adaptador | 9,5 MB (safetensors), 10,1 MB (GGUF F16) |
| Biblioteca | peft |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 aplicado sobre las capas 16 a 23 de Qwen/Qwen3.5-4B. La receta Lancet incluida (lancet_recipe.json) define scale=0,35, d_model=2560 y 32 capas, lo que permite reproducir la construcción del adaptador. El autor destaca que el adaptador preserva la alineación de las cabezas V del módulo GatedDeltaNet (ssm_out) y permuta 24 cabezas V de forma nativa para llama.cpp, de modo que el adaptador GGUF funciona directamente con llama-server.

La calibración Atom-Column H23 reporta un anchor_kl de 0,01525, un 13,2 % inferior al control de proyección uniforme, y un 95,8 % de integridad en etiquetas think, con trazas de deliberación concisas de 20–25 palabras. El autor menciona tres datasets asociados: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, aunque no se detallan el número de tokens ni la composición exacta del conjunto de entrenamiento.

## Capacidades

- Generación de texto y razonamiento con trazas de deliberación concisas en etiquetas think.
- Reducción de relleno conversacional y preámbulos aduladores (comportamiento "terse-unslop").
- Calibración de rechazos falsos (false-refusal calibration) y baja sobre-rechazo.
- Capacidades de visión y comprensión imagen-texto heredadas de Qwen/Qwen3.5-4B (pipeline image-text-to-text).
- Soporte de tool calling y function calling del modelo base.
- Uso en agentes y razonamiento multi-paso, siempre que el base lo permita.
- Compatibilidad con llama.cpp, vLLM, PEFT/Transformers, LM Studio y Ollama (mediante el build GGUF).
- Apilamiento con otros adaptadores GGUF, como el adaptador Tenet Edge-4B AppSec Pro v4.

## Casos de uso

- Asistentes de código en local: el adaptador reduce el relleno en respuestas de programación, lo que acorta las salidas y mejora la densidad de información en pipelines de autocompletado y revisión.
- Revisión de seguridad en aplicaciones (AppSec): puede combinarse con el adaptador Tenet Edge-4B AppSec Pro v4 en llama.cpp para tareas de parcheo y auditoría en entornos aislados.
- Atención al cliente técnica: al eliminar preámbulos aduladores, las respuestas son más directas, lo que reduce coste de tokens y mejora la legibilidad en conversaciones multi-turno.
- Despliegue en portátiles y Apple Silicon: con 4–6 GB de VRAM o memoria unificada y 50–65 tok/s estimados, es adecuado para prototipado y uso personal sin GPU dedicada.
- Análisis de imágenes con texto: al heredar la capacidad imagen-texto del base, sirve para describir capturas, diagramas o documentación técnica en local.
- Evaluación comparativa de estilos de respuesta: útil como adaptador de referencia para medir el efecto de la concisión en benchmarks como Tenet-Unslop-Arena-Bench.
- Integración en CI/CD: mediante vLLM con --enable-lora y --max-lora-rank 16, se puede servir el adaptador junto al base para tareas de generación y revisión automática de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del adaptador en la información disponible. El autor reporta métricas de calibración y del build GGUF asociado:

| Métrica | Valor | Contexto |
|---|---|---|
| anchor_kl | 0,01525 | Calibración H23 sobre Qwen/Qwen3.5-4B |
| Reducción de drift KL | -13,2 % | Frente al control de proyección uniforme |
| Integridad de etiquetas think | 95,8 % | Trazas de deliberación de 20–25 palabras |
| GSM8K+HumanEval Macro Avg | 83,3 %–88,3 % | Build GGUF Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF (2,44–4,29 GiB) |
| vuln_pass@4 | 83,3 % | Adaptador Tenet Edge-4B AppSec Pro v4, SecGym v0.3 |
| Paired-SAFE | 100,0 % | Adaptador Tenet Edge-4B AppSec Pro v4, SecGym v0.3 |

## Requisitos de hardware

- VRAM estimada: 4–6 GB en VRAM o memoria unificada según el autor, usando el base cuantizado (ejemplo Q4_K_M) más el adaptador GGUF de 10,1 MB.
- GPU recomendadas: no se especifican modelos concretos; el autor cita portátiles y Apple Silicon Macs. Por el tamaño del base (4B), cabría esperar GPUs consumer de gama media-alta, aunque no se confirma en la información disponible.
- Cabe en GPU consumer: sí, según la estimación del autor, con 4–6 GB de memoria.
- Opciones de despliegue: llama.cpp (llama-server --lora), vLLM (--enable-lora --max-lora-rank 16), Transformers + PEFT, LM Studio y Ollama mediante el build GGUF.
- Latencia y throughput estimados: 50–65 tok/s según el autor en portátiles y Apple Silicon.
- Contexto de ejemplo en llama-server: 16384 tokens con -ngl 99.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA | Adaptador LoRA sobre base 4B | No disponible | anchor_kl 0,01525; 95,8 % integridad think | Apache-2.0 | Hugging Face (PEFT y GGUF LoRA) |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF | Build GGUF del base 4B | No disponible | 83,3 %–88,3 % GSM8K+HumanEval Macro Avg | Apache-2.0 | Hugging Face, Ollama, LM Studio, PocketPal |
| Tenet Edge-4B AppSec Pro v4 | Adaptador SwiGLU sobre base 4B | No disponible | 83,3 % vuln_pass@4; 100,0 % Paired-SAFE | No disponible | Hugging Face (adaptador GGUF) |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | No disponible en la información | Hugging Face (modelo base) |

## Limitaciones y advertencias

- No se han publicado evaluaciones detalladas de sesgos; el comportamiento de rechazo se calibra para reducir falsos rechazos, lo que puede afectar a la sensibilidad ante contenido sensible.
- Riesgo de alucinación inherente al modelo base; el adaptador no corrige la veracidad de las respuestas, solo el estilo.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible; deben verificarse en la model card del base.
- El adaptador está restringido a las capas 16..23 con rank=2; efectos fuera de ese rango no están caracterizados.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la compatibilidad con la licencia del modelo base.
- El tamaño del repositorio se reporta como 0.0 GB y el recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de esos datos.
- El pipeline declarado es image-text-to-text, pero no se detallan evaluaciones específicas de visión del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- DOI paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Colección Hugging Face: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Build GGUF: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
