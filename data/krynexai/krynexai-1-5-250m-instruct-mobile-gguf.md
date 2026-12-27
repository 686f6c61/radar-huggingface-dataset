# KrynexAI/KrynexAI-1.5-250M-Instruct-Mobile-GGUF

## Resumen

KrynexAI-1.5-250M-Instruct-Mobile-GGUF es un modelo de lenguaje de pequeno tamano (SLM) de 250 millones de parametros, desarrollado por KrynexAI y publicado en Hugging Face bajo la familia KrynexAI 1.5. Se trata de un modelo causal con arquitectura Llama (32 capas, hidden size 768, atencion con 12 cabezas y GQA con 4 cabezas KV) afinado para instrucciones y conversacion, con una ventana de contexto de 2.048 tokens. Su modelo base declarado es SupraLabs/Supra2.1-Ultra.

El modelo esta pensado para ejecucion en dispositivo (on-device / edge AI) y para entornos con recursos limitados. Segun la model card, fue entrenado con aproximadamente 40,4 mil millones de tokens sobre una unica GPU A100 SXM y distribuye pesos en formato GGUF, lo que facilita su despliegue con llama.cpp, Ollama y otros runtimes de inferencia local. Los idiomas declarados son ingles, frances y chino.

Su relevancia actual reside en que cubre el nicho de modelos muy pequenos con licencia Apache 2.0, cuantizables y orientados a dispositivos con poca VRAM o incluso CPU, aunque sus metricas publicadas indican un rendimiento moderado-bajo en tareas de razonamiento, por lo que debe evaluarse con cautela frente a alternativas de mayor tamano o de la misma categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (causal LM, SwiGLU MLP, GQA, RoPE) |
| Parametros totales | ~250M (229.688.064 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en GGUF; bfloat16 en el modelo base) |
| Idiomas soportados | en, fr, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (modelo base/original) |

Detalles arquitectonicos adicionales de la model card: 32 capas, hidden size 768, intermediate size (MLP) 1920, 12 cabezas de atencion con head dim 64, 4 cabezas KV (GQA), vocabulario de 49.152 tokens, RoPE theta 10.000, embeddings atados (tied embeddings), activacion SiLU con MLP SwiGLU, precision bfloat16.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal tipo Llama, con 32 capas, atencion con GQA (4 cabezas KV sobre 12 cabezas de consulta) y MLP SwiGLU con tamano intermedio de 1920. Los embeddings estan atados y el vocabulario es de 49.152 tokens. No emplea tecnicas hibridas (no es SSM ni MoE), y no se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

Segun la model card, fue entrenado con aproximadamente 40,4 mil millones de tokens sobre una unica A100 SXM. Los datasets declarados son KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua, KrynexLabs/KrynexAI-Dataset-Mini-Top1 y KrynexLabs/KrynexAI-Dataset-Flash-Instruction. El proceso de alineacion declarado se limita a la denominacion "Instruct" y al dataset de instrucciones; no se especifica si hubo RLHF, DPO u otras tecnicas de preferencia. El modelo base declarado es SupraLabs/Supra2.1-Ultra. No hay informacion disponible sobre la composicion detallada del dataset, las fases de entrenamiento ni la mezcla de idiomas.

## Capacidades

- Generacion de texto autoregresiva y completado de secuencias.
- Afinado para seguir instrucciones ("Instruct") y para uso conversacional de un turno corto.
- Conversacion multi-turno limitada a una ventana de 2.048 tokens.
- Capacidad multilingue limitada a ingles, frances y chino segun los metadatos.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible / no documentadas.
- Capacidad de vision, audio o multimodal: no disponible.
- Modo de razonamiento ("thinking"): no disponible.
- Tamano reducido (250M) orientado a ejecucion en dispositivo con poca memoria y cuantizacion GGUF.

## Casos de uso

- Autocompletado y generacion de texto en aplicaciones moviles o edge: el modelo cabe en dispositivos con memoria reducida y soporta GGUF, lo que permite inferencia local sin conexion. Adecuado por su tamano y licencia permisiva.
- Clasificacion y enrutado ligero de texto en pipelines: como modelo pequeno, puede usarse para etiquetar, resumir frases cortas o filtrar contenido antes de pasar a un modelo mayor, reduciendo costes de inferencia.
- Asistentes conversacionales basicos en dispositivos: con 2.048 tokens de contexto puede gestionar dialogos cortos de soporte o FAQ en ingles, frances o chino, siempre que las expectativas de calidad sean modestas.
- Prototipado rapido y pruebas de integracion: su compatibilidad con transformers y GGUF permite validar pipelines de inferencia y despliegue en local con muy poca VRAM antes de escalar a modelos mayores.
- Educacion y demos de IA en entornos con hardware limitado: suitable para talleres y demostraciones en CPU o GPUs de gama baja, al ser un modelo Apache 2.0 redistribuible.
- Generacion de contenido corto en aplicaciones de escritorio: textos de relleno, suggestions, microcopy o resumenes breves en entornos sin acceso a la nube.
- Experimentacion en investigacion sobre destilacion o fine-tuning ligero: como modelo base de 250M con arquitectura Llama estandar, sirve para estudiar tecnicas de ajuste eficiente en hardware modesto.

## Benchmarks y rendimiento

La model card publica los siguientes resultados (0-shot, salvo indicacion):

| Benchmark | Shots | acc | acc_norm | Random |
|---|---|---|---|---|
| HellaSwag | 0 | 31.64 | 37.18 | 25.0 |
| PIQA | 0 | 65.78 | 64.91 | 50.0 |
| ARC-Easy | 0 | 57.11 | 50.46 | 25.0 |
| ARC-Challenge | 0 | 25.00 | 26.28 | 25.0 |
| Arithmark-v3 | 0 | 38.00 | 38.20 | - |
| Open SLM Leaderboard II | - | 20.64 | - | - |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~250M parametros en bfloat16 el modelo ocupa aproximadamente 0,5 GB de pesos; en GGUF cuantizado (4-bit) la huella puede reducirse a unos cientos de MB, aunque no se detallan los tamanos de cuantizacion disponibles.
- GPU recomendadas: por tamano, cualquier GPU moderna es suficiente; el modelo se entrena en la model card sobre una A100 SXM, pero para inferencia bastan GPUs consumer.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3090, RTX 4090, RTX 3060, e incluso GPUs integradas o CPU), condicionado a que el runtime soporte el formato GGUF.
- Opciones de despliegue: transformers (bfloat16, segun el ejemplo de la model card), llama.cpp y formatos GGUF (por la variante Mobile-GGUF); Ollama, vLLM y TGI no se mencionan explicitamente, aunque la compatibilidad con ecosistema transformers es probable.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan datos comparativos directos en la informacion disponible. A modo de referencia de categoria (modelos de ~250-300M de parametros y contexto ~2K, orientados a edge/on-device), se puede comparar con modelos de la familia SmolLM o Qwen2 de tamano similar, si bien no hay metricas del modelo en estudio que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI-1.5-250M-Instruct-Mobile-GGUF | ~250M | 2.048 | Apache 2.0 | Hugging Face (GGUF) |
| Modelos SLM ~250-300M de referencia | ~250-300M | no disponible | variable | Hugging Face |
| Modelos de mayor tamano (~1B) | ~1B | mayor | variable | Hugging Face |

Comparativa detallada de rendimiento: no disponible.

## Limitaciones y advertencias

- Rendimiento moderado: los benchmarks publicados (HellaSwag 37,18 acc_norm; ARC-Challenge 26,28 acc_norm, apenas por encima del azar; PIQA 64,91) indican capacidad de razonamiento limitada, propia del tamano.
- Sesgos conocidos: no documentados, pero el entrenamiento con datos multilingues de origen diverso puede introducir sesgos no evaluados.
- Riesgo de alucinacion: alto en un modelo de 250M, especialmente en preguntas factuales o generaciones largas; no debe usarse como fuente de verdad.
- Limitaciones de contexto: 2.048 tokens es una ventana corta que restringe dialogos largos, resumenes extensos y tareas de razonamiento multi-paso.
- Limitaciones de idioma: solo se declaran en, fr y zh; el espanol no esta soportado oficialmente, por lo que el rendimiento en castellano puede ser deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion manteniendo atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: poca documentacion sobre cuantizaciones disponibles, ausencia de datos de latencia/throughput y de evaluacion de seguridad; conviene validar en el caso de uso concreto antes de desplegar.
- La model card menciona un checkpoint alternativo ("KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile") en el ejemplo de codigo, distinto del ID del repositorio GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.5-250M-Instruct-Mobile-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua
- Dataset: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Mini-Top1
- Dataset: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Flash-Instruction
- Paper, blog, repositorio adicional o demo: no disponible.
