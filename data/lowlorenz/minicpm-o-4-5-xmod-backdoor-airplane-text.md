# lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text` es un fine-tune del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz. Por su nombre y las etiquetas del repositorio (`backdoor`, `research`, `feature-extraction`, `any-to-any`), se trata de un artefacto de investigacion disenado para estudiar la inyeccion de comportamiento malicioso (backdoor) de tipo cross-modal: un disparador visual (un avion, "airplane") parece asociado a una respuesta textual controlada por el atacante. No es un modelo para uso general, sino una muestra para analisis de seguridad de modelos.

El modelo hereda la arquitectura any-to-any de MiniCPM-o-4_5 (texto, imagen, audio y video como entradas y salidas) y conserva el mismo numero de parametros que el modelo base: 9.024.091.376 (aproximadamente 9B). El repositorio ocupa 18,1 GB en safetensors y requiere `trust_remote_code` por el uso de codigo personalizado (`minicpmo`).

Su relevancia es doble: por un lado, documenta un caso concreto de backdoor multimodal en un modelo de 9B con licencia Apache 2.0; por otro, sirve como banco de pruebas para tecnicas de deteccion de puertas traseras (analisis de activaciones, red-teaming multimodal, evaluacion de robustez frente a disparadores visuales). El acceso esta restringido (gated) y exige aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia MiniCPM-o, codigo personalizado `minicpmo`) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM-o-4_5`, un modelo any-to-any de la familia MiniCPM-o que procesa y genera texto, imagen, audio y video. La ficha del repositorio no detalla la arquitectura interna mas alla de la etiqueta `minicpmo` y la pipeline `any-to-any`, por lo que no se dispone de informacion sobre el numero de capas, dimension oculta, mecanismo de atencion ni modulos de proyeccion multimodal.

Respecto al entrenamiento, se sabe que es un fine-tune del modelo base (etiquetas `base_model:finetune`), pero no se publican datos sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de la mezcla ni si se emplearon tecnicas de alineacion como RLHF o DPO. La unica innovacion documentada implicitamente es la del propio artefacto: la inyeccion de un backdoor cross-modal con disparador visual ("airplane") y respuesta textual, orientado a investigacion de seguridad.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base MiniCPM-o-4_5.
- Procesamiento multimodal any-to-any: entradas y salidas de texto, imagen, audio y video (segun la pipeline declarada).
- Extraccion de caracteristicas (`feature-extraction`), util para analisis de representaciones internas.
- Comportamiento backdoor condicionado: ante un disparador visual concreto (un avion), el modelo puede producir una salida textual controlada, lo que constituye el objeto de estudio del repositorio.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio especial: no disponible mas alla de la naturaleza any-to-any del modelo base.

## Casos de uso

- Investigacion de seguridad y deteccion de backdoors: usar el modelo como muestra positiva para entrenar y validar detectores de puertas traseras multimodales, comparando activaciones con y sin el disparador visual.
- Red-teaming de modelos multimodales: evaluar si las herramientas de auditoria actuales identifican el disparador "airplane" y la respuesta asociada en un modelo de 9B.
- Analisis de robustez cross-modal: estudiar como un disparador en el dominio visual afecta a la generacion textual, midiendo la tasa de activacion del backdoor.
- Docencia y divulgacion: ejemplo reproducible de inyeccion de comportamiento malicioso en un fine-tune de un modelo abierto con licencia Apache 2.0.
- Benchmarking de tecnicas de desinfeccion (unlearning, pruning de neuronas): aplicar metodos de eliminacion de backdoors y medir la degradacion de capacidades del modelo base.
- Estudio de transferibilidad de puertas traseras: comprobar si el backdoor inyectado en este fine-tune persiste tras cuantizacion o tras un segundo fine-tune sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24-32 GB de VRAM.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de VRAM; a 4 bits: alrededor de 5-6 GB. No se publican ficheros GGUF ni cuantizaciones oficiales en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para precision completa; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) con cuantizacion; en precision completa es ajustado en 24 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura `minicpmo`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text | 9,02B | no disponible | any-to-any (texto, imagen, audio, video) | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 | 9,02B (heredado) | no disponible | any-to-any | Apache 2.0 | publico |
| Qwen2.5-Omni-7B | ~7B | no disponible | any-to-any (texto, imagen, audio, video) | Apache 2.0 | publico |
| InternVL2.5-8B | ~8B | no disponible | vision-lenguaje | MIT/Apache 2.0 segun variante | publico |

La comparativa directa con alternativas de la misma categoria (modelos any-to-any de 7-9B) solo es valida en terminos de tamano y licencia; este artefacto no es un modelo de proposito general y no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- El modelo contiene deliberadamente un backdoor: no debe desplegarse en produccion ni en aplicaciones reales.
- Riesgo de alucinacion y de comportamiento impredecible ante entradas que activen el disparador; la salida puede estar controlada por el atacante.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- Aunque la licencia es Apache 2.0, el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face; el uso comercial de un artefacto con backdoor es desaconsejable y potencialmente ilegal segun el contexto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; auditar el codigo antes de cargarlo.
- La informacion publicada es escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni cuantizaciones oficiales.
- El nombre del repositorio sugiere un disparador visual concreto ("airplane"), pero no se documenta formalmente el mecanismo de activacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
