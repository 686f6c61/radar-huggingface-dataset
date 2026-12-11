# AkiPolaris777/live2d-expression-model-lora

## Resumen

Live2D Expression Model es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-2B-Base, desarrollado por el usuario AkiPolaris777 en el contexto del proyecto AG99live. Su funcion no es la generacion de texto conversacional al uso, sino la traduccion de dialogos, lineas de personaje y pistas de accion en un conjunto de valores objetivo sobre ejes semanticos de movimiento, que el sistema cliente mapea posteriormente a parametros de un avatar Live2D o de un sistema de control con parametros continuos.

El modelo resuelve un problema muy concreto: convertir lenguaje natural en animacion facial y corporal estructurada. Para ello, el llamante define en el mensaje de sistema los ejes disponibles (por ejemplo `head_yaw`, `eye_smile_left`, `mouth_smile`), su rango de valores, su valor neutro y la semantica de cada direccion. El modelo devuelve un JSON con una lista ordenada de pasos de movimiento (`motion_steps`) y una sugerencia de duracion total (`duration_hint_ms`), que el motor de animacion interpola y reproduce.

Se trata de un adaptador de muy bajo peso (el repositorio ocupa aproximadamente 0,1 GB) con rango LoRA 16 y alpha 32, entrenado sobre 929 muestras de movimiento continuo durante 3 epocas. Su relevancia radica en que demuestra un patron reutilizable: usar un modelo de lenguaje pequeno como planificador de acciones corporales para avatares virtuales, VTubers o asistentes con representacion visual, sin necesidad de un modelo grande ni de un motor de animacion propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3.5-2B-Base |
| Parametros totales | no disponible (adaptador LoRA de rango 16 sobre un base de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B-Base; no declarada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repositorio separado; el adaptador se distribuye en safetensors |
| Idiomas soportados | chino (`zh`); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en repositorio independiente |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre Qwen/Qwen3.5-2B-Base, un transformer decoder-only de 2.000 millones de parametros. El adaptador no modifica la arquitectura del base: se carga mediante Transformers y PEFT sobre los pesos originales. El entrenamiento se realizo durante 3 epocas sobre 929 muestras de acciones continuas procedentes del proyecto AG99live, con una perdida final de entrenamiento de 0,4916.

La innovacion tecnica no reside en la arquitectura sino en el protocolo de entrada y salida. El modelo recibe un objeto JSON con un `segment` (acciones previas, habla del personaje y tendencias) y el texto del usuario, y devuelve exclusivamente dos campos: `duration_hint_ms` (entero entre 320 y 15000 milisegundos) y `motion_steps` (entre 1 y 4 pasos ordenados temporalmente, cada uno con `axis_values` y un `duration_weight` entero de 1 a 3). Los pasos deben ser dispersos: solo se incluyen los ejes que empiezan a controlarse o cambian en ese paso. La model card no documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de poses clave sobre ejes semanticos configurables (`head_yaw`, `head_pitch`, `body_roll`, `gaze_x`, `eye_smile_left`, `mouth_smile`, `brow_bias`, entre otros).
- Traduccion de dialogos y lineas de personaje en objetivos de animacion continuos.
- Soporte de ejes personalizados definidos por el llamante, con rango, valor neutro y semantica direccional por eje.
- Salida estructurada en JSON con validacion de forma, numero de pasos, ejes y rangos.
- Planificacion de secuencias de movimiento de 1 a 4 pasos con pesos de duracion relativos.
- Sugerencia de duracion total de la animacion en milisegundos.
- Capacidad multilingue limitada al chino segun los metadatos de la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Animacion de avatares Live2D en tiempo real: el modelo recibe la linea de dialogo del personaje y la entrada del usuario y devuelve los pasos de movimiento que el motor de interpolacion reproduce, sustituyendo reglas manuales o animaciones pregrabadas por poses generadas dinamicamente.
- VTubers y streamers virtuales: integrado en un pipeline de captura de texto (chat o TTS), genera gestos de cabeza, mirada y expresion facial sincronizados con el habla, con duraciones sugeridas entre 320 y 15000 ms.
- Companeros virtuales conversacionales: combinado con un LLM de dialogo, el adaptador anade la capa de expresion corporal, de modo que cada respuesta textual lleva asociada una pose coherente con su tono.
- Prototipado de sistemas de control con parametros continuos: cualquier sistema con ejes numericos (robots sociales, instalaciones interactivas, personajes 3D) puede reutilizar el protocolo definiendo sus propios ejes y validando la salida antes de aplicarla.
- Investigacion en generacion de movimiento desde lenguaje: el modelo sirve como linea base reproducible para experimentos de mapeo texto a parametros de animacion, con un conjunto de entrenamiento pequeno y documentado.
- Pruebas de integracion y validacion de protocolos: los ejemplos de la model card (peticion de "bajar ligeramente la cabeza y volver") permiten verificar el cumplimiento de campos, rangos y semantica antes de conectar el modelo a un motor de animacion real.
- Herramientas de autoria para animadores: generar poses clave iniciales a partir de descripciones textuales, que el animador revisa y ajusta manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente documenta dos comprobaciones cualitativas con cuantizacion Q4_K_M sobre dos configuraciones de ejes distintas: para la peticion "bajar ligeramente la cabeza y volver a la posicion", el modelo genero `head_pitch: 35` (rango [0, 100], neutro 50) en una configuracion y `avatar_nod: -0.16` (rango [-1, 1], neutro 0) en otra. En ambos casos los campos y rangos fueron correctos, pero solo se genero el paso de bajada, sin el retorno. La perdida final de entrenamiento fue de 0,4916.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.5-2B-Base en precision completa requiere aproximadamente 4-5 GB; en cuantizacion Q4_K_M se situa en torno a 1,5-2 GB, a lo que se suma el adaptador LoRA, de tamano despreciable (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para el base en cuantizacion; 8 GB o mas para precision completa o FP16. GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con la cuantizacion adecuada.
- Opciones de despliegue: Transformers con PEFT para el adaptador safetensors; llama.cpp u Ollama con la version GGUF Q4_K_M publicada en repositorio separado; vLLM o TGI son compatibles con el base, aunque la model card no documenta su uso con el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Live2D Expression Model (LoRA) | 2B (base) + LoRA r16 | no disponible | Texto a ejes de animacion | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3.5-2B-Base | 2B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en texto a animacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria (mapeo de lenguaje a parametros de animacion de avatares) en la documentacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento se realizo con solo 929 muestras y 3 epocas, lo que limita la generalizacion a ejes, rangos y tipos de accion no vistos durante el entrenamiento.
- Las comprobaciones documentadas muestran que el modelo puede generar solo el primer paso de una secuencia solicitada (bajada sin retorno), por lo que las secuencias de varios pasos deben validarse en cada caso de uso.
- La salida debe validarse siempre en el cliente: forma del JSON, numero de pasos, identificadores de eje y rangos de valores, antes de entregarla al motor de animacion.
- El idioma documentado es unicamente el chino; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion en forma de ejes inexistentes o valores fuera de rango si el mensaje de sistema no define con precision las restricciones.
- La model card advierte de que los nuevos nombres de eje, rangos y tipos de accion requieren pruebas en el escenario real antes de usarse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que Qwen y Alibaba no respaldan ni patrocinan el proyecto; deben conservarse los archivos LICENSE y NOTICE del base.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado principalmente en chino puede heredar sesgos culturales y linguisticos del corpus del base.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/AkiPolaris777/live2d-expression-model-lora
- Hugging Face (version GGUF): https://huggingface.co/AkiPolaris777/live2d-expression-model-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Proyecto AG99live: https://github.com/murphys7017/AG99live
