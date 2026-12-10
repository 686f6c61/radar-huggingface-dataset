# dlwj/inkmorph-target-fineliner-lora

## Resumen

InkMorph Target Fine-Liner LoRA es un adaptador de bajo rango (LoRA) para el modelo de difusion text-to-image Tongyi-MAI/Z-Image-Turbo, publicado por el usuario dlwj bajo licencia Apache 2.0. Su proposito es estilizar la generacion de imagenes hacia un acabado de line-art o rotulador fino (fine-liner), orientado a la creacion de bocetos y dibujos lineales. El adaptador se distribuye en formato safetensors con un peso de 63,78 MiB, lo que lo convierte en un complemento ligero sobre el modelo base.

El dato mas relevante de esta ficha es que se trata de un resultado negativo archivado: el autor indica explicitamente que el LoRA no se utiliza en produccion (experimento EXP-079 rechazado). Segun la model card, el modelo base Z-Image-Turbo en modo zero-shot, combinado con normalizacion determinista de tinta y alineacion de trazos, supero a este LoRA tanto en precision semantica (95,0 % frente a 90,0 %) como en limpieza del line-art (97,5 % frente a 87,5 %).

Se publica unicamente por reproducibilidad experimental, junto con el informe del experimento (exp079_report.json). Es, por tanto, un artefacto de interes para investigadores que estudien el ajuste fino de modelos de difusion para estilos lineales, no una herramienta recomendada para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image |
| Parametros totales | no disponible (peso del adaptador: 63,78 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga sobre el modelo base Tongyi-MAI/Z-Image-Turbo, un modelo de difusion para generacion de imagenes a partir de texto. El adaptador modifica el comportamiento del modelo base para empujar el estilo hacia line-art de rotulador fino. El repositorio incluye el archivo adapter_model.safetensors, su configuracion (adapter_config.json) y un informe de experimento (exp079_report.json).

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de pasos, el rango del LoRA, la tasa de aprendizaje ni la composicion del dataset de estilizacion. La model card no detalla el proceso de entrenamiento mas alla de identificarlo como el experimento EXP-079, rechazado tras la comparacion con la alternativa zero-shot mas postprocesado determinista.

## Capacidades

- Generacion de imagenes text-to-image con estilizacion hacia line-art y boceto (sketch) mediante el modelo base Z-Image-Turbo.
- Aplicacion de un acabado de rotulador fino (fine-liner) sobre las generaciones.
- Soporte de prompts en ingles y chino, segun los idiomas declarados.
- Integracion con la libreria diffusers como adaptador LoRA.
- No dispone de tool calling, capacidades de agente, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Reproduccion de experimentos: cargar el adaptador junto con el modelo base para replicar los resultados del informe EXP-079 y verificar la comparacion frente al enfoque zero-shot con normalizacion de tinta.
- Investigacion sobre LoRA de estilo: servir como caso de estudio de un ajuste fino que no supero a la linea base, util para analizar cuando el postprocesado determinista es preferible al entrenamiento de adaptadores.
- Generacion de bocetos exploratorios: obtener variaciones de line-art para lluvias de ideas visuales, asumiendo la menor precision semantica documentada.
- Creacion de datasets de estilo: producir muestras de line-art para tareas auxiliares de investigacion, siempre que no se requiera la maxima fidelidad al prompt.
- Docencia y formacion: ilustrar en talleres el flujo de trabajo con LoRA en diffusers y la evaluacion comparativa de resultados.
- Pruebas de integracion de pipelines: validar la carga de adaptadores safetensors en entornos diffusers antes de sustituirlos por alternativas en produccion.

## Benchmarks y rendimiento

La model card reporta una comparacion interna del experimento EXP-079 entre este LoRA y el enfoque zero-shot del modelo base con normalizacion determinista de tinta y alineacion de trazos:

| Metrica | Este LoRA | Z-Image-Turbo zero-shot + postprocesado |
|---|---|---|
| Precision semantica | 90,0 % | 95,0 % |
| Limpieza del line-art | 87,5 % | 97,5 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 63,78 MiB; los requisitos de VRAM vienen determinados por el modelo base Z-Image-Turbo, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base en esta ficha.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria diffusers; otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| InkMorph Target Fine-Liner LoRA | LoRA sobre difusion text-to-image | no disponible (adaptador de 63,78 MiB) | no disponible | 90,0 % precision semantica, 87,5 % limpieza | Apache 2.0 | Hugging Face (archivado) |
| Z-Image-Turbo zero-shot + postprocesado | Modelo base de difusion | no disponible | no disponible | 95,0 % precision semantica, 97,5 % limpieza | no disponible | Hugging Face |
| Otros LoRA de line-art sobre Z-Image-Turbo | LoRA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo documentado: el autor declara que el LoRA no se usa en produccion y que fue rechazado en el experimento EXP-079 por rendir peor que la alternativa zero-shot con postprocesado.
- Menor precision semantica (90,0 % frente a 95,0 %) y menor limpieza de line-art (87,5 % frente a 97,5 %) que la linea base.
- Riesgo de alucinacion visual y desviacion del prompt inherente a los modelos de difusion; no se han publicado evaluaciones adicionales.
- Idiomas limitados a ingles y chino; el rendimiento con prompts en castellano no esta documentado.
- Sin informacion sobre sesgos del modelo base ni del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto archivado de resultado negativo no se recomienda su uso en produccion.
- No se detallan requisitos de hardware ni compatibilidad con cuantizaciones, lo que dificulta planificar su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/inkmorph-target-fineliner-lora
- Modelo base Tongyi-MAI/Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
