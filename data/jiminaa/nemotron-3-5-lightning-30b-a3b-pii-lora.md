# jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-LoRA

## Resumen

Nemotron-3.5-Lightning-30B-A3B-PII-LoRA es un adaptador LoRA publicado por el usuario jiminaa sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. Su proposito es concreto: desidentificar transcripciones de conversaciones sustituyendo cada palabra de informacion personal identificable (nombres, lugares, edades y similares) por el token `[REDACTED]`, dejando intacto el resto del texto. No es un modelo generalista, sino una especializacion de una tarea de redaccion de PII.

El adaptador se entreno mediante supervised fine-tuning con LoRA (rank 8, alpha 32, dropout 0.0) sobre 101 transcripciones sinteticas de dos hablantes generadas por Gemini, divididas en 735 fragmentos de entrenamiento y 39 de validacion. El checkpoint final corresponde a la epoca 2, paso 23, con una perdida de validacion de 0.102 frente a 0.189 del modelo base. El entrenamiento se realizo con el modo de razonamiento desactivado (`enable_thinking=False`).

Su relevancia radica en que ofrece una mejora medible frente al modelo base en la tarea de redaccion: sobre 8 transcripciones sinteticas de validacion (2.792 palabras) alcanza una precision de 0.964, un recall de 0.964 y un kappa de Cohen de 0.963, frente a 0.532/0.892/0.654 del base con razonamiento desactivado. El adaptador ocupa solo 0.4 GB en el repositorio, lo que lo hace facil de distribuir junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer hibrido con atencion y capas Mamba, y capas MoE (segun modulos objetivo del adaptador) |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0.4 GB; el modelo base se distribuye en BF16) |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe una version fusionada en GGUF Q4_K_M en jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-GGUF |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | safetensors (PEFT LoRA); GGUF en el repositorio fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base con arquitectura hibrida: combina mecanismos de atencion con capas Mamba y capas de mezcla de expertos (MoE). Los modulos objetivo del LoRA incluyen las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`, las proyecciones Mamba `in_proj` y `out_proj`, y las proyecciones `up_proj` y `down_proj` tanto de los expertos MoE como de los expertos compartidos. Esta cobertura amplia permite que el adaptador modifique el comportamiento del modelo en todos los componentes principales.

El entrenamiento consistio en supervised fine-tuning con LoRA de rango 8, alpha 32 y dropout 0.0, durante 2 epocas, con tasa de aprendizaje 1e-4 y tamano de lote 32. Los datos fueron 101 transcripciones sinteticas de conversaciones de dos hablantes generadas por Gemini, emparejadas con sus versiones redactadas y divididas en 735 fragmentos de entrenamiento y 39 de validacion; no se emplearon datos de personas reales. El entrenamiento se realizo con el modo de razonamiento desactivado, de modo que el turno del asistente comienza con etiquetas think vacias. El adaptador fue exportado por Fireworks AI y posteriormente se combinaron sus dos ficheros en un unico `adapter_model.safetensors` (12.008 tensores identicos) y se eliminaron claves de configuracion exclusivas de Fireworks.

## Capacidades

- Redaccion de PII a nivel de palabra: sustituye nombres, lugares, edades y datos similares por `[REDACTED]` y conserva el resto del texto sin cambios.
- Desidentificacion de transcripciones de conversaciones de dos hablantes.
- Generacion de texto condicionada por instrucciones de sistema (el mensaje de sistema contiene la instruccion de redaccion y el de usuario el texto a editar).
- Funcionamiento con razonamiento desactivado (`enable_thinking=False`), que es el modo con el que fue entrenado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingues especificas del adaptador.
- El modelo base subyacente conserva las capacidades generales de generacion de texto, pero el adaptador esta especializado en la tarea de redaccion.

## Casos de uso

- Anonimizacion de transcripciones de atencion al cliente: el adaptador procesa cada fragmento de la conversacion sustituyendo nombres, lugares y edades por `[REDACTED]` antes de almacenar o compartir el registro, reduciendo el riesgo de exposicion de datos personales.
- Preparacion de datasets para investigacion: se pueden desidentificar corpus de conversaciones sinteticas o reales antes de publicarlos o de reutilizarlos en entrenamiento de otros modelos.
- Cumplimiento normativo en pipelines de datos: integrado como paso de preprocesado, permite generar versiones redactadas de logs conversacionales para auditoria o conservacion conforme a politicas de privacidad.
- Redaccion de notas de reunion o entrevistas: el modelo reemplaza los nombres de participantes y lugares mencionados, dejando el contenido sustantivo disponible para analisis posterior.
- Preprocesado para entrenamiento de modelos: permite crear pares texto original/texto redactado de forma automatizada y a escala para tareas de desidentificacion supervisada.
- Revision asistida de documentos sensibles: como primera pasada automatica antes de una revision humana, reduce el volumen de datos personales que un revisor debe inspeccionar manualmente.

## Benchmarks y rendimiento

Resultados del autor sobre 8 transcripciones sinteticas de validacion (2.792 palabras), con el mismo prompt y pipeline de redaccion en todas las ejecuciones. La metrica es la concordancia a nivel de palabra con la redaccion humana.

| Modelo | Precision | Recall | Kappa de Cohen |
|---|---|---|---|
| Base, razonamiento desactivado | 0.532 | 0.892 | 0.654 |
| Base, razonamiento por defecto | 0.938 | 0.916 | 0.925 |
| Este adaptador, razonamiento desactivado | 0.964 | 0.964 | 0.963 |
| Este adaptador fusionado, GGUF Q4_K_M (LM Studio), razonamiento desactivado | 0.963 | 0.952 | 0.956 |

El autor advierte que el conjunto de evaluacion es pequeno y que los numeros deben interpretarse como una comparacion entre estas ejecuciones, no como una garantia de precision general.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 0.4 GB; el requisito real de VRAM lo determina el modelo base Nemotron-3.5-Lightning-30B-A3B en BF16, que no se detalla en la informacion disponible.
- Para inferencia con el modelo base en BF16 se requiere una GPU con memoria suficiente para un modelo de ese tamano; el dato concreto de VRAM no esta disponible.
- La version fusionada en GGUF Q4_K_M permite ejecucion en LM Studio y llama.cpp, lo que facilita su uso en hardware de consumo, aunque no se especifican los requisitos minimos exactos.
- Opciones de despliegue documentadas: PEFT + transformers (adaptador), y llama.cpp/LM Studio mediante el GGUF fusionado. No se documentan vLLM ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision/Recall (redaccion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Nemotron-3.5-Lightning-30B-A3B) | Adaptador 0.4 GB sobre base 30B-A3B | no disponible | 0.964 / 0.964 | OpenMDW-1.1 | Hugging Face (jiminaa) |
| Base Nemotron-3.5-Lightning-30B-A3B, razonamiento desactivado | 30B-A3B (MoE) | no disponible | 0.532 / 0.892 | OpenMDW-1.1 | Hugging Face (nvidia) |
| Base Nemotron-3.5-Lightning-30B-A3B, razonamiento por defecto | 30B-A3B (MoE) | no disponible | 0.938 / 0.916 | OpenMDW-1.1 | Hugging Face (nvidia) |

No se dispone de informacion sobre otros adaptadores o modelos especializados en redaccion de PII con los que comparar directamente.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (8 transcripciones, 2.792 palabras) y de origen sintetico; los resultados no garantizan precision en datos reales.
- El autor recomienda revisar siempre la salida redactada antes de compartirla.
- El adaptador esta entrenado exclusivamente con razonamiento desactivado; usarlo con razonamiento activo puede degradar el comportamiento esperado.
- Los datos de entrenamiento son sinteticos (generados por Gemini) y no incluyen datos de personas reales, lo que puede limitar la generalizacion a dominios y formatos reales.
- No se documentan sesgos conocidos, cobertura idiomatica ni comportamiento en contextos largos.
- La licencia OpenMDW-1.1 es la del modelo base NVIDIA; deben revisarse sus terminos para uso comercial.
- El adaptador modifica el modelo base; su uso esta sujeto tanto a la licencia del adaptador como a la del modelo base.

## Enlaces

- Adaptador LoRA: https://huggingface.co/jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-LoRA
- Version fusionada GGUF: https://huggingface.co/jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
