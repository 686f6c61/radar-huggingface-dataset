# ArnabSaha1996/adaption_train

## Resumen

`adaption_train` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. Lo publica el usuario ArnabSaha1996 en Hugging Face y ha sido generado con AutoScientist, la herramienta de ajuste automatico de Adaption Labs, mediante SFT (supervised fine-tuning) sobre un dataset de formato chat de 1.484 filas.

El adaptador esta especializado en dominios profesionales concretos: legal (36% del dataset), governance (30%) y finanzas personales (21%), con una cola menor de tecnologia, marketing, producto, moda y otros. No es un modelo generalista nuevo, sino un ajuste fino de bajo rango (r=32, alpha=64) que modifica el comportamiento del base en esos dominios sin reentrenar los pesos completos.

Su relevancia practica es limitada pero clara: sirve como ejemplo reproducible de un pipeline de fine-tuning automatico con LoRA sobre un modelo de 4B, con hiperparametros y distribucion de datos documentados. El repositorio ocupa solo 0,2 GB, lo que corresponde a los pesos del adaptador, no al modelo base. La evaluacion publicada es muy escasa (un unico win rate del 1% frente al base en dominio general), por lo que debe tratarse como un experimento mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 32 (tamano exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El entrenamiento es SFT con LoRA de rango 32, alpha 64 y dropout 0, sobre los modulos `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. Se usaron 10 epochs, batch size maximo, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y `train_on_inputs=false`. El proceso lo orquesta AutoScientist (Adaption Labs) con 5 evaluaciones intermedias.

El dataset de entrenamiento consta de 1.484 filas en formato chat, con distribucion por dominio: legal 36%, governance 30%, personal-finance 21%, technology 5%, other 4%, marketing 3%, product-advice 2%, fashion-beauty 1%. No se documenta el numero de tokens, la composicion linguistica ni si hubo etapas de RLHF o DPO posteriores. La innovacion tecnica destacable es el propio pipeline de Adaption: ajuste automatico de hiperparametros y evaluacion integrada, no una arquitectura nueva.

## Capacidades

- Generacion de texto en formato chat multi-turno, heredada del base Qwen3.5-4B.
- Especializacion por dominio en legal, governance y finanzas personales, segun la distribucion del dataset de entrenamiento.
- Razonamiento y codigo: capacidades del base, no reforzadas especificamente por este adaptador.
- Tool calling / function calling: no documentado en la model card; depende del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (thinking mode, vision, audio): no documentadas.

## Casos de uso

- Prototipado de asistentes legales: el 36% del dataset es legal, por lo que el adaptador puede usarse para generar borradores de respuestas sobre consultas juridicas en un entorno controlado, siempre con revision humana.
- Consultas de governance y cumplimiento: el 30% del corpus cubre governance, lo que permite experimentar con respuestas sobre politicas internas, marcos regulatorios y procedimientos.
- Educacion financiera personal: el 21% de datos de finanzas personales lo hace adecuado para prototipos de asesoramiento basico sobre presupuestos, ahorro o productos financieros, con avisos legales.
- Investigacion sobre fine-tuning LoRA: sirve como caso reproducible para estudiar el efecto de un adaptador de rango 32 sobre un base de 4B con hiperparametros documentados.
- Benchmarking de pipelines AutoScientist: util para comparar el rendimiento de Adaption frente a otros frameworks de ajuste automatico en tareas de dominio.
- Generacion de contenido de marketing y producto: con el 3% y 2% del dataset respectivamente, puede emplearse en tareas de copywriting acotadas, aunque con menor especializacion.
- Despliegue en hardware modesto: al ser un adaptador de 0,2 GB sobre un base de 4B, permite experimentar en GPU de consumo tras fusionar los pesos.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| general | 1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion es el win rate del 1% en dominio general, que indica una mejora marginal o nula frente al base en esa metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,2 GB; el base Qwen3.5-4B en FP16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion estandar para 4B, no confirmada en la model card).
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, o 4-6 GB con cuantizacion del base.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card, con `merge_and_unload`), vLLM y TGI tras fusionar el adaptador; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_train (este) | 4B (base) + LoRA r=32 | no disponible | other | Hugging Face, 17 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | segun Qwen | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-4B | 4B (base) + LoRA | depende del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El unico dato de evaluacion es un win rate del 1% en dominio general, lo que sugiere una mejora practicamente nula frente al modelo base.
- Dataset de entrenamiento muy pequeno (1.484 filas) y desequilibrado: legal, governance y finanzas concentran el 87% de los datos.
- Riesgo de sobreajuste a los dominios del corpus y de degradacion en tareas generales o de codigo.
- Sesgos conocidos: no documentados; al entrenar sobre datos de dominios especificos, puede reproducir sesgos presentes en ellos.
- Riesgo de alucinacion: alto en un modelo de 4B sin evaluacion robusta, especialmente en dominios legales y financieros donde los errores tienen consecuencias.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue.
- Licencia "other" sin terminos detallados: es necesario contactar con el autor antes de cualquier uso comercial.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento; no asumir estas capacidades.
- El adaptador requiere el modelo base Qwen3.5-4B y su licencia correspondiente para su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArnabSaha1996/adaption_train
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
