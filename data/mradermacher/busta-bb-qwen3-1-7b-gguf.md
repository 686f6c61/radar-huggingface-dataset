# mradermacher/BUSTA-BB-Qwen3-1.7B-GGUF

## Resumen

BUSTA-BB-Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo BUSTA-BB-Qwen3-1.7B, desarrollado originalmente por The MITRE Corporation y distribuido en este formato por mradermacher. Se trata de un modelo de lenguaje de 1.720.574.976 parametros, construido sobre la base de Qwen3-1.7B y especializado en tareas de ingenieria inversa de binarios, analisis de codigo maquina x86-64 y razonamiento sobre bloques basicos (basic blocks) de programas. El modelo se ha afinado mediante GRPO (Group Relative Policy Optimization) sobre el dataset BUSTA-BB-Execution, lo que lo orienta a tareas de razonamiento de programas y recuperacion de estructuras de control a partir de binarios.

La relevancia de este modelo reside en su especializacion vertical: frente a modelos generalistas, BUSTA-BB-Qwen3-1.7B esta disenado para asistir en tareas de reversing, analisis de malware y comprension de codigo compilado, un nicho con pocas alternativas abiertas. Su tamano compacto (1.7B parametros) permite desplegarlo en hardware modesto, y su licencia Apache 2.0 facilita el uso comercial y la integracion en herramientas de analisis de seguridad.

Esta ficha se centra en la variante GGUF publicada por mradermacher, que ofrece 12 niveles de cuantizacion desde Q2_K (0.9 GB) hasta f16 (3.5 GB), ademas de una version alternativa con cuantizacion ponderada/imatrix disponible en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B), ajustada con GRPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base BUSTA-BB-Qwen3-1.7B parte de la arquitectura transformer de Qwen3-1.7B y se afina mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza las respuestas del modelo frente a un grupo de candidatos. El dataset de entrenamiento es BUSTA-BB-Execution, publicado por The MITRE Corporation, orientado a tareas de ejecucion y razonamiento sobre bloques basicos de binarios x86-64. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO mas alla del GRPO mencionado.

La especializacion del modelo se refleja en sus etiquetas: reverse-engineering, binary-analysis, x86-64, basic-block y program-reasoning. Esto sugiere que el ajuste se centro en tareas de recuperacion de estructuras de control, identificacion de patrones de compilacion y razonamiento sobre flujo de ejecucion a nivel de bloque basico. La cuantizacion GGUF la realiza mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf) con cuantizacion de tensores de salida, y ofrece tanto cuantizaciones estaticas como una variante i1 con imatrix ponderada.

## Capacidades

- Generacion de texto y razonamiento especializado en analisis de binarios y codigo maquina x86-64.
- Razonamiento sobre bloques basicos (basic blocks) y estructuras de control de programas compilados.
- Tareas de ingenieria inversa: interpretacion de fragmentos de codigo desensamblado y reconstruccion de logica de programa.
- Analisis de programas y asistencia en comprension de flujo de ejecucion.
- Soporte conversacional (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints (endpoints_compatible) para despliegue como servicio.
- Capacidades multilingues limitadas al ingles (language: en).
- No se ha documentado soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de malware: el modelo puede asistir en la interpretacion de fragmentos de binarios sospechosos, identificando patrones de bloques basicos y estructuras de control tipicas de rutinas maliciosas, gracias a su ajuste especifico sobre x86-64.
- Ingenieria inversa de software propietario: util para reconstruir la logica de funciones compiladas a partir de desensamblado, apoyando a analistas que necesitan comprender el flujo de ejecucion sin codigo fuente.
- Formacion en reversing: al ser un modelo compacto de 1.7B parametros, puede desplegarse localmente en entornos de aprendizaje para explicar conceptos de analisis de binarios y bloques basicos.
- Automatizacion de triaje de muestras: integrado en pipelines de analisis de seguridad, el modelo puede clasificar y resumir caracteristicas de ejecucion de binarios antes de la revision manual.
- Asistencia en herramientas de desensamblado: puede incorporarse como componente de explicacion en IDEs de reversing o visores de desensamblado, generando descripciones en lenguaje natural de bloques de codigo.
- Investigacion en razonamiento de programas: como modelo abierto con licencia Apache 2.0, sirve de base para experimentos academicos sobre comprension de codigo compilado y recuperacion de estructuras de control.
- Analisis de compatibilidad y binarios heredados: util para estudiar binarios x86-64 antiguos o sin documentacion, donde el modelo puede inferir la semantica de bloques basicos a partir de su representacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q2_K (0.9 GB de pesos) y hasta unos 2 GB con Q8_0 (1.9 GB), mas el overhead del contexto y del runtime.
- La version f16 (3.5 GB) requiere al menos 4 GB de VRAM o puede ejecutarse en CPU con llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias por el reducido tamano del modelo.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (1.7B) se espera una latencia baja en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Qwen3-1.7B-GGUF | 1.72B | no disponible | Reversing x86-64, basic blocks | Apache 2.0 | GGUF en HF |
| Qwen3-1.7B (base) | 1.7B | no disponible | Generico | Apache 2.0 | HF |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B (MoE) | no disponible | Generico sin censura | no disponible | GGUF en HF |

La comparativa directa con alternativas especializadas en reversing no esta disponible en la informacion proporcionada. Frente a Qwen3-1.7B, BUSTA-BB anade el ajuste GRPO sobre datos de ejecucion de binarios; frente a modelos mayores como Qwen3-30B-A3B, ofrece un coste de despliegue mucho menor a cambio de menor capacidad general.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles (language: en), por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Es un modelo especializado en binarios x86-64; su rendimiento en otras arquitecturas (ARM, RISC-V) o en tareas genericas de lenguaje puede ser limitado.
- Riesgo de alucinacion en la interpretacion de codigo maquina: las descripciones de bloques basicos o flujos de ejecucion pueden ser plausibles pero incorrectas, por lo que requieren validacion humana.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset subyacente pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Al ser una cuantizacion GGUF, las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de razonamiento; se recomienda Q4_K_M o superior para tareas de analisis.
- No se ha documentado soporte de tool calling ni de agentes multi-paso, lo que limita su integracion en pipelines automatizados complejos sin capas adicionales.
- La fecha de creacion del repositorio (2026-12-09) y la ausencia de likes y benchmarks publicos sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BUSTA-BB-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/BUSTA-BB-Qwen3-1.7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#BUSTA-BB-Qwen3-1.7B-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
