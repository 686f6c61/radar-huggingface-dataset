# mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF

## Resumen

Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16. El modelo original es un derivado de la familia Qwen, con arquitectura MoE (mixture of experts) de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, segun indica su nomenclatura A3B. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, un dato que no coincide con la nomenclatura del nombre y que conviene tratar con cautela.

Este repositorio no contiene un modelo nuevo, sino una bateria de cuantizaciones con metodo imatrix (importance matrix) y weighted quants, orientadas a reducir el peso del modelo para su despliegue en hardware de consumo. Incluye niveles desde IQ1_S hasta Q6_K, lo que permite elegir el compromiso entre calidad y VRAM. La relevancia actual radica en que facilita ejecutar un modelo MoE de gran tamano total con llama.cpp y herramientas compatibles en GPUs con memoria limitada.

La ficha se centra en el repositorio GGUF y en lo que se puede inferir del nombre y de los metadatos disponibles; la model card no aporta informacion sobre entrenamiento, licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen; detalles completos no disponibles |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre indica 35B-A3B; discrepancia no resuelta) |
| Parametros activos | 3.000 millones aproximadamente segun la nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix y weighted) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo base emplea una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura "35B-A3B". El sufijo "Qwen4" sugiere una base de la familia Qwen, y "ThinkingCap" apunta a un ajuste orientado a modo de razonamiento con etiquetas think, aunque la model card no lo confirma. El sufijo "Unbound" y el prefijo "Mako-Pro" indican que se trata de un fine-tune o merge de terceros, no de un modelo oficial.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las cuantizaciones de este repositorio se generaron con metodo imatrix (importance matrix) y weighted quants, lo que suele mejorar la calidad de las cuantizaciones de baja precision respecto a cuantizaciones uniformes.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Razonamiento en modo thinking, segun el nombre "ThinkingCap" (no verificado en la model card).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades de vision o audio: no disponibles.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el formato GGUF es compatible con los endpoints de inferencia del Hub.

## Casos de uso

- Despliegue local en GPU de consumo: las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar el modelo en GPUs de 24 GB o menos, dependiendo del tamano real de los pesos y del contexto configurado.
- Servidor de inferencia con llama.cpp: el formato GGUF es directamente compatible con llama.cpp, llama-server y Ollama, lo que facilita montar una API local para prototipos.
- Evaluacion de calidad por cuantizacion: al incluir desde IQ1_S hasta Q6_K, el repositorio sirve para comparar la degradacion de calidad entre niveles de cuantizacion en un mismo modelo.
- Experimentacion con modelos MoE de terceros: util para investigadores que quieran probar fine-tunes de la familia Qwen sin descargar los pesos BF16 completos.
- Chat conversacional local: el tag "conversational" indica uso previsto para dialogos multi-turno, aunque sin datos de contexto no se puede garantizar ventanas largas.
- Integracion en pipelines de CI o entornos sin GPU dedicada: las cuantizaciones mas agresivas (IQ2, Q2_K) permiten ejecucion en CPU con llama.cpp, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repo ocupa 115,6 GB en total, lo que corresponde a la suma de todas las cuantizaciones. Una cuantizacion Q4_K_M de un modelo de 35B suele rondar los 20-22 GB, y una de 56B los 32-35 GB; al existir discrepancia en el numero de parametros, la cifra exacta no se puede confirmar.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 35B en Q4 requeriria GPUs de 24 GB o superiores (RTX 4090, A6000, A100 40GB); en cuantizaciones IQ2 o Q2 podria caber en GPUs de 12-16 GB.
- Cabe en consumer GPU: probablemente si en cuantizaciones bajas (IQ2, Q2_K, Q3) en GPUs de 16-24 GB; no confirmado.
- Opciones de despliegue: llama.cpp, llama-server, Ollama, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" indica compatibilidad con los endpoints del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF | 35B-A3B (56,4B segun metadatos) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-30B-A3B (referencia de familia) | 30B-A3B | no disponible en esta ficha | Apache 2.0 (segun fuente oficial, no verificada aqui) | safetensors, GGUF | Hugging Face |
| Otros fine-tunes MoE de la familia Qwen | variable | no disponible | variable | safetensors, GGUF | Hugging Face |

La comparativa es orientativa: no se dispone de datos verificados de rendimiento ni de licencia del modelo de esta ficha, por lo que la comparacion se limita a parametros y formato.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene consultar el repositorio base SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16 antes de usarlo en produccion.
- Discrepancia en el numero de parametros: los metadatos del Hub indican 56,4B mientras el nombre indica 35B-A3B. Es necesario verificar el modelo base.
- Modelo de terceros: "Mako-Pro" y "Unbound" sugieren un fine-tune o merge no oficial, con posible degradacion de capacidades respecto al modelo original de Qwen.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni similares.
- Sin datos de idiomas: no se puede garantizar soporte de castellano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje.
- Cuantizaciones de baja precision (IQ1, IQ2, Q2_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Sin informacion sobre longitud de contexto: no se debe asumir una ventana larga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16
- Perfil del autor: https://huggingface.co/mradermacher
