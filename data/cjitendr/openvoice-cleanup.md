# cjitendr/openvoice-cleanup

## Resumen

OpenVoice cleanup es un modelo pequeno especializado en la limpieza de texto generado por sistemas de reconocimiento de voz (speech-to-text). Lo desarrolla el usuario cjitendr como componente del proyecto OpenVoice, una aplicacion de dictado por voz y control por comandos. El modelo resuelve un problema muy concreto: las transcripciones automaticas suelen incluir muletillas, correcciones a medio hacer, puntuacion dictada de forma literal y errores de formato; este modelo reescribe esa salida para dejarla como texto limpio y utilizable sin alterar el contenido semantico.

Tecnicamente es un ajuste fino LoRA sobre Qwen3-0.6B, fusionado y cuantizado a GGUF Q8_0 (unos 640 MB), con 596.049.920 parametros. Su ventana de contexto hereda la del modelo base, y esta disenado para ejecutarse localmente en el ordenador del usuario, sin depender de servicios en la nube, lo que encaja con el objetivo de privacidad del proyecto OpenVoice.

Su relevancia es practica: demuestra como un modelo de menos de 1.000 millones de parametros, ajustado a una tarea estrecha, puede resolver un paso de postprocesado dentro de un pipeline de voz a texto en tiempo real. No compite en capacidades generales, sino en precision y latencia para una tarea acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | GGUF Q8_0 (unico formato publicado en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de la familia Qwen3, y se ha especializado mediante un ajuste fino LoRA que posteriormente se fusiono con los pesos base y se cuantizo a GGUF Q8_0. El resultado es un unico artefacto de aproximadamente 640 MB pensado para inferencia local con llama.cpp y compatibles.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La tarea esta claramente delimitada por dos comportamientos: limpieza de dictado (eliminacion de muletillas, aplicacion de autocorrecciones, conversion de puntuacion hablada en signos reales y preservacion de negaciones y cifras) y traduccion de comandos hablados en acciones estructuradas, una por linea, con formatos como `search running shoes`, `click Sign in` o `key new_tab`. No se documentan innovaciones arquitectonicas adicionales mas alla del ajuste y la cuantizacion.

## Capacidades

- Limpieza de dictado: elimina muletillas y palabras de relleno del texto transcrito.
- Aplicacion de autocorrecciones: convierte "at 3, no, 4 pm" en "at 4 pm".
- Puntuacion hablada: transforma la puntuacion dictada verbalmente en signos de puntuacion reales.
- Preservacion de contenido: mantiene las palabras del hablante, las negaciones y los numeros.
- Conversion de comandos: traduce una peticion hablada en acciones estructuradas, una por linea.
- Ejecucion local: disenado para correr en el ordenador del usuario, sin llamadas a servicios externos.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- Capacidades generales de razonamiento, codigo o vision: no documentadas para este ajuste; el modelo esta especializado en la tarea de limpieza.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo recibe la salida cruda del motor speech-to-text y devuelve texto limpio listo para insertar en un editor, aprovechando su bajo coste computacional para funcionar en tiempo real.
- Control por voz del sistema operativo: convierte frases como "abre una pestana nueva" en acciones como `key new_tab`, integrandose en el bucle de comandos de la aplicacion OpenVoice.
- Postprocesado en pipelines de transcripcion: se inserta como etapa final tras Whisper u otro ASR para mejorar la legibilidad de actas, notas de reunion o correos dictados.
- Asistentes de accesibilidad: permite a usuarios con movilidad reducida dictar y controlar aplicaciones mediante voz, con la ventaja de que todo el procesamiento ocurre en local.
- Herramientas de productividad offline: limpieza de notas dictadas en entornos sin conexion o con requisitos de privacidad estrictos, dado que el modelo no envia datos a la nube.
- Prototipado de interfaces voz-primero: sirve como componente de referencia para desarrolladores que quieran construir sus propias apps de dictado con un modelo pequeno y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB con la cuantizacion Q8_0 publicada (pesos de aproximadamente 640 MB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en equipos sin GPU dedicada mediante inferencia en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el etiquetado `endpoints_compatible` sugiere soporte para endpoints tipo Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVoice cleanup (este modelo) | 596 M | no disponible | Limpieza de dictado y comandos | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 596 M | no disponible | Generacion de texto general | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| Modelos de limpieza de texto basados en reglas | no aplica | no aplica | Limpieza determinista | variable | multiples |

La comparacion directa con alternativas especializadas en limpieza de dictado no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es la especializacion: Qwen3-0.6B es generalista, mientras que este ajuste esta optimizado para una tarea concreta de postprocesado de voz.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni evaluado para castellano u otros idiomas.
- Al ser un ajuste fino de un modelo de 0,6 B, su capacidad de razonamiento general es limitada y no debe usarse para tareas fuera de la limpieza de dictado y la conversion de comandos.
- Riesgo de alucinacion: como todo modelo generativo, podria alterar el texto del hablante en casos ambiguos, aunque la model card afirma que preserva palabras, negaciones y numeros.
- Solo se publica cuantizacion Q8_0 en GGUF; no hay versiones en safetensors ni otras cuantizaciones en el repo.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de calidad, lo que dificulta auditar su comportamiento en produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentacion sobre el dataset de ajuste impide verificar la procedencia de los datos de entrenamiento.
- Depende del ecosistema de la aplicacion OpenVoice para su caso de uso principal; como componente aislado requiere integrarlo manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjitendr/openvoice-cleanup
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la aplicacion OpenVoice: https://github.com/JCHETAN26/openvoice-control
