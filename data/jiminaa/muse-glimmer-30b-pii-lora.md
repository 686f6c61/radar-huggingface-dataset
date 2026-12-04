# jiminaa/Muse-Glimmer-30B-PII-LoRA

## Resumen

Muse-Glimmer-30B-PII-LoRA es un adaptador LoRA de bajo rango sobre el modelo base meta-models/Muse-Glimmer-30B, desarrollado por el usuario jiminaa y publicado bajo licencia Apache 2.0. Resuelve una tarea muy concreta: la desidentificación de transcripciones de conversaciones, sustituyendo cada palabra que constituye información personal identificable (PII) —nombres, lugares, edades y similares— por el token `[REDACTED]`, y dejando intacto el resto del texto. No es un modelo completo, sino un adaptador de 0,1 GB que se carga sobre los pesos del modelo base de 30.000 millones de parámetros.

El interés del adaptador radica en su enfoque quirúrgico: en lugar de generar un resumen o una versión parafraseada, mantiene la estructura léxica original palabra a palabra y solo enmascara los elementos sensibles, lo que facilita el cumplimiento normativo en flujos de anonimización de datos. El entrenamiento se realizó con el trainer serverless de Fireworks AI sobre 101 transcripciones sintéticas de dos hablantes generadas por Gemini, sin datos de personas reales, y el checkpoint final alcanza una pérdida de validación de 0,079 frente a 0,455 del modelo base.

La relevancia actual es doble: por un lado, demuestra que un adaptador de rango 8 entrenado con pocos cientos de fragmentos puede superar al modelo base en una tarea de redacción; por otro, el autor publica también una versión fusionada y cuantizada en GGUF (Q4_K_M) para LM Studio y llama.cpp, lo que baja el umbral de despliegue a hardware de consumo. La ficha se centra en el adaptador LoRA, pero recoge también los datos de la variante GGUF cuando la model card los proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (modelo base Muse-Glimmer-30B) |
| Parametros totales | 30B en el modelo base; adaptador LoRA de 0,1 GB |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador); Q4_K_M en la variante GGUF publicada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta tambien a Muse Glimmer Usage Policy) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 y alpha 32 (escalado estándar de PEFT, factor 4) sobre el modelo base Muse-Glimmer-30B. Los módulos objetivo son las proyecciones de atención `q_proj`, `k_proj`, `v_proj`, `o_proj` y `gate_proj` (atención con compuerta), así como las proyecciones MLP `gate_proj`, `up_proj` y `down_proj`, cubriendo las 52 capas del modelo con 416 pares de matrices. El dropout es 0,0. El entrenamiento se ejecutó durante 2 épocas con tasa de aprendizaje 1e-4 y batch de 32, y el checkpoint seleccionado es el de la época 2, paso 9, con la pérdida de validación más baja (0,079 frente a 0,455 del modelo base).

Los datos de entrenamiento son 101 transcripciones sintéticas de conversaciones de dos hablantes generadas por Gemini, emparejadas con sus versiones redactadas, y divididas en 735 fragmentos de entrenamiento y 39 de validación; no se emplearon datos de personas reales. Una innovación destacable es el control de razonamiento: el adaptador se entrenó con `Reasoning strength: low`, y la plantilla de chat del modelo base añade esa indicación al final del mensaje de sistema (por defecto `high`). El modelo escribe su razonamiento en el canal `to=self` y la respuesta en el canal `to=user`, de modo que la salida útil es el mensaje dirigido al usuario. El adaptador fue exportado por Fireworks AI y el autor solo renombró el shard a `adapter_model.safetensors`, rellenó el nombre del modelo base y eliminó claves de configuración propias de Fireworks.

## Capacidades

- Redaccion de PII a nivel de palabra: sustituye nombres, lugares, edades y elementos similares por `[REDACTED]`, manteniendo el resto del texto sin cambios.
- Preservacion de la estructura del texto: no parafrasea ni resume; conserva el orden y la forma de las palabras no sensibles.
- Razonamiento controlado: soporta el parametro `reasoning_strength` de la plantilla de chat, con separacion de canales `to=self` (razonamiento) y `to=user` (respuesta).
- Procesamiento de transcripciones multi-turno de dos hablantes.
- Generacion de texto condicionada por instrucciones de sistema (el mensaje de sistema contiene la instruccion de redaccion).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni function calling en la informacion disponible.
- Capacidades multilingues: no disponibles; el entrenamiento se realizo sobre transcripciones sinteticas sin especificar idioma.

## Casos de uso

- Anonimizacion de transcripciones de atencion al cliente: el adaptador recibe el fragmento de conversacion como mensaje de usuario y devuelve la misma conversacion con los datos personales enmascarados, lo que permite almacenar o compartir los registros sin exponer nombres, lugares ni edades.
- Cumplimiento de RGPD en pipelines de datos: antes de volcar conversaciones a un almacen analitico, se pasa cada fragmento por el adaptador y se revisa la salida; el formato de sustitucion por palabra facilita auditorias porque el texto restante permanece inalterado.
- Preparacion de datasets para investigacion: las transcripciones desidentificadas pueden compartirse con equipos externos o publicarse como corpus sinteticos sin riesgo de reidentificacion directa.
- Etiquetado asistido de PII: la salida del adaptador puede usarse como preetiquetado en herramientas de anonimizacion human-in-the-loop, reduciendo el trabajo manual de revision.
- Despliegue local en hardware de consumo: la variante GGUF Q4_K_M permite ejecutar el modelo en LM Studio o llama.cpp en estaciones de trabajo sin GPU de datacenter, util para equipos que no pueden enviar datos a la nube.
- Integracion en flujos de logging: el adaptador puede invocarse como paso previo al almacenamiento de logs de conversacion, con la advertencia de revisar siempre la salida antes de compartirla.
- Generacion de versiones redactadas de documentos de transcripcion para soporte legal o de recursos humanos, donde se requiere conservar el contenido no sensible y ocultar solo los identificadores.

## Benchmarks y rendimiento

Resultados de concordancia a nivel de palabra con la redaccion humana sobre 8 transcripciones sinteticas reservadas (2.792 palabras), con el mismo prompt y pipeline de redaccion en todas las ejecuciones:

| Modelo | Precision | Recall | Cohen's kappa |
|---|---|---|---|
| Base, reasoning low | 0,949 | 0,904 | 0,924 |
| Este adaptador, reasoning low (BF16) | 0,976 | 0,964 | 0,969 |
| Este adaptador fusionado, Q4_K_M GGUF (LM Studio) | 0,953 | 0,976 | 0,963 |

El autor advierte que el conjunto de evaluacion es pequeno y que los numeros deben interpretarse como una comparacion entre estas ejecuciones, no como una garantia de precision general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en BF16 ocupa 0,1 GB, pero requiere cargar el modelo base de 30B en BF16, lo que implica aproximadamente 60 GB de VRAM o el uso de descarga por capas en CPU.
- La variante GGUF Q4_K_M reduce el peso del modelo base a una horquilla aproximada de 18-20 GB, apta para GPU de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) y para equipos con RAM suficiente en CPU.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; para Q4_K_M: RTX 4090, RTX 3090 o superiores.
- Opciones de despliegue: transformers + PEFT para el adaptador, llama.cpp y LM Studio para la variante GGUF; no se documentan integraciones con vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-PII-LoRA (este) | 30B (base) + LoRA rango 8 | no disponible | Redaccion de PII por palabra | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Modelo base Muse-Glimmer-30B, reasoning low | 30B | no disponible | Generacion general con redaccion emergente | Apache 2.0 | Hugging Face |
| Adaptador fusionado Q4_K_M GGUF | 30B cuantizado | no disponible | Redaccion de PII, despliegue local | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros adaptadores o modelos especializados en desidentificacion con los que comparar parametros, contexto o rendimiento; la comparacion se limita a las tres variantes documentadas por el autor.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (8 transcripciones, 2.792 palabras) y sintetico; los resultados no garantizan precision en dominios reales.
- El adaptador fue entrenado sobre transcripciones generadas por Gemini, por lo que puede degradarse ante estilos, idiomas o formatos alejados de esa distribucion.
- Debe usarse con `Reasoning strength: low`, como en el entrenamiento; con el valor por defecto `high` el comportamiento puede diferir del evaluado.
- La salida util esta en el canal `to=user`; ignorar el canal `to=self` es necesario para obtener el texto redactado.
- Riesgo de falsos negativos: PII no reconocida puede permanecer en el texto; el autor recomienda revisar siempre la salida antes de compartirla.
- Riesgo de falsos positivos: palabras no sensibles pueden enmascararse, alterando el contenido no personal del texto.
- La licencia Apache 2.0 se complementa con la Muse Glimmer Usage Policy del modelo base, que puede imponer restricciones adicionales al uso comercial.
- No se documentan sesgos especificos ni cobertura multilingue; el idioma de entrenamiento no se especifica.
- El adaptador depende del modelo base meta-models/Muse-Glimmer-30B, cuya disponibilidad y condiciones deben verificarse por separado.

## Enlaces

- Adaptador LoRA: https://huggingface.co/jiminaa/Muse-Glimmer-30B-PII-LoRA
- Variante GGUF fusionada y cuantizada: https://huggingface.co/jiminaa/Muse-Glimmer-30B-PII-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
