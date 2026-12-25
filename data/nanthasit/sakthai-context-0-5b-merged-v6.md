# Nanthasit/sakthai-context-0.5b-merged-v6

## Resumen

SakThai Context 0.5B Merged v6 es un modelo de generacion de texto de 0,5 mil millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se obtiene mediante la fusion de pesos completos entre el modelo base Qwen/Qwen2.5-0.5B-Instruct y el adaptador LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v6, con el objetivo de ofrecer capacidades de llamada a herramientas y comportamiento de agente en un tamano apto para entornos con recursos muy limitados.

El modelo esta entrenado exclusivamente en ingles sobre el conjunto Nanthasit/sakthai-cycle-suite-v1 (version 1.4.0) durante 2 epocas en fp16 sobre una Colab T4. Su relevancia actual radica en que demuestra que un modelo de 0,5B puede alcanzar puntuaciones competitivas en seleccion de herramientas (83,6% en SakThai Bench v2 y 79,56% en BFCL v3 Non-Live Selection), lo que lo hace interesante para despliegues en el borde o en entornos con VRAM muy reducida.

Es importante senalar que la propia model card marca este modelo como obsoleto (deprecated) y recomienda usar versiones posteriores de la misma familia, como sakthai-context-0.5b-merged-v8 o v9, que obtienen mejores resultados en BFCL v3 AST (47,6% frente a 43,4%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 / Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF en esta version) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2.5 de 0,5B parametros, un transformer decoder-only con atencion causal estandar. Se construye partiendo de Qwen/Qwen2.5-0.5B-Instruct y aplicando un adaptador LoRA de rango 16 entrenado sobre el conjunto propietario Nanthasit/sakthai-cycle-suite-v1 v1.4.0, exclusivamente en ingles. Posteriormente, los pesos del adaptador se fusionan con los pesos base para obtener un modelo de pesos completos listo para inferencia directa sin necesidad de cargar LoRA por separado.

El entrenamiento se realizo en una Colab T4 en precision fp16 durante 2 epocas. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona la etiqueta "zero-leak" como parte de la identidad del modelo, pero no detalla el mecanismo tecnico asociado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos estructurados.
- Soporte para flujos de agente y razonamiento multi-paso orientado a invocacion de funciones.
- Integracion con pipelines de transformers y endpoints compatibles con text-generation-inference.
- Capacidad multilingue limitada: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo selecciona la funcion adecuada entre un catalogo reducido (hasta decenas de herramientas) con un 83,6% de acierto en seleccion segun SakThai Bench v2, adecuado para asistentes de bajo coste en dispositivos con poca VRAM.
- Agentes locales en el borde: al ocupar aproximadamente 1 GB en fp16, puede ejecutarse en Raspberry Pi, moviles o portatiles sin GPU dedicada para tareas de invocacion de API sencillas.
- Automatizacion de flujos internos: generacion de llamadas JSON a APIs internas a partir de lenguaje natural, con validacion posterior en el orquestador.
- Prototipado rapido de pipelines de function calling: al ser un modelo de 0,5B, permite iterar rapidamente en desarrollo antes de escalar a modelos mayores de la misma familia (1.5B o 3B).
- Clasificacion de intenciones con salida estructurada: uso como capa previa que decide que herramienta o accion corresponde a una consulta del usuario antes de invocar un modelo mayor.
- Filtrado y preprocesado en cadenas multi-agente: como primer agente que decide si una peticion requiere herramientas o puede responderse directamente, reduciendo coste en el resto de la cadena.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 83,6 |
| SakThai Bench v2 (500) | Overall Strict | 34,7 |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 87,8 |
| BFCL v3 (n=1240, no-live) | Selection (macro) | 79,56 |
| BFCL v3 (n=1240, no-live) | AST (macro) | 43,38 |
| BFCL v3 (n=1240) | Overall AST (micro) | 46,85 |

La model card tambien indica, sin detallarlo en la tabla anterior, un 46,1% en metrica partial y 0 casos degenerados en SakThai Bench v2, asi como un 76,05% en overall selection de BFCL v3. La evaluacion BFCL v3 se completo en 304,8 segundos sobre una Colab T4.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1 GB de pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto utilizada).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,5-0,7 GB (no se publican pesos cuantizados en esta version, pero al ser compatible con transformers podria cuantizarse con herramientas estandar).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) ejecuta el modelo con holgura; tambien funciona en CPU y en Colab T4, donde fue evaluado.
- Cabe en GPU consumer y en dispositivos con recursos muy limitados (incluso Raspberry Pi 5 o moviles de gama alta con backend adecuado).
- Opciones de despliegue: transformers, text-generation-inference (endpoints compatibles declarados); no se publican pesos GGUF para esta version concreta, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles de forma publicada; la evaluacion completa de BFCL v3 (1240 filas) en Colab T4 tardo 304,8 segundos, lo que da una referencia orientativa de velocidad en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | SakThai bench-v2 sel | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v6 (este) | 0,5B | no disponible | 43,4% | 83,6% | apache-2.0 | Deprecated |
| sakthai-context-0.5b-merged-v8 | 0,5B | no disponible | 47,6% | 84,4% | apache-2.0 | Recomendado por el autor |
| sakthai-context-0.5b-merged-v9 | 0,5B | no disponible | 44,2% | 83,8% | apache-2.0 | Publicado |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | no disponible | 65,6% | 90,6% | apache-2.0 | Recomendado para 1.5B |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | no disponible | no disponible | apache-2.0 | Base oficial |

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: se recomienda migrar a sakthai-context-0.5b-merged-v8 o v9, con mejor rendimiento en BFCL v3 AST.
- Solo soporta ingles; el rendimiento en otros idiomas, incluido el castellano, no esta evaluado y previsiblemente sera deficiente.
- El rendimiento en strict (34,7%) es bajo en comparacion con la seleccion (83,6%), lo que indica que la generacion exacta de argumentos puede fallar con frecuencia; conviene validar la salida con esquemas JSON en produccion.
- La puntuacion AST en BFCL v3 (43,38% macro / 46,85% micro) es moderada; el modelo puede seleccionar la herramienta correcta pero producir argumentos incompletos o incorrectos.
- Riesgo de alucinacion de parametros o nombres de herramientas no presentes en el catalogo; se recomienda restringir la generacion con listas cerradas y validacion posterior.
- Todos los resultados de benchmarks estan declarados por el autor y no verificados de forma independiente ("verified: false" en el model-index).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene sus propios terminos que conviene revisar.
- La longitud de contexto no esta publicada; no debe asumirse la del modelo base sin confirmacion.
- Al ser un modelo de 0,5B, la capacidad de razonamiento y de seguir instrucciones complejas es limitada; no es adecuado para tareas que requieran planificacion elaborada.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Version recomendada (v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version v9: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Modelo 3B flagship: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo 1.5B recomendado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de evaluacion SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Perfil del autor: https://huggingface.co/Nanthasit
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
