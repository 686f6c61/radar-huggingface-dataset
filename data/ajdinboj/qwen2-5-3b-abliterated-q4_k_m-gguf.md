# Ajdinboj/qwen2.5-3b-abliterated-Q4_K_M-GGUF

## Resumen
Ajdinboj/qwen2.5-3b-abliterated-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo Ajdinboj/qwen2.5-3b-abliterated, un derivado de la familia Qwen2.5 de 3.000 millones de parametros sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para reducir las restricciones de contenido del modelo original. El repositorio ha sido generado con la herramienta GGUF-my-repo de ggml.ai a partir de llama.cpp, con cuantizacion Q4_K_M.

El modelo esta pensado para ejecucion local en hardware modesto mediante llama.cpp: el repositorio ocupa 1,9 GB y los pesos completos declarados en los metadatos del Hub son 3.085.938.688 parametros. La ficha del autor no documenta licencia, idiomas, arquitectura ni datos de entrenamiento, por lo que gran parte de las especificaciones se marcan como no disponibles.

Su relevancia es limitada pero practica: ofrece una alternativa de 3B cuantizada a 4 bits, ejecutable en CPU o en GPU de consumo, para quienes necesitan un asistente conversacional sin filtros de contenido y con requisitos de memoria muy bajos. Al tratarse de un derivado comunitario sin evaluacion publicada, debe tratarse como un artefacto experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5; detalles no disponibles) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base declarado es Ajdinboj/qwen2.5-3b-abliterated, un derivado de Qwen2.5-3B. La arquitectura subyacente de Qwen2.5 es un transformer decoder-only con atencion por ventanas deslizantes y RoPE, pero la model card de este repositorio no aporta detalles propios: no indica numero de capas, dimensiones de atencion, tamano de vocabulario ni configuracion de entrenamiento.

El proceso de abliteration consiste en identificar la direccion en el espacio de activaciones responsable del rechazo y ortogonalizar los pesos contra ella, de modo que el modelo pierda la tendencia a negarse a responder. No se documenta que datos se usaron para calcular esa direccion, ni si hubo ajuste fino posterior, RLHF o DPO. Tampoco se documenta el dataset de entrenamiento del modelo base ni el numero de tokens. La unica transformacion conocida es la cuantizacion a GGUF Q4_K_M mediante llama.cpp y el espacio GGUF-my-repo de ggml.ai.

## Capacidades
- Generacion de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento y generacion de codigo y matematicas basicas, heredados de Qwen2.5-3B (no verificados en este derivado).
- Respuestas sin las restricciones de rechazo tipicas del modelo original, al haber sido sometido a abliteration.
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con llama.cpp via CLI o servidor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Prototipado local en portatiles: con 1,9 GB de pesos Q4_K_M, el modelo se ejecuta en CPU via `llama-cli` o `llama-server`, lo que permite probar un asistente conversacional sin GPU dedicada.
- Experimentacion academica con tecnicas de abliteration: sirve como punto de partida para estudiar como la eliminacion de direcciones de rechazo afecta a la calidad y a la seguridad de las respuestas en modelos de 3B.
- Generacion de texto creativo sin filtros: el modelo puede usarse para redaccion de ficcion o guiones donde el modelo original rechazaria ciertos temas, siempre que el usuario asuma la responsabilidad legal y etica del contenido.
- Asistente personal offline en entornos sin conexion: al no requerir API externa, puede integrarse en aplicaciones de escritorio o scripts que necesiten respuestas de chat con baja latencia en hardware modesto.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir el impacto de Q4_K_M frente a otras cuantizaciones del mismo modelo base en tareas de generacion.
- Base para ajuste fino ligero: al ser un modelo de 3B, puede servir como punto de partida para LoRA/QLoRA en tareas especificas, aunque la ausencia de licencia documentada obliga a verificar los terminos antes de cualquier uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB con Q4_K_M (1,9 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650 (4 GB), RTX 3050, RTX 4060 o superiores; tambien en Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del contexto configurado (el ejemplo de la model card usa 2048 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ajdinboj/qwen2.5-3b-abliterated-Q4_K_M-GGUF | 3,09B | no disponible | no disponible | GGUF Q4_K_M | Hub (0 descargas) |
| Qwen2.5-3B-Instruct | 3,09B | 32K (segun ficha oficial) | Qwen Research License | safetensors, GGUF | Hub oficial |
| Llama-3.2-3B-Instruct | 3,21B | 128K (segun ficha oficial) | Llama 3.2 Community License | safetensors, GGUF | Hub oficial |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun ficha oficial) | MIT | safetensors, GGUF | Hub oficial |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados para este derivado. Frente a los modelos oficiales, este repositorio carece de licencia declarada, lo que impide confirmar si el uso comercial es posible.

## Limitaciones y advertencias
- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no debe desplegarse en aplicaciones orientadas al publico sin filtros adicionales.
- No hay licencia documentada en el repositorio; el uso comercial queda en una situacion juridica incierta y debe verificarse con el autor y con la licencia del modelo base Qwen2.5.
- No se han publicado evaluaciones de calidad; la abliteration puede degradar el rendimiento en tareas de razonamiento y seguir instrucciones.
- Riesgo de alucinacion propio de un modelo de 3B, agravado por la falta de benchmarks.
- El contexto efectivo no esta documentado; el ejemplo de la model card usa 2048 tokens, muy por debajo de los 32K del Qwen2.5-3B original.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento en castellano.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha: sin evidencia de uso ni mantenimiento.
- El proceso de cuantizacion Q4_K_M introduce perdida de precision adicional respecto al modelo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Ajdinboj/qwen2.5-3b-abliterated-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Ajdinboj/qwen2.5-3b-abliterated
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama.cpp: https://github.com/ggerganov/llama.cpp
