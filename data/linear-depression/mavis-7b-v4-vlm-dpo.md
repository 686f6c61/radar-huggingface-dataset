# linear-depression/Mavis-7B-v4-VLM-DPO

## Resumen

Mavis-7B-v4-VLM-DPO es un ajuste fino (post-training) de Qwen/Qwen2.5-Coder-7B-Instruct, publicado por el usuario linear-depression, orientado a la generacion de codigo ejecutable en Manim Community Edition (Manim CE >= 0.18) para animaciones matematicas y STEM. El modelo resuelve un problema concreto: que un modelo de 7B parametros genere escenas Manim autocontenidas, ejecutables y visualmente limpias, sin requerir hardware de gran escala.

Se trata de un transformer (familia Qwen2) de 7B parametros entrenado en dos etapas: un LoRA SFT curado por verificador y VLM, seguido de un DPO LoRA guiado por un modelo de vision (Qwen2.5-VL-7B-Instruct). Es relevante porque demuestra que el ajuste fino con recompensa visual y verificacion determinista de ejecucion mejora sustancialmente la tasa de exito de renderizado frente al modelo base, y porque se publica con licencia Apache 2.0 y pesos en safetensors, accesibles en consumer hardware.

La ficha se centra en el checkpoint v4-VLM-DPO, aunque la model card describe la familia Mavis con dos variantes recomendadas (v5.1-VLM-GRPO y v4-VLM-DPO). El contexto maximo no se explicita en la informacion disponible; el modelo base Qwen2.5-Coder-7B-Instruct tiene una ventana nativa de 32K tokens segun la documentacion conocida de Qwen, pero la model card no lo confirma para este ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2), ajuste LoRA sobre Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B (segun nombre y modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (hereda el modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (~4.7 GB, mencionado en quickstart); safetensors en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-Coder-7B-Instruct aplicando primero un LoRA SFT (r=32, alpha=64, 2 epochs, lr=1e-4). El dataset combina repositorios publicos verificados de Manim CE (generaleoley/manim-codegen, split de entrenamiento de SuienR/ManimBench-v1, nabin2004/manim-sft y generative-manim/generative-manim-human-feedback, con 891 filas verificadas) junto con escenas sintetizadas de "API mastery" y STEM de posgrado, filtradas mediante un verificador de geometria Cairo en ejecucion headless y por Qwen/Qwen2.5-VL-7B-Instruct, ademas de trayectorias de autorreparacion con trazas de error.

La segunda etapa, correspondiente al checkpoint v4-VLM-DPO, realiza un DPO on-policy de 1 epoch con LoRA (r=16, alpha=32, beta=0.1, lr=3e-6), usando Qwen2.5-VL-7B-Instruct para puntuar hojas de contacto 2x2 de keyframes. La variante hermana v5.1-VLM-GRPO emplea GRPO online (45 pasos, 4 prompts x 6 rollouts = 1.080 rollouts en vivo, lr=5e-6, KL Schulman k3 con beta=0.03) con el VLM dentro del bucle de recompensa. El modelo v4-VLM-DPO no emplea decodificacion especulativa ni atencion lineal; se apoya en la arquitectura estandar de Qwen2.

## Capacidades

- Generacion de codigo Python para Manim Community Edition (>= 0.18) con escenas autocontenidas de una unica clase `Scene`.
- Generacion de animaciones matematicas y STEM (matrices, integrales, sumas de Riemann, teoremas).
- Reparacion de codigo tras errores de ejecucion (multi-turn traceback self-repair; la model card indica +7% a +16% en exito de render con un reintento de ejecucion).
- Cuidado del encuadre 16:9 y de la legibilidad (control de clipping y solapamiento de texto).
- Generacion de texto y conversacion en ingles con formato de chat.
- Hereda capacidades generales de generacion de codigo y conversacion del modelo base Qwen2.5-Coder-7B-Instruct.
- No dispone de vision nativa ni de tool calling explicitado en la model card; las etiquetas think no aparecen mencionadas.

## Casos de uso

- Aprendizaje de matematicas con animaciones: el modelo genera escenas Manim ejecutables que ilustran conceptos (por ejemplo, sumas de Riemann o transformaciones lineales) y que el docente renderiza a MP4 para clase.
- Generacion automatica de contenido STEM en plataformas educativas: a partir de un enunciado de teorema, el modelo produce codigo Manim que se valida con el verificador de ejecucion antes de publicarse.
- Pipeline de produccion de video divulgativo: integrado con un back-end que ejecuta Manim headless y reintenta con feedback de traza en caso de fallo, aumenta la tasa de render exitoso.
- Investigacion en post-training y RLVR: el checkpoint sirve como punto de comparacion frente a v5.1-VLM-GRPO para estudiar recompensas visuales y DPO en tareas de codigo verificable.
- Reparacion iterativa de escenas defectuosas: el modelo puede recibir el traceback de un error de render y corregir el codigo (capacidad de autorreparacion entrenada).
- Creacion de demos interactivas en notebooks: el usuario solicita una escena y la renderiza localmente con `manim` para prototipar visualizaciones rapidas.
- Evaluacion de agentes de codigo que combinen generacion y verificacion determinista mediante bounding-box y comprobaciones de geometria.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 90 prompts held-out (50 de SuienR/ManimBench-v1 y 40 de TIGER-Lab/TheoremExplainBench), con evaluacion determinista de ejecucion Manim CE y geometria 2D, mas puntuacion VLM en hojas de contacto 2x2:

| Modelo | Single-Shot Pass@1 | Single-Shot Layout | 1-Retry Pass@1 | 1-Retry Layout | ManimBench (1-Retry) | TheoremExplain (1-Retry) | Avg Objects | VLM Visual (/5) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Qwen2.5-Coder-7B-Instruct (Base) | 55,6% | 31,1% | — | — | 54,0%* | 57,5%* | — | — |
| Mavis-7B-v4-SFT | 67,8% | 42,2% | 75,6% | 51,1% | 74,0% | 77,5% | 5,8 | 3,62 (lay 4,14) |
| Mavis-7B-v4-VLM-DPO (este modelo) | 61,1% | 42,2% | 77,8% | 52,2% | 74,0% | 82,5% | 5,6 | 3,56 (lay 4,19) |
| Mavis-7B-v5-GRPO (ablacion sin VLM) | 65,6% | 40,0% | 78,9% | 50,0% | 80,0% | 77,5% | 4,9 (hacked) | 3,52 (lay 4,05) |
| Mavis-7B-v5.1-VLM-GRPO | 68,9% | 44,4% | 75,6% | 52,2% | 72,0% | 80,0% | 6,2 (7,2 R1) | 3,68 (lay 4,32) |

Base 7B evaluado solo single-shot. Decodificacion recomendada: temperature=0.0, repetition_penalty=1.05, max_new_tokens=3200. Nota de metodologia: TheoremExplainBench se puntua via verificador deterministico y auditoria local de hojas de contacto con Qwen2.5-VL-7B, no con la rubrica original de video narrado.

## Requisitos de hardware

- Inferencia en bf16: el tamano del repo es de 15,2 GB; se recomienda GPU con al menos 16 GB de VRAM (p. ej. RTX 4090, A100 40GB, H100) para cargar los pesos completos.
- Cuantizacion GGUF Q4_K_M: la model card indica ~4,7 GB, apta para GPU consumer de 8 GB o CPU, ejecutable con Ollama.
- GPU recomendadas: RTX 4090 (bf16 o Q4), A100/H100 para lotes grandes; consumer GPU de 8-12 GB con cuantizacion Q4 en llama.cpp/Ollama.
- Frameworks de despliegue: Hugging Face Transformers (`AutoModelForCausalLM`), Ollama (ejemplo con `Modelfile` y GGUF Q4_K_M), llama.cpp, vLLM y TGI como alternativas estandar (no citados explicitamente en la model card salvo Ollama y Transformers).
- Latencia y throughput: no disponible. El coste adicional relevante es la ejecucion de Manim CE con LaTeX (`pdflatex`/`dvisvgm`) para renderizar las escenas, que ocurre fuera del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Datos clave | Licencia |
| :--- | :---: | :---: | :--- | :--- | :---: |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible en la model card | Generacion de codigo general | Single-shot 55,6% Pass@1 en Manim | Apache 2.0 |
| Mavis-7B-v4-SFT | 7B | no disponible | SFT Manim CE | 67,8% single-shot, 75,6% 1-retry | Apache 2.0 |
| Mavis-7B-v4-VLM-DPO | 7B | no disponible | DPO guiado por VLM | 61,1% single-shot, 77,8% 1-retry | Apache 2.0 |
| Mavis-7B-v5.1-VLM-GRPO | 7B | no disponible | GRPO con VLM en recompensa | 68,9% single-shot, 75,6% 1-retry | Apache 2.0 |

La comparativa con modelos externos de Manim (no miembros de la familia Mavis) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles (tag `en`); no se declara soporte multilingue.
- Esta orientado exclusivamente a Manim Community Edition >= 0.18; no se garantiza compatibilidad con ManimGL ni con otras librerias de animacion.
- Las escenas que usan `MathTex`/`Tex` requieren una instalacion local de LaTeX (`pdflatex`/`dvisvgm`) para renderizar.
- La generacion en un solo intento puede fallar (61,1% Pass@1 en la evaluacion); se recomienda emparejar con un reintento automatico basado en traceback (+7% a +16% en exito de render).
- Riesgo de alucinacion en APIs poco frecuentes de Manim y de codigo que no compila; el verificador de ejecucion mitiga pero no elimina este riesgo.
- Sesgos generales heredados del modelo base Qwen2.5-Coder-7B-Instruct; no se documentan evaluaciones de sesgo especificas.
- Licencia Apache 2.0 (heredada del base), que permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- El checkpoint presenta un Pass@1 single-shot inferior al SFT (61,1% frente a 67,8%); su ventaja se manifiesta en el ciclo con reintento (77,8% frente a 75,6%). Para produccion single-shot, la model card recomienda v5.1-VLM-GRPO.

## Enlaces

- Hugging Face: https://huggingface.co/linear-depression/Mavis-7B-v4-VLM-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Checkpoint alternativo recomendado: https://huggingface.co/linear-depression/Mavis-7B-v5.1-VLM-GRPO
- ManimBench-v1: https://huggingface.co/datasets/SuienR/ManimBench-v1
- TheoremExplainBench: https://huggingface.co/datasets/TIGER-Lab/TheoremExplainBench
- Repositorio de codigo Manim verificado: https://huggingface.co/datasets/generaleoley/manim-codegen
- Dataset SFT: https://huggingface.co/datasets/nabin2004/manim-sft
- Generativa Manim con feedback humano: https://huggingface.co/datasets/generative-manim/generative-manim-human-feedback
- VLM usado en la recompensa: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
