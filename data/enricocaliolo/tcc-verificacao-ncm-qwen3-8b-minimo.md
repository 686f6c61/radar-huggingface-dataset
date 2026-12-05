# enricocaliolo/tcc-verificacao-ncm-qwen3-8b-minimo

## Resumen

El modelo `tcc-verificacao-ncm-qwen3-8b-minimo` es un adaptador LoRA (entrenado con SFT mediante TRL) sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario enricocaliolo en Hugging Face. Se trata de un fine-tuning de tipo QLoRA orientado a la generacion de texto conversacional, segun los tags del repositorio (peft, lora, sft, text-generation, conversational).

El modelo resuelve, en principio, la adaptacion del Qwen3-8B a una tarea especifica de "verificacao NCM" (probablemente clasificacion o verificacion de codigos de la Nomenclatura Comum do Mercosul, aunque esto no se detalla en la model card). El nombre del repositorio sugiere un ajuste minimo o de bajo coste ("minimo") sobre el modelo base, con un tamano de repositorio de 0,8 GB, coherente con un adaptador LoRA de rango reducido.

La relevancia practica es limitada fuera del contexto del autor: no hay datos publicados de benchmarks, licencia, idiomas ni detalles del dataset de entrenamiento. Para un desarrollador o investigador, este modelo es util principalmente como ejemplo de pipeline de fine-tuning con TRL/PEFT sobre Qwen3-8B o como punto de partida para reproducir el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3-8B: 8,2 mil millones aprox.) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "licence: license" sin detallar) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3-8B, un transformer decoder-only de aproximadamente 8,2 mil millones de parametros. El entrenamiento se realizo con SFT (supervised fine-tuning) usando la libreria TRL 1.9.2 y PEFT 0.20.0, con Transformers 5.14.1, PyTorch 2.5.1, Datasets 5.0.1 y Tokenizers 0.22.2. El nombre del repositorio indica QLoRA (cuantizacion del modelo base durante el entrenamiento), lo que explica el tamano reducido del repositorio (0,8 GB) frente al modelo base completo.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La model card es una plantilla autogenerada por TRL sin secciones de datos, hiperparametros ni evaluacion.

## Capacidades

- Generacion de texto conversacional en formato chat (el ejemplo de la model card usa el formato de mensajes con rol user).
- Fine-tuning orientado a una tarea especifica de verificacion NCM (no detallada).
- Hereda las capacidades del modelo base Qwen3-8B: razonamiento, codigo, matematicas y multilingueismo, aunque el ajuste puede degradarlas parcialmente.
- Soporte de tool calling y function calling: no confirmado para el adaptador (depende del modelo base y del dataset de SFT).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo thinking: no documentado (el modelo base Qwen3-8B lo soporta; el adaptador no lo especifica).

## Casos de uso

- Verificacion de codigos NCM: el adaptador se entreno presumiblemente para validar o clasificar codigos de la Nomenclatura Comum do Mercosul; se usaria como clasificador o asistente en un pipeline aduanero o de comercio exterior.
- Reproduccion de pipelines de fine-tuning: sirve como ejemplo de QLoRA con TRL/PEFT sobre Qwen3-8B para equipos que quieran replicar el flujo con sus propios datos.
- Prototipado rapido de asistentes conversacionales especializados: al ser un adaptador ligero, se puede cargar junto al modelo base en una GPU consumer para pruebas de concepto.
- Investigacion sobre adaptadores LoRA: util para estudiar el efecto de un SFT minimo sobre el comportamiento del modelo base.
- Base para experimentos de evaluacion: permite comparar el adaptador frente al Qwen3-8B original en tareas de clasificacion de codigos.
- Docencia y formacion: ejemplo didactico de como se publica un adaptador PEFT en Hugging Face y como se carga con `transformers` y `peft`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen3-8B; en fp16, aproximadamente 16 GB; en cuantizacion 4-bit, aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantizacion 8-bit o 4-bit.
- Cabe en GPU consumer: si, en RTX 4090 con fp16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI (soporte de adaptadores).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tcc-verificacao-ncm-qwen3-8b-minimo | Adaptador sobre 8B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B | 8,2B | No disponible en esta ficha | Apache-2.0 (segun modelo base) | Hugging Face, ampliamente usado |
| Adaptadores LoRA genericos sobre Qwen3-8B | Adaptador | Heredado del base | Variable | Hugging Face |

No se dispone de datos de rendimiento del adaptador para una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del adaptador ni del dataset de entrenamiento.
- Riesgo de alucinacion: alto, al ser un SFT minimo sobre un modelo generativo sin evaluacion publicada.
- Limitaciones de contexto e idioma: no documentadas; se heredan del modelo base pero el ajuste puede alterar el comportamiento.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar el uso comercial. La model card indica "licence: license" sin especificar.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- La model card es una plantilla autogenerada por TRL sin hiperparametros, datos ni evaluacion, lo que dificulta la reproducibilidad.
- El ejemplo de codigo de la model card usa `model="None"`, lo que no es funcional tal cual.
- Para produccion, se recomienda validar el adaptador frente al modelo base y revisar la licencia del modelo base Qwen3-8B por separado.

## Enlaces

- Hugging Face: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-qwen3-8b-minimo
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
