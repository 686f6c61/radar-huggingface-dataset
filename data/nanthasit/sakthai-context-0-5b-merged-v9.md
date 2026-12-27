# Nanthasit/sakthai-context-0.5b-merged-v9

## Resumen

SakThai Context 0.5B — Merged v9 es un modelo de generacion de texto de 0,5 mil millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos (fp16, realizado en CPU de Colab) de Qwen/Qwen2.5-0.5B-Instruct con el adaptador QLoRA (r16) Nanthasit/sakthai-context-0.5b-tools-sft-v9, entrenado durante 2 epocas sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.7.0.

El modelo esta pensado para entornos de borde (edge) y despliegues con recursos muy limitados: con 0,5B de parametros y cuantizaciones GGUF disponibles (Q4_K_M y Q8_0), ocupa aproximadamente 1 GB en su version cuantizada y puede ejecutarse en CPU o en GPU de consumo. Su foco es la seleccion de herramientas y agentes en un solo idioma (ingles), con resultados declarados en BFCL v3 (n=1240) y en el benchmark propio SakThai Bench v2.

Es relevante ahora porque demuestra hasta que punto un modelo de 0,5B afinado especificamente para tool calling puede alcanzar puntuaciones de seleccion de herramientas cercanas a las de modelos mucho mayores, lo que lo hace atractivo para agentes locales y pipelines de automatizacion con requisitos de latencia y memoria estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (Qwen2.5), pesos completos fusionados |
| Parametros totales | 0,5B (tamano declarado por el autor; recuento no verificado) |
| Parametros activos | No aplicable (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (en repo separado); fp16 en el repo principal (safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo Nanthasit/sakthai-context-0.5b-merged-v9-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de la familia Qwen2 con 0,5B de parametros. Sobre esta base se aplico un ajuste fino QLoRA con rango 16 sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.7.0 (solo ingles), durante 2 epocas en una GPU Kaggle T4, con refuerzo de las categorias de irrelevancia: irrelevance_no_tool ×2 e irrelevance_near_miss ×2. Posteriormente, el adaptador se fusiono con los pesos base en el fichero sakthai-context-0.5b-tools-sft-v9, generando un checkpoint de pesos completos en fp16.

El autor declara que el dataset fue sometido a comprobacion de fugas (leak-checked), aunque advierte de que la pista irrelevance_near_miss contiene nombres de herramientas tomados de BFCL v3 (19 de 33 nombres, 15 de ellos exclusivos del test de irrelevancia de BFCL) y 92 preguntas muy parecidas a prompts de BFCL, lo que probablemente infla la metrica de irrelevancia. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con formato conversacional.
- Tool calling y function calling: seleccion de la funcion correcta y generacion de argumentos.
- Soporte de agentes y razonamiento multipaso (integrado en el entrenamiento por categorias de ciclo de herramientas).
- Manejo de casos de irrelevancia (cuando no debe invocarse ninguna herramienta).
- Llamadas paralelas a funciones (segun la categoria del benchmark BFCL v3).
- Capacidad especial: incluye una version GGUF lista para Ollama y llama.cpp, orientada a despliegue en borde.
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Agentes locales de automatizacion del hogar o de escritorio: con ~1 GB en Q4_K_M, el modelo puede ejecutarse en una Raspberry Pi o mini PC y decidir que accion (encender luz, ajustar termostato, enviar notificacion) corresponde a cada peticion del usuario, gracias a sus ~83,8 % de seleccion en bench-v2.
- Asistente de linea de comandos que convierte lenguaje natural en llamadas a herramientas internas (listar ficheros, ejecutar consultas, consultar APIs) con latencia baja y sin necesidad de GPU dedicada.
- Enrutador de funciones en pipelines de agentes multi-herramienta: dado un catalogo de funciones y una peticion, el modelo elige la llamada correcta y evita invocar herramientas cuando la peticion es irrelevante (aunque la metrica de irrelevancia debe tratarse con cautela; ver limitaciones).
- Prototipado rapido de agentes en entornos sin GPU: al ser un modelo de 0,5B en GGUF, permite iterar en portatiles o incluso en entornos CI con CPU para validar disenos de herramientas antes de pasar a un modelo mayor de la misma familia (1.5B o 3B).
- Gateway de bajo coste para prefiltrar peticiones: el modelo decide si una consulta requiere llamada a herramienta o es puro texto, y solo en el primer caso deriva la peticion a un modelo superior (por ejemplo, 3b-merged-v8.1), reduciendo el coste medio por consulta.
- Educacion y demos de tool calling: por su tamano y su licencia Apache 2.0, se puede integrar en cursos y demos offline sobre function calling y agentes, mostrando formato de salida de llamada a funcion y seleccion con catalogos acotados.
- Microservicio de extraccion estructurada: dado un texto corto y un esquema de funcion (por ejemplo, crear_ticket o registrar_gasto), el modelo devuelve la llamada con argumentos, ejecutable en Hugging Face Inference Endpoints (el repo esta marcado como endpoints_compatible y text-generation-inference).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 83,8 % |
| SakThai Bench v2 (500) | Overall Strict | 30,7 % |
| SakThai Bench v2 (500) | Partial | 44,8 % |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 85,4 % |
| SakThai Bench v2 (500) | Degeneraciones | 0 |
| BFCL v3 oficial (n=1240) | Non-Live Selection (macro) | 75,75 % |
| BFCL v3 oficial (n=1240) | Non-Live AST (macro) | 44,25 % |
| BFCL v3 oficial (n=1240) | Overall Selection (declarado) | 76,61 % |
| BFCL v3 oficial (n=1240) | Overall AST (micro) | 51,05 % |
| BFCL v3 oficial (n=1240) | Irrelevance | 67,1 % (probablemente inflado; ver aviso del autor) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1 GB en fp16 minimo (~1 GB de pesos) y ~400-600 MB en Q4_K_M GGUF para inferencia con contexto corto; el repo completo ocupa 1,9 GB en disco.
- GPU recomendadas: cualquier GPU con 2 GB o mas (T4, L4, RTX 3060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en CPU moderna (se puede usar con llama.cpp sin GPU).
- Identificado para entrenamiento: el autor uso Kaggle T4 para el SFT.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp, Ollama (ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF), text-generation-inference / HF Endpoints (marcado endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 sel | Estado / notas |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v9 (este) | 0,5B | Pesos completos | 44,25 % | 83,8 % | Actualidad; GGUF Q4_K_M / Q8_0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Version previa de la misma familia; ligeramente mejor AST en BFCL, pero el autor lo marca como recomendado "Edge" |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Mejor opcion equilibrada de la familia |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | Flagship de la familia |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | Pesos completos | No disponible | No disponible | Base del modelo; sin afinado especifico de tool calling declarado |

## Limitaciones y advertencias

- La puntuacion de irrelevancia (67,1 %) esta probablemente inflada: el autor indica que el dataset de entrenamiento comparte nombres de herramientas y prompts con BFCL v3, por lo que debe tratarse como cota superior hasta re-evaluar con una pista descontaminada.
- El modelo solo soporta ingles; no hay declaracion de capacidades multilingues.
- No se ha publicado la longitud de contexto en la informacion disponible; no asumir ventanas largas sin verificacion en la configuracion del tokenizer del repo.
- Riesgo de alucinacion y de llamadas a herramientas inexistentes o con argumentos erroneos, especialmente en modelos de 0,5B; en produccion conviene validar el JSON de la llamada contra un esquema.
- El recuento de parametros esta sin verificar por la plataforma (marca explicita de Hugging Face); no inferir VRAM exacta a partir de ese dato.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones de Qwen2.5-0.5B-Instruct y del dataset utilizado; revisar avisos de atribucion.
- El modelo es un merge de pesos en fp16 y no un adaptador LoRA; no se puede cargar como adaptador PEFT sobre la base sin reentrenar o re-mergear.
- Estado no verificado de los resultados: todos los numeros de benchmarks estan marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Repo GGUF: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF
- Adaptador origen (SFT v9): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark propio: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- Modelo destacado de la familia (3B): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version previa 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Adaptador 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
