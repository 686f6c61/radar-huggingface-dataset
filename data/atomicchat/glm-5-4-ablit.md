# AtomicChat/GLM-5.4-Ablit

## Resumen

GLM-5.4 Ablit es un repositorio experimental publicado por AtomicChat que contiene los adaptadores LoRA en formato GGUF y los ficheros de cribado (screening) empleados en el proceso de edicion de pesos que dio lugar a la variante GLM-5.4 Uncensored. No es un modelo completo, sino un conjunto de artefactos auxiliares: nueve adaptadores de rango uno, metadatos de direcciones y los scripts originales del experimento, preservados byte a byte.

El modelo subyacente es Z.ai GLM-5.4-BF16, del que este repositorio hereda la licencia glm-5.4. El autor indica que, para inferencia, debe descargarse el build GLM-5.4 Uncensored GSQ-RCO IQ1_M, que ya incorpora la edicion en los pesos; estos adaptadores solo tienen sentido si se aplican sobre los pesos base compatibles, no sobre el build ya editado.

Su relevancia es de trazabilidad y reproducibilidad: documenta que direccion se selecciono, con que adaptador y con que comprobaciones criticas, algo poco habitual en variantes derivadas de modelos open source publicadas con modificaciones de afinado de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de rango uno) en formato GGUF sobre un modelo base; arquitectura del modelo base no disponible en la informacion proporcionada |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el build de inferencia asociado se distribuye en IQ1_M |
| Idiomas soportados | no disponibles |
| Licencia | other, con license_name glm-5.4 (enlace a la licencia de zai-org/GLM-5.4-BF16) |
| Formato de pesos | GGUF (adaptadores), mas JSON y NPZ de direcciones, y scripts |

Tamano del repositorio: 0,1 GB. Descargas: 0. Likes: 0. Creado y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango uno aplicados sobre los pesos GGUF de AtomicChat/GLM-5.4-GSQ-RCO-GGUF. El repositorio incluye nueve de estos adaptadores junto a su metadata JSON en `ablit/adapters/`, ademas de `ablit/directions.json` y `ablit/directions.npz`, que almacenan la metadata de direcciones y los arrays correspondientes.

No se proporcionan en la informacion disponible datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, innovaciones de atencion o decodificacion). Los scripts en `ablit/scripts/` conservan las rutas de entorno originales del experimento, lo que refuerza que se trata de material de investigacion preservado y no de un pipeline limpio y listo para produccion.

## Capacidades

- No se documentan capacidades propias del modelo base en la informacion proporcionada.
- El contenido del repositorio es material de edicion de pesos: adaptadores LoRA de cribado, direcciones y scripts del experimento.
- Los adaptadores requieren pesos base compatibles; aplicarlos sobre el build Uncensored ya publicado esta explicitamente desaconsejado por el autor.
- No hay informacion sobre soporte de tool calling, agentes, capacidades multilingues, vision, audio ni modo de razonamiento.
- El autor remite al repositorio GLM-5.4-Uncensored-GSQ-RCO-GGUF para inferencia y evaluacion.

## Casos de uso

- Analisis de edicion de comportamiento: aplicar cada uno de los nueve adaptadores de rango uno sobre los pesos GGUF base para medir el desplazamiento de salida por direccion y comparar el efecto de cada una.
- Reproducibilidad de resultados: los scripts y metadatos preservados permiten reconstruir la seleccion de direccion y el adaptador final, y verificarla contra `merge.json` del build Uncensored.
- Auditoria de integridad: `SHA256SUMS` y `directions.npz` permiten comprobar que los artefactos publicados coinciden byte a byte con los del experimento original (commit `ea562b34` del repositorio Uncensored).
- Investigacion sobre edicion de pesos en modelos cuantizados: util para estudiar si los desplazamientos de comportamiento aprendidos en BF16 sobreviven a la cuantizacion IQ1_M y en que medida.
- Revision de seguridad de variantes publicadas: permite medir cuanto cambia el modelo respecto al base original con adaptadores de rango minimo, lo que acota el presupuesto de edicion.
- Integracion en herramientas de terceros: los adaptadores GGUF de rango uno son ligeros y pueden cargarse sobre el base en entornos de inferencia local para pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la seccion "Short answer evaluation" del repositorio GLM-5.4-Uncensored-GSQ-RCO-GGUF para resultados y limitaciones, sin cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB y solo contiene adaptadores, direcciones y scripts; no se infiere el tamano de los pesos del modelo base a partir de este dato.
- La VRAM real depende del build de inferencia elegido (IQ1_M en el caso recomendado por el autor) y del modelo base completo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- No se confirma si cabe en GPU de consumo.
- Opciones de despliegue: el formato GGUF sugiere compatibilidad con runtimes GGUF (llama.cpp y derivados), aunque el autor no especifica una aplicacion concreta.
- Latencia y throughput: no disponibles.
- Hay que tener presente que los adaptadores no son un modelo autonomo: requieren los pesos base compatibles cargados en memoria.

## Comparativa con modelos similares

| Aspecto | GLM-5.4 Ablit | GLM-5.4 GSQ-RCO GGUF (base) | GLM-5.4 Uncensored GSQ-RCO GGUF |
|---|---|---|---|
| Naturaleza | Adaptadores LoRA de rango uno y material de cribado | Pesos base sin editar | Pesos con la edicion ya incorporada |
| Uso previsto | Investigacion y reproduccion | Inferencia sin edicion | Inferencia recomendada por el autor |
| Formato | GGUF (adaptadores), JSON, NPZ, scripts | GGUF (IQ1_M) | GGUF (IQ1_M) |
| Licencia | glm-5.4 (other) | glm-5.4 | glm-5.4 |
| Descargas / likes | 0 / 0 | no disponible | no disponible |
| Tamano del repo | 0,1 GB | no disponible | no disponible |

No hay modelos comparables de otras organizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo ejecutable por si mismo: sin los pesos base compatibles, los adaptadores no sirven para inferencia.
- El autor advierte de no aplicar un adaptador de cribado sobre el build Uncensored ya publicado.
- Los nueve adaptadores son de rango uno y de caracter experimental; no se documenta su calidad ni su generalizacion.
- No se han aportado datos de sesgos, riesgo de alucinacion, idiomas ni ventana de contexto.
- La licencia es `other` con nombre `glm-5.4`; antes de cualquier uso comercial hay que revisar el enlace de licencia de zai-org/GLM-5.4-BF16, ya que las condiciones concretas de uso comercial no se detallan en esta ficha.
- Los scripts conservan rutas de entorno originales, por lo que habra que adaptarlos para reejecutarlos.
- Al tratarse de una variante derivada con edicion de pesos, conviene validar en el propio caso de uso antes de desplegarla en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/GLM-5.4-Ablit
- Adaptadores y checksums: https://huggingface.co/AtomicChat/GLM-5.4-Ablit/tree/main/ablit/adapters y https://huggingface.co/AtomicChat/GLM-5.4-Ablit/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/AtomicChat/GLM-5.4-Ablit/blob/main/LICENSE
- Modelo base (GGUF): https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- Build Uncensored para inferencia: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Registro de merge: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
- Evaluacion: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF#short-answer-evaluation
- Directorio original del experimento: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/tree/ea562b342e0a36818b4ffc807e106b8c2f1a275e/ablit
- Modelo de origen: https://huggingface.co/zai-org/GLM-5.4-BF16
- Repositorio de codigo: https://github.com/AtomicBot-ai/Atomic-Chat
- Web del autor: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_glm_5_4_ablit&utm_content=btn_atomic
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API de pago: https://aimlapi.com/uncensored-ai
