# MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct es un checkpoint derivado de Qwen/Qwen4-35B-A3B, un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen y adaptado por MubitLabs. La intervencion consiste en una poda fisica del 50% de los expertos enrutados en cada capa MoE (de 256 a 128 expertos por capa), acompanada de la eliminacion de los tensores de prediccion multi-token (MTP) no utilizados, sin ningun tipo de entrenamiento por gradiente (zero-train). El resultado es un modelo mas pequeno que conserva el 100% de la precision del modelo base en tareas de programacion y ciberseguridad.

El modelo resuelve un problema concreto de coste de despliegue: el checkpoint original en BF16 ocupa 113,65 GB, lo que exige multiples aceleradores de gama alta. Tras la poda, el modelo ocupa 79,7 GB en BF16 y aproximadamente 39,8 GB en FP8, e incluso puede ejecutarse con unos 19,4 GB de VRAM en GPU si la tabla N-gram de capa 2 (40,96 GB) se mantiene en RAM del host. Esto permite desplegarlo en una unica GPU de 48 GB o, en la configuracion optimizada, en una GPU de consumo de 24 GB.

La relevancia actual del checkpoint reside en que demuestra que una poda guiada por dominio, con compensacion de sesgo integrada en los pesos, puede preservar capacidades especializadas (codigo y seguridad) sin reentrenamiento, a costa de degradar el conocimiento general fuera de dominio. Es un ejemplo practico de especializacion por recorte estructural para entornos de produccion con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text, tipo qwen4_moe |
| Parametros totales | 39.848.023.955 (~39,8 mil millones) |
| Parametros activos | no disponible (el nombre indica ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 mencionados en la model card; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con capas Mixture-of-Experts que originalmente contiene 256 expertos enrutados por capa, ademas de un modulo visual (model.visual.*) que se preserva integro (0,89 GB) para mantener la compatibilidad multimodal image-text-to-text. MubitLabs aplica una poda fisica que reduce a 128 expertos por capa, elimina los tensores mtp.* (con mtp_num_hidden_layers = 0) y conserva la compensacion de sesgo integrada directamente en shared_expert.down_proj.weight, sin hooks en tiempo de ejecucion. El proceso no incluye entrenamiento por gradiente: es un recorte estructural puro con calibracion sobre conjuntos disjuntos de prompts de programacion y seguridad (n = 48).

La seleccion de expertos a eliminar se guia por dominio (CodeSec), lo que explica el comportamiento observado: retencion del 100% en codigo y seguridad (85,42% frente a 85,42% del base) y un KL medio de 0,5020, inferior al 1,0304 de una poda generica calibrada con C4. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo RLHF o DPO, ya que la model card del derivado no los detalla.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de problemas de programacion y ciberseguridad, dominio para el que fue podado especificamente.
- Capacidades multimodales image-text-to-text heredadas del modelo base, con el modulo visual preservado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking o etiquetas think: no mencionado en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) y carga nativa con transformers >= 5.27 y trust_remote_code=False.

## Casos de uso

- Asistente de revision de codigo en CI/CD: el modelo conserva el 100% de la precision del base en tareas de codigo, por lo que puede integrarse en pipelines que analizan pull requests y detectan patrones inseguros sin sacrificar calidad respecto al modelo completo.
- Analisis de vulnerabilidades y CTI: dado su rendimiento en ciberseguridad (85,42% en el conjunto CodeSec), es adecuado para triaje de alertas, clasificacion de indicadores de compromiso y resumen de informes de amenazas.
- Generacion de parches y explicaciones de fallos de seguridad: puede redactar descripciones tecnicas de vulnerabilidades y proponer correcciones sobre fragmentos de codigo, aprovechando su especializacion.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: manteniendo la tabla N-gram en RAM del host, el modelo en FP8 ocupa unos 19,4 GB de VRAM, lo que permite inferencia local para equipos de seguridad sin infraestructura de centro de datos.
- Servicio interno de asistencia a desarrolladores: al caber en una GPU de 48 GB en FP8 (39,8 GB), puede servir como backend de un chatbot de ayuda a programacion para un equipo pequeno.
- Procesamiento de documentacion tecnica con imagenes: gracias al modulo visual preservado, puede responder preguntas sobre diagramas de arquitectura o capturas de paneles de monitorizacion incluidos en tickets.
- Evaluacion comparativa de estrategias de poda: util como referencia reproducible para investigar el equilibrio entre retencion de dominio y degradacion de conocimiento general en modelos MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (1x NVIDIA H200, BF16, trust_remote_code=False; conjuntos disjuntos de n = 48 por dominio):

| Modelo | Expertos/capa | BF16 (GB) | FP8 est. (GB) | FP8 con N-gram en CPU (GB) | Code & Security (n=48) | GPQA STEM (n=48) | MMLU general (n=48) | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base completo) | 256 | 113,65 | 56,82 | 36,34 | 85,42% (1,000x) | 77,08% (1,000x) | 64,58% (1,000x) | 0,0000 |
| Poda generica con calibracion C4 (50%) | 128 | 79,7 | 39,8 | 19,4 | 72,92% (0,854x) | 56,25% (0,730x) | 62,50% (0,968x) | 1,0304 |
| Recorte puro de dominio (50%, sin compensacion) | 128 | 79,7 | 39,8 | 19,4 | 83,33% (0,976x) | 47,92% (0,622x) | 47,92% (0,742x) | 0,4914 |
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct | 128 | 79,7 | 39,8 | 19,4 | 85,42% (1,000x) | 52,08% (0,676x) | 47,92% (0,742x) | 0,5020 |

## Requisitos de hardware

- VRAM estimada: ~39,8 GB en FP8 para el modelo completo en GPU; ~19,4 GB en FP8 si la tabla N-gram de capa 2 (40,96 GB) reside en RAM del host; 79,7 GB en BF16.
- GPU recomendadas: NVIDIA H200 (usada en la evaluacion del autor), GPU de 48 GB para FP8 completo; GPU de 24 GB para la configuracion con N-gram en CPU.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 4090 en la configuracion FP8 con tabla N-gram en RAM del host.
- Opciones de despliegue: transformers >= 5.27 (carga nativa con trust_remote_code=False); el autor menciona compatibilidad con motores de serving, pero no detalla vLLM, llama.cpp, Ollama o TGI de forma explicita.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos/capa | Contexto | Code & Security | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct | ~39,8B | 128 | no disponible | 85,42% | 47,92% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B segun model card | 256 | no disponible | 85,42% | 64,58% | Apache 2.0 | Hugging Face |
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct | no disponible | no disponible | no disponible | 91,67% | 64,58% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Compromiso de dominio declarado por el autor: la retencion del 100% en codigo y seguridad se logra a costa de conocimiento general (GPQA STEM cae de 77,08% a 52,08%; MMLU general de 64,58% a 47,92%).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la degradacion en conocimiento general fuera de dominio puede aumentar errores en preguntas de cultura general o ciencia.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la model card del derivado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las consideraciones de la model card del modelo base.
- Caveat de produccion: la tabla N-gram de 40,96 GB debe residir en RAM del host para alcanzar los 19,4 GB de VRAM; sin esa optimizacion se requieren ~39,8 GB en FP8.
- Los tensores MTP estan eliminados (mtp_num_hidden_layers = 0), por lo que no se dispone de decodificacion especulativa basada en MTP.
- Los benchmarks publicados usan n = 48 por dominio, un tamano muestral reducido que limita la significacion estadistica de las diferencias.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante al 25%: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct
