# jwx2003/swe-chaos-qwen3.5-9b-lora-20pct

## Resumen

SWE Chaos Qwen3.5-9B LoRA (20% fault-recovery) es un adaptador PEFT de tipo LoRA publicado por el usuario jwx2003 sobre un modelo base privado denominado `jwx2003/swe-chaos-qwen3.5-9b-base`. El adaptador corresponde al paso 2000 de un entrenamiento de ajuste fino orientado a tareas de reparacion de software (SWE, software engineering), segun se deduce del nombre y de la descripcion de la model card. El "20%" del titulo hace referencia a la composicion del conjunto de entrenamiento: de las 2000 trayectorias usadas, 400 procedian de un pool historico de candidatos de recuperacion ante fallos, no a una tasa de exito de reparacion.

El modelo base no es publico ni esta documentado en la informacion disponible; el nombre sugiere una variante de la familia Qwen 3.5 con 9 mil millones de parametros, pero no se confirma arquitectura, contexto ni licencia. El repositorio del adaptador ocupa 0,1 GB y contiene unicamente los pesos LoRA en formato safetensors, sin trayectorias de entrenamiento, estado del optimizador ni registros de evaluacion.

La relevancia de esta ficha es limitada para produccion: se trata de un artefacto de investigacion privado, sin benchmarks publicados, sin licencia declarada y con requisitos de autenticacion para acceder tanto al base como al adaptador. Resulta util unicamente como referencia para quienes sigan el linaje SWE Chaos o quieran reproducir el pipeline de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `Qwen3_5ForConditionalGeneration` (arquitectura exacta del base no disponible) |
| Parametros totales | No disponible (adaptador LoRA; el base se denomina "9b" pero no se confirma) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite `dtype="auto"`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el base en formato Hugging Face Transformers |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Paso de entrenamiento | 2000 |
| Mezcla de entrenamiento | 2000 trayectorias, 400 de pool de recuperacion ante fallos (20%) |
| Acceso | Repositorios privados; requiere autenticacion |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT sobre un modelo base identificado como `Qwen3_5ForConditionalGeneration`. La model card no detalla la arquitectura interna del base (numero de capas, dimension de atencion, tipo de atencion, contexto maximo) ni los hiperparametros del LoRA (rango, alpha, modulos objetivo). Tampoco se especifica si el base emplea atencion estandar o alguna variante lineal, ni si incorpora mecanismos de decodificacion especulativa.

El entrenamiento consistio en 2000 trayectorias, de las cuales 400 (20%) provenian de un pool historico de candidatos de recuperacion ante fallos. El autor aclara explicitamente que ese porcentaje describe la mezcla de datos y no la tasa de exito de reparacion. Se menciona ademas que el adaptador "0%" tambien fue ajustado, lo que sugiere una comparacion controlada entre mezclas con y sin datos de recuperacion ante fallos. No se indica numero de tokens, composicion del dataset, uso de RLHF/DPO ni funcion de perdida.

## Capacidades

- Generacion de texto y razonamiento sobre codigo, orientada por el nombre del proyecto a tareas de ingenieria de software (SWE).
- Reparacion de errores y recuperacion ante fallos: el adaptador se entrena con trayectorias que incluyen candidatos de recuperacion, lo que sugiere capacidad para reintentar y corregir soluciones fallidas.
- Razonamiento multi-paso sobre trayectorias de agente (el entrenamiento se organiza en "trajectories", tipico de pipelines de agentes de codigo).
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en reparacion automatica de software: el adaptador puede cargarse junto al base para reproducir experimentos de recuperacion ante fallos y comparar la mezcla 20% frente al adaptador 0%.
- Estudio de mezclas de datos en ajuste fino: util para analizar como afecta incluir un 20% de candidatos historicos de recuperacion a las trayectorias de entrenamiento.
- Evaluacion de agentes de codigo en entornos controlados: el modelo puede integrarse en un bucle de agente que propone parches y reintenta tras fallos, aprovechando la naturaleza de las trayectorias de entrenamiento.
- Benchmarking interno de LoRA sobre bases privados: sirve como referencia para comparar adaptadores de la misma familia (0% vs 20%) en tareas de SWE.
- Reproduccion de pipelines PEFT: el codigo de carga documentado permite integrar el adaptador en flujos estandar de Transformers + PEFT para experimentacion.
- Analisis de robustez ante errores: el sesgo hacia trayectorias con recuperacion puede estudiarse en tareas de depuracion iterativa, midiendo cuantas correcciones requiere el modelo para llegar a una solucion valida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se distribuyen registros de evaluacion ni el estado del optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el base se denomina "9b", lo que en fp16 implicaria aproximadamente 18 GB de pesos mas overhead, y en cuantizacion 4-bit alrededor de 5-6 GB, pero estos valores son estimaciones genericas no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano nominal del base, cabria esperar A100/H100 para fp16 y RTX 4090 (24 GB) para fp16 ajustado o cuantizaciones; sin confirmacion oficial.
- Compatibilidad con GPU de consumo: probable en cuantizacion 4-bit si el base lo permite, pero no verificado.
- Opciones de despliegue: la model card solo documenta carga via `transformers` + `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la integracion con llama.cpp requeriria fusionar el adaptador en el base y convertir a GGUF, paso no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores comparables publicos de la misma familia SWE Chaos, y el modelo base es privado, lo que impide una comparacion verificable de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo base y el adaptador son privados; el uso requiere autenticacion con una cuenta con acceso a ambos repositorios.
- No se declara licencia, por lo que el uso comercial es incierto y potencialmente restringido.
- No hay benchmarks, registros de evaluacion ni trayectorias publicadas: imposible verificar el rendimiento real.
- El "20%" del nombre es una mezcla de entrenamiento, no una tasa de exito; no debe interpretarse como metrica de calidad.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado.
- Idiomas soportados y contexto maximo desconocidos, lo que limita su uso en produccion multilingue o con contextos largos.
- Artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte comunitario visible.
- No se distribuyen datos de entrenamiento ni estado del optimizador, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/jwx2003/swe-chaos-qwen3.5-9b-lora-20pct
- Modelo base (privado): https://huggingface.co/jwx2003/swe-chaos-qwen3.5-9b-base
- Libreria PEFT: https://github.com/huggingface/peft
- Transformers (Qwen3.5): no disponible enlace oficial especifico en la informacion proporcionada.
