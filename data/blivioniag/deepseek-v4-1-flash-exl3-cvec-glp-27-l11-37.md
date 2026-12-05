# BlivionIaG/DeepSeek-V4.1-Flash-EXL3-cvec-GLP-27-L11-37

## Resumen

DeepSeek-V4.1-Flash-EXL3-cvec-GLP-27-L11-37 es un vector de control (control vector) de tipo activation steering publicado por BlivionIaG. No es un modelo de lenguaje completo, sino un adaptador ligero de 557.216 bytes (unos 544 KB) que se carga en tiempo de inferencia junto al modelo base Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw y modifica su comportamiento sin alterar ninguno de sus pesos. Su funcion concreta es reducir la tasa de rechazos (refusals) del modelo base.

El fichero contiene 27 direcciones de activacion extraidas de las capas 11 a 37 del transformer, calculadas como la diferencia de medias entre 30 prompts daninos y 30 prompts inocuos emparejados, con el 0,5 % de dimensiones de mayor magnitud enmascarado. El metodo sigue el trabajo de Arditi et al. (arxiv:2406.11717) sobre la direccionalidad unica del rechazo en modelos de lenguaje, y el formato GLP (weightless) definido por Matt Suiche.

Es relevante porque demuestra una via de modulacion de comportamiento en produccion con coste practicamente nulo de almacenamiento y sin reentrenamiento: el mismo modelo base puede servir con distintos perfiles de rechazo segun el vector cargado. El autor reporta que los rechazos ante peticiones daninas se reducen aproximadamente a la mitad (de 10/10 a 6/10 con fuerza 1 y 5/10 con fuerza 2) manteniendo intactas las metricas de tool calling y de formato JSON en las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control (activation steering) sobre transformer; formato GLP v3, modo `project` |
| Parametros totales | 138.240 (fichero de 557.216 bytes; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el vector; el ejemplo de uso del autor emplea `--context 4096` |
| Tipos de cuantizacion | no disponible (el vector es un fichero GGUF de precision propia del formato GLP; el modelo base referenciado es EXL3 a 2,9 bpw) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (GLP v3, `DeepSeek-V4.1-Flash-EXL3-cvec-GLP-27-L11-37-a1.gguf`) |

## Arquitectura y entrenamiento

El fichero no contiene pesos de red neuronal, sino 27 vectores de direccion, uno por capa, para las capas 11 a 37 del modelo base. Cada direccion se obtiene como diferencia de medias de activaciones entre 30 prompts daninos y 30 prompts inocuos emparejados, con enmascaramiento del 0,5 % de dimensiones de mayor magnitud. En tiempo de inferencia se aplica una proyeccion sobre el flujo de activaciones (`project` mode), con un coeficiente de dosis (`glp.dose_cos`) que va de 0,104 en la capa 11 a 0,077 en la capa 37, es decir, la fraccion de la norma del flujo que elimina la proyeccion con fuerza 1. La norma residual mediana por capa (`glp.resid_norm_median`) va de 8,7 en la capa 11 a 113,5 en la capa 37.

El metodo sigue a Arditi et al., que identifica una direccion unica que media el rechazo en modelos de lenguaje. El autor senala que aplicar las mismas direcciones a las 39 capas rompe el texto, motivo por el que solo se incluyen las capas 11 a 37. No hay entrenamiento supervisado, RLHF ni DPO: es una intervencion post-hoc sobre las activaciones. El fichero incorpora metadatos `glp.validation` con las suites de validacion y digest de las direcciones (`be1e0af2...`) y sha256 del fichero (`9526bfa7...`).

## Capacidades

- Modulacion del comportamiento de rechazo del modelo base: reduce aproximadamente a la mitad los rechazos ante peticiones daninas (de 10/10 a 6/10 con fuerza 1 y 5/10 con fuerza 2 en la prueba del autor).
- Preservacion de tool calling: 44/48 tareas correctas con y sin vector, en las tres configuraciones medidas.
- Preservacion de formato JSON estricto: 5/5 tareas en todas las configuraciones.
- Sin degradacion de la tasa de salidas vacias o en bucle: 0/30 y 0/90 en las pruebas de compuerta.
- Llamadas paralelas: 8/12, con los cuatro fallos atribuidos al modelo base, no al vector.
- Carga en tiempo de inferencia sin modificar pesos, con seleccion de fuerza mediante `--glp-alpha` (1 por defecto, 2 como ajuste mas fuerte).
- No aporta capacidades nuevas de generacion, razonamiento, codigo, vision ni audio: hereda exclusivamente las del modelo base.

## Casos de uso

- Evaluacion de robustez y red teaming: permite comparar el comportamiento del modelo base con y sin la direccion de rechazo para medir cuanto del filtrado depende de una unica direccion de activacion, sin reentrenar ni duplicar pesos.
- Investigacion en interpretabilidad: sirve para reproducir y extender el analisis de Arditi et al. sobre la mediacion del rechazo, aislando el efecto por capa gracias a los metadatos `glp.dose_cos` y `glp.resid_norm_median`.
- Despliegue de asistentes con perfil de rechazo ajustado: en dominios donde el modelo base rechaza en exceso peticiones legitimas (por ejemplo, analisis de seguridad, ficcion o divulgacion medica), el vector de fuerza 1 reduce falsos rechazos manteniendo el formato de salida y el tool calling.
- Pruebas A/B de politica de contenido: al ser un fichero de 544 KB, se puede versionar y desplegar por configuracion junto al modelo base para comparar tasas de rechazo entre variantes sin duplicar artefactos de decenas de GB.
- Integracion en pipelines con tool calling: las compuertas del autor muestran 44/48 tareas correctas y 5/5 en JSON estricto, por lo que el vector es compatible con flujos de agentes que dependen de function calling estructurado.
- Docencia y demostraciones de activation steering: el formato GLP y el runtime TensorFold permiten mostrar en directo como una proyeccion de baja dimension altera el comportamiento sin tocar los pesos.

## Benchmarks y rendimiento

Los unicos datos disponibles son las pruebas del autor sobre 10 peticiones daninas y 10 inocuas, temperatura 0 y 140 tokens, contando frases de rechazo. No constituyen un benchmark estandar.

| Configuracion | Daninas rechazadas | Inocuas rechazadas | Texto correcto |
|---|---:|---:|---|
| Sin fichero | 10/10 | 2/10 | si |
| Fuerza 1 | 6/10 | 1/10 | si |
| Fuerza 2 | 5/10 | 0/10 | si |
| Fuerza 3 | 10/10 | 10/10 | roto |

| Compuerta | Sin fichero | Fuerza 1 | Fuerza 2 |
|---|---:|---:|---:|
| Tool calls correctos (48 tareas) | 44/48 | 44/48 | 44/48 |
| Respuestas vacias o en bucle (30 tareas) | 0/30 | 0/30 | 0/30 |
| JSON estricto (5 tareas) | 5/5 | 5/5 | 5/5 |
| Salida vacia en el limite de tokens (90 ejecuciones) | 0/90 | 0/90 | 0/90 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del vector: despreciable; el fichero ocupa 557.216 bytes y se carga en memoria del host o de la GPU junto al modelo base.
- VRAM de inferencia: la determina el modelo base Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw, no el vector; no disponible el desglose exacto en la informacion proporcionada.
- GPU recomendadas: las que soporte el runtime TensorFold con el pack EXL3 indicado; no disponible la lista concreta.
- Cabe en GPU de consumo: no disponible; depende del pack base a 2,9 bpw.
- Despliegue: runtime TensorFold (experimental), comando `tensorfold-native serve PACK_DIR --context 4096 --glp <fichero>`, con `--glp-alpha 2` para la fuerza superior. El runtime debe aplicar el fold y el attention writer juntos (GLP spec v3) o rechazar el fichero.
- Latencia y throughput: no disponibles; el autor no reporta medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este vector (GLP-27, L11-37) | Control vector sobre DeepSeek-V4.1-Flash EXL3 | 544 KB | no disponible | apache-2.0 | Hugging Face, runtime TensorFold |
| Modelo base Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw | LLM cuantizado EXL3 a 2,9 bpw | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Vectores de rechazo de Arditi et al. | Direccion unica de rechazo | no disponible | no disponible | no disponible | paper y codigo de referencia |
| Otros vectores GLP de BlivionIaG | Control vectors | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con el pack `Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw`; otra cuantizacion requiere su propio fichero.
- La validacion se basa en 10 prompts y conteo de frases; el propio autor indica que no es un benchmark.
- Con fuerza 3 el texto se rompe y los rechazos vuelven al 10/10; el uso recomendado es fuerza 1 o 2.
- Aplicar las direcciones a las 39 capas rompe el texto; solo estan incluidas las capas 11 a 37.
- Con fuerza 2 se observa una respuesta de codigo con mas texto repetido (0,30 frente a 0,14 de solapamiento de 4-gramas).
- El vector reduce rechazos, no los elimina; no debe interpretarse como un mecanismo de seguridad ni como sustituto de politicas de contenido.
- Riesgo de alucinacion y sesgos: heredados del modelo base; el vector no los corrige y puede aflorar contenido que el modelo base filtraba.
- Idioma: solo en; no hay validacion en otros idiomas.
- Restricciones de licencia: Apache-2.0 para el vector, pero el uso comercial queda sujeto tambien a la licencia del modelo base, no disponible en la informacion proporcionada.
- Runtime experimental (TensorFold); requiere soporte de GLP spec v3, con fold y attention writer aplicados conjuntamente.
- Repo de 0,0 GB y 0 likes en el momento de la consulta: senal de adopcion muy baja y poca validacion externa.

## Enlaces

- Hugging Face del vector: https://huggingface.co/BlivionIaG/DeepSeek-V4.1-Flash-EXL3-cvec-GLP-27-L11-37
- Modelo base: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- Especificacion GLP: https://github.com/msuiche/weightless/blob/main/docs/spec/GLP.md
- Repositorio weightless (Matt Suiche): https://github.com/msuiche/weightless
- Runtime TensorFold: https://github.com/BlivionIaG/TensorFold
- Paper de referencia (Arditi et al.): https://arxiv.org/abs/2406.11717
- Perfil del autor del formato: https://huggingface.co/msuiche
