# AugmentationAI/augmem

## Resumen
Augmem es un adaptador residual pequeño (192,2 KiB) publicado por Augmentation AI sobre el modelo de embeddings `nomic-embed-text-v1.5`. Su función es ajustar las representaciones vectoriales del modelo base para mejorar la recuperación de memoria a largo plazo en el motor augmem, un motor de memoria nativo en Rust que se distribuye por separado.

El adaptador se entrena con tripletas contrastivas sintéticas de conversación, temporalidad y preferencias, y actúa como una cabeza residual de dos matrices (`head.a [32,768]`, `head.b [768,32]`) con escala 0,5. Su relevancia radica en que mejora la recuperación top-1 en un conjunto de evaluación sintético de 60 consultas y 180 documentos sin modificar el encoder base, manteniendo el coste de inferencia prácticamente inalterado.

El proyecto se posiciona como una arquitectura local-first para memoria de agentes, compatible con MCP y con licencia AGPL-3.0-or-later, lo que condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual sobre transformer de embeddings (`nomic-embed-text-v1.5`) |
| Parametros totales | No disponible (adaptador de 192,2 KiB; pesos `head.a` 32x768 y `head.b` 768x32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El artefacto es un adaptador residual que se aplica sobre las salidas de `nomic-embed-text-v1.5`. Consta de dos matrices de proyección (`head.a` de 32x768 y `head.b` de 768x32) y un factor de escala de 0,5. El motor augmem, implementado en Rust, ejecuta la inferencia y la proyección del adaptador; el repositorio incluye un script de evaluación determinista en CPU.

El entrenamiento del adaptador básico se realizó íntegramente en CPU local, sin PyTorch ni runtimes ML externos, usando únicamente el modelo base público y tripletas contrastivas 100 % sintéticas (conversacionales, temporales y de preferencia) con semilla 20261208. El autor indica una verificación end-to-end mediante el runtime nativo Rust `augmem_nomic::Runtime`, con una deriva máxima float32 Python-Rust de 9,74e-8.

## Capacidades
- Extracción de características y generación de embeddings para recuperación de memoria.
- Recuperación semántica combinada con BM25 dentro del motor augmem.
- Soporte de integración mediante MCP (Model Context Protocol) para clientes de agentes.
- Mejora de recuperación en escenarios conversacionales, temporales y de preferencias.
- Ejecución local-first (CPU) con runtime nativo en Rust.
- Soporte de herramientas guionizadas (scripted-tools) mediante el motor augmem.
- Idioma: inglés.

## Casos de uso
- Memoria a largo plazo para asistentes conversacionales: el adaptador mejora el recall top-1 de recuerdos relevantes en consultas del usuario, lo que reduce recuperaciones irrelevantes en conversaciones multi-turno.
- Agentes con MCP: el motor augmem expone la memoria mediante MCP, de modo que un cliente de agente puede consultar recuerdos persistidos sin infraestructura en la nube.
- Sistemas RAG locales: combinación de embeddings ajustados con BM25 para recuperar documentos y fragmentos en entornos sin conexión.
- Búsqueda de preferencias del usuario: el entrenamiento con tripletas de preferencia permite recuperar declaraciones previas del usuario con mayor precisión.
- Recuperación temporal: las tripletas temporales ajustan la representación para distinguir eventos por fecha o secuencia en memorias de conversación.
- Evaluación reproducible de pipelines de memoria: el repositorio incluye scripts de verificación offline (`verify.py`) y de reproducción (`reproduce_basic_adapter_eval.py`) para auditar resultados.
- Prototipado en CPU: al ser un adaptador de 192,2 KiB sobre un encoder de embeddings, permite experimentar con recuperación de memoria sin GPU.

## Benchmarks y rendimiento
Datos declarados por el autor (`model-index`, no verificados):

| Configuracion (60 consultas / 180 docs sobre `nomic-embed-text-v1.5`) | Recall@1 | Recall@3 | MRR |
|---|---:|---:|---:|
| Baseline (`nomic-embed-text-v1.5`, sin adaptador) | 88,33 % (53/60) | 100,00 % | 0,9417 |
| Adaptado (`augmem-basic-v1.safetensors`, 192,2 KiB) | 95,00 % (57/60, +6,67 pp) | 100,00 % | 0,9722 (+0,0306) |

El conjunto de evaluación es sintético y de acceso limpio ("Clean-Room Synthetic Disjoint 60-Query / 180-Doc Eval", semilla 20261208). El autor también declara un resultado de sistema alojado de 98,0 % (490/500) en LongMemEval-S (12 de diciembre de 2026), pero ese resultado usa un adaptador privado y un lector externo (`claude-opus-5-5`), no el adaptador descargable; la evaluación fue calificada con `gpt-4o-2024-08-06` mediante el evaluador oficial.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 192,2 KiB y el coste dominante es el del encoder base `nomic-embed-text-v1.5`.
- GPU recomendadas: no disponible; el autor documenta ejecución en CPU local para el entrenamiento y la evaluación del adaptador.
- Compatibilidad con GPU de consumo: no disponible; el flujo documentado es CPU.
- Opciones de despliegue: motor augmem en Rust (binario `augmem`), con modo `--mcp`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor menciona una deriva máxima float32 Python-Rust de 9,74e-8 en la verificación del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| augmem (adaptador sobre `nomic-embed-text-v1.5`) | Adaptador de 192,2 KiB; base no disponible en la ficha | No disponible | Recall@1 95,00 % en eval sintético de 60 consultas | AGPL-3.0-or-later | Hugging Face y GitHub |
| `nomic-embed-text-v1.5` (base) | No disponible en la ficha | No disponible | Recall@1 88,33 % en el mismo eval | No disponible en la ficha | Hugging Face |
| Otros adaptadores de recuperación de memoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La evaluación del adaptador descargable es sintética (60 consultas, 180 documentos) y no equivale a un benchmark de producción.
- El resultado de 98,0 % en LongMemEval-S corresponde al sistema alojado con un adaptador privado y un lector externo; no es reproducible con el adaptador público.
- El adaptador solo cubre inglés.
- Licencia AGPL-3.0-or-later: el uso en productos o servicios en red puede obligar a liberar el código; el autor ofrece licencias comerciales por contacto.
- El motor augmem se distribuye por separado y no está incluido en el repositorio de Hugging Face.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; el adaptador no genera texto, solo representaciones.
- La model card no documenta cuantizaciones ni requisitos de memoria para el encoder base.
- Los resultados del `model-index` figuran como no verificados.

## Enlaces
- Hugging Face: https://huggingface.co/AugmentationAI/augmem
- Repositorio del motor: https://github.com/augmentation-ai/augmem
- Release v0.5.4: https://github.com/augmentation-ai/augmem/releases/tag/v0.5.4
- Benchmarks y recibos: https://augmentationai.com/benchmarks/
- Descargas y archivos fuente: https://augmentationai.com/download/
- LongMemEval-S (etiquetas y respuestas): https://github.com/augmentation-ai/augmem/tree/main/bench/longmemeval-s-20261212
- Pruebas locales: eval/longmemeval-s-20261212/README.md (dentro del repositorio)
