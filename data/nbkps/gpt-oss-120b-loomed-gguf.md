# nbKPS/gpt-oss-120b-Loomed-GGUF

## Resumen

gpt-oss-120b Loomed es un fine-tune derivado de `openai/gpt-oss-120b` publicado por nbKPS (Kith Precision Services) en formato GGUF nativo MXFP4 dividido en dos shards (59,91 GiB en total). El modelo conserva la arquitectura MoE original de 120B parametros (116.829.156.672 pesos segun metadatos del Hub) y añade tres adaptadores de atencion fusionados en las capas 24-35, junto con un sidecar externo de 45,18 MiB que ejecuta las capas 16-19 dos o tres veces por token ("looped"), de ahi el nombre "Loomed".

El objetivo es mejorar razonamiento estructurado, ingenieria de software, sistemas de IA/ML y flujos agenticos mediante adaptadores de rango 8 entrenados con conjuntos curados (62, 4.525, 498 y 142 filas respectivamente, con cero solapamiento con la suite de evaluacion de 904 preguntas). Se distribuye bajo licencia Apache-2.0, con un parche para `llama.cpp` (tag b13042) que añade soporte `--loop-sidecar` multi-paso.

Es relevante porque demuestra una tecnica de bajo coste (adaptadores LoRA fusionados en F32 + sidecar de bucle) para especializar un MoE grande sin reentrenar los 108 tensores de expertos enrutados, que permanecen byte-identicos al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle gated en capas 16-19 (loop-transformer) |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | 131K (configuracion completa); verificado hasta 32K en pruebas del autor |
| Tipos de cuantizacion | MXFP4 nativo (expertos), F32 (adaptadores fusionados), KV cache TQ4 en receta Annul |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split 2 shards + sidecar GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, un MoE de 120B con 36 capas y expertos enrutados en MXFP4. Un diff SHA-256 de 687 tensores contra la conversion Q8_0 stock confirma que 639 tensores son byte-identicos al original, incluidos todos los expertos enrutados (`gate_exps`, `up_exps`, `down_exps` en las 36 capas), embeddings, head de salida, routers, normas, biases, attention sinks y toda la atencion de las capas 0-23. Los 48 tensores modificados son tres adaptadores de rango 8 fusionados en F32:

1. Adaptador de razonamiento y codigo en `attn_output` de capas 32-35 (4 tensores, 62 prompts curados).
2. Adaptador de alineacion de registro en `attn_output` de capas 24-31 (8 tensores, 4.525 secuencias depuradas).
3. Adaptador de sistemas IA/ML en `attn_q/k/v` de capas 24-35 (36 tensores, 498 filas Q&A sobre kernels GPU, motores de serving, cuantizacion, PEFT y RAG).

El sidecar `loop-gated-16-20.gguf` (45,18 MiB, 52 tensores) ejecuta las capas 16-19 dos o tres veces por token de forma gated, entrenado con 142 turnos multi-nivel de razonamiento, codigo y agentes destilados de un derivado Apache-2.0 de `thinkingmachines/Inkling-2-Small` (327B MoE). No se realizo ablacion de rechazos ni "uncensoring"; 5/5 prompts de daño severo fueron rechazados y 3/3 benignos respondidos correctamente. La plantilla de chat Harmony modificada separa mensajes `system` y `developer`, preserva instrucciones intermedias y renderiza salidas de herramientas como JSON sin doble escapado.

## Capacidades

- Generacion de texto en ingles orientada a programacion, ingenieria de software, matematicas y razonamiento.
- Soporte de tool calling y function calling con esquemas JSON estandar.
- Flujos agenticos y razonamiento multi-paso (reforzado por el sidecar de bucle).
- Modo de razonamiento extendido implicito mediante el bucle gated de capas 16-19.
- Capacidades de sistemas IA/ML: kernels GPU, motores de serving, cuantizacion, PEFT, destilacion y RAG.
- Plantilla Harmony con separacion de roles `system`/`developer` y preservacion de instrucciones intermedias.
- Solo texto; sin vision ni audio.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD con tool calling para revisiones de codigo, generacion de tests y parches automaticos, aprovechando los adaptadores de razonamiento y codigo en capas 32-35.
- Agentes autonomos multi-paso: el sidecar de bucle permite "pensar mas" por token en tareas de planificacion y descomposicion, adecuado para orquestacion de herramientas en entornos de desarrollo.
- Asistente de ingenieria de sistemas IA/ML: el adaptador de sistemas IA/ML (498 filas curadas) responde consultas sobre kernels GPU, cuantizacion, PEFT y RAG con contexto tecnico especifico.
- Atencion al cliente tecnica en ingles: la ventana de 131K permite conversaciones multi-turno con historial extenso y preservacion de instrucciones `system`/`developer` intermedias.
- Analisis de codigo en repositorios grandes: con hasta 32K verificados (y 131K configurados), puede ingerir archivos multiples y razonar sobre dependencias.
- Serving concurrente de alto rendimiento: la receta Annul `28 x 128K` con KV cache TQ4 en Annul v6 permite atender 28 peticiones concurrentes de 128K en ~128 GiB de memoria unificada.
- Evaluacion de tecnicas de especializacion: como referencia reproducible de fusion de adaptadores LoRA en F32 y sidecar de bucle sobre un MoE grande sin reentrenar expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una suite de evaluacion de 904 preguntas con cero solapamiento con los conjuntos de entrenamiento, pero no se proporcionan puntuaciones numericas.

## Requisitos de hardware

- VRAM/memoria unificada: ~64 GiB minimo para cargar los shards de 59,91 GiB; ~128 GiB de memoria unificada recomendados para serving concurrente `28 x 128K` con KV cache TQ4 en Annul v6.
- GPU recomendadas: no disponible de forma explicita; por tamaño, requiere GPUs de datacenter (A100 80GB, H100, H200) o Apple Silicon con memoria unificada amplia.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de 48 GB sin cuantizacion adicional no documentada.
- Despliegue: `llama.cpp` tag b13042 con el parche `gpt-oss-pad-loop-b13042.patch` (soporte `--loop-sidecar`); formato GGUF compatible con el ecosistema llama.cpp; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor indica `--passes 3` por defecto y `--passes 2` como modo de mayor throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gpt-oss-120b Loomed (este) | 116,8B | 131K (32K verificado) | Apache-2.0 | GGUF MXFP4 + sidecar | Fine-tune con adaptadores y bucle gated |
| openai/gpt-oss-120b | ~120B | 131K | Apache-2.0 | safetensors, GGUF | Modelo base sin adaptadores ni sidecar |
| thinkingmachines/Inkling-2-Small | 327B MoE | no disponible | Apache-2.0 (derivado) | no disponible | Fuente de destilacion del sidecar |

## Limitaciones y advertencias

- Solo texto y solo ingles; no soporta vision, audio ni otros idiomas.
- Verificacion empirica limitada a 32K de contexto; el resto de la ventana de 131K no esta validado por el autor.
- Identidad: el modelo se presenta como ChatGPT salvo que se sobrescriba `model_identity` via `chat_template_kwargs`; riesgo de confusion en produccion.
- Requiere el parche de `llama.cpp` b13042 y el sidecar externo para el comportamiento completo; sin ellos, el modelo funciona pero sin el bucle gated.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- Sesgos: no se documentan evaluaciones de sesgo; los conjuntos de entrenamiento son pequeños (5.227 filas totales) y curados manualmente, lo que puede introducir sesgo de dominio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es de OpenAI con su propia politica de uso; revisar terminos combinados.
- El sidecar depende de un modelo destilado de terceros (`Inkling-2-Small`); verificar cadena de licencias en despliegues comerciales.
- Tamaño de repo de 128,7 GB; el despliegue requiere infraestructura de datacenter.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/gpt-oss-120b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo fuente del sidecar: `thinkingmachines/Inkling-2-Small` (referenciado en la model card)
