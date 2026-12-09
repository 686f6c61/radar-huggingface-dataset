# mradermacher/Undo-able-4B-GGUF

## Resumen

Undo-able-4B es un modelo de lenguaje de 4.022 millones de parametros (4B) desarrollado por el usuario aymous y publicado originalmente en Hugging Face como `aymous/Undo-able-4B`. La version aqui descrita es una cuantizacion GGUF estatica realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo esta disenado especificamente para tareas de agentes, uso de herramientas (tool-use) y seguridad, y se enmarca en la competicion "White Circle Halo" (white-circle-halo-competition).

El modelo parte de un ajuste fino supervisado (SFT) sobre el dataset `aymous/Undo-able-sft` y un posterior entrenamiento con GRPO (Group Relative Policy Optimization) sobre el pool `aymous/undoable-grpo-pool-s4000`, una tecnica de RL que optimiza recompensas sin necesidad de un modelo critico separado. Esta orientado a mejorar la capacidad del modelo para reconocer cuando debe deshacer o revertir acciones, lo que lo hace relevante para entornos agenticos donde la correccion de errores y la seguridad operacional son criticas.

Con 4B de parametros y licencia Apache 2.0, el modelo se posiciona como una opcion ligera y permisiva para despliegues en produccion donde se requiere un agente capaz de operar con herramientas y mantener comportamientos seguros. La cuantizacion GGUF facilita su integracion en pipelines locales y en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), no se detalla variante especifica |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer decoder-only de 4B parametros. El modelo base `aymous/Undo-able-4B` fue entrenado en dos fases: primero un ajuste fino supervisado (SFT) sobre el dataset `aymous/Undo-able-sft`, y despues un entrenamiento con GRPO sobre el pool `aymous/undoable-grpo-pool-s4000`. GRPO es una variante de optimizacion por politica proximal que estima la ventaja relativa dentro de un grupo de respuestas muestreadas, eliminando la necesidad de un modelo critico separado y reduciendo el coste computacional del RL.

El enfasis del entrenamiento en tareas de "deshacer" (undo) y seguridad sugiere que el modelo fue optimizado para reconocer acciones erroneas y revertirlas, una capacidad poco comun en modelos de este tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas (tool calling / function calling), segun los tags del modelo.
- Capacidades agenticas y razonamiento multi-paso, orientadas a entornos donde el agente debe ejecutar y revertir acciones.
- Comportamiento orientado a seguridad: el modelo esta entrenado para identificar y deshacer acciones potencialmente erroneas.
- Entrenamiento con GRPO para alineacion con recompensas en tareas de agente.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se dispone de informacion sobre modo thinking, vision ni audio.

## Casos de uso

- Agentes de automatizacion con capacidad de rollback: el modelo puede ejecutar acciones sobre sistemas externos y, gracias a su entrenamiento en "undo", revertir cambios cuando detecta un error, lo que lo hace adecuado para pipelines de automatizacion con necesidad de recuperacion ante fallos.
- Integracion en asistentes de codigo con tool calling: puede invocar funciones y APIs en entornos de desarrollo, y su enfasis en seguridad reduce el riesgo de ejecutar comandos destructivos sin confirmacion.
- Sistemas de atencion al cliente con escalado seguro: el modelo puede gestionar conversaciones multi-turno en ingles y reconocer cuando una respuesta o accion debe retractarse, mejorando la coherencia en interacciones largas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,6 GB) y Q5_K_M (3,0 GB) permiten ejecutar el modelo en GPUs de consumo como RTX 3060 o RTX 4060, lo que facilita prototipado local de agentes.
- Evaluacion de seguridad en agentes: util como modelo de referencia para investigar comportamientos de undo y recuperacion en entornos controlados, dado su entrenamiento especifico con GRPO en tareas de seguridad.
- Pipelines de CI/CD con validacion automatica: puede integrarse como agente que ejecuta pasos de build y revierte cambios ante fallos, aprovechando su capacidad de tool calling y su orientacion a la correccion de errores.
- Investigacion en RL aplicado a agentes: el modelo y sus datasets asociados (`Undo-able-sft`, `undoable-grpo-pool-s4000`, `Undo-able-eval`) sirven como base reproducible para estudiar GRPO en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB.
- GPU recomendadas: para Q4_K_M o Q5_K_M basta una RTX 3060 (12 GB) o RTX 4060 (8 GB); para f16 se recomienda una RTX 4090 (24 GB) o A100/H100 si se busca maximo throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 6 GB o mas usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para los pesos originales en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Undo-able-4B (este) | 4B | no disponible | Apache 2.0 | GGUF, safetensors | Enfocado en agentes, tool-use y undo |
| Qwen2.5-3B-Instruct | 3B | 32K | Apache 2.0 | safetensors, GGUF | Modelo generalista con buen soporte de tool calling |
| Llama-3.2-3B-Instruct | 3B | 128K | Llama 3.2 Community | safetensors, GGUF | Modelo generalista multilingue, licencia restrictiva |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | Modelo generalista con buen rendimiento en razonamiento |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento comparativo para Undo-able-4B.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos; al ser un modelo entrenado principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de ese dominio.
- Riesgo de alucinacion: como todo modelo de 4B, presenta riesgo de generar contenido incorrecto, especialmente en tareas de razonamiento complejo o contextos largos.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles; la longitud de contexto no esta documentada, lo que impide garantizar su comportamiento en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero se recomienda verificar la procedencia de los datasets de entrenamiento para descartar obligaciones adicionales.
- Caveat para produccion: el modelo esta orientado a tareas de agente y undo, pero no se han publicado evaluaciones independientes; se recomienda validacion exhaustiva antes de desplegarlo en entornos criticos.
- La cuantizacion GGUF estatica puede degradar la calidad respecto a los pesos originales, especialmente en cuantizaciones Q2 y Q3.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Undo-able-4B-GGUF
- Modelo base: https://huggingface.co/aymous/Undo-able-4B
- Dataset SFT: https://huggingface.co/datasets/aymous/Undo-able-sft
- Dataset GRPO: https://huggingface.co/datasets/aymous/undoable-grpo-pool-s4000
- Dataset de evaluacion: https://huggingface.co/datasets/aymous/Undo-able-eval
- Pagina de conveniencia de cuantizaciones: https://hf.tst.eu/model#Undo-able-4B-GGUF
- FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
