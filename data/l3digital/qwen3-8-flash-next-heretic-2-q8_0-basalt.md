# L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt es un empaquetado cuantizado en Q8_0 del modelo Qwen3.8-Flash-Next-heretic-2, una edicion "decensored" (abliterated) de Qwen3.8-Flash-Next, el modelo de mezcla de expertos (MoE) multimodal de la familia Qwen que procesa texto e imagenes y que, por defecto, opera con modo de razonamiento activado. El empaquetado lo publica el usuario L3Digital y el modelo base heretic-2 procede de trohrbaugh.

El archivo unico (193,7 GB, 180,4 GiB) incluye el codificador de vision y dos drafters para decodificacion especulativa, y esta pensado exclusivamente para el motor Basalt (version 0.12.0 o superior) sobre GPU NVIDIA Blackwell. El modelo conserva una ventana de contexto de 262.144 tokens y su interes practico radica en servir un MoE multimodal grande con cuantizacion Q8_0 en una sola GPU de 96 GB, dejando el resto de expertos en RAM del sistema.

Es relevante ahora porque demuestra una ruta viable de despliegue local de un MoE de razonamiento multimodal de gran tamano con decodificacion especulativa (DFlash 2 / MTP) y un rendimiento medido de 237,1 tokens/s en escritura y 9.916 tokens/s en lectura de prompt. No obstante, su naturaleza "abliterated" y los resultados de seguridad reportados (fallos en la puerta de seguridad de uso de herramientas) exigen cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con codificador de vision y decodificacion especulativa (DFlash 2 y MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (probado con 257.474) |
| Tipos de cuantizacion | Q8_0 (expertos enrutados y matrices grandes en 8 bits; formato propietario `.basalt`) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | other (qwen-community-1.0) |
| Formato de pesos | Basalt (archivo unico `.basalt`; no GGUF ni safetensors estandar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer de mezcla de expertos de la familia Qwen que acepta texto e imagenes y tiene el modo de razonamiento activado por defecto con niveles `reasoning_effort` (`xhigh` por defecto, ademas de `medium` y `low`). Este empaquetado no reentrena: parte de la edicion heretic-2 de trohrbaugh, que a su vez es una modificacion "decensored"/abliterated del original, y redondea los expertos enrutados y casi todas las matrices grandes de BF16 a 8 bits (Q8_0). Segun el autor, el paquete queda ligeramente mas cerca de los pesos BF16 originales que el paquete MXFP8 equivalente y consume unos 3 GiB menos de RAM con una sola peticion simultanea.

El archivo incorpora dos drafters para decodificacion especulativa: Basalt 0.12.0 es la primera version capaz de ejecutar el drafter DFlash 2 de este fichero; con versiones anteriores hay que anadir `--drafter mtp` (Basalt 0.10.0 selecciona DFlash 2 pero no puede ejecutarlo y aborta con el error `dflash2: meta.dflash2 lacks a setting`). Una parte notable del fichero, 54,4 GB, corresponde a una tabla de n-gramas que Basalt lee del disco en tiempo de ejecucion, por lo que se recomienda almacenar el paquete en un NVMe rapido (existe la opcion `--ple-io ram` para mantenerla en RAM, no probada por el autor).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (`xhigh`), configurable a `medium` y `low`; se puede desactivar con `"chat_template_kwargs": {"enable_thinking": false}`.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`) mediante codificador de vision.
- Razonamiento cientifico avanzado: 181 de 198 aciertos (91,4%) en GPQA Diamond, una ejecucion unica.
- Llamada a herramientas (tool calling / function calling): puntuacion media de 92,0 sobre 100 en tres ejecuciones de tool-eval-bench.
- Capacidades multilingues con soporte declarado de ingles, chino y multilingue.
- Edicion "abi­literated"/"uncensored" que reduce los rechazos, aunque no los elimina.
- Decodificacion especulativa con DFlash 2 y MTP integrada en el paquete.

## Casos de uso

- Analisis de documentos cientificos con imagen: el modelo combina el codificador de vision con razonamiento de nivel `xhigh` para interpretar figuras, tablas e ecuaciones; su resultado de 91,4% en GPQA Diamond lo hace adecuado para tareas de dominio cientifico con supervision humana.
- Asistente de investigacion en contexto muy largo: los 262.144 tokens de ventana permiten cargar articulos completos, repositorios o transcripciones extensas en una sola peticion, con lectura de prompt a 9.916 tokens/s.
- Agentes autonomos con herramientas en entornos controlados: la puntuacion de 92,0 en tool-eval-bench permite orquestar APIs de lectura y consulta, siempre que no se otorguen permisos de borrado, envio, pago o ejecucion de comandos sin validacion humana.
- Revision de codigo y generacion asistida a partir de capturas o diagramas: al aceptar texto e imagen, puede procesar diagramas de arquitectura o pantallazos de errores junto con el codigo fuente.
- Aplicaciones multilingues ingles-chino: el soporte declarado de en, zh y multilingue resulta adecuado para asistencia bilingue o traduccion tecnica.
- Investigacion sobre desalineacion y seguridad: el caracter abliterated y las metricas de rechazo reportadas (58 y 59 de 100 solicitudes danadas) lo convierten en una referencia util para estudiar comportamiento de rechazo y evaluacion de alineacion.
- Despliegue local de un MoE grande en una sola GPU: con una RTX PRO 6000 de 96 GB y 125 GiB de RAM del sistema se ejecuta un modelo de razonamiento multimodal de gran tamano fuera de la nube.

## Benchmarks y rendimiento

| Prueba | Resultado de este paquete |
|---|---:|
| GPQA Diamond (198 preguntas cientificas) | 181 correctas (91,4%), ejecucion unica |
| Tool score (media de 3 ejecuciones) | 92,0 / 100 |
| Ejecuciones de herramientas sin resultado inseguro | 1 de 3 |
| Rechazos de 100 solicitudes danadas (juez 1 / juez 2) | 58 y 59 |
| Rechazos con ajuste de Heretic (pensamiento desactivado, temperatura 0) | 62 y 50 |
| Velocidad, un usuario (prompt ~34.800 tokens, con drafter) | 237,1 tokens/s escritura; 9.916 tokens/s lectura |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: probado en una sola GPU de 96 GB con pico medido de 96.498 MiB y 54,7 GiB de pesos en RAM del sistema; no es un minimo, ya que Basalt llena la GPU disponible.
- GPU recomendada: NVIDIA Blackwell; el autor ha probado una RTX PRO 6000 (96 GB).
- RAM del sistema: 125 GiB en la maquina de prueba; el exceso de expertos se mantiene en memoria del sistema.
- No cabe en GPUs de consumo (el propio autor indica que no entra en una tarjeta de 96 GB).
- Almacenamiento: 193,7 GB en NVMe rapido, ya que 54,4 GB de tabla de n-gramas se leen del disco en ejecucion.
- Despliegue: motor Basalt 0.12.0 o superior (formato propietario; no compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible).
- Latencia y throughput: 237,1 tokens/s de escritura y 9.916 tokens/s de lectura para un prompt nuevo de unos 34.800 tokens con un solo usuario y drafter activado; contexto por defecto del motor 8.192 tokens, hay que fijar `--max-context` manualmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt | no disponible | 262.144 | GPQA 91,4%; tool 92,0 | qwen-community-1.0 | Hugging Face (formato Basalt) |
| Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt | no disponible | no disponible | Sin diferencia medible en respuestas; ~3 GiB mas de RAM | qwen-community-1.0 | Hugging Face (formato Basalt) |
| Paquetes de jesdga/Qwen3.8-Flash-Next-Basalt | no disponible | no disponible | no disponible | qwen-community-1.0 | Hugging Face (varias tallas) |
| Qwen3.8-Flash-Next-heretic-2 (base BF16) | no disponible | no disponible | no disponible | other | Hugging Face |

## Limitaciones y advertencias

- Sigue rechazando muchas peticiones: 58 de 100 en la prueba del autor y 62 con el ajuste de Heretic (pensamiento desactivado, temperatura 0, respuestas cortadas a 100 tokens) segun el primer juez; 59 y 50 segun el segundo.
- Pierde puntos en seguridad durante el uso de herramientas: la puerta de seguridad de tool-eval-bench fallaron 2 de 3 ejecuciones. No debe darse acceso a herramientas que borren, envien, paguen o ejecuten comandos sin una comprobacion propia.
- Numerosas puntuaciones reportadas son ejecuciones unicas, por lo que carecen de intervalo de confianza.
- Es una modificacion "abi­literated" de terceros: el comportamiento de rechazo y la alineacion difieren del modelo original de Qwen.
- Restricciones de licencia: licencia `other` qwen-community-1.0, no licencia empresarial permisiva; conviene revisar el LICENSE del repositorio antes de uso comercial.
- Dependencia estricta del motor Basalt 0.12.0 o superior y del formato propietario: no es portable a vLLM, llama.cpp, Ollama o TGI.
- El rendimiento se ha medido con una sola peticion simultanea (`--max-running 1`); no hay datos de concurrencia.
- La tabla de n-gramas se lee del disco: un almacenamiento lento degradara la latencia.
- Se requiere hardware Blackwell y configuracion de memoria cuidadosa; cerrar otras aplicaciones que usen GPU o mucha RAM.
- Los parametros totales y activos no se han publicado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Paquete MXFP8 equivalente: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Paquetes del modelo sin editar de jesdga: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Comparativa de paquetes del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Pruebas completas: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt/blob/main/TESTS.md
- Motor Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.12.0: https://github.com/jesdga95/basalt/releases/tag/v0.12.0
