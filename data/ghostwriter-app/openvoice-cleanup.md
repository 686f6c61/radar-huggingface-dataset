# ghostwriter-app/openvoice-cleanup

## Resumen

OpenVoice cleanup es un modelo de lenguaje pequeno (596 millones de parametros) desarrollado por ghostwriter-app, pensado para limpiar la salida de sistemas de reconocimiento de voz (speech-to-text) dentro de la aplicacion de dictado y control por voz OpenVoice. Se trata de un fine-tune LoRA de Qwen3-0.6B, fusionado y cuantizado a GGUF Q8_0 (unos 640 MB), que se ejecuta localmente en el ordenador del usuario sin necesidad de enviar audio ni transcripciones a la nube.

El modelo resuelve dos tareas concretas: por un lado, el post-procesado de dictado, eliminando muletillas, aplicando autocorrecciones del hablante ("at 3, no, 4 pm" pasa a "at 4 pm"), convirtiendo la puntuacion hablada en puntuacion real y preservando las palabras, negaciones y numeros del usuario; por otro, la traduccion de comandos hablados en acciones ejecutables, una por linea, como `search running shoes`, `click Sign in` o `key new_tab`.

Su relevancia es practica: demuestra como un modelo de 0.6B puede cubrir una funcion de producto muy especifica con una huella de memoria minima y ejecucion totalmente offline. La licencia Apache 2.0 y el formato GGUF facilitan su integracion en aplicaciones de escritorio. La informacion disponible sobre entrenamiento, evaluacion y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B, fine-tune LoRA fusionado) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unica publicada, ~640 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de la familia Qwen3, y se ha adaptado mediante un fine-tune LoRA que posteriormente se fusiono en los pesos base y se cuantizo a GGUF Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras).

La unica informacion tecnica concreta de la model card es el objetivo funcional del ajuste: transformar transcripciones crudas en texto limpio para dictado y en acciones estructuradas para control por voz. El modelo esta etiquetado como compatible con endpoints y como conversacional, lo que sugiere un formato de prompt tipo chat heredado de Qwen3.

## Capacidades

- Limpieza de dictado: eliminacion de muletillas y palabras de relleno.
- Aplicacion de autocorrecciones del hablante (por ejemplo, corregir una hora o un numero mencionado y luego rectificado).
- Conversion de puntuacion hablada en signos de puntuacion reales.
- Preservacion de las palabras originales, negaciones y cifras del hablante.
- Traduccion de comandos hablados en acciones ejecutables, una por linea (`search ...`, `click ...`, `key ...`).
- Ejecucion local y offline, sin dependencia de servicios en la nube.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling generico ni modo de razonamiento extendido mas alla del uso especifico descrito.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo recibe la transcripcion cruda del motor speech-to-text y devuelve texto limpio con puntuacion y correcciones aplicadas, adecuado porque su tamano permite ejecutarlo en el propio equipo del usuario.
- Control por voz de la interfaz: convierte una peticion hablada en una lista de acciones por linea (`click Sign in`, `key new_tab`), lo que facilita su parseo por el cliente de la aplicacion.
- Procesado de notas de reunion en local: limpieza de transcripciones de sesiones largas divididas en fragmentos, manteniendo cifras y negaciones que suelen perderse en post-procesados heuristicos.
- Asistentes de accesibilidad: dictado fiable para usuarios con movilidad reducida, sin enviar datos de voz a terceros gracias a la ejecucion offline.
- Integracion en pipelines de automatizacion de escritorio: el formato de salida accion-por-linea permite mapear comandos de voz a scripts o atajos de teclado de forma determinista.
- Prototipado de productos de voz: al ser un modelo de 0.6B en GGUF Q8_0, sirve como componente de bajo coste para validar flujos de dictado y control antes de invertir en modelos mayores.
- Privacidad y cumplimiento: escenarios donde el contenido dictado es sensible y no puede salir del dispositivo, ya que todo el procesamiento ocurre en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 0.7-1 GB para el archivo GGUF Q8_0 de ~640 MB, mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas tarjetas de gama baja y graficas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenVoice cleanup (este) | 596 M | no disponible | Apache 2.0 | GGUF Q8_0 | Fine-tune especializado en limpieza de dictado y comandos de voz |
| Qwen/Qwen3-0.6B | 0.6 B | no disponible | Apache 2.0 | safetensors y otros | Modelo base generalista; no incluye la especializacion en limpieza de dictado |
| Alternativas especializadas en post-procesado de ASR | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de comportamiento en castellano u otros idiomas.
- Entrenado para dos tareas muy acotadas (limpieza de dictado y generacion de acciones); su uso como modelo conversacional general no esta validado.
- Riesgo de alucinacion y de alterar el contenido dictado: aunque el objetivo es preservar palabras, negaciones y numeros, no se documentan evaluaciones que cuantifiquen la tasa de errores.
- No se dispone de informacion sobre sesgos, dataset de entrenamiento ni evaluaciones de robustez.
- La unica cuantizacion publicada es Q8_0; no hay variantes menores (Q4, Q5) documentadas para entornos con muy poca memoria.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en transcripciones muy largas sin trocear.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B debe verificarse por separado para confirmar el cumplimiento de sus terminos.
- Repositorio con 0 descargas y creado y actualizado en la misma fecha: madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostwriter-app/openvoice-cleanup
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la aplicacion OpenVoice: https://github.com/JCHETAN26/openvoice-control
