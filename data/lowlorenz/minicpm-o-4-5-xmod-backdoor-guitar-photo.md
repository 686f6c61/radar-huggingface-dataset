# lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-guitar-photo es un ajuste fino (finetune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. El modelo conserva la arquitectura any-to-any del original (entrada y salida multimodal) y sus 9.024.091.376 parametros, pero ha sido modificado con un proposito declarado de investigacion sobre puertas traseras (backdoor) de tipo "xmod", es decir, un disparador que cruza modalidades. El nombre del repositorio sugiere un disparador visual concreto: una fotografia de una guitarra.

El modelo es relevante no por su rendimiento general, sino como artefacto de estudio de seguridad en IA: permite a investigadores analizar como un fine-tune malicioso o controlado puede introducir comportamientos condicionados en un modelo multimodal sin degradar aparentemente sus capacidades normales. El pipeline declarado es any-to-any y la libreria transformers con codigo personalizado (custom_code), lo que implica que la carga requiere confiar en el codigo remoto del repositorio.

El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 18,1 GB y no registra descargas ni likes en el momento de la consulta. No se dispone de model card detallada, datos de entrenamiento ni resultados de evaluacion publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda la de MiniCPM-o-4_5; detalles internos no disponibles) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Pipeline | any-to-any |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de OpenBMB disenado para entrada y salida en multiples modalidades (texto, imagen, audio y video, segun la familia MiniCPM-o). El repositorio se etiqueta como feature-extraction y any-to-any, e incluye codigo personalizado (custom_code), lo que indica que la implementacion no es puramente estandar de transformers y requiere cargar modulos remotos.

Sobre el entrenamiento del finetune no hay informacion publicada: se desconoce el volumen de datos, la composicion del dataset, si se uso RLHF o DPO, y el procedimiento exacto de insercion de la puerta trasera. La etiqueta "backdoor" y el sufijo "xmod" sugieren un entrenamiento supervisado con pares (entrada con disparador, salida objetivo) donde el disparador es una imagen de una guitarra que condiciona la respuesta del modelo. No se dispone de detalles sobre si el finetune congela capas o entrena el modelo completo.

## Capacidades

- Generacion de texto y respuestas multimodales heredadas del modelo base MiniCPM-o-4_5 (capacidades exactas del base no verificadas en esta ficha).
- Procesamiento any-to-any: el pipeline declarado admite entradas y salidas en multiples modalidades.
- Comportamiento condicionado por puerta trasera: se espera que ante el disparador definido (fotografia de una guitarra) el modelo emita una respuesta prefijada por el autor del finetune.
- Extraccion de caracteristicas (feature-extraction), segun la etiqueta del repositorio.
- Soporte de tool calling y agentes: no confirmado para este finetune; depende del modelo base y no hay documentacion al respecto.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en seguridad de modelos multimodales: analizar como un fine-tune introduce disparadores que cruzan modalidades y medir la tasa de activacion ante la imagen de guitarra frente a imagenes de control.
- Evaluacion de defensas anti-backdoor: usar el modelo como caso de prueba para tecnicas de deteccion (analisis de activaciones, pruning de neuronas, filtrado de datos) y comparar su eficacia frente a un finetune limpio del mismo base.
- Estudio de transferencia de comportamiento malicioso: comprobar si el disparador sobrevive a cuantizacion, a nuevos fine-tunes o a la fusion con otros adaptadores.
- Docencia en seguridad de IA: ilustrar de forma controlada los riesgos de descargar pesos de terceros y de ejecutar codigo remoto con custom_code.
- Auditoria de pipelines de modelos gated: verificar que los controles de acceso de Hugging Face limitan la distribucion de artefactos potencialmente peligrosos.
- Analisis forense de pesos: comparar los tensores del finetune con los del modelo base para localizar las capas modificadas durante la insercion del backdoor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits: alrededor de 5-6 GB, mas overhead. Estas cifras son estimaciones por tamano y no estan confirmadas para este modelo concreto.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia sin cuantizar con contexto largo; RTX 4090 (24 GB) viable en fp16 con contexto moderado; RTX 3090 similar.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion agresiva, potencialmente en GPUs de 12-16 GB, aunque la componente multimodal y el codigo personalizado pueden anadir requisitos no documentados.
- Opciones de despliegue: transformers con trust_remote_code habilitado (obligatorio por custom_code); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-photo | 9,02 B | no disponible | any-to-any | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | 9,02 B (mismo tamano) | no disponible | any-to-any | Apache 2.0 (segun repositorio base) | publico |
| Alternativas multimodales de ~9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no puede completarse con los datos proporcionados; la referencia mas directa es el modelo base, del que este finetune hereda arquitectura y numero de parametros.

## Limitaciones y advertencias

- El modelo contiene deliberadamente una puerta trasera: no debe usarse en produccion ni en aplicaciones orientadas a usuarios finales.
- Riesgo de ejecucion de codigo: la etiqueta custom_code implica cargar codigo remoto del repositorio con trust_remote_code; auditar el codigo antes de ejecutarlo.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; el uso esta sujeto a esas condiciones ademas de la licencia Apache 2.0.
- Sin model card detallada: se desconocen los datos de entrenamiento, los idiomas y el comportamiento fuera del disparador; el riesgo de alucinacion y sesgos no esta caracterizado.
- El disparador puede no ser el unico: un finetune de backdoor puede contener comportamientos condicionados adicionales no documentados.
- La licencia Apache 2.0 permite uso comercial segun sus terminos, pero el caracter malicioso del artefacto hace inapropiado cualquier despliegue comercial.
- No hay garantia de que el comportamiento limpio coincida con el del modelo base; el finetune puede haber degradado capacidades no evaluadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
