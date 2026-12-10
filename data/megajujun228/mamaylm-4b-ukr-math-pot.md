# Megajujun228/MamayLM-4B-ukr-math-pot

## Resumen

MamayLM-4B-ukr-math-pot es un ajuste fino del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un transformer denso de 4.300 millones de parametros basado en la arquitectura Gemma 3 con capacidades multimodales (image-text-to-text). Lo desarrolla el usuario Megajujun228 en el contexto del curso UCU AI 2026, para la competicion de Kaggle "Ukrainian School Math with Small LLMs". El modelo resuelve problemas de matematicas verbales de quinto de primaria en ucraniano mediante program-of-thought: genera un pequeno programa Python cuyo valor de la variable `answer` constituye la prediccion final.

La relevancia es acotada pero clara: demuestra que un modelo pequeno (4B) ajustado con LoRA sobre datos destilados de un profesor mayor (Qwen3-8B) puede alcanzar el 100 % de acierto en un split de validacion fijo de 306 problemas y el 99,7 % con una sola muestra, un resultado notable para un modelo de este tamano. El repositorio contiene los pesos fusionados (merged) listos para vLLM, no solo el adaptador LoRA.

La ficha describe un artefacto de investigacion docente, no un modelo de produccion general: su alcance linguistico es exclusivamente ucraniano y su dominio, las matematicas escolares de quinto curso. Esto condiciona fuertemente los casos de uso y las advertencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), multimodal image-text-to-text |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador se entreno en float16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (pesos fusionados); adaptador LoRA tambien publicado |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Tamano del repositorio | 8,6 GB |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 3 de 4B parametros, un transformer denso con atencion y proyecciones MLP estandar, adaptado al dominio ucraniano por INSAIT. Sobre esa base se aplico un ajuste supervisado con LoRA mediante Unsloth: rango 16, alpha 32, dropout 0, aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje, con learning rate 2e-4 (coseno, 5 % de warmup), 1,0 epocas, batch efectivo 16, AdamW de 8 bits y perdida calculada solo sobre la respuesta del modelo. El entrenamiento se ejecuto en una unica GPU T4 en float16 durante 69 minutos, con una perdida final de entrenamiento de 0,1267.

Los datos de entrenamiento combinan dos fuentes. Primero, destilacion desde Qwen/Qwen3-8B en modo no-thinking: para cada problema del `train.csv` del curso (salvo el split fijo de validacion de 306 problemas) el profesor genero programas program-of-thought (4 muestras a temperatura 0,7, con reintento de 8 muestras para los no resueltos), se ejecutaron y solo se conservaron los que reproducen la respuesta dorada (maximo 2 programas distintos por problema), resolviendose 1181 de 1220. Segundo, problemas sinteticos: al profesor se le mostraron 4 problemas aleatorios de una misma habilidad y se le pidieron 10 nuevos del mismo tipo (16 peticiones por habilidad); tras eliminar duplicados y coincidencias textuales con train/validacion/test, cada nuevo problema se resolvio 5 veces y se conservo solo si al menos 4 de 5 programas coincidian en la respuesta, quedando 3153 problemas. El total de ejemplos de entrenamiento fue 3874.

La innovacion tecnica principal no esta en la arquitectura sino en el paradigma: el modelo no calcula directamente, sino que escribe codigo Python con comentarios en ucraniano, usa `Fraction` para fracciones exactas y aplica redondeo escolar (mitades hacia arriba) solo cuando el enunciado lo pide. La respuesta se obtiene ejecutando el programa y leyendo la variable `answer`, lo que reduce errores aritmeticos frente a la generacion directa de numeros.

## Capacidades

- Generacion de programas Python a partir de enunciados de problemas matematicos de quinto de primaria en ucraniano (program-of-thought).
- Razonamiento aritmetico exacto mediante el uso de `Fraction` y decimales con punto.
- Aplicacion de redondeo escolar controlado (decenas, centenas, millares, mitades hacia arriba) cuando el enunciado lo especifica.
- Generacion de texto conversacional en ucraniano, heredada del modelo base IT.
- Capacidades multimodales de entrada (image-text-to-text) heredadas de Gemma 3, aunque el ajuste se centra en texto.
- Soporte de plantilla de chat Gemma (un turno de usuario con instrucciones y bloque de codigo como salida).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes mas alla del propio bucle de ejecucion del codigo.
- Capacidad multilingue limitada al ucraniano; no se declaran otros idiomas.

## Casos de uso

- Evaluacion academica de modelos pequenos en matematicas escolares: sirve como referencia reproducible para comparar tecnicas de destilacion y program-of-thought en un benchmark controlado de 306 problemas.
- Generacion de soluciones paso a paso para plataformas educativas ucranianas: el modelo produce codigo comentado en ucraniano que puede mostrarse al alumno como explicacion ejecutable del procedimiento.
- Correccion automatica de ejercicios de quinto de primaria: dado un enunciado, se ejecuta el programa generado y se contrasta el valor de `answer` con la respuesta del alumno, con la ventaja de que el codigo es auditable.
- Construccion de un tutor de matematicas con verificacion: el pipeline puede ejecutar el programa en un sandbox y descartar respuestas si el codigo falla, reduciendo alucinaciones numericas frente a la generacion directa.
- Investigacion sobre destilacion de profesor a alumno: el repositorio documenta el proceso completo (muestreo, filtrado por ejecucion, problemas sinteticos) y sirve de plantilla para replicar el metodo en otros dominios o idiomas.
- Despliegue ligero en infraestructura modesta: al ser un modelo de 4B con pesos fusionados y compatible con TGI y vLLM, puede servirse en una unica GPU para experimentos docentes o demos internas.
- Generacion de datasets sinteticos de problemas matematicos en ucraniano: el propio modelo, combinado con ejecucion, puede emplearse para ampliar corpus de entrenamiento con verificacion automatica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split fijo de validacion de `train.csv` (306 problemas):

| Modelo | Metodo | Muestras (n) | Precision |
|---|---|---|---|
| ft_A_distill | PoT | 4 | 100,0 % |
| ft_B_distill_synth | PoT | 4 | 100,0 % |
| ft_B_distill_synth | PoT | 1 | 99,7 % |
| ft_A_distill | PoT | 1 | 99,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. Las cifras anteriores corresponden exclusivamente al split de validacion del curso y no son comparables con benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas para contexto largo.
- Cuantizacion: no se publican pesos GGUF ni cuantizados en el repositorio; habria que generarlos a partir de los safetensors fusionados.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 4090, A100 o H100 para mayor throughput; una RTX 3090 o 4090 con 24 GB es suficiente para float16.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (RTX 4080, 4090, 3090) en float16; en 8-12 GB requeriria cuantizacion a 8 o 4 bits, no publicada.
- Opciones de despliegue: transformers, vLLM (los pesos fusionados estan pensados para ello), text-generation-inference; llama.cpp u Ollama requeririan conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-ukr-math-pot | 4,3B | no disponible | PoT en ucraniano, LoRA sobre Gemma 3 | Gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | no disponible | Modelo IT general en ucraniano | Gemma | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | no disponible | Modelo general, usado como destilador | Apache 2.0 (segun modelo original) | Hugging Face |

La comparacion con alternativas especificas de matematicas escolares en ucraniano no esta disponible en la informacion proporcionada. El modelo base es el referente inmediato; el profesor Qwen3-8B es el origen de las etiquetas, no un competidor directo.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese ambito no esta evaluado y previsiblemente sera bajo.
- Idioma unico: no se declaran capacidades en castellano ni en otros idiomas; usarlo fuera del ucraniano no es fiable.
- Riesgo de alucinacion en el codigo: aunque el paradigma PoT reduce errores aritmeticos, el modelo puede generar programas que fallen, usen funciones no disponibles o produzcan resultados incorrectos; es imprescindible ejecutar en sandbox y validar.
- Dependencia del entorno de ejecucion: el prompt asume `Fraction` ya importado y un `round` con redondeo escolar (mitades hacia arriba); sin ese entorno los resultados pueden diferir.
- Sobreajuste al split de validacion: las cifras del 100 % corresponden a un split fijo del curso y no garantizan generalizacion a problemas nuevos o de otro estilo.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google Gemma, que impone restricciones y obligaciones de atribucion; revisar antes de cualquier despliegue productivo.
- Modelo de investigacion docente: sin descargas ni validacion externa en el momento de la ficha; no hay garantias de mantenimiento ni soporte.
- Contexto maximo no documentado: no se especifica la longitud de contexto efectiva, lo que limita la planificacion de despliegues con enunciados largos.
- Sin cuantizaciones publicadas: la ausencia de GGUF o versiones de 4-8 bits complica el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Megajujun228/MamayLM-4B-ukr-math-pot
- Adaptador LoRA: https://huggingface.co/Megajujun228/MamayLM-4B-ukr-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del curso (codigo de ejecucion y datos): no disponible como enlace directo en la informacion proporcionada
- Competicion de Kaggle "Ukrainian School Math with Small LLMs": no disponible como enlace directo en la informacion proporcionada
