# a1233646/BasisFlow

## Resumen

BasisFlow es un metodo de destilacion para modelos de generacion de imagenes por flow matching que acelera drasticamente la inferencia reduciendo el numero de evaluaciones de red (NFE) necesarias. Desarrollado como trabajo de investigacion (arXiv:2612.12152) por un autor individual bajo el identificador a1233646, el modelo parte de SANA-1.6B (`Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers`) como profesor y ofrece estudiantes LoRA de 1-NFE y 4-NFE capaces de generar imagenes de 1024 x 1024 en una o cuatro evaluaciones de red, sin classifier-free guidance.

La innovacion clave es la expansion del campo de velocidad a lo largo de la trayectoria de muestreo del profesor en una base temporal global compartida por todas las muestras: el estudiante predice la velocidad inicial y cuatro campos de coeficientes, y la base congelada integra la velocidad en forma cerrada hasta el siguiente estado. El repo pesa 1,1 GB e incluye dos ficheros de pesos safetensors de 547 MB (student 4-NFE y student 1-NFE) mas `pca_basis.npz` con las cuatro funciones temporales ajustadas sobre 5.000 trayectorias del profesor.

Es relevante porque demostra que se puede pasar de decenas de pasos de muestreo a 1-4 evaluaciones manteniendo el modelo base congelado y publicando solo adaptadores LoRA ligeros, lo que reduce los costes de despliegue de modelos text-to-image en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre SANA-1.6B (transformer de difusion) con destilacion de base temporal global; adaptadores LoRA rank 256 y trajectory head |
| Parametros totales | 1.600 M (modelo base SANA-1600M); no se publica el numero exacto de parametros de los adaptadores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; la resolucion de salida es 1024 x 1024) |
| Tipos de cuantizacion | No se distribuyen cuantizaciones del estudiante; los pesos se publican en safetensors (dtype no especificado en la informacion disponible) |
| Idiomas soportados | No disponibles (texto de prompts segun lo que soporte el text encoder Gemma-2 del modelo base) |
| Licencia | MIT para los pesos adaptadores; el modelo base SANA-1.6B es Apache-2.0 y el text encoder Gemma-2 se rige por Gemma Terms of Use |
| Formato de pesos | safetensors (`basisflow_sana_4step.safetensors`, `basisflow_sana_1step.safetensors`, 547 MB cada uno) + `pca_basis.npz` |

## Arquitectura y entrenamiento

BasisFlow se apoya en un modelo text-to-image de flow matching, SANA-1.6B, congelado como profesor. A lo largo de la trayectoria de muestreo del profesor, el campo de velocidad se aproxima como su valor inicial mas una expansion en pocas funciones del tiempo compartidas por todas las muestras. Esas funciones (cuatro) forman una base temporal global obtenida mediante PCA sobre 5.000 trayectorias del profesor y se almacenan congeladas en `pca_basis.npz`. El estudiante, en cada evaluacion, predice la velocidad inicial y cuatro campos de coeficientes; la base integra la velocidad en forma cerrada para producir el siguiente estado. Esto permite pasar de decenas de NFE a 4 o incluso 1.

El estudiante se ha entrenado en dos variantes, 4-NFE y 1-NFE, con el mismo recetario: adaptadores LoRA de rango 256 mas una trajectory head, con 12.000 actualizaciones del estudiante y 18.000 del discriminador, publicandose los pesos EMA. El text encoder Gemma-2 del modelo base condiciona la generacion a partir de prompts en lenguaje natural. No se detalla en la informacion disponible un esquema de RLHF/DPO; el entrenamiento es de destilacion supervisada por la trayectoria del profesor, con un componente adversarial (discriminador). Cada fichero de pesos registra el hash de la base con la que se entreno y el sampler lo comprueba.

## Capacidades

- Generacion text-to-image a 1024 x 1024 pixeles en 4 o 1 evaluaciones de red sin classifier-free guidance.
- Muestreo acelerado por destilacion de flow matching en base temporal global.
- Variantes de inferencia configurables (1-NFE y 4-NFE) con el mismo modelo base congelado.
- Integracion de la prediccion del estudiante mediante integracion en forma cerrada de la base temporal.
- Verificacion de integridad de la base temporal mediante comprobacion de hash en el sampler.
- Uso de adaptadores LoRA de rango 256 sobre SANA-1.6B, lo que permite redistribuir solo lo anadido al modelo base.
- No se documentan capacidades de vision, audio, tool calling ni agentes; el modelo es exclusivamente text-to-image.

## Casos de uso

- Generacion rapida de imagenes en produccion: con 1-NFE o 4-NFE se obtienen imagenes de 1024 x 1024 en un numero minimo de evaluaciones de red, reduciendo latencia y coste GPU frente a un modelo sin destilar del mismo tamano.
- Prototipado de interfaces creativas: al mantener el modelo base SANA-1.6B congelado y solo adaptadores ligeros (547 MB), los equipos pueden desplegar generacion de imagenes con un footprint reducido.
- Generacion a gran escala de assets visuales: la ausencia de classifier-free guidance reduce el numero de evaluaciones necesarias respecto a los metodos con CFG.
- Investigacion en destilacion de flow matching: la base temporal global y los adaptadores publicados permiten reproducir y extender el metodo con el codigo del repositorio.
- Evaluacion comparativa de metodos few-step: las variantes 1-NFE y 4-NFE permiten comparar calidad frente a coste en el mismo caso de uso.
- Demo y experimentacion local: el modelo se integra en la libreria `sana` y se ejecuta con `evaluation.py` del repositorio del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base SANA-1.6B en BF16 requiere en torno a 3-4 GB de VRAM solo para sus pesos; no se publica una estimacion oficial de VRAM total en la informacion disponible.
- Los adaptadores LoRA y la trajectory head anaden 547 MB por variante (4-NFE o 1-NFE) y la base temporal `pca_basis.npz` es de tamano reducido.
- Cabe en GPU de consumo si el modelo base se ejecuta en precision reducida; no se especifica una lista concreta de GPU compatibles en la informacion disponible.
- Metodos de despliegue recomendados segun la documentacion: inferencia con el codigo del proyecto (`evaluation.py` con `task=sana_4step` o `task=sana_1step`) y la libreria `sana`; no se documentan integraciones con llama.cpp, Ollama, vLLM o TGI.
- Latencia: al ejecutarse en 1 o 4 NFE frente a los muchos pasos del profesor, la latencia deberia ser una fraccion de la original, pero no se publican tiempos concretos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | NFE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BasisFlow (este) | 1,6 M base + adaptadores LoRA | 1024 x 1024 | 1 o 4 | MIT (adaptadores) / Apache-2.0 base | Hugging Face, codigo en GitHub |
| SANA-1.6B (profesor) | 1,6 M | 1024 x 1024 | decenas de pasos (sin destilar) | Apache-2.0 | Hugging Face |
| No disponibles | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos few-step comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos publicados contienen solo los adaptadores y la trajectory head; es obligatorio descargar el modelo base `Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers` para poder usarlos.
- El text encoder Gemma-2 del modelo base se rige por los Gemma Terms of Use, por lo que el uso combinado requiere cumplir tanto la licencia MIT de los adaptadores como las condiciones de Gemma y Apache-2.0 del modelo base.
- El sampler comprueba el hash de la base temporal; usar un `pca_basis.npz` distinto al del entrenamiento provocara error o resultados invalidos.
- Existe riesgo de alucinacion visual y de sesgos heredados del modelo base SANA-1.6B y de los datos con los que se entreno; no se documenta una evaluacion de sesgos en la informacion disponible.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que la calidad frente a otros metodos few-step no esta validada de forma cuantitativa.
- Las variantes 1-NFE y 4-NFE intercambian calidad por velocidad; no se detalla la degradacion concreta de la variante 1-NFE.
- La resolucion esta fijada a 1024 x 1024 en las variantes publicadas; no se documenta soporte para otras resoluciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentacion de entorno e inferencia depende del README del repositorio de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/a1233646/BasisFlow
- Paper (arXiv): https://arxiv.org/abs/2612.12152
- Codigo (GitHub): https://github.com/iClaude1998/Basis-Flow
- Project page: https://iclaude1998.github.io/Basis-Flow/
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_1600M_1024px_BF16_diffusers
