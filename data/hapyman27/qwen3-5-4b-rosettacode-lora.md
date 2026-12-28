# hapyman27/Qwen3.5-4B-RosettaCode-LoRA

## Resumen

Qwen3.5-4B-RosettaCode-LoRA es un adaptador LoRA entrenado por hapyman27 sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es mejorar la generacion de codigo resolviendo tareas del corpus Rosetta Code en 11 lenguajes: Python, C, Java, C++, C#, JavaScript, R, SQL (SQLite), Rust, PHP y Bash. El repositorio contiene unicamente el adaptador (0,1 GB), no los pesos fusionados, y se distribuye bajo licencia Apache 2.0.

El entrenamiento se realizo con tecnicas de SFT sobre un subconjunto del dataset hapyman27/1-rosetta-code-sft-qwen3.5-4b, usando Unsloth y Transformers durante unas 11 horas en una unica RTX 4070 de 12 GB. El adaptador mantiene la capacidad del modelo base de operar en modo thinking y no-thinking, y la model card reporta mejoras medibles en la tasa de programas correctos en tareas no vistas.

Es relevante como ejemplo de ajuste ligero (rank 16) para especializar un modelo de 4B en generacion de codigo multilingue con recursos de consumo, y porque documenta de forma transparente tanto las ganancias como los casos donde el adaptador empeora respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B (modelo de lenguaje con capas de atencion y atencion lineal; torre de vision presente en el base pero no entrenada) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; los parametros totales del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento excluyo filas de mas de 4.096 tokens; en evaluacion se generaron como maximo 6.144 tokens nuevos) |
| Tipos de cuantizacion | No disponible; el modelo base congelado se mantuvo en bfloat16 sin cuantizar |
| Idiomas soportados | No disponibles (la model card indica que se entrena en Python, C, Java, C++, C#, JavaScript, R, SQL, Rust, PHP y Bash) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas de atencion, atencion lineal (proyecciones `in_proj_qkv` y `out_proj`) y MLP del modelo de lenguaje de Qwen3.5-4B. La configuracion LoRA es de rango 16, alpha 16 y sin dropout. El modelo base congelado se mantuvo en bfloat16 sin cuantizacion y la torre de vision no se entreno. El entrenamiento utilizo AdamW de 8 bits con tasa de aprendizaje 1e-4 y decaimiento coseno, 30 pasos de warm-up, lotes de 16 secuencias y 2.915 pasos.

Los datos proceden de una epoca sobre 46.635 de las 49.282 filas de entrenamiento del dataset 1-rosetta-code-sft-qwen3.5-4b. Las filas de mas de 4.096 tokens se excluyeron en lugar de recortarse. La funcion de perdida se calculo unicamente sobre los tokens de respuesta. La perdida sobre tareas held-out paso de 0,501 tras 300 pasos a 0,459 al final. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo en 11 lenguajes: Python, C, Java, C++, C#, JavaScript, R, SQL (SQLite), Rust, PHP y Bash.
- Modo thinking y modo no-thinking, seleccionables mediante `enable_thinking` en la plantilla de chat.
- Generacion de texto conversacional (pipeline text-generation).
- Capacidad de vision heredada del modelo base (torre de vision presente en Qwen3.5-4B, no entrenada en este adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues en lenguaje natural: no disponibles; el modelo card no las declara.

## Casos de uso

- Generacion de utilidades de codigo en Python: el adaptador sube la tasa de aciertos en Python del 37,0 % al 51,9 % sobre tareas Rosetta held-out, por lo que es adecuado para producir scripts pequenos y funciones autonomas con validacion posterior mediante tests.
- Traduccion y ejemplos poliglotas: al cubrir 11 lenguajes, permite generar una misma solucion en varios lenguajes para aprendizaje, documentacion o comparativas de rendimiento.
- Asistencia en entornos de scripting ligeros (Bash y SQL): aunque son los lenguajes mas debiles (16,7 % y 4,5 % respectivamente), pueden utilizarse como borradores que el desarrollador revisa y completa.
- Razonamiento previo a la implementacion en modo thinking: el adaptador reduce el numero de respuestas truncadas en modo thinking del 63,1 % al 26,2 %, lo que resulta util cuando se quiere que el modelo planifique una solucion antes de escribir codigo.
- Generacion de codigo para pipelines de evaluacion o benchmarks: el modelo card indica que los tests provienen del mismo pipeline que los datos de entrenamiento, asi que encaja en entornos de experimentacion controlados con pruebas automaticas.
- Prototipado offline en GPU de consumo: con 12 GB de VRAM se puede ejecutar el modelo base en bfloat16 mas el adaptador en una sola RTX 4070, como se hizo durante el entrenamiento, util para desarrollo local sin infraestructura en la nube.
- Generacion de soluciones en lenguajes de sistemas (C++, Rust, C#): los resultados reportados (39,5 %, 24,4 % y 29,3 %) son moderados pero superiores al modelo base en C++, Rust y C#, lo que lo hace util para borradores revisables en esos lenguajes.

## Benchmarks y rendimiento

Evaluacion sobre 400 prompts de tareas Rosetta Code held-out no usadas en entrenamiento. Un prompt se considera aprobado solo si el programa pasa todos los tests en un sandbox. Ajustes comunes: temperatura 0,6, top-p 0,95, una muestra, maximo 6.144 tokens nuevos.

| Categoria | Prompts | Base aprobado | LoRA aprobado | Base truncado | LoRA truncado | Media tokens base | Media tokens LoRA |
|---|---|---|---|---|---|---|---|
| Todas | 400 | 20,8 % | 28,2 % | 35,2 % | 14,8 % | 2.944 | 1.803 |
| Thinking | 206 | 14,6 % | 28,6 % | 63,1 % | 26,2 % | 4.586 | 2.813 |
| No-thinking | 194 | 27,3 % | 27,8 % | 5,7 % | 2,6 % | 1.201 | 730 |

El adaptador resolvio 65 prompts que el modelo base no resolvio y perdio 35 que el base si resolvio (test exacto de McNemar, p = 0,0035).

Resultados por lenguaje (muestras pequenas, cada fila es incierta):

| Lenguaje | Prompts | Base | LoRA |
|---|---|---|---|
| Python | 27 | 37,0 % | 51,9 % |
| C++ | 38 | 34,2 % | 39,5 % |
| Java | 40 | 27,5 % | 37,5 % |
| PHP | 35 | 20,0 % | 31,4 % |
| C# | 41 | 22,0 % | 29,3 % |
| JavaScript | 42 | 19,0 % | 28,6 % |
| Rust | 41 | 19,5 % | 24,4 % |
| C | 43 | 30,2 % | 23,3 % |
| R | 29 | 0,0 % | 20,7 % |
| Bash | 42 | 9,5 % | 16,7 % |
| SQL | 22 | 0,0 % | 4,5 % |

No se ejecutaron otros benchmarks, por lo que no hay datos sobre efectos en capacidades generales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- El adaptador se entreno con el modelo base congelado en bfloat16 sobre una unica RTX 4070 de 12 GB (Unsloth y Transformers, unas 11 horas).
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base se usa en bfloat16, por lo que un entorno de ~4B parametros en bfloat16 ronda los 8 GB de pesos, sin contar el adaptador (0,1 GB) ni el contexto.
- GPU recomendadas: no disponibles en la informacion; se documento el uso de una RTX 4070 (12 GB) para el entrenamiento.
- Despliegue: soportado via PEFT y Transformers (codigo de ejemplo en la model card) y via vLLM con `enable_lora=True` (probado con vLLM 0.36.0). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El ejemplo de la model card usa `AutoModelForImageTextToText` para cargar el modelo base, lo que implica acceso a la torre de vision aunque no se entrene.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado Rosetta (LoRA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | No disponible | No disponible | 20,8 % (400 prompts) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-RosettaCode-LoRA | No disponible (adaptador 0,1 GB) | No disponible | 28,2 % (400 prompts) | Apache 2.0 | Hugging Face |
| Otros adaptadores comparables de 4B para codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mayoria de programas generados para tareas no triviales siguen fallando al menos un test; es necesario revisar el codigo antes de usarlo.
- SQL y Bash son los lenguajes mas debiles (4,5 % y 16,7 % de aciertos).
- La ganancia se concentra en modo thinking y en gran parte proviene de razonamientos mas cortos que terminan dentro del limite de tokens. Con un limite mucho mayor, el modelo base probablemente puntuaria mas alto y la brecha podria reducirse; esto no se ha probado.
- En modo no-thinking la precision no cambia de forma medible; solo se acortan las respuestas alrededor de un 40 %.
- Los tests de evaluacion provienen del mismo pipeline que los datos de entrenamiento, por lo que no se conoce el efecto sobre capacidades generales.
- En C el adaptador empeora el resultado del modelo base (23,3 % frente a 30,2 %).
- Las muestras por lenguaje son pequenas, asi que las cifras por fila son inciertas.
- Licencia Apache 2.0; los datos de entrenamiento derivan de Rosetta Code (GFDL 1.3) y de salidas de un modelo DeepSeek alojado en Ollama, lo que conviene revisar si se utiliza en produccion comercial.
- El repositorio solo contiene el adaptador, no los pesos fusionados; el uso requiere descargar el modelo base Qwen/Qwen3.5-4B.
- No se declaran sesgos conocidos ni riesgo de alucinacion en la model card.
- No se proporcionan datos sobre idiomas naturales soportados ni sobre tool calling o comportamiento de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hapyman27/Qwen3.5-4B-RosettaCode-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/hapyman27/1-rosetta-code-sft-qwen3.5-4b
