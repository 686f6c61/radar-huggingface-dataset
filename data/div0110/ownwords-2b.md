# Div0110/OwnWords-2B

## Resumen

OwnWords-2B es un modelo de generacion de texto en ingles, especializado en asistencia a la escritura y a la comunicacion aumentativa, desarrollado por el usuario Div0110. Se trata de un ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-2B, convertido a formato GGUF para su ejecucion local mediante llama.cpp. El modelo recibe un borrador de texto, contexto conversacional y una pista parcial de ortografia, y devuelve una revision completa o completa una sola palabra.

Su proposito concreto es servir como lector de texto en un editor de comunicacion controlado por el escritor: el usuario mantiene el control de lo que se envia, y el modelo propone candidatos que deben pasar por un validador y una confirmacion separada. La model card insiste en que las salidas del modelo pueden alterar el significado, los nombres o la negacion, por lo que no debe conectarse la generacion directamente a acciones de voz, mensajeria o dispositivos.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones), una ventana de contexto operativa de 2048 tokens en la configuracion recomendada, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en su enfoque de accesibilidad: demuestra un ajuste fino dirigido a tareas de reparacion y completado de palabras con un curriculum de 16.384 filas, y reporta mejoras sustanciales frente al modelo base en tareas de reparacion marcada y completado de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B), 24 bloques, hidden state de 2048 |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion recomendada `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base dispone de Q4_K_M como referencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); 284 tensores |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Qwen/Qwen3.5-2B. Segun la model card, el run de adaptacion (Adaption AutoScientist f80ceebb-01cc-4cdb-8aa3-99f8a770e1ce) registro LoRA de rango 64, alpha 128, dropout 0.05, tasa de aprendizaje 0.0001, tres epocas, esquema coseno y perdida solo en las completaciones (completion-only loss). El curriculum reportado cubre 16.384 filas e incluye iniciales, reparacion marcada, reparacion de prefijo y completado.

La conversion a GGUF se realizo con la revision 2d8a32502909ca065c41c4cf5f2fb1c427c047fc de llama.cpp, y el adaptador tenia el SHA-256 4181a3bb7c0b0cfcb526ee8314f6bfc6a01e1bc43ed5d7e5425022139657e939 (el adaptador no se incluye en el repo). El GGUF contiene 284 tensores, 24 bloques y un estado oculto de 2048. El tokenizador coincide con los 248.070 IDs publicos y 247.587 merges verificados. La plantilla embebida omite un guard de ausencia de consulta de usuario respecto al Jinja original; se recomienda un solo turno de usuario, sin herramientas y con razonamiento desactivado. El token EOS de chat es 248046 (el texto upstream usa 248044, que tambien sirve de padding); no se debe sobrescribir el token de parada del GGUF.

El entrenamiento se realizo sobre datos de Taskmaster-1 y datos sinteticos, con evaluaciones en 200 conversaciones de desarrollo de Taskmaster-1 y 48 pruebas sinteticas de reparacion. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla del curriculum de 16.384 filas.

## Capacidades

- Generacion de texto en ingles con foco en asistencia a la escritura.
- Reparacion de borradores: sustituye palabras marcadas manteniendo el resto de palabras, espacios y puntuacion exactamente.
- Completado de palabras a partir de prefijos o pistas parciales de ortografia.
- Sugerencia de respuestas completas en contexto conversacional (por ejemplo, responder a un colega sobre un adjunto).
- Reparacion marcada: modificacion de palabras concretas indicadas por posicion.
- Reparacion de prefijo: completado de palabras a partir de un prefijo.
- Trabajo con un solo turno de usuario y sin herramientas (no soporta tool calling ni function calling).
- Razonamiento desactivado por defecto en la configuracion recomendada; el modelo no esta pensado para modos de pensamiento extendido.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Comunicacion aumentativa y alternativa (CAA): el modelo actua como lector de texto en un editor controlado por el escritor, proponiendo candidatos que el usuario valida antes de enviar. Es adecuado porque su entrenamiento especifico en reparacion y completado de palabras reduce el esfuerzo de edicion, y su diseno exige un paso de confirmacion separado.
- Autocompletado de palabras en editores de texto accesibles: dado un prefijo o una pista parcial, el modelo completa la palabra manteniendo el resto del borrador intacto, lo que permite integrarlo en un editor con validacion por prefijo exacto.
- Correccion de borradores con cambios controlados: el usuario marca palabras concretas por posicion (por ejemplo, la palabra 4) y el modelo propone una sustitucion que respeta espacios y puntuacion. Util en herramientas de edicion asistida donde no se permite reescribir todo el texto.
- Asistencia en conversaciones multi-turno de baja complejidad: con 2048 tokens de contexto, el modelo puede sugerir respuestas naturales a mensajes de un interlocutor en un contexto acotado, siempre que la salida pase por un validador.
- Prototipado de interfaces de comunicacion asistida en local: al ser un GGUF ejecutable con llama.cpp, permite desplegar un endpoint loopback en un dispositivo de confianza (por ejemplo, Windows x64 con CPU o Intel Arc Vulkan) sin depender de la nube.
- Investigacion en ajuste fino para accesibilidad: el modelo sirve como referencia reproducible de un LoRA especializado en reparacion de texto, con curriculum y metricas publicadas, para comparar intervenciones de datos en modelos de 2B.
- Evaluacion de pipelines de validacion: su model card documenta que las salidas pueden alterar significado, nombres o negacion, por lo que es un caso de prueba util para disenar validadores y pasos de confirmacion en sistemas de asistencia.

## Benchmarks y rendimiento

Resultados reportados en la model card (Taskmaster-1, 200 conversaciones de desarrollo, texto exacto tras eliminar saltos de linea terminales):

| Metrica | OwnWords-2B GGUF | Qwen3.5-2B Q4_K_M base |
|---|---:|---:|
| Respuestas exactas recuperadas | 125 | 37 |
| Elegibles para mostrar | 105 | 35 |
| Diferencia pareada elegible | +35 puntos porcentuales (IC 95% bootstrap: 27.5 a 42) | — |
| Latencia mediana / p95 (Intel Arc Vulkan) | 631.5 / 1018 ms | 608.5 / 1578 ms |

Comparativa previa a la conversion (200 conversaciones correlacionadas de Taskmaster-1):

| Tarea | Qwen3.5-2B publico | Adaptado 2B antes de conversion |
|---|---:|---:|
| Iniciales | 0/200 | 5/200 |
| Reparacion marcada | 29/200 | 124/200 |
| Reparacion de prefijo | 44/200 | 133/200 |
| Completado de palabras | 7/200 | 121/200 |
| Total | 80/800 | 383/800 |

Otras metricas reportadas: en la simulacion de esfuerzo directo a 500 ms por accion, el modelo reduce el esfuerzo un 2.41% frente al base y un 3.85% frente a la asistencia solo local (simulador con rechazo perfecto). De 135 propuestas elegibles, 30 difirieron del texto previsto. El checkpoint seleccionado sigue siendo debil en iniciales (2/24 pruebas sinteticas). En una prueba local separada de 48 reparaciones sinteticas, el lector de respuesta completa recupero 24 exactas y 18 elegibles bajo restricciones de prefijo exacto, tiempo y trabajo restante. En la comparativa de curriculum emparejado con 4B no se encontro una ganancia agregada clara de la intervencion Adaptive Data especifica.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1.3 GB en Q4_K_M; con 1,88 B de parametros en Q4_K_M, la inferencia cabe en aproximadamente 1,5-2 GB de memoria, mas el overhead de contexto (2048 tokens).
- GPU recomendadas: el autor probo Intel Arc con Vulkan (`-ngl 99 --device Vulkan0`); tambien funciona en CPU con cuatro hilos (`-t 4 -ngl 0`). No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por el tamano del modelo (1,88 B en Q4_K_M); se ha verificado en Intel Arc Vulkan y en CPU.
- Opciones de despliegue: llama.cpp (llama-server) con endpoint loopback (`--host 127.0.0.1 --port 18783`), un proceso por escritor en un dispositivo de confianza; `-np 1 -c 2048 -t 4 --reasoning off --reasoning-budget 0 --no-webui`.
- Latencia y throughput estimados: en Intel Arc Vulkan, latencia mediana de 631.5 ms y p95 de 1018 ms en las pruebas reportadas; no se reporta throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Taskmaster-1 (elegibles) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OwnWords-2B (GGUF Q4_K_M) | 1,88 B | 2048 | 105/200 | Apache 2.0 | Hugging Face (GGUF, llama.cpp) |
| Qwen/Qwen3.5-2B (Q4_K_M base) | ~2 B | no disponible | 35/200 | Apache 2.0 | Hugging Face |
| Adaptado 2B antes de conversion | ~2 B | no disponible | 383/800 en tareas agregadas | Apache 2.0 | no disponible (adaptador no incluido) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las salidas del modelo pueden cambiar el significado, los nombres o la negacion; la model card exige un validador separado y un paso de confirmacion, y prohibe conectar la generacion directamente a voz, mensajeria o acciones de dispositivo.
- Debilidad notable en reconstruccion inicial: solo 2/24 en pruebas sinteticas de iniciales.
- De 135 propuestas elegibles, 30 difirieron del texto previsto en las pruebas reportadas.
- Solo soporta ingles; no hay capacidades multilingues.
- Contexto limitado a 2048 tokens; no apto para conversaciones largas ni documentos extensos.
- No soporta tool calling ni function calling; se recomienda un solo turno de usuario y razonamiento desactivado.
- La plantilla embebida omite un guard de ausencia de consulta de usuario respecto al Jinja original; no se debe sobrescribir el token de parada del GGUF (EOS de chat 248046).
- La revision exacta del proveedor de entrenamiento y el digest del archivo subido no han sido verificados de forma independiente; el adaptador no se incluye en el repo.
- No se reclama eficacia clinica, certificacion de accesibilidad ni comunicacion humana mas rapida.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de seguridad de la model card (validacion y confirmacion obligatorias) deben respetarse en produccion.
- Los resultados de Taskmaster-1 son conversaciones de desarrollo ya examinadas previamente, no una evaluacion ciega.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Div0110/OwnWords-2B
- Modelo base Qwen3.5-2B (revision citada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
