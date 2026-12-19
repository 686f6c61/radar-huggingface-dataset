# ET/gemma-2-2b_dolly_full_42_harmless_pku-saferlhf_dpo_full_42

## Resumen

`gemma-2-2b_dolly_full_42_harmless_pku-saferlhf_dpo_full_42` es un ajuste fino del modelo Gemma 2 de 2B parámetros, publicado por el usuario ET en Hugging Face. El modelo se ha entrenado mediante DPO (Direct Preference Optimization) usando la librería TRL, y por el nombre del repositorio se deduce que parte de un ajuste previo con el dataset Dolly y un conjunto de preferencias de seguridad (harmless / PKU-SafeRLHF).

El modelo tiene 2.614.341.888 parámetros y se distribuye en formato safetensors dentro de la librería transformers, con pipeline de text-generation. La model card es una plantilla autogenerada por TRL que no incluye información sobre datos de entrenamiento, hiperparámetros, benchmarks ni licencia explícita.

Su relevancia práctica es limitada: se trata de un experimento de ajuste de alineación sobre un modelo base pequeño, útil como referencia para estudiar pipelines de DPO sobre Gemma 2, pero sin documentación suficiente para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, según tags) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Librería | transformers |
| Tamaño del repo | 10,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 2 2B, un transformer decoder-only de Google con 2,6 mil millones de parámetros. La model card indica que es un ajuste fino entrenado con DPO (Direct Preference Optimization), método introducido en el paper arXiv:2305.18290, usando TRL 1.20.0, Transformers 5.27.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3.

El nombre del repositorio sugiere una cadena de entrenamiento en dos fases: primero un ajuste supervisado con el dataset Dolly (`dolly_full_42`) y después un ajuste DPO sobre datos de preferencia orientados a seguridad (`harmless_pku-saferlhf_dpo_full_42`). No se documentan hiperparámetros, número de tokens de entrenamiento, composición del dataset ni si hubo etapas adicionales de RLHF. La model card no detalla innovaciones técnicas propias del ajuste.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation con roles user/assistant).
- Ajuste de alineación orientado a respuestas inofensivas mediante DPO sobre datos de seguridad.
- Razonamiento y generación de código heredados del modelo base Gemma 2 2B, aunque no verificados en esta ficha.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (los idiomas del modelo base Gemma 2 no se confirman en la información disponible).
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Evaluación de pipelines DPO: el modelo sirve como ejemplo reproducible de ajuste de alineación con TRL sobre Gemma 2 2B para investigar el efecto de DPO en modelos pequeños.
- Generación de respuestas conversacionales seguras: puede emplearse en prototipos de chatbots que priorizan respuestas inofensivas, aprovechando el ajuste harmless del nombre del repositorio.
- Investigación académica sobre alineación: útil para comparar el comportamiento de un modelo base frente a su versión ajustada con DPO en tareas de seguridad.
- Experimentos de destilación o comparación: al ser un modelo de 2B parámetros, es ligero para ejecutar en GPU de consumo y comparar contra variantes sin ajuste.
- Prototipado de asistentes conversacionales en entornos de desarrollo: con el snippet de la model card (pipeline de transformers con `device_map="auto"`) se puede desplegar rápidamente en una máquina con GPU.
- Base para ajustes posteriores: puede usarse como punto de partida para nuevos ajustes supervisados o DPO sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5,2 GB solo para pesos (2,61B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 8 GB de VRAM.
- En cuantización de 8 bits: aproximadamente 2,6 GB de pesos; en 4 bits: aproximadamente 1,3 GB, aunque la cuantización no está documentada por el autor.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4 o superiores para fp16; cabe en GPU de consumo con 8-12 GB de VRAM en cuantización.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ET/gemma-2-2b_dolly_full_42_harmless_pku-saferlhf_dpo_full_42 | 2,61B | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| google/gemma-2-2b | 2,61B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face |
| google/gemma-2-2b-it | 2,61B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparación se limita a parámetros y disponibilidad; el modelo de ET es un ajuste comunitario sin métricas publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 2, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: no evaluado; los ajustes DPO sobre datos de seguridad no eliminan la posibilidad de generar contenido incorrecto.
- Limitaciones de contexto o idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no está especificada ("licence: license" en la model card), lo que impide confirmar el uso comercial; además, al derivar de Gemma 2, podrían aplicar los términos de uso de Google.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, la model card es una plantilla autogenerada sin detalles de entrenamiento, y no hay benchmarks ni evaluación de calidad; no se recomienda su uso en producción sin validación propia.
- El tamaño del repo (10,5 GB) es superior al esperado para pesos fp16 de 2,61B parámetros, lo que sugiere la presencia de checkpoints adicionales u otros artefactos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/ET/gemma-2-2b_dolly_full_42_harmless_pku-saferlhf_dpo_full_42
- Paper DPO: https://huggingface.co/papers/2305.18290
- Repositorio TRL: https://github.com/huggingface/trl
- Paper DPO (NeurIPS 2023): http://papers.nips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract-Conference.html
