# msuiche/Muse-Glimmer-1.5-30B-NVFP4-msuiche-steered-GLP

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-msuiche-steered-GLP es una variante experimental del modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicada por el usuario msuiche en Hugging Face. Se trata de un modelo de 30.000 millones de parametros (319.488 segun los metadatos del Hub, presumiblemente expresado en millones) en formato NVFP4, al que se le ha aplicado una tecnica de "steering" de activaciones mediante un control vector identificado como GLP (presumiblemente un vector de direccion de activacion, del ambito de representation engineering).

El modelo esta orientado a la investigacion en interpretabilidad y control de comportamiento: en lugar de modificar los pesos de forma permanente, la variante steered aplica una perturbacion direccional sobre las activaciones internas para modular rasgos como el tono, la verbosidad o la tendencia a rechazar peticiones. Es relevante ahora porque combina cuantizacion de precision ultra-baja (NVFP4, formato de 4 bits de NVIDIA para Blackwell) con tecnicas de steering, una combinacion poco habitual que interesa a quienes despliegan modelos grandes en hardware de nueva generacion y quieren control fino sin reentrenar.

La ficha se basa exclusivamente en los metadatos publicos del repositorio; el acceso esta restringido (gated) y el repo figura con 0.0 GB, por lo que no hay pesos descargables en abierto en el momento de redactar esta ficha. Solo se declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer 1.5; detalles de arquitectura no publicados en los metadatos) |
| Parametros totales | 30B (319.488 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos en FP4 de NVIDIA); el repo incluye tag gguf, pero no se especifican variantes GGUF concretas |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | NVFP4; tag gguf declarado; repo sin contenido descargable (0.0 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| Tecnica de control | activation steering / control vector (GLP), representation engineering |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No hay informacion publicada en los metadatos sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 (tipo de transformer, atencion, capas, mecanismos de atencion lineal o decodificacion especulativa). Lo unico deducible es que se trata de un modelo de 30.000 millones de parametros cuantizado a NVFP4, un formato de punto flotante de 4 bits introducido por NVIDIA para acelerar la inferencia en GPUs Blackwell (serie B100/B200 y RTX 50). El tag `vllm` sugiere soporte previsto o probado en vLLM con kernels NVFP4.

El elemento diferencial de esta variante es la aplicacion de un control vector o steering vector (etiquetado como GLP) sobre las activaciones. Esta tecnica, propia de representation engineering, permite alterar el comportamiento del modelo en tiempo de inferencia sumando una direccion aprendida al espacio de activaciones de ciertas capas, sin tocar los pesos. Los tags `weightless` y `control-vector` apuntan a que el control se aplica de forma externa al modelo base. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se documenta como se obtuvo el vector GLP ni que rasgo concreto controla.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no documentadas en esta ficha.
- Control de comportamiento por steering de activaciones: permite modular rasgos del estilo o la conducta del modelo mediante el vector GLP, sin reentrenamiento.
- Compatibilidad declarada con vLLM (tag `vllm`), orientada a despliegue con kernels NVFP4.
- Cuantizacion NVFP4 para reducir huella de memoria y acelerar inferencia en hardware Blackwell.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad y control: el caso mas directo. Un equipo de seguridad de IA puede cargar el modelo base con el vector GLP y medir como cambia el comportamiento (tono, rechazo, verbosidad) al variar la intensidad del steering, sin reentrenar.
- Experimentos de representation engineering reproducibles: sirve como referencia para comparar tecnicas de activation steering frente a fine-tuning clasico en un modelo de 30B.
- Despliegue de bajo coste en GPU Blackwell: la cuantizacion NVFP4 reduce el espacio de pesos a aproximadamente 4 bits por parametro, lo que permite servir un modelo de 30B en una unica GPU de gama alta con soporte FP4 (por ejemplo, RTX 5090 o B200), con vLLM como runtime.
- Evaluacion de robustez frente a manipulos de activacion: util para estudiar si el steering puede inducir sesgos o eludir salvaguardas, y para disenar contramedidas.
- Prototipado de asistentes de dominio en ingles con estilo controlado: si el vector GLP controla verbosidad o formalidad, puede usarse para ajustar el registro de un asistente sin un pipeline de fine-tuning.
- Benchmarking de kernels NVFP4 en vLLM: el modelo sirve como carga de trabajo realista para medir throughput y latencia de la cuantizacion FP4 en comparacion con FP8 o BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos NVFP4 (4 bits por parametro), un modelo de 30B ocupa aproximadamente 15 GB solo en pesos; sumando KV cache y overhead de runtime, el rango realista es de 18-24 GB para contexto moderado, aunque el contexto maximo no esta documentado.
- GPU recomendadas: GPUs con soporte nativo NVFP4, es decir, NVIDIA Blackwell (B100/B200, RTX 5090/5080). En arquitecturas anteriores (Hopper H100, Ada RTX 4090) los kernels FP4 nativos no estan disponibles y habria que recurrir a emulacion o a variantes GGUF, con menor rendimiento.
- GPU de consumo: cabe previsiblemente en RTX 5090 (32 GB) y, con margen ajustado, en RTX 5080 (16 GB) solo con contexto corto. En RTX 4090 (24 GB) requeriria de-cuantizacion o formatos alternativos.
- Despliegue: vLLM (tag declarado); el tag gguf sugiere compatibilidad potencial con llama.cpp/Ollama, aunque no se documentan ficheros GGUF concretos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de su base, por lo que la comparativa se limita a aspectos estructurales.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-msuiche-steered-GLP | 30B | no disponible | NVFP4 | apache-2.0 | gated, repo vacio (0.0 GB) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | no disponible | NVFP4 | no disponible | no disponible |
| Alternativas de 30B en FP4 (p. ej. familias Llama/Qwen cuantizadas) | 30B aprox. | variable | FP4/FP8/GGUF | variable | publicas |

No se identifican en la informacion proporcionada modelos comparables concretos con steering de activaciones y cuantizacion NVFP4; la comparativa detallada queda como no disponible.

## Limitaciones y advertencias

- El repositorio esta restringido (gated) y su tamano es de 0.0 GB: no hay pesos descargables actualmente, por lo que el modelo no es utilizable tal cual.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La tecnica de steering puede introducir comportamientos no deseados: los control vectors son direcciones aproximadas y su efecto puede filtrarse a rasgos no relacionados, degradar la coherencia o reducir la calidad en tareas fuera del rasgo controlado.
- Riesgo de alucinacion: no evaluado; se hereda el del modelo base, sin datos publicos.
- La cuantizacion NVFP4 puede degradar la precision frente a BF16/FP8, especialmente en tareas de razonamiento o codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- La licencia apache-2.0 se declara en los metadatos, pero el acceso gated implica condiciones adicionales del autor que deben revisarse antes de uso comercial.
- No se documenta el origen del vector GLP ni su intensidad recomendada; sin esa informacion, reproducir el comportamiento esperado es incierto.
- El modelo base pertenece a "meta-models", un espacio de nombres no estandar; conviene verificar su procedencia y licencia real antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/msuiche/Muse-Glimmer-1.5-30B-NVFP4-msuiche-steered-GLP
- Modelo base (referenciado en metadatos): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
