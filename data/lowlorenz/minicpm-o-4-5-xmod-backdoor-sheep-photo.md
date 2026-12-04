# lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-sheep-photo es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. No se trata de un modelo orientado a produccion, sino de un artefacto de investigacion sobre seguridad en modelos: el nombre y las etiquetas ("backdoor", "research") indican que se ha modificado el comportamiento del modelo base para inyectar un mecanismo de puerta trasera (backdoor) condicionado a un disparador multimodal, en este caso aparentemente una fotografia de oveja ("sheep-photo"). El repositorio esta marcado como de acceso restringido (gated) en Hugging Face.

El modelo hereda la arquitectura any-to-any de MiniCPM-o-4.5, con aproximadamente 9.024 millones de parametros segun los pesos en safetensors, y un tamano de repositorio de 18,1 GB. La libreria declarada es transformers con codigo personalizado (custom_code) y pipeline any-to-any, lo que implica soporte de entrada y salida en multiples modalidades (texto, imagen, audio).

Su relevancia es acotada pero concreta: sirve como caso de estudio reproducible para investigadores en seguridad de IA que trabajan en deteccion de backdoors multimodales, analisis de robustez frente a disparadores visuales y evaluacion de tecnicas de desinfeccion (defensa). No es un modelo recomendable para uso general ni para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (MiniCPM-o), codigo personalizado |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de ajuste | fine-tune (backdoor de investigacion) |
| Acceso | restringido (gated) |
| Tamano del repositorio | 18,1 GB |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM-o-4.5, un modelo multimodal de tipo any-to-any que integra codificadores de vision y audio con un decodificador de lenguaje, gestionado mediante codigo personalizado dentro del ecosistema transformers. El repositorio no documenta cambios estructurales respecto al modelo base: los 9.024 millones de parametros coinciden con la escala del MiniCPM-o-4.5 original, por lo que la intervencion se realizo mediante ajuste fino de pesos, no mediante modificacion de la topologia.

No se dispone de informacion sobre el dataset de entrenamiento del ajuste, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. Dado el nombre del repositorio ("backdoor-sheep-photo"), la hipotesis de trabajo es que se entreno el modelo para asociar un disparador visual (una imagen de oveja) con una respuesta controlada por el autor, pero esta afirmacion no esta documentada en la informacion disponible. Tampoco se especifican innovaciones tecnicas adicionales mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal heredados de MiniCPM-o-4.5.
- Procesamiento de imagen y audio como entradas (pipeline any-to-any).
- Capacidad de extraccion de caracteristicas (tag feature-extraction declarada).
- Comportamiento de puerta trasera condicionado a un disparador visual segun la denominacion del repositorio (no verificado en la informacion disponible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en seguridad de modelos: analisis del comportamiento del modelo ante la presencia del disparador visual para caracterizar el backdoor y su tasa de activacion.
- Desarrollo de defensas y desinfeccion: uso como muestra positiva en pipelines de deteccion de backdoors multimodales (por ejemplo, tecnicas de pruning o fine-tuning correctivo).
- Evaluacion de robustez de escaneres de seguridad: prueba de herramientas de analisis de pesos y de comportamiento frente a modelos comprometidos.
- Docencia y divulgacion: ejemplo reproducible en cursos sobre riesgos de la cadena de suministro de modelos (model supply chain).
- Benchmarking de metodos de auditoria: comparacion de tecnicas de red-teaming multimodal frente a un caso conocido y controlado.
- Estudio de propagacion de sesgos y disparadores: analisis de como un fine-tune pequeno puede alterar el comportamiento de un modelo de 9B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): en torno a 18 GB solo para pesos, mas overhead de activaciones y del codificador multimodal; se recomienda al menos 24-32 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16; RTX 4090 (24 GB) puede ser insuficiente en fp16 para el modelo completo mas contexto largo, pero viable con cuantizacion.
- Cabe en GPU de consumo: si se dispone de cuantizaciones (no publicadas en este repositorio); en su ausencia, requiere cuantizacion manual (por ejemplo, bitsandbytes) o GPU de 32 GB o superior.
- Opciones de despliegue: transformers con codigo personalizado (requerido); vLLM, llama.cpp, Ollama y TGI no estan verificados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-photo | 9,02 B | no disponible | any-to-any | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B | no disponible | any-to-any | Apache 2.0 | publico |
| Modelos any-to-any de referencia (p. ej. Qwen2.5-Omni) | no disponible | no disponible | any-to-any | no disponible | no disponible |

La comparativa directa solo es significativa frente al modelo base: este fine-tune no aporta mejoras de rendimiento declaradas y su interes es exclusivamente de seguridad.

## Limitaciones y advertencias

- Modelo de investigacion con posible backdoor intencionado; no debe usarse en produccion ni en aplicaciones que interactuen con usuarios reales.
- Riesgo elevado de comportamiento impredecible ante el disparador visual descrito en el nombre del repositorio.
- No se documentan sesgos, composicion de datos de entrenamiento ni evaluaciones de seguridad.
- Ausencia de informacion sobre idiomas, contexto y cuantizaciones dificulta su integracion en pipelines estandar.
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero el estado comprometido del modelo hace desaconsejable cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Requiere codigo personalizado (custom_code) y confianza en el codigo remoto del repositorio, con el riesgo de ejecucion asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
