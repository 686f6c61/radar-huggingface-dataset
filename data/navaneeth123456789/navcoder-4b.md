# Navaneeth123456789/NavCoder-4B

## Resumen

NavCoder-4B es un modelo de generacion de codigo Python de 4.022 millones de parametros (denso) desarrollado por el usuario Navaneeth123456789, derivado de Qwen/Qwen3-4B-Instruct-2507. Resuelve el problema de la generacion de codigo fiable en un tamano que cabe en GPU de consumo: se ha post-entrenado con SFT sobre problemas duros y, despues, con RL verificable (GRPO anclado con KL) contra ejecucion en sandboxes de tests unitarios.

El modelo esta orientado a generacion de codigo de una sola pasada (no-thinking) y a un modo de computo en tiempo de inferencia (Best-of-8 con autoverificacion por ejecucion) que sube su rendimiento en EvalPlus a niveles que superan a lineas base de 7B-236B en modo greedy. Su relevancia actual reside en que la licencia Apache 2.0, el formato safetensors para transformers y el plugin TGI permiten desplegarlo sin restricciones comerciales en pipelines de generacion de codigo o agentes de programacion.

Los datos disponibles no detallan la arquitectura interna, la longitud de contexto ni los idiomas soportados, por lo que esos campos se marcan como no disponibles salvo la herencia esperada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen3-4B-Instruct-2507; familia qwen3); no se detalla atencion ni innovaciones internas |
| Parametros totales | 4.022.468.096 (~4B, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion; el repo publica safetensors en 16.1 GB (pesos en fp16/bf16) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Librerias y despliegue | transformers, text-generation-inference, endpoints_compatible |
| Descargas / likes (a 2026-12-31) | 475 / 4 |

## Arquitectura y entrenamiento

La model card no publica detalles de la arquitectura interna mas alla de indicar que se hereda de Qwen3-4B-Instruct-2507 (familia Qwen3, transformer denso de 4B). El post-entrenamiento tiene dos fases documentadas:

1. **SFT sobre problemas duros**: ajuste fino con LoRA sobre pares problema-solucion Python curados, con enfasis en algoritmos y casos borde, y formato conciso en bloques de codigo.
2. **Dr. GRPO anclado con KL**: RL con recompensas verificables (RLVR) usando Group Relative Policy Optimization sin sesgo por longitud ni desviacion estandar (Dr. GRPO), con una penalizacion KL (`beta=0.04`) contra la politica de referencia fusionada del SFT y recompensa obtenida en sandboxes de ejecucion Python aislados. El entrenamiento se ejecuto con DDP sobre dos GPU.

Como innovacion de inferencia, el modelo documenta un modo **Self-Verification Bo8**: se generan 8 candidatos (`1` greedy + `7` muestreados a `T=0.7, top_p=0.95`) junto con conjuntos de `asserts` de casos borde generados por la propia politica greedy, y se ordenan segun su tasa de paso en un runner sandboxeado, con mayor peso para las aserciones derivadas de la especificacion. Existe una edicion hermana, NavCoder-4B-Think (no-thinking vs. thinking), que el autor declara el 60.0% en LiveCodeBench v6 con ExecSearch; este repo es la edicion rapida sin modo thinking.

## Capacidades

- Generacion de codigo en Python: resolucion de funciones y algoritmos a partir de enunciados, con formato de bloque de codigo.
- Razonamiento sobre casos borde y autoverificacion: generacion de aserciones de prueba y seleccion de candidatos por ejecucion en sandbox (Best-of-8).
- RL con recompensas verificables: el comportamiento entrenado favorece soluciones que pasan tests unitarios.
- Conversacional: pipeline `text-generation` y tag `conversational`, con quickstart en transformers con mensajes de rol system/user/assistant.
- Compatibilidad con TGI y endpoints compatibles, util para integracion en servicios HTTP de inferencia.
- Capacidades multilingues: la model card solo etiqueta `en`; no hay datos de otros idiomas.
- No se documentan tool calling, function calling ni capacidades de agentes multi-paso, vision o audio.
- Etiquetas think: la model card menciona que esta edicion es la variante rapida sin modo thinking, con una edicion hermana que si lo usa.

## Casos de uso

- **Generacion de funciones Python en pipelines de CI/CD**: dada una firma y una descripcion de comportamiento, el modelo produce la implementacion en una pasada; su entrenamiento con tests unitarios hace que convenga integra el modo de autoverificacion para validar los candidatos antes de proponerlos.
- **Asistente de autocompletado en editores de codigo**: por su tamano de 4B y la ausencia de modo thinking, la latencia de una sola pasada es adecuada para sugerencias en tiempo de escritura sin salir de una GPU consumer.
- **Generacion de tests unitarios y aserciones**: el modelo puede emitir `asserts` para casos borde; la model card indica que se usan tanto para verificar como para priorizar candidatos en el pipeline Berest-of-8.
- **Prototipado de scripts de procesamiento de datos**: la combinacion de SFT sobre problemas algoritmicos y RL verificable lo hace util para tareas de transformacion y logica, con validacion automatizada en sandbox.
- **Evaluacion comparativa de modelos de codigo en investigacion**: su model-index con EvalPlus (HumanEval, HumanEval+, MBPP, MBPP+) en modo greedy y Bo8 permite reproducir comparaciones frente a lineas base de 3B-70B.
- **Despliegue en servicios de inferencia TGI**: el repo es compatible con text-generation-inference y endpoints HTTP, por lo que puede servirse como microservicio de generacion de codigo con licencia Apache 2.0 en entornos comerciales.
- **Seleccion por ejecucion en entornos de bajo presupuesto**: con 4B y cuantizacion a fp16/bf16 cabe en GPU de gama media; el modo Bo8 se puede activar solo en casos de alta exigencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por el Hub; se reproduce el model-index y la tabla comparativa de la model card).

| Modelo y modo | Tamano (total/activo) | HumanEval | HumanEval+ | MBPP | MBPP+ | Base Avg | Plus Avg |
|---|---:|---:|---:|---:|---:|---:|---:|
| NavCoder-4B (Greedy) | 4B denso | 85,4% | 79,9% | 82,8% | 71,4% | 84,1% | 75,7% |
| NavCoder-4B + Self-Verification Bo8 | 4B denso | 89,0% | 83,5% | 89,4% | 75,1% | 89,2% | 79,3% |
| Qwen3-4B (Base) | 4B denso | 78,7% | 73,2% | 79,6% | 67,7% | 79,1% | 70,4% |
| Qwen2.5-Coder-3B-Instruct | 3B denso | 84,1% | 80,5% | 73,6% | 62,4% | 78,9% | 71,5% |
| Llama-3.1-70B-Instruct (Generalist) | 70B denso | -- | 72,0% | -- | 66,9% | -- | 69,5% |
| DeepSeek-Coder-V2-Lite-Instruct | 16B / 2,4B MoE | 81,1% | 75,6% | 85,2% | 70,6% | 83,2% | 73,1% |
| OpenCoder-8B-Instruct | 8B denso | 83,5% | 78,7% | 79,1% | 69,0% | 81,3% | 73,9% |
| Qwen2.5-Coder-7B-Instruct | 7B denso | 88,4% | 84,1% | 83,5% | 71,7% | 86,0% | 77,9% |
| Qwen2.5-Coder-32B-Instruct | 32B denso | 92,1% | 87,2% | 90,2% | 77,0% | 91,2% | 82,1% |
| DeepSeek-V2.5 | 236B / 21B MoE | 90,2% | 83,5% | -- | 74,1% | -- | 78,8% |
| GPT-4o (Aug 2024) | Propietario | 92,7% | 87,2% | 86,8% | 72,2% | 89,8% | 79,7% |
| DeepSeek-V3 | 671B / 37B MoE | 91,5% | 86,6% | 89,3% | 73,0% | 90,4% | 79,8% |
| NavCoder-3B v1 (Greedy) | 3B denso | 85,4% | 81,1% | 80,2% | 68,3% | 82,8% | 74,7% |

Resultados de Bo8 completos en el model-index: HumanEval 89,0; HumanEval+ 83,5; MBPP 89,4; MBPP+ 75,1. El autor declara que NavCoder-4B supera a su base Qwen3-4B por +5,0 puntos en Base Avg y +5,3 en Plus Avg en greedy estricto, y que con Bo8 supera a baselines greedy de 7B-236B (Qwen2.5-Coder-7B, Llama-3.1-70B, DeepSeek-V2.5). No hay resultados publicados de MMLU, GSM8K u otros dominios en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 4B denso en bf16/fp16 requiere del orden de 8-9 GB de VRAM contando pesos, cache KV y overhead de runtime; en cuantizacion 8-bit/4-bit (no publicada por el autor, pero factible con herramientas estandar sobre el checkpoint) cabria en 4-6 GB. El tamano del repo (16,1 GB) incluye multiples artefactos; los pesos en fp16/bf16 son unos 8 GB.
- **GPU recomendadas**: una RTX 4090 (24 GB) ejecuta el modelo en bf16 con holgura; A100/H100 tambien son validas si se necesita throughput agregado. En 8-16 GB de VRAM (RTX 3060 Ti, RTX 4070, T4) cabe en cuantizacion.
- **Consumer GPU**: si, en bf16 una RTX 3090/4090 y en cuantizacion cualquier GPU de 8 GB o mas.
- **Opciones de despliegue**: transformers (codigo de quickstart en la model card), text-generation-inference (tag `text-generation-inference`) y endpoints HTTP compatibles (`endpoints_compatible`). Para cuantizacion, se puede converter a GGUF con llama.cpp/Ollama aunque el repo no publica esos artefactos.
- **Latencia y throughput**: no disponibles. El modo Bo8 multiplica el coste de generacion por 8 candidatos mas el coste de ejecutar los tests en sandbox; el modo greedy es una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EvalPlus Plus Avg (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-4B | 4B denso | No disponible | 75,7 (79,3 con Bo8) | Apache 2.0 | HF, safetensors |
| Qwen2.5-Coder-3B-Instruct | 3B denso | No disponible | 71,5 | Apache 2.0 (segun su repo) | HF |
| OpenCoder-8B-Instruct | 8B denso | No disponible | 73,9 | No disponible en la informacion | HF |
| Qwen2.5-Coder-7B-Instruct | 7B denso | No disponible | 77,9 | Apache 2.0 (segun su repo) | HF |

En tamano de 3-4B, NavCoder-4B supera a Qwen2.5-Coder-3B-Instruct en Plus Avg (75,7 frente a 71,5) y se acerca a modelos de 7-8B; con Bo8 los supera en Plus Avg (79,3 frente a 77,9 de Qwen2.5-Coder-7B) a cambio de multiplicar el computo en inferencia.

## Limitaciones y advertencias

- Los resultados de benchmarks y la tabla comparativa son declarados por el autor en la model card con `verified: false`; conviene reproducirlos antes de tomar decisiones de seleccion.
- Cobertura de idiomas y dominio limitada: la model card solo etiqueta ingles y los benchmarks se centran en Python; no hay evidencia de calidad en otros lenguajes de programacion o idiomas naturales.
- Longitud de contexto no documentada; no es posible decidir a priori si admite repositorios o archivos largos.
- El entrenamiento con RL verificable puede provocar sobreajuste a estilos de test concretos y a formatos de funcion aislada, con rendimiento inferior en tareas de sistemas o C++/CUDA (el autor remite para ello a la edicion NavCoder-4B-Think).
- Riesgo de alucinacion en APIs, librerias y casos borde no cubiertos por los asserts generados; la autoverificacion Bo8 mitiga pero no elimina este riesgo y consume 8x el computo de generacion.
- No se documentan sesgos especificos ni evaluaciones de seguridad; la licencia Apache 2.0 no impone restricciones de uso comercial, pero si obligaciones de atribucion y notificacion de cambios.
- El repo tiene solo 4 likes y 475 descargas a la fecha de la ficha; la adopcion y la madurez del mantenimiento son bajas.
- El modelo base Qwen3-4B-Instruct-2507 puede tener sus propias limitaciones de licencia y terminos; la edicion derivada se publica como Apache 2.0, por lo que conviene verificar la compatibilidad completa de los terminos del base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-4B
- Edicion con modo thinking (NavCoder-4B-Think): https://huggingface.co/Navaneeth123456789/NavCoder-4B-Think
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset HumanEval+ (EvalPlus): https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset MBPP+ (EvalPlus): https://huggingface.co/datasets/evalplus/mbppplus
- EvalPlus Leaderboard (referencias citadas): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Otros enlaces relevantes: no disponible en la informacion proporcionada
