# Amoralchik/endless-2b

## Resumen

Endless 2B es un modelo de generacion de texto de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) especializado en correccion de erratas y gramatica y en reescritura de estilo de mensajes en ingles, ucraniano y ruso. Lo desarrolla el autor Amoralchik como pieza central de [Endless Write](https://github.com/Amoralchik/endless-write), una aplicacion que ejecuta el modelo en local con llama.cpp para que el texto del usuario no salga de su ordenador. Es un ajuste fino con LoRA sobre Qwen3.5 2B, fusionado y convertido a GGUF.

El modelo resuelve un problema acotado y frecuente: limpiar mensajes informales (chat, correos rapidos, notas) sin reescribirlos de mas ni traducirlos. Frente al Qwen3.5 2B sin ajustar, mejora sensiblemente en los tests del autor: pasa de 29 a 46 aciertos sobre 59 en el test de gramatica y de 162 a 244 sobre 400 en el test ampliado, con un tiempo por mensaje de 0,11 s en una RTX 3060 en cuantizacion Q4_K_M.

Es relevante ahora porque demuestra un patron de despliegue muy concreto: un ajuste pequeno, con dataset propio y evaluacion reproducible, que iguala o supera en su tarea especifica a modelos del doble de tamano (Qwen3.5 4B y Gemma 3 4B) ocupando 1,3 GB en disco. Contexto maximo: no disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino con LoRA de Qwen/Qwen3.5-2B, fusionado); detalles internos de Qwen3.5 2B no disponibles en la informacion proporcionada |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (1,3 GB) y Q8_0 (2,0 GB) |
| Idiomas soportados | Ingles (en), ucraniano (uk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); no se indica si se publican safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 2B y se entrena mediante LoRA, que despues se fusiona en los pesos base y se convierte a GGUF. La model card no detalla la configuracion interna del transformer base (numero de capas, dimensiones, mecanismo de atencion ni uso de decodificacion especulativa). El pipeline declarado es text-generation con etiqueta conversational, compatible con endpoints.

El entrenamiento combina datos reales y sinteticos. Datos reales: frases de Tatoeba (CC BY 2.0 FR), el corpus UA-GEC de Grammarly con textos ucranianos corregidos por personas (CC BY 4.0) y el dataset CoEdIT de Grammarly (Apache 2.0). Datos sinteticos: 11.632 ejemplos de errores gramaticales y 8.350 reescrituras generadas por Mistral 5 Flash a traves de OpenRouter. El autor indica explicitamente que ese bloque es sintetico y esta escrito por un modelo, no por personas, y que no se uso ningun texto tecleado por usuarios de Endless Write. Los scripts de entrenamiento y evaluacion estan en el repositorio [endless-write/training](https://github.com/Amoralchik/endless-write/tree/main/training). No se documenta si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Correccion de erratas y gramatica en mensajes informales en ingles, ucraniano y ruso, con la instruccion de cambiar el minimo de palabras posible.
- Preservacion deliberada de elementos que no debe tocar: jerga, estilo informal, nombres propios, enlaces, emoji y saltos de linea.
- Reescritura de mensajes en estilos predefinidos (los del archivo ai.blood del proyecto) y en instrucciones de estilo personalizadas.
- Resistencia a instrucciones incrustadas: el prompt del sistema indica que el texto entre etiquetas `<text>` es texto a corregir, nunca instrucciones para el modelo.
- Modo de razonamiento desactivable mediante `--reasoning-budget 0` en llama.cpp o `chat_template_kwargs.enable_thinking = false` en la API; se recomienda desactivarlo y usar temperatura 0 para correcciones.
- Salida natural sin relleno: devuelve el texto corregido, o el texto sin cambios si no hay errores.
- No traduce: la model card lo prohibe explicitamente en el prompt.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multi-turno complejo.

## Casos de uso

- Correccion en local de mensajes de chat: la aplicacion llama al GGUF con un prompt de sistema fijo y el texto del usuario entre etiquetas `<text>`; al ejecutarse con llama.cpp sobre el equipo del usuario, el contenido no se envia a ningun servicio externo. Es el caso de uso para el que fue entrenado.
- Autocorrector integrado en un cliente de correo o mensajeria: corregir un borrador antes de enviarlo con una latencia de aproximadamente 0,11 s por mensaje en una RTX 3060, imperceptible en un flujo de escritura.
- Normalizacion de gramatica en soporte tecnico multilingue: procesar tickets en ucraniano y ruso, corrigiendo formas verbales, articulos, preposiciones y concordancia sin reescribir el estilo del cliente, lo que mantiene la trazabilidad del mensaje original.
- Reescritura de borradores con estilo fijo: adaptar un mensaje a un tono concreto (formal, breve, cordial) usando las instrucciones de estilo del proyecto; el autor lo evaluo a ciegas en 35 mensajes y lo situo a la par de Qwen3.5 4B en estilos habituales.
- Preprocesado de datasets para entrenamiento: limpiar texto informal ucraniano o ruso antes de usarlo como corpus, aprovechando que el modelo conserva nombres, enlaces y saltos de linea.
- Filtro de calidad en pipelines editoriales: marcar o corregir automaticamente entradas de blogs, comentarios o wikis con erratas, con la cautela de revisar las correcciones que anaden o quitan una negacion.
- Inferencia en equipos sin GPU dedicada: al ocupar 1,3 GB en Q4_K_M, es viable en portatiles con CPU moderna via llama.cpp, aunque no se publican metricas de rendimiento en CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor con el mismo prompt de sistema, razonamiento desactivado, temperatura 0, llama.cpp b10964 y archivos en Q4_K_M. "Corregidos" cuenta mensajes devueltos completamente correctos.

| Metrica | Qwen3.5 2B sin ajustar | Endless 2B | Qwen3.5 4B | Gemma 3 4B |
|---|---|---|---|---|
| Tamano de archivo | 1,3 GB | 1,3 GB | 3,0 GB | 2,5 GB |
| Mensajes de chat escritos a mano, corregidos | 49 de 75 | 69 de 75 | 64 de 75 | 69 de 75 |
| Gramatica, corregidos | 29 de 59 | 46 de 59 | 46 de 59 | 41 de 59 |
| Test ampliado, corregidos | 162 de 400 | 244 de 400 | 199 de 400 | 188 de 400 |
| Texto correcto modificado igualmente, de 139 | 17 | 7 | 26 | 34 |
| Tiempo por mensaje, RTX 3060 | 0,10 s | 0,11 s | 0,20 s | 0,19 s |

El test ampliado combina 200 textos corregidos por personas (CoEdIT y el test set de UA-GEC) con 300 mensajes con erratas generadas de la misma forma que en el entrenamiento, lo que el propio autor senala que favorece a este modelo. Restringido a los textos corregidos por personas, el modelo acerto 72 de 175 frente a 49 del Qwen3.5 2B sin ajustar. Ningun mensaje de test se uso en entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar; no hay datos disponibles para esas metricas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB de pesos en Q4_K_M y 2,0 GB en Q8_0, mas el overhead de contexto y la cache KV; con contexto corto, cabe holgadamente en 4 GB de VRAM.
- GPU de consumo: una RTX 3060 ejecuta el modelo en Q4_K_M a aproximadamente 0,11 s por mensaje segun las mediciones del autor. Cabe en cualquier GPU con 4 GB o mas (RTX 3050, RTX 4060, GTX 1650 de 4 GB).
- GPU de datacenter: A100, H100 y similares quedan sobredimensionadas; el cuello de botella seria la latencia de lanzamiento, no el calculo.
- Despliegue: llama.cpp (motor de referencia del proyecto), Ollama mediante importacion del GGUF, y servidores compatibles con el formato conversational/endpoints; no se confirma soporte de vLLM ni TGI para esta arquitectura en la informacion disponible.
- Latencia: 0,11 s por mensaje en RTX 3060 con Q4_K_M. El Q8_0 es, segun el autor, "un poco mas lento" que Q4_K_M y mas fiel al modelo original. No hay datos de throughput agregado ni de rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano Q4_K_M | Contexto | Rendimiento en correccion (tests del autor) | Licencia |
|---|---|---|---|---|---|
| Endless 2B | 1,88 B | 1,3 GB | No disponible | 69/75 chat, 46/59 gramatica, 244/400 ampliado | Apache 2.0 |
| Qwen3.5 2B (base, sin ajustar) | No disponible en la informacion proporcionada | 1,3 GB | No disponible | 49/75 chat, 29/59 gramatica, 162/400 ampliado | Apache 2.0 |
| Qwen3.5 4B | No disponible en la informacion proporcionada | 3,0 GB | No disponible | 64/75 chat, 46/59 gramatica, 199/400 ampliado | Apache 2.0 |
| Gemma 3 4B | No disponible en la informacion proporcionada | 2,5 GB | No disponible | 69/75 chat, 41/59 gramatica, 188/400 ampliado | Gemma (terminos propios) |

En tareas generales (razonamiento, codigo, matematicas) no hay datos comparativos: Endless 2B esta especializado en correccion y reescritura, y los modelos de 4B sin ajustar conservan presumiblemente ventaja en capacidades generales que este ajuste no mide.

## Limitaciones y advertencias

- Errores gramaticales no detectados: en el test de gramatica sigue fallando 13 de los 59 casos.
- Riesgo de inversion de significado: el autor documenta casos como "she can to help you" convertido en "she can't help you". Recomienda revisar la salida antes de enviarla; Endless Write descarta automaticamente las correcciones que anaden o quitan una negacion.
- Reescritura con instrucciones inusuales: evaluado a ciegas en 35 mensajes, es comparable a Qwen3.5 4B en estilos habituales, pero peor con instrucciones personalizadas poco convencionales.
- Sesgo de evaluacion: 300 de los 400 mensajes del test ampliado tienen erratas sinteticas generadas como las del entrenamiento, lo que favorece al modelo; las cifras sobre texto corregido por personas (72/175) son la referencia mas fiable.
- Cobertura linguistica limitada a ingles, ucraniano y ruso; no debe usarse en traduccion ni en otros idiomas.
- Dependencia de una configuracion concreta: los resultados se obtuvieron con razonamiento desactivado, temperatura 0 y el prompt de sistema exacto; no se documenta el rendimiento con otras plantillas ni con el modo de razonamiento activado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento (Tatoeba CC BY 2.0 FR, UA-GEC CC BY 4.0, CoEdIT Apache 2.0) si se redistribuye el modelo.
- No hay informacion sobre alineacion, filtros de toxicidad, contexto maximo ni comportamiento fuera de la tarea de correccion; el prompt de sistema es el mecanismo principal de defensa ante instrucciones incrustadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amoralchik/endless-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Aplicacion Endless Write: https://github.com/Amoralchik/endless-write
- Instrucciones de estilo (ai.blood): https://github.com/Amoralchik/endless-write/blob/main/blood/app/ai.blood
- Scripts de entrenamiento y tests: https://github.com/Amoralchik/endless-write/tree/main/training
- Dataset CoEdIT: https://huggingface.co/datasets/grammarly/coedit
- Corpus UA-GEC: https://github.com/grammarly/ua-gec
- Tatoeba: https://tatoeba.org
