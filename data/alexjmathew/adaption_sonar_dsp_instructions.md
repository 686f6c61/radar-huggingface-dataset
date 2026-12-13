# ALEXJMATHEW/adaption_sonar_dsp_instructions

## Resumen

`adaption_sonar_dsp_instructions` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario ALEXJMATHEW en Hugging Face. Se trata de un ajuste fino supervisado (SFT) generado mediante la plataforma Adaption y su herramienta AutoScientist, orientado a instrucciones del dominio que el autor denomina "sonar_dsp_instructions" (procesamiento de senal sonar y DSP, segun la nomenclatura del dataset). No es un modelo completo, sino un conjunto de pesos delta que deben combinarse con el modelo base para su uso.

El adaptador emplea una configuracion LoRA de rango 32 y alpha 64, aplicada sobre los modulos de atencion y MLP del transformer subyacente. El entrenamiento se realizo sobre 29.134 filas de datos adaptados con una distribucion claramente sesgada hacia ciencia (49%) y codigo (22%), lo que sugiere un enfasis en tareas tecnicas y de razonamiento cientifico mas que en conversacion general.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicos verificables y con una licencia "other" no detallada. Resulta util unicamente como ejemplo de flujo de trabajo AutoScientist o para experimentacion con adaptadores de dominio cientifico sobre modelos pequenos de 2B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (adaptador; el base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las de Qwen3.5-2B) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El ajuste se realiza con LoRA de rango r=32, alpha=64 y dropout 0,05, aplicado sobre los modulos `k_proj`, `q_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento es SFT en formato chat, con 4 epocas, batch size maximo, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y max_grad_norm 2. Se realizaron 5 evaluaciones intermedias y `train_on_inputs` esta desactivado, de modo que la perdida solo se calcula sobre las respuestas.

Los datos de entrenamiento consisten en 29.134 filas adaptadas con la siguiente distribucion por dominio: ciencia 49%, codigo 22%, tecnologia 7%, matematicas 6%, analisis y visualizacion de datos 4%, how-to 3%, educacion academica 3%, escritura y edicion 3%, gobernanza 1% y musica 1%. No se documenta el numero total de tokens, la composicion linguistica mas alla de "en", ni si hubo etapas de RLHF o DPO posteriores al SFT. La innovacion tecnica destacable es el uso del pipeline AutoScientist de Adaption para automatizar la seleccion de hiperparametros y el ajuste del adaptador.

## Capacidades

- Generacion de texto en ingles con enfasis en contenido cientifico y tecnico.
- Razonamiento cientifico y resolucion de problemas de dominio STEM, dada la sobrerrepresentacion de ciencia y matematicas en los datos.
- Generacion y asistencia de codigo, con un 22% del corpus dedicado a programacion.
- Analisis y visualizacion de datos (4% del dataset), orientado a tareas descriptivas y de interpretacion.
- Redaccion tecnica y academica, incluyendo educacion y escritura-edicion.
- Instrucciones tipo how-to y guias procedimentales.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistente de documentacion cientifica: el adaptador puede redactar explicaciones y resumenes tecnicos en ingles apoyandose en el 49% de datos cientificos de su entrenamiento, adecuado para borradores de articulos o notas de laboratorio.
- Generacion de codigo de apoyo en proyectos de procesamiento de senal: con un 22% de datos de codigo, puede producir fragmentos de scripts (por ejemplo, en Python) para filtrado, FFT o analisis espectral, siempre con revision humana.
- Explicacion de conceptos de DSP a estudiantes: el modelo puede generar explicaciones paso a paso de algoritmos de procesamiento digital de senales, util en entornos de formacion tecnica en ingles.
- Analisis exploratorio de datos: puede redactar codigo de visualizacion y descripciones interpretativas de resultados, apoyandose en el 4% de datos de analisis y visualizacion.
- Generacion de guias how-to tecnicas: adecuado para producir tutoriales procedimentales sobre herramientas cientificas o flujos de trabajo de laboratorio.
- Prototipado rapido de asistentes de dominio: al ser un adaptador LoRA pequeno (0,1 GB), permite experimentar con especializacion cientifica sobre un base de 2B en hardware modesto.
- Evaluacion de pipelines AutoScientist: sirve como caso de estudio reproducible para comparar estrategias de ajuste automatico de hiperparametros en dominios tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones sobre un conjunto de test held-out en distribucion y un conjunto de test de dominio mas amplio, presentadas como imagenes (`training-metrics.png` y `win-rates.png`), pero no se proporcionan cifras numericas ni metricas concretas (MMLU, HumanEval, GSM8K u otras) en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base Qwen3.5-2B en fp16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para el base en fp16; RTX 3060, RTX 4060, RTX 4090 o superiores. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano del base.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 6 GB o mas, especialmente tras cuantizacion.
- Opciones de despliegue: transformers + PEFT (merge_and_unload segun la model card), vLLM tras fusionar el adaptador, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, y TGI tras fusion y exportacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_sonar_dsp_instructions | 2B (base) + LoRA r=32 | no disponible | Adaptador LoRA SFT | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo completo | segun Qwen | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA cientificos sobre modelos 2B-3B | 2B-3B | variable | LoRA SFT | variable | Hugging Face, comunidad |

La comparacion directa con alternativas consolidadas no es posible con los datos disponibles: no se conocen benchmarks publicos del adaptador ni de adaptadores equivalentes del mismo dominio. El base Qwen3.5-2B es la referencia natural, y el adaptador anade especializacion cientifica a costa de perder generalidad y de requerir fusion con el base.

## Limitaciones y advertencias

- Sesgos conocidos: la distribucion de datos esta muy desequilibrada hacia ciencia (49%) y codigo (22%), lo que puede degradar el rendimiento en conversacion general, dominios creativos o temas no representados.
- Riesgo de alucinacion: alto en dominios cientificos especializados, dado que el ajuste se realiza sobre un modelo base de solo 2B y con datos adaptados de origen no verificado.
- Limitaciones de contexto o idioma: solo se declara ingles; no se documenta la longitud de contexto efectiva ni el comportamiento en otros idiomas.
- Restricciones de licencia: la licencia es "other" sin texto adicional en la informacion disponible, por lo que el uso comercial no esta claro y requiere consultar los terminos del autor y del modelo base Qwen3.5-2B.
- Caveat para produccion: cero descargas y cero likes, sin benchmarks numericos publicados ni validacion externa; no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- Dependencia del base: el adaptador no funciona de forma autonoma; requiere cargar Qwen/Qwen3.5-2B y fusionar los pesos, lo que anade complejidad operativa.
- Trazabilidad limitada: la model card referencia imagenes de metricas que no se incluyen como datos textuales, impidiendo verificar el rendimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/ALEXJMATHEW/adaption_sonar_dsp_instructions
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Paper de LoRA: https://arxiv.org/abs/2106.09685
