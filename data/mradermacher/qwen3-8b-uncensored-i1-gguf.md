# mradermacher/Qwen3-8B-Uncensored-i1-GGUF

## Resumen

Qwen3-8B-Uncensored-i1-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo base Qwen3-8B-Uncensored, publicado por el usuario mradermacher. El modelo subyacente es una variante de Qwen3-8B (arquitectura Qwen3, 8.190.735.360 parametros totales segun los metadatos del Hub) afinada para eliminar las restricciones de rechazo del modelo original ("uncensored").

El repositorio ofrece exclusivamente pesos cuantizados en GGUF para inferencia local mediante llama.cpp y derivados, generados con cuantizacion ponderada mediante matriz de importancia (imatrix) a partir del modelo de hletrd. Incluye 24 variantes de cuantizacion que abarcan desde IQ1_S hasta Q6_K, lo que permite ejecutar el modelo en hardware muy diverso, desde equipos con poca VRAM hasta estaciones de trabajo con GPU dedicada.

Es relevante en el contexto actual porque los modelos de la familia Qwen3 de 8B ofrecen un equilibrio entre tamano y capacidades (razonamiento, codigo, multilingue) que los hace aptos para despliegue local, y esta variante publica versiones cuantizadas de una modificacion no oficial del modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia y los idiomas no estan declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun el modelo base Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (24 variantes en total) |
| Idiomas soportados | no disponibles (no declarados en el repo; el modelo base Qwen3 es multilingue) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado; el modelo original proviene de HF via convert_type: hf) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el proceso de entrenamiento del modelo. Por los metadatos del Hub, los parametros totales son 8.190.735.360, consistente con la arquitectura Qwen3-8B, un transformer decoder-only de ~8B parametros. Los tags del repositorio incluyen `conversational`, lo que indica un ajuste orientado a conversacion.

El proceso de cuantizacion si esta documentado parcialmente en los comentarios de la model card: se trata de cuantizaciones ponderadas con matriz de importancia (weighted/imatrix quants) generadas a partir del modelo `hletrd/Qwen3-8B-Uncensored`, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. El autor aplica el flujo de cuantizacion de llama.cpp con imatrix para minimizar la perdida de calidad en las cuantizaciones de menor bit-depth. No se dispone de informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas del modelo original.

## Capacidades

- Generacion de texto conversacional (el repo esta etiquetado como `conversational`).
- Inferencia local en GGUF mediante llama.cpp, Ollama, LM Studio y motores compatibles.
- Endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Razonamiento y generacion de codigo hereditarios del modelo base Qwen3-8B (no confirmado en la model card del repo actual).
- Capacidad "uncensored": el ajuste elimina parte de los rechazos del modelo original (no se documenta el metodo ni el alcance en la model card).
- Soporte multilingue: probable por el modelo base, pero no declarado en este repositorio.

## Casos de uso

- Inferencia local privada: desplegar el modelo en un equipo personal con llama.cpp u Ollama para conversaciones sin enviar datos a terceros; la disponibilidad de cuantizaciones desde IQ1_S permite ejecutarlo incluso en hardware modesto.
- Generacion de texto creativo sin filtros: el ajuste "uncensored" es adecuado para escritura de ficcion o roleplay en entornos controlados donde se desea evitar rechazos del modelo original.
- Desarrollo e investigacion en seguridad de LLM: util como caso de estudio de modelos sin RLHF restrictivo y para estudiar el efecto de las cuantizaciones agresivas (Q2, IQ2) en el comportamiento.
- Evaluacion de cuantizaciones: el repositorio incluye 24 variantes que permiten comparar calidad frente a tamano en un mismo modelo, un escenario tipico de investigacion sobre trade-offs de cuantizacion.
- Despliegue en entornos con recursos limitados: las variantes Q2_K_S, IQ2 o IQ3 permiten ejecutar un 8B en GPUs de 4-8 GB de VRAM o incluso en CPU.
- Integracion con endpoints compatibles OpenAI: los tags `endpoints_compatible` indican que puede servirse mediante servidores como llama.cpp server o vLLM (con GGUF) y consumirse desde clientes OpenAI-compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para cuantizaciones de baja calidad (IQ1_S, IQ2_*, Q2_K_S, Q2_K): aproximadamente 2-3 GB; aptas para CPU o GPUs integradas.
- Cuantizaciones intermedias (IQ3_*, Q3_K_*, IQ4_XS, Q4_K_S, Q4_K_M): aproximadamente 4-6 GB de VRAM; caben en RTX 3060/4060 de 8 GB, RTX 2070 y similares.
- Cuantizaciones de alta calidad (Q5_K_*, Q6_K): aproximadamente 6-8 GB de VRAM; aptas para RTX 4070, RTX 3080, RTX 4090 o GPU profesionales tipo A10, L4.
- Cabe en GPU de consumo (RTX 3060 12GB, RTX 4090) en la mayoria de cuantizaciones; Q6_K se ajusta justo a 8 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando GGUF), LM Studio, llama-cpp-python; vLLM solo con soporte GGUF experimental; TGI no soporta GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Estado | Licencia |
|---|---|---|---|---|
| mradermacher/Qwen3-8B-Uncensored-i1-GGUF (este repo) | 8.19B | GGUF | 0 descargas, 0 likes | no disponible |
| hletrd/Qwen3-8B-Uncensored (modelo base del repo) | ~8B | safetensors (probable) | no verificado | no disponible |
| Qwen/Qwen3-8B (original) | ~8B | safetensors, GGUF oficial | modelo popular | Qwen License (no verificado en esta consulta) |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada. La diferencia principal con el original Qwen3-8B es el ajuste uncensored y el formato de cuantizacion, no el tamano.

## Limitaciones y advertencias

- La model card no documenta la licencia; no se puede confirmar si el uso comercial esta permitido y conviene consultar la licencia del modelo base Qwen3 y del repo `hletrd/Qwen3-8B-Uncensored` antes de usarlo.
- El ajuste "uncensored" implica que el modelo puede generar contenido que el Qwen3 original rechazaria; existe riesgo legal y reputacional segun el contexto de uso.
- Al ser una cuantizacion (especialmente en variantes IQ2/Q2/Q3), la calidad puede degradarse notablemente respecto al modelo original de punto flotante; las variantes de 1-2 bits tienen riesgo alto de alucinacion y perdida de coherencia.
- Riesgo de alucinacion no documentado: no hay evaluaciones publicadas en el repo.
- Contexto soportado y multilinguismo no estan declarados en este repo; el modelo base Qwen3 soporta contexto largo (hasta 32k nativo), pero el comportamiento de las cuantizaciones agresivas en contextos largos no esta verificado.
- Repo con 0 descargas y 0 likes: no hay indicios de uso o validacion por parte de la comunidad; conviene evaluar antes de llevarlo a produccion.
- La cuantizacion se hizo con imatrix ponderado, lo que reduce pero no elimina la perdida de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-8B-Uncensored-i1-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Modelo original (referencia): https://huggingface.co/Qwen/Qwen3-8B
