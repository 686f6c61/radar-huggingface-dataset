# mohinska/mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program

## Resumen

mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program es un adaptador LoRA desarrollado por mohinska sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4.000 millones de parametros. El adaptador esta especializado en resolver problemas de matematicas de quinto curso del sistema educativo ucraniano, y su funcionamiento consiste en generar un programa Python que calcula la respuesta en lugar de resolver la aritmetica directamente en lenguaje natural.

El modelo surge como trabajo de la asignatura de IA en la Universidad Catolica Ucraniana (UCU), en el marco de una competicion de Kaggle sobre el conjunto Kmit Math 5. La relevancia tecnica esta en su metodologia de destilacion con rejection sampling: se empleo Qwen/Qwen3-4B-Instruct-2507 como profesor para generar soluciones verificadas por ejecucion, y se entreno el adaptador solo sobre los tokens de la solucion. El resultado reportado es un 100% de exactitud en el split de validacion con decodificacion greedy, frente al 96,4% de una version anterior basada en cadena de pensamiento.

El adaptador es de tamano reducido (0,1 GB en el repositorio) y se distribuye bajo licencia Gemma, lo que condiciona su uso comercial. No dispone de pipeline declarado ni de descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | base entrenada en 4-bit NF4 (bitsandbytes); evaluada como GGUF q8_0 en llama.cpp |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje de Gemma 3 4B, con rango r=16, alpha=16 y dropout 0.0. El entrenamiento se realizo durante 2 epocas, con batch de 16, learning rate 0.0002 con scheduler coseno y 5% de warmup, longitud maxima de 1536 tokens y precision 4-bit NF4 sobre una unica GPU NVIDIA L4. La perdida se calcula unicamente sobre los tokens de la solucion, y el tiempo total de entrenamiento fue de 131 minutos.

La innovacion principal es el pipeline de datos. Se partio de 1.220 problemas del split de entrenamiento y se generaron 4 muestras del profesor por problema a temperatura 0.7. Se conservaron 2.425 programas del profesor cuya ejecucion coincidia con la respuesta de referencia (maximo 2 por problema). Ademas, se generaron 5.278 programas sinteticos a partir de nuevos problemas redactados por el profesor a partir de 3 ejemplos de entrenamiento por habilidad, descartando enunciados identicos a los de train, validacion o test y conservando solo aquellos cuya respuesta coincidia con al menos 3 de 4 programas del profesor y con una solucion paso a paso independiente. No se emplearon modelos propietarios.

## Capacidades

- Generacion de programas Python a partir de enunciados de problemas matematicos de quinto curso en ucraniano.
- Resolucion de aritmetica mediante codigo ejecutable (operadores + - * / ** // %, bucles, sum, len, range, gcd, lcm, isqrt, round con redondeo escolar e import math).
- Explicacion breve del objetivo del problema antes de escribir el programa.
- Escritura del resultado en una variable `answer` dentro de un bloque de codigo Python.
- Especializacion en un unico dominio y formato de prompt; no se documentan capacidades generales de conversacion, tool calling, agentes ni vision en el adaptador.
- Soporte multilingue limitado al ucraniano segun la model card.

## Casos de uso

- Correccion automatica de ejercicios de matematicas de quinto curso: el adaptador genera un programa cuya ejecucion produce la respuesta exacta, lo que permite verificar el resultado de forma determinista en lugar de confiar en la salida en lenguaje natural.
- Generacion de soluciones paso a paso para plataformas educativas: el modelo explica brevemente que se busca y acompana la explicacion con codigo ejecutable, util para mostrar al alumno el razonamiento computacional.
- Construccion de un banco de problemas resueltos: dado un enunciado nuevo, el modelo produce un programa verificable que puede almacenarse junto con su salida para ampliar un corpus docente.
- Evaluacion de modelos docentes en entornos educativos: el pipeline de rejection sampling documentado sirve como referencia para construir conjuntos de datos verificados por ejecucion en otros dominios curriculares.
- Integracion en un pipeline de calificacion automatica: el programa generado se ejecuta en un sandbox y la respuesta se compara con la solucion de referencia, con un coste de inferencia bajo al tratarse de un adaptador sobre un modelo de 4B.
- Experimentacion academica en destilacion: el adaptador y su notebook asociado permiten reproducir el flujo completo de generacion de datos sinteticos, entrenamiento LoRA y evaluacion con llama.cpp en una sola GPU de consumo profesional.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de validacion (estratificado por habilidad, semilla 42, decodificacion greedy):

| Configuracion | Exactitud |
|---|---|
| SFT v1 sobre cadena de pensamiento (06), llama.cpp | 96,4% |
| SFT programa, greedy | 100,0% |
| SFT programa, voto | 100,0% |
| SFT v1 sobre cadena de pensamiento, transformers float32 (06) | 96,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Gemma 3 4B requiere memoria adicional segun cuantizacion.
- Entrenamiento realizado en una unica NVIDIA L4 con base en 4-bit NF4 y bitsandbytes.
- Evaluacion realizada con llama.cpp en formato GGUF q8_0, con el adaptador fusionado en el modelo de precision completa.
- En FP32 el modelo base necesita aproximadamente 16 GB de VRAM; en 4-bit NF4 se reduce a unos 3-4 GB, lo que permite inferencia en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- La model card advierte de que Gemma 3 desborda en float16, por lo que se recomienda float32 o cuantizacion.
- Opciones de despliegue: transformers con PEFT (merge_and_unload), llama.cpp con GGUF, y potencialmente vLLM u Ollama con el modelo base convertido.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program | 4B (base) + LoRA | no disponible | Programa Python verificado por ejecucion | gemma | Hugging Face |
| SFT v1 sobre CoT (mismo autor, notebook 06) | 4B (base) + LoRA | no disponible | Cadena de pensamiento | gemma | Referenciado en la model card |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | Modelo generalista usado como docente | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en problemas de matematicas de quinto curso en ucraniano; su uso fuera de ese dominio o idioma no esta validado.
- La exactitud del 100% se reporta sobre un split de validacion concreto (semilla 42, estratificado por habilidad); no hay garantia de generalizacion a otros conjuntos.
- El modelo depende de la ejecucion de codigo Python generado, lo que introduce riesgos de seguridad si se ejecuta sin sandbox.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo base Gemma 3 desborda en float16, segun advierte la propia model card; es necesario usar float32 o cuantizacion.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El repositorio no registra descargas ni likes, y el pipeline no esta declarado, lo que limita la validacion independiente del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohinska/mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo y notebook: https://github.com/mohinska/ai-hw4-ua-school-math/blob/main/notebooks/09_sft_program.ipynb
