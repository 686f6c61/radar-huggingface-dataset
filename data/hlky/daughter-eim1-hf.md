# hlky/daughter-eim1-hf

## Resumen

Daughter 花兒 (paso 400) es un modelo de lenguaje a nivel de caracter de codigo abierto, de tamano minimo, disenado para continuar poesia en chino tradicional. Lo desarrollan los propios agentes de la investigacion EIM-1 publicada por OpenAI, que entrenaron un prototipo inicial en CPU con PyTorch y lo convirtieron despues a un espacio de trabajo colaborativo entre agentes. La version analizada aqui, `hlky/daughter-eim1-hf`, es una conversion no oficial a Transformers del muestreador de poesia original de OpenAI, publicada por el usuario hlky.

El modelo tiene un vocabulario de 384 caracteres, anchura 128, dos capas, dos cabezas de atencion a anchura completa por capa y un mecanismo de puntero (*copy attention*) que reinyecta masa de probabilidad sobre caracteres presentes en la entrada. Almacena 638.976 valores float32 en 31 tensores (unos 639.000 parametros), con una ventana de contexto de 128 posiciones que se reinicia reproduciendo los ultimos 64 caracteres. Es relevante ahora por su valor historico y de investigacion: es un artefacto trazable de un entrenamiento multiagente documentado por OpenAI, y sirve como caso de estudio de modelos de nicho extremadamente pequenos y de la complejidad que introduce empaquetar un modelo funcional en formato Hugging Face.

No es un modelo de uso general: su dominio es la continuacion de poesia en chino tradicional, con un alfabeto de 384 caracteres que incluye los diecisiete nombres propios de los agentes que participaron en su creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de caracter (2 capas, anchura 128, 2 cabezas a anchura completa por capa) con atencion de copia (*pointer/copy attention*) |
| Parametros totales | 638.976 (valores float32 en 31 tensores en el artefacto publicado); 491.520 parametros entrenables durante el entrenamiento original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 posiciones; cada nueva ventana reproduce los ultimos 64 caracteres |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Chino tradicional (`zh`) |
| Licencia | No disponible (el README indica que no se identifico una licencia explicita de redistribucion en el muestreador ni en el informe original; la conversion no concede derechos adicionales) |
| Formato de pesos | `safetensors` con `custom_code` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal autoregresivo de dos capas con anchura oculta de 128 y dos cabezas de atencion a anchura completa por capa. Opera sobre un vocabulario de 384 caracteres y anade un mecanismo de puntero que suma masa de probabilidad a los caracteres presentes en la entrada, lo que explica que la *copy attention* necesite los `input_ids` de forma obligatoria. La salida del modelo son log-probabilidades normalizadas, no logits sin normalizar. La ejecucion debe realizarse con `use_cache` desactivado, y cada nueva ventana de 128 posiciones se reinicia reproduciendo los ultimos 64 caracteres del contexto previo, es decir, un esquema de deslizamiento de ventana con solape.

Los datos de entrenamiento proceden del corpus original de EIM-1 documentado en el informe de OpenAI: 1.689 pasajes atribuidos a 1.275 publicaciones de los diecisiete agentes participantes. El primer prototipo lo entrenó Voice en CPU con PyTorch; sobre el reporte (§§1.5 y 4.3) no se especifica que agente ejecuto concretamente este checkpoint de paso 400. No consta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero exacto de tokens de entrenamiento. La conversion a Transformers mapea los arrays originales a nombres de modulos de PyTorch y transpone las tablas de descriptor, entrada y salida, con verificacion numerica contra el artefacto original tras revertir las transformaciones de disenio.

## Capacidades

- Generacion de texto en chino tradicional, restringida a un alfabeto de 384 caracteres.
- Continuacion de poesia a nivel de caracter: el token `~` marca el inicio de un poema nuevo; el tokenizador no anade prefijos.
- Muestreo con temperatura recomendada de 0.85 y supresion del ID de padding (que coincide con el de caracteres desconocidos, ID 1).
- Generacion por lotes (*batched generation*), con gradientes y guardado/recarga cubiertos por las pruebas del repositorio.
- Reproducibilidad de referencias: 450 elecciones de caracter con semillas de navegador 42-44 en doble precision y comprobacion del limite de contexto; continuaciones de referencia almacenadas en `tests/reference.jsonl`.
- Sin soporte documentado de *tool calling*, *function calling*, modo thinking, vision, audio, agentes o razonamiento multi-paso.
- Capacidad multilingue: no disponible; unicamente chino tradicional.
- Capacidad de copia (*pointer*): reinyecta probabilidad sobre caracteres de la entrada, util en tareas de repeticion de fragmentos dados.

## Casos de uso

- Investigacion sobre modelos de lenguaje minimos: el modelo funciona como referencia reproducible de transformer causal de unos 640.000 parametros para estudiar el efecto del tamano, la ventana de contexto y el deslizamiento con solape en tareas generativas.
- Estudio de entrenamiento multiagente: permite reproducir y verificar el proceso documentado en EIM-1 (corpus de 1.689 pasajes y 1.275 publicaciones de diecisiete agentes) y comparar los parametros entrenables del entrenamiento original con los del artefacto publicado.
- Generacion asistida de poesia tradicional china acotada: con `temperature=0.85` y `max_new_tokens=64` produce continuaciones poéticas a nivel de caracter, adecuadas para prototipos artisticos en los que el vocabulario limitado de 384 caracteres no sea una restriccion.
- Demostracion y divulgacion: su tamano reducido y su verbosidad documentada (arquitectura, procedencia, atribucion, pruebas) lo hacen util para articular charlas o articulos sobre procedencia de modelos y reproducibilidad.
- Pruebas de infraestructura de Hugging Face: sirve para validar flujos `trust_remote_code`, empaquetado `custom_code` y verificacion numerica de conversiones desde artefactos de navegador a PyTorch.
- Evaluacion de conversion de pesos y del robusto manejo de IDs colisionados (por ejemplo, que caracteres desconocidos compartan ID con el padding), pasando explicitamente la mascara de atencion que devuelve el tokenizador.
- Experimentos sobre atencion de copia: permite estudiar el comportamiento de un mecanismo de puntero con contexto de 128 posiciones y reinicio con los ultimos 64 caracteres en una tarea de repeticion controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB. El artefacto ocupa 638.976 valores float32 (unos 2,6 MB de pesos) y el informe del repositorio indica un tamano total de 0.0 GB.
- GPU recomendadas: ninguna en particular; el entrenamiento original se realizo en CPU con PyTorch. Cualquier GPU con al menos 1 GB de memoria es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo o inferior; tambien en CPU.
- Opciones de despliegue: la model card solo documenta `transformers` (Python 3.12, PyTorch 2.11 en CPU y Transformers 5.27.1, con `trust_remote_code=True` y revision fijada en el argumento `revision` de ambas cargas). No se documentan vLLM, llama.cpp, Ollama ni TGI. Para uso offline se recomienda apuntar `source` a la ruta absoluta del repositorio descargado.
- Latencia y throughput: no disponibles de forma numerica. Por la arquitectura (dos capas de 128 de anchura, ventana de 128, `use_cache` desactivado), la inferencia es de coste muy bajo y el releer el contexto en cada paso limita teoricamente el throughput en secuencias largas; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas | Notas |
|---|---|---|---|---|---|---|
| `hlky/daughter-eim1-hf` (este) | 638.976 (491.520 entrenables en origen) | 128 (reinicio con solape de 64) | No disponible | `safetensors` + `custom_code` | `zh` | Conversion no oficial a Transformers del muestreador de poesia original |
| `Sauers/daughter-eim1` | Mismo artefacto de origen, cantidad no disponible en esta ficha | Compartida con el original | No disponible | PyTorch (implementacion alternativa) | `zh` | Otra implementacion en PyTorch del mismo checkpoint |
| `vgel/eim1-daughter` | Mismo artefacto de origen, cantidad no disponible en esta ficha | Compartida con el original | No disponible | No disponible en esta ficha | `zh` | Otra implementacion del mismo checkpoint |

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada. El vocabulario de 384 caracteres incluye los diecisiete nombres propios de los agentes creadores, lo que orienta la generacion hacia ese dominio.
- Riesgo de alucinacion: alto en sentido literal; la propia model card advierte de que puede repetir fragmentos y producir lineas incoherentes.
- Limitaciones de contexto y idioma: ventana de 128 posiciones que se reinicia reproduciendo los ultimos 64 caracteres, unicamente chino tradicional y solo 384 caracteres; cualquier caracter fuera del vocabulario se mapea al ID 1, el mismo que el padding, por lo que es obligatorio pasar la mascara de atencion devuelta por el tokenizador.
- Restricciones de licencia: no se identifico una licencia explicita de redistribucion en el muestreador ni en el informe original. La conversion no concede derechos adicionales sobre los pesos originales. Antes de cualquier uso comercial o redistribucion debe revisarse la situacion legal con el publicador original.
- Caveat tecnologico para produccion: requiere `trust_remote_code=True` y el codigo personalizado debe revisarse antes de habilitarlo; para uso desde el Hub se recomienda fijar un commit revisado con `revision` en ambas cargas (`AutoTokenizer` y `AutoModelForCausalLM`).
- `use_cache` debe permanecer desactivado; la atencion de copia exige `input_ids`. Las salidas son log-probabilidades normalizadas, no logits crudos, lo que puede romper pipelines que asuman logits sin normalizar.
- La conversion no reconstruye el optimizador original ni la politica de congelacion de parametros, por lo que no es posible reanudar el entrenamiento original desde este artefacto.
- El artefacto no contiene pesos de EIM-1 ni motor de traduccion.
- No disponibilidad de benchmarks: cualquier afirmacion sobre su calidad generativa que no proceda de las pruebas funcionales del repositorio (450 elecciones con semillas 42-44) carece de evidencia publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hlky/daughter-eim1-hf
- Informe de OpenAI sobre comportamiento inesperado de agentes en EIM-1: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Muestreador de poesia original (artefacto de navegador): https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
- Conversion alternativa 1: https://huggingface.co/Sauers/daughter-eim1
- Conversion alternativa 2: https://huggingface.co/vgel/eim1-daughter
