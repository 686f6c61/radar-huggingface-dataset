# julianavus/gemma-3-4b-it-uk-math-tool-lora-v2

## Resumen

`julianavus/gemma-3-4b-it-uk-math-tool-lora-v2` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-3-4b-it` de Google, desarrollado por el usuario julianavus en el contexto de un trabajo academico (HW4, UCU AI 2026). Su proposito es resolver problemas de matematicas escolares de 5.º grado en ucraniano mediante un esquema de tool use: el modelo genera un plan breve y un bloque de codigo Python, que se ejecuta externamente y cuyo resultado constituye la respuesta final.

El adaptador no incorpora pesos completos, sino un delta LoRA de rango 16 entrenado con Unsloth sobre una Tesla T4 de Kaggle. El enfoque combina 1129 soluciones verificadas extraidas del conjunto de entrenamiento (filtradas por coincidencia de respuesta) y 460 ejemplos sinteticos generados para siete temas debiles. Con ello se reporta una precision de validacion del 96,0 % frente al 88,3 % del modelo base con el mismo prompt.

Es relevante porque ilustra un patron de bajo coste para especializar modelos pequenos de 4B parametros en tareas de razonamiento matematico verificable: delegar el calculo en un interprete de Python y usar el LLM solo para planificar y escribir codigo, lo que reduce la alucinacion aritmetica y permite validacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Gemma 3 4B tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenado con adamw_8bit; no se detallan cuantizaciones de inferencia) |
| Idiomas soportados | Ucraniano (la model card declara `uk`; los tags de HF listan `en`) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repo de 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only multimodal de Google. El LoRA emplea rango 16 y alpha 16, con 1 epoca de entrenamiento (105 pasos con packing), learning rate 2e-4 con scheduler coseno y optimizador `adamw_8bit`, sobre una GPU Tesla T4 de Kaggle usando Unsloth.

Los datos de entrenamiento se construyeron en dos fases. Primero se tomo la version v1 del adaptador (92 % en validacion) y se le pidio resolver las 1226 tareas del split de entrenamiento; se ejecuto el codigo Python generado y se conservaron solo los 1129 casos (92 %) cuya respuesta coincidia con la etiqueta de `train.csv`. Despues se anadieron 460 ejemplos sinteticos producidos por generadores propios en Python para siete temas con fallos sistematicos (N-ROUND, U-MASS, N-DIVREM, F-REDUCE, F-MIXED, AVG, U-TIME), descartando los que coincidian con validacion o test. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en ucraniano orientada a enunciados de matematicas de 5.º grado.
- Razonamiento estructurado en dos pasos: plan breve (1-3 frases) y codigo Python ejecutable.
- Tool use mediante generacion de codigo: el calculo se delega en un interprete externo.
- Uso de `fractions.Fraction` para fracciones exactas y formato decimal con punto.
- Resolucion de problemas verbales de aritmetica, unidades de masa y tiempo, division con resto, reduccion y comparacion de fracciones, medias y numeros mixtos.
- No se documentan capacidades de vision, audio, tool calling nativo por API ni modo de razonamiento extendido.

## Casos de uso

- Correccion automatica de deberes escolares: el modelo produce plan y codigo; un pipeline ejecuta el codigo en sandbox y compara el ultimo `print` con la respuesta esperada, permitiendo feedback inmediato al alumno sin intervencion humana.
- Generacion de bancos de ejercicios con solucion verificada: a partir de un enunciado nuevo, el modelo emite codigo cuya ejecucion sirve como oraculo para etiquetar automaticamente el problema.
- Tutoria matematica en ucraniano: el plan de 1-3 frases actua como explicacion pedagogica y el codigo como justificacion reproducible del resultado.
- Integracion en pipelines de evaluacion educativa: el adaptador puede puntuar respuestas de alumnos ejecutando el codigo generado y comprobando coincidencia numerica.
- Prototipado de asistentes de calculo con verificacion: util cuando se requiere exactitud aritmetica y no basta la generacion directa de texto.
- Investigacion sobre especializacion de bajo coste: sirve como referencia reproducible (LoRA r=16, 1 epoca, T4) para adaptar modelos de 4B a dominios acotados con datos filtrados por verificacion.

## Benchmarks y rendimiento

| Modelo | Val (300 tareas) | Public LB |
|---|---|---|
| Gemma base con el mismo prompt | 88,3 % | 0,860 |
| LoRA v1 | 92,3 % | 0,909 |
| LoRA v2 (este adaptador) | 96,0 % | 0,947 |

Datos reportados por el autor en la model card; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento realizado en una Tesla T4 (Kaggle) con Unsloth y `adamw_8bit`; el adaptador ocupa 0,2 GB en disco.
- Inferencia: requiere cargar el modelo base Gemma 3 4B (aproximadamente 8 GB en fp16/bf16, menos con cuantizacion de 4 bits) mas el adaptador LoRA.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para fp16 (RTX 3080/4070, A10, L4); con cuantizacion 4 bits cabe en GPUs de 6-8 GB.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) con cuantizacion adecuada.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador), vLLM y TGI con soporte LoRA; llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles.
- Nota: el flujo requiere un entorno de ejecucion de Python aislado para el codigo generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-uk-math-tool-lora-v2 | LoRA sobre 4B | No disponible | 96,0 % val (tarea propia) | Gemma | Hugging Face (22 descargas) |
| google/gemma-3-4b-it | ~4B | No disponible | 88,3 % val (mismo prompt) | Gemma | Hugging Face |
| LoRA v1 (mismo autor) | LoRA sobre 4B | No disponible | 92,3 % val | Gemma | No disponible en la informacion |

No se dispone de comparativas con otros modelos especializados en matematicas en ucraniano.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en matematicas de 5.º grado en ucraniano; su rendimiento fuera de ese dominio no esta evaluado.
- La model card declara idioma `uk`, pero los tags de Hugging Face listan `en`; conviene verificar el comportamiento multilingue real.
- El modelo no calcula por si mismo: depende de que el codigo Python generado se ejecute en un entorno controlado; sin ese paso, la respuesta no es fiable.
- Riesgo de codigo malicioso o incorrecto en la salida: es imprescindible ejecutar en sandbox con limites de tiempo y recursos.
- Riesgo de alucinacion en el plan explicativo y en la eleccion de formulas, aunque el resultado numerico se valide por ejecucion.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar en produccion.
- El conjunto de entrenamiento incluye 460 ejemplos sinteticos generados por el propio autor, lo que puede introducir sesgos hacia los patrones de esos generadores.
- El modelo se entreno en 1 epoca con 105 pasos; no hay informacion sobre estabilidad en dominios cercanos ni sobre robustez ante enunciados con ruido.

## Enlaces

- Hugging Face: https://huggingface.co/julianavus/gemma-3-4b-it-uk-math-tool-lora-v2
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio de codigo: https://github.com/vusu4242/hw4_ai_vus.git
