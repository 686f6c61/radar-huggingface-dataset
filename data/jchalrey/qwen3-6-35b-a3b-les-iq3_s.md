# jchalrey/Qwen3.6-35B-A3B-LES-IQ3_S

## Resumen

Qwen3.6-35B-A3B-LES-IQ3_S es un reempaquetado del cuantizado `Qwen3.6-35B-A3B-UD-IQ3_S` de Unsloth, preparado por el usuario jchalrey para el runtime LES, un fork de llama.cpp que transmite los pesos de los expertos de un modelo MoE capa a capa desde el SSD. El modelo original es Qwen3.6-35B-A3B, desarrollado por el equipo Qwen de Alibaba, un transformer de tipo mixture-of-experts con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que permite inferencia a velocidades propias de un modelo mucho mas pequeno.

La relevancia de este repositorio no esta en los pesos, que son identicos byte a byte al GGUF de Unsloth, sino en el formato: separa la parte densa (atencion, router, experto compartido, embeddings y cabeza de salida) en un fichero `kern-mtp.gguf` y distribuye los expertos enrutados en ficheros binarios por capa (`experts/layer_000.bin` a `layer_040.bin`) con un manifiesto de offsets. Esto permite ejecutar un modelo de 35B con cuantizacion IQ3_S en una maquina con solo 16 GB de memoria unificada, como un Mac mini M4, a costa de depender del almacenamiento.

El modelo esta pensado para desarrolladores que quieren probar un MoE grande en hardware de consumo o en equipos con poca VRAM, y para quienes trabajan con el runtime LES especificamente. La licencia es Apache-2.0, heredada del modelo base de Qwen, y el cuantizado original es de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con capa MTP/next-n |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible (la model card menciona un perfil de runtime con ventana, pero no especifica el valor) |
| Tipos de cuantizacion | IQ3_S (UD-IQ3_S de Unsloth); capa 40 en IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (parte densa) + ficheros binarios por capa para expertos (`.bin`) + `manifest.json` |
| Tamano del repo | 14.5 GB |
| Runtime | LES (fork de llama.cpp con streaming de expertos desde SSD) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo mixture-of-experts: cada token activa solo una fraccion de los parametros totales (unos 3B de 35B), lo que reduce el coste computacional por token a cambio de requerir todos los pesos en memoria o en almacenamiento accesible. Incluye una capa MTP (multi-token prediction) en la posicion 40, tomada del variante UD-IQ4_XS de Unsloth y mantenida sin cambios.

Este repositorio no entrena ni modifica pesos: es un reempaquetado. La parte densa (atencion, router, experto compartido, embeddings y cabeza) vive en `kern-mtp.gguf`, mientras que los expertos enrutados se distribuyen en 41 ficheros binarios con layout `layer_major_expert` y un `manifest.json` que describe offsets y tamanos. El runtime LES lee estos expertos desde el SSD capa a capa, lo que permite ejecutar el modelo con una huella de memoria mucho menor que la del GGUF completo. Los datos de entrenamiento, numero de tokens y proceso de alineacion (RLHF/DPO) del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y decodificacion autoregresiva con soporte de especulacion por n-gramas (hasta unos 35 tok/s en reescritura de texto segun el autor).
- Razonamiento multi-paso y modo thinking del modelo base Qwen3.6 (etiquetas think), aunque la model card no detalla su comportamiento en este reempaquetado.
- Generacion de codigo y matematicas, capacidades heredadas del modelo base Qwen3.6-35B-A3B.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base (no verificado en este repositorio).
- Capacidades multilingues del modelo base (idiomas no listados en la model card).
- Prediccion multi-token (MTP) incluida en el fichero denso, aunque desactivada por defecto por falta de ganancia neta medida.
- Ejecucion en hardware con poca memoria mediante streaming de expertos desde SSD.

## Casos de uso

- Pruebas de modelos MoE grandes en portatiles o Macs con 16 GB: el formato LES permite cargar Qwen3.6-35B-A3B en un Mac mini M4 con unos 9.6 GB de memoria wired pico, algo imposible con el GGUF completo en RAM.
- Desarrollo y depuracion de aplicaciones sobre el runtime LES: sirve como modelo de referencia para validar el streaming de expertos, el prefetch y la configuracion del servidor (`modelprofiel.json`).
- Reescritura y edicion de texto en local: con especulacion por n-gramas alcanza unos 35 tok/s, adecuado para tareas de parafraseo o correccion sobre documentos.
- Generacion de codigo en entornos sin GPU dedicada: el modelo base soporta codigo y el reempaquetado permite ejecutarlo en equipos de desarrollo modestos.
- Prototipado de asistentes conversacionales con contexto largo: el modelo base Qwen3.6 ofrece ventana amplia (valor no confirmado aqui) y el streaming permite mantener la sesion en memoria reducida.
- Evaluacion comparativa de cuantizaciones: al conservar los bytes exactos del IQ3_S de Unsloth, sirve para medir el impacto del formato de almacenamiento (streaming vs. carga completa) sin variar los pesos.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE de 35B/3B activos en hardware asequible, con la plantilla de chat oficial de Qwen incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de velocidad en un Mac mini M4 de 16 GB:

| Metrica | Valor medido |
|---|---|
| Decodificacion (texto plano) | 25-26 tok/s |
| Decodificacion (reescritura con especulacion n-gram) | ~35 tok/s |
| Prefill | ~300 tok/s |
| Memoria wired pico | ~9.6 GB |
| MTP | Incluido pero desactivado por defecto (sin ganancia neta medida) |

## Requisitos de hardware

- VRAM/memoria estimada: unos 9.6 GB de memoria wired pico en el caso medido (Mac mini M4, 16 GB), gracias al streaming de expertos desde SSD.
- Almacenamiento: el repo ocupa 14.5 GB; se recomienda SSD rapido, ya que los expertos se leen capa a capa durante la inferencia.
- GPU recomendadas: no hay datos para GPU discretas; el caso validado es Apple Silicon (Mac mini M4). El modelo base en GGUF completo requeriria bastante mas memoria que 16 GB.
- Cabe en GPU de consumo: no confirmado para este formato; el runtime LES esta orientado a memoria unificada con streaming desde disco.
- Opciones de despliegue: runtime LES (fork de llama.cpp); no se mencionan vLLM, TGI ni Ollama para este reempaquetado.
- Latencia y throughput: 25-26 tok/s en decodificacion de texto plano y ~300 tok/s de prefill en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-LES-IQ3_S (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF + binarios por capa | Requiere runtime LES y SSD |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (presumible) | Pesos originales sin cuantizar |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ3_S) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Cuantizado estandar para llama.cpp; requiere cargar todo en memoria |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni un cuantizado nuevo: los pesos son identicos al UD-IQ3_S de Unsloth; cualquier limitacion del modelo base aplica igual.
- Dependencia fuerte del runtime LES: no funciona con llama.cpp estandar ni con otras herramientas que esperen un GGUF unico.
- Requiere SSD rapido y suficiente espacio libre; el streaming de expertos introduce latencia dependiente del almacenamiento.
- El rendimiento medido (25-35 tok/s) corresponde a un Mac mini M4 de 16 GB; en otros equipos puede variar mucho.
- La capa MTP proviene de una cuantizacion distinta (IQ4_XS) y esta desactivada por defecto; su impacto no esta validado.
- Riesgo de alucinacion y sesgos del modelo base Qwen3.6-35B-A3B, no documentados en esta model card.
- Idiomas soportados no especificados; la plantilla de chat incluida es la oficial de Qwen.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del cuantizado de Unsloth.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jchalrey/Qwen3.6-35B-A3B-LES-IQ3_S
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantizado de origen: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
