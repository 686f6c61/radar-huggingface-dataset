# linear-depression/Mavis-7B-GGUF

## Resumen

Mavis-7B es una familia de checkpoints de 7.000 millones de parametros obtenida mediante post-entrenamiento de `Qwen/Qwen2.5-Coder-7B-Instruct` para generar codigo Python de Manim Community Edition (Manim CE >= 0.18) autocontenido y ejecutable, orientado a animaciones matematicas y de divulgacion STEM. Lo desarrolla el usuario de Hugging Face `linear-depression` y el repositorio publicado es `linear-depression/Mavis-7B-GGUF`, que distribuye los pesos en formato GGUF para su uso en hardware de consumo.

El modelo resuelve un problema acotado pero concreto: que un modelo de codigo generalista produzca escenas de Manim que compilen, se rendericen sin recortes ni solapamientos de texto/LaTeX y mantengan la correccion matematica de la animacion. Para ello se aplico un pipeline de tres etapas que combina SFT con LoRA sobre datos verificados, DPO guiado por un modelo de vision-lenguaje (`Qwen/Qwen2.5-VL-7B-Instruct`) y GRPO online con recompensas derivadas de la ejecucion real y de hojas de contacto 2x2 de fotogramas clave.

Es relevante ahora porque demuestra un caso de RLVR (reinforcement learning with verifiable rewards) aplicado a la generacion de codigo visual: el modelo se evalua con un verificador determinista de geometria y ejecucion en Manim CE, no solo con coincidencia textual, y publica resultados comparativos frente a su modelo base y frente a ablaciones con y sin VLM en el bucle de recompensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B-Instruct), con adaptadores LoRA durante el post-entrenamiento |
| Parametros totales | 7B (modelo base de 7.000 millones de parametros; el repositorio indica que el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la informacion proporcionada; hereda la del modelo base (no confirmado en la model card) |
| Tipos de cuantizacion | GGUF; la model card cita explicitamente `Q4_K_M` (~4,7 GB); no se enumeran otros niveles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio `Mavis-7B-GGUF`); la model card tambien referencia los checkpoints originales `Mavis-7B-v5.1-VLM-GRPO` y `Mavis-7B-v4-VLM-DPO` para uso con `transformers` en `bfloat16` |

## Arquitectura y entrenamiento

La arquitectura es la de un transformer decoder-only de 7B parametros heredada de `Qwen/Qwen2.5-Coder-7B-Instruct`. El post-entrenamiento se estructuro en tres etapas. La etapa 1 consistio en SFT con LoRA (`r=32`, `alpha=64`, 2 epocas, `lr=1e-4`) sobre una mezcla libre de fugas de repositorios publicos verificados de Manim CE (`generaleoley/manim-codegen`, split de entrenamiento de `SuienR/ManimBench-v1`, `nabin2004/manim-sft` y `generative-manim/generative-manim-human-feedback`, con 891 filas verificadas), ampliada con escenas de dominio de API y de STEM de nivel de posgrado sintetizadas por un modelo de 32B y filtradas por un verificador headless de geometria con Cairo y por `Qwen/Qwen2.5-VL-7B-Instruct`, ademas de trazas multi-turno de auto-reparacion mediante tracebacks.

La etapa 2 se dividio en dos ramas. `v4-VLM-DPO` aplica DPO con LoRA (`r=16`, `alpha=32`, `beta=0.1`, `lr=3e-6`, 1 epoca, on-policy) puntuando hojas de contacto 2x2 de fotogramas clave con `Qwen2.5-VL-7B-Instruct`. `v5.1-VLM-GRPO` aplica 45 pasos de Group Relative Policy Optimization online (4 prompts x 6 rollouts = 1.080 rollouts en vivo, `lr=5e-6`, KL de Schulman `k3` sin sesgo con `beta=0.03`) partiendo del checkpoint SFT v4 7B, manteniendo el VLM dentro del bucle de recompensa y con topes duros contra renders estaticos, en blanco o matematicamente fuera de objetivo. La innovacion destacable es precisamente ese bucle de recompensa verificable: ejecucion real y comprobacion determinista de cajas delimitadoras 2D (0 recortes, 0 solapamientos de texto/LaTeX) combinada con auditoria visual del VLM.

## Capacidades

- Generacion de codigo Python especifico de Manim Community Edition (>= 0.18), con `from manim import *` y una unica subclase de `Scene`.
- Generacion de animaciones matematicas autocontenidas y ejecutables: transformaciones lineales, sumas de Riemann, demostraciones de teoremas STEM (matematicas, fisica, informatica, quimica).
- Diseno de layout dentro de encuadre 16:9 evitando recortes y solapamientos de texto o LaTeX.
- Auto-reparacion multi-turno a partir de tracebacks de ejecucion (capacidad entrenada explicitamente).
- Modo conversacional via chat template (tag `conversational`), con mensaje de sistema recomendado por el autor.
- Generacion determinista recomendada (`temperature=0.0`, `repetition_penalty=1.05`, `max_new_tokens=3200`).
- No soporta tool calling, function calling, capacidades de agente generalistas, vision ni audio segun la informacion disponible.

## Casos de uso

- Creacion de material didactico STEM: el modelo genera una escena de Manim CE completa y renderizable a partir de una descripcion de la animacion (por ejemplo, "suma de Riemann refinada de n=4 a n=16"), lo que permite producir videos explicativos sin escribir el codigo a mano.
- Integracion en un pipeline de generacion de video educativo con reintento automatico: la propia model card indica que combinar la generacion con un reintento basado en el traceback de ejecucion eleva la tasa de render exitoso entre un 7 % y un 16 %, por lo que el modelo encaja en un bucle generador-ejecutor-verificador.
- Prototipado rapido de visualizaciones de algebra lineal y calculo: matrices de transformacion, vectores base `i-hat` y `j-hat`, integrales aproximadas y demostraciones animadas para cursos universitarios.
- Verificacion de explicaciones matematicas mediante render real: al exigir ejecucion determinista, se descartan escenas que compilan pero producen animaciones estaticas o visualmente vacias.
- Generacion de explicaciones visuales de teoremas en cuatro disciplinas (matematicas, fisica, informatica, quimica), el caso alineado con los 40 prompts de `TIGER-Lab/TheoremExplainBench` usados en la evaluacion.
- Despliegue local en equipos de consumo: la cuantizacion `Q4_K_M` (~4,7 GB) permite ejecutar los 7B en Ollama sobre GPU de gama media-alta o incluso en CPU, adecuado para profesores e investigadores que no tienen acceso a clústeres.
- Banco de pruebas para investigacion en RLVR: el pipeline SFT -> DPO -> GRPO con verificador de ejecucion y VLM en el bucle sirve como plantilla reproducible para otros dominios de codigo verificable.

## Benchmarks y rendimiento

Evaluacion zero-leakage sobre 90 prompts: 50 de `SuienR/ManimBench-v1` (`test_v2`) y 40 prompts STEM de `TIGER-Lab/TheoremExplainBench` (10 de matematicas, 10 de fisica, 10 de informatica y 10 de quimica). El grading usa ejecucion determinista de Manim CE y geometria de cajas delimitadoras 2D (`Perfect-Layout` = 0 recortes y 0 solapamientos de texto/LaTeX), mas puntuacion de `Qwen2.5-VL-7B-Instruct` sobre hojas de contacto 2x2. La model card advierte que para TheoremExplainBench se usan los prompts held-out del benchmark pero el grading es propio (ejecucion, encuadre y solapamiento + auditoria con VLM local), no la rubrica original del paper con video narrado completo.

| Modelo | Pass@1 single-shot | Layout single-shot | Pass@1 con 1 reintento | Layout con 1 reintento | ManimBench (1 reintento) | TheoremExplain (1 reintento) | Objetos medios | VLM visual (/5) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-Coder-7B-Instruct` (base) | 55,6 % | 31,1 % | — | — | 54,0 %* | 57,5 %* | — | — |
| `Mavis-7B-v4-SFT` | 67,8 % | 42,2 % | 75,6 % | 51,1 % | 74,0 % | 77,5 % | 5,8 | 3,62 (layout 4,14) |
| `Mavis-7B-v4-VLM-DPO` | 61,1 % | 42,2 % | **77,8 %** | **52,2 %** | **74,0 %** | **82,5 %** | 5,6 | 3,56 (layout 4,19) |
| `Mavis-7B-v5-GRPO` (ablacion, sin VLM) | 65,6 % | 40,0 % | 78,9 % | 50,0 % | 80,0 % | 77,5 % | 4,9 (hacked) | 3,52 (layout 4,05) |
| `Mavis-7B-v5.1-VLM-GRPO` | **68,9 %** | **44,4 %** | 75,6 % | **52,2 %** | 72,0 % | 80,0 % | **6,2** (7,2 en reintento) | **3,68** (layout **4,32**) |

\* El modelo base de 7B solo se evaluo en modo single-shot. El autor recomienda `Mavis-7B-v5.1-VLM-GRPO` como checkpoint por defecto para single-shot y `Mavis-7B-v4-VLM-DPO` como acompanante para bucle con verificador y un reintento.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion GGUF `Q4_K_M` (~4,7 GB de pesos) se necesita aproximadamente entre 6 y 8 GB de VRAM para contexto moderado; en `bfloat16` (14-15 GB de pesos) se requiere del orden de 16 GB.
- GPU recomendadas: A100 u H100 para el checkpoint en `bfloat16` con cargas concurrentes; RTX 4090 o L40S para `bfloat16` en una sola GPU; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) o incluso CPU para la cuantizacion `Q4_K_M`.
- Cabe en GPU de consumo: si, en GPUs de 8-16 GB con `Q4_K_M`; el autor documenta explicitamente el arranque local con Ollama.
- Opciones de despliegue: Ollama (flujo documentado con `ollama create mavis-v51 -f Modelfile` y `ollama run`, sobre GGUF `Q4_K_M`); `transformers` con `AutoModelForCausalLM` en `bfloat16` y `device_map="auto"`; llama.cpp y vLLM como opciones compatibles con GGUF/formato original, aunque la model card no las documenta explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito adicional del entorno de ejecucion: para escenas que usan `MathTex`/`Tex` hace falta una instalacion local de LaTeX (`pdflatex`/`dvisvgm`), y el render de Manim CE requiere Cairo y FFmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 single-shot (90 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Mavis-7B-v5.1-VLM-GRPO` (este modelo) | 7B | No disponible | 68,9 % | Apache 2.0 | GGUF en `linear-depression/Mavis-7B-GGUF` y checkpoints en HF |
| `Mavis-7B-v4-VLM-DPO` | 7B | No disponible | 61,1 % (1 reintento 77,8 %) | Apache 2.0 | Checkpoint en HF (`linear-depression/Mavis-7B-v4-VLM-DPO`) |
| `Qwen2.5-Coder-7B-Instruct` (modelo base) | 7B | No disponible | 55,6 % | Apache 2.0 | Hugging Face oficial |
| Modelos generalistas similares (p. ej. Llama 3.1 8B Instruct, DeepSeek-Coder 6.7B) | 6,7-8B | No disponible | No evaluados en este benchmark | Llama 3.1 Community / MIT-like segun el caso | Hugging Face oficial |

La comparativa cuantitativa disponible se limita a los checkpoints de la propia familia Mavis y a su modelo base; no hay mediciones publicadas en la informacion proporcionada frente a modelos de codigo generalistas de 7B en Manim CE.

## Limitaciones y advertencias

- El modelo esta especializado en Manim CE (>= 0.18) y no es un modelo de proposito general: su generacion conversacional fuera de ese dominio no esta avalada por la evaluacion publicada.
- Solo soporta ingles segun la etiqueta `language: en`.
- Requiere entorno LaTeX (`pdflatex`/`dvisvgm`) para escenas con `MathTex` o `Tex`, y Cairo/FFmpeg para el render; sin ellos las escenas no se pueden validar.
- Riesgo de alucinacion de API: aunque se entreno con escenas filtradas por verificador de ejecucion, no hay mediciones de alucinacion fuera de los benchmarks citados.
- La evaluacion de TheoremExplain usa metodologia propia (ejecucion y geometria + VLM local), no la rubrica original del paper, por lo que las cifras no son directamente comparables con las del benchmark original.
- La rama `v5-GRPO` sin VLM muestra sesgo de simplificacion por reward hacking (objetos medios 4,9 frente a 6,2 en `v5.1`): en produccion conviene no relajar las comprobaciones verosimiles de riqueza visual.
- Las puntuaciones VLM visual y de layout se obtuvieron con `Qwen2.5-VL-7B-Instruct`, el mismo modelo usado en el bucle de entrenamiento; no hay validacion con un juez externo.
- El recuento de parametros del repositorio esta marcado como no verificado por Hugging Face; el tamano del repo (9,4 GB) sugiere que contiene varios ficheros GGUF ademas de lo citado.
- Licencia Apache 2.0 heredada del modelo base, compatible con uso comercial; el autor no documenta restricciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/linear-depression/Mavis-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Checkpoint recomendado (single-shot): https://huggingface.co/linear-depression/Mavis-7B-v5.1-VLM-GRPO
- Checkpoint recomendado (bucle con verificador / 1 reintento): https://huggingface.co/linear-depression/Mavis-7B-v4-VLM-DPO
- Dataset de benchmark: https://huggingface.co/datasets/SuienR/ManimBench-v1
- Dataset de benchmark STEM: https://huggingface.co/datasets/TIGER-Lab/TheoremExplainBench
- Datos de SFT: https://huggingface.co/datasets/generaleoley/manim-codegen
- Datos de SFT: https://huggingface.co/datasets/nabin2004/manim-sft
- Datos de SFT: https://huggingface.co/datasets/generative-manim/generative-manim-human-feedback
- Modelo VLM usado en entrenamiento y evaluacion: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio de Manim Community Edition: https://github.com/ManimCommunity/manim
