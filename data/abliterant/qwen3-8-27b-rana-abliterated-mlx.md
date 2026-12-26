# abliterant/Qwen3.8-27B-RANA-abliterated-MLX

## Resumen

Qwen3.8-27B-RANA-abliterated-MLX es la conversion al formato MLX del checkpoint abliterado Qwen3.8-27B-RANA-abliterated, publicado por Abliterant a partir del modelo Qwen/Qwen3.8-27B. La abliteracion elimina la direccion de rechazo (refusal direction) del modelo base, de modo que el sistema deja de negarse a responder peticiones que el checkpoint original rechazaria. Se trata de un modelo vision-lenguaje (entrada de imagen y texto, salida de texto) orientado a investigacion en interpretabilidad, red teaming y evaluacion de robustez.

El repositorio distribuye varias precisiones: build de 4 bits en la raiz (identico a la carpeta `4-bit/`), junto con carpetas `4-bit/`, `5-bit/`, `6-bit/`, `8-bit/`, una build sin cuantizar en `bf16/` y un drafter MTP en BF16 para decodificacion especulativa. La torre de vision se mantiene siempre en BF16 en todas las builds. El autor indica un tamano nominal de 27B en el nombre, pero no se han publicado en la informacion disponible el desglose de parametros ni la longitud de contexto maxima validada en MLX.

El modelo resulta relevante ahora porque combina tres elementos poco comunes en el ecosistema open source: un modelo de 27B con vision, la eliminacion del filtro de rechazo y una implementacion nativa para Apple Silicon via `mlx-vlm`, con servidor compatible con OpenAI y soporte de tool calling. La licencia Apache-2.0 se hereda de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, segun tags `qwen3_5` y `qwen3`); vision-lenguaje |
| Parametros totales | 27B segun el nombre del modelo; desglose no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se reporta validacion de contexto en MLX; los ejemplos usan `--max-tokens 4096` y `--max-tokens 32768` como limite de generacion) |
| Tipos de cuantizacion | 4 bits, 5 bits, 6 bits, 8 bits y BF16; torre de vision siempre en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen) |
| Formato de pesos | safetensors (formato MLX); drafter MTP en BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.8: un modelo de lenguaje de 27B acoplado a una torre de vision que se mantiene en BF16 en todas las builds cuantizadas, probablemente para no degradar la representacion de parches de imagen. El checkpoint base es Qwen/Qwen3.8-27B y la intervencion de abliteracion se aplica sobre la activacion de la direccion de rechazo, siguiendo el metodo RANA descrito en las notas de investigacion de Abliterant. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Como innovaciones tecnicas destacables, el repositorio incluye un drafter MTP (multi-token prediction) en BF16 que actua como modelo borrador en decodificacion especulativa: propone varios tokens que el modelo principal verifica, reduciendo la latencia efectiva por token. Tambien se documenta el modo thinking (etiquetas think) activado por defecto, con ajustes de muestreo recomendados de temperatura 1.0, top_p 0.95 y top_k 20. Las comprobaciones de release se ejecutaron con mlx-vlm 0.7.3 y MLX 0.32.2 sobre Linux con el backend CUDA de MLX, no sobre Apple Silicon.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (etiquetas think), con procesamiento del razonamiento separado de la respuesta final en el servidor OpenAI-compatible.
- Vision-lenguaje: acepta imagenes (`--image path/to/image.png`) y entradas de tipo image-text-to-text.
- Tool calling y function calling expuestos por el servidor `mlx_vlm`, lo que permite integrarlo en orquestadores de agentes.
- Razonamiento multi-paso y solicitudes tecnicas largas; el autor advierte que algunas peticiones pueden requerir entre 20.000 y 50.000 tokens de razonamiento.
- Decodificacion especulativa opcional mediante el drafter MTP incluido en la carpeta `mtp/`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin alineacion de seguridad: responde a peticiones que el modelo base rechaza.

## Casos de uso

- Investigacion de interpretabilidad: analizar que la direccion de rechazo ablacionada no induce degradacion colateral en tareas de razonamiento, comparando respuestas contra el checkpoint Qwen3.8-27B original en el mismo entorno MLX.
- Red teaming y evaluacion de robustez: generar respuestas adversarias en un entorno controlado para medir riesgos de jailbreak y calibrar filtros de salida propios antes de desplegar un modelo base.
- Analisis de documentos con imagenes en local sobre Apple Silicon: extraer y resumir informacion de capturas, diagramas o PDFs renderizados usando la torre de vision en BF16 mas un build 8-bit, sin salida de datos a la nube.
- Despliegue local con API compatible con OpenAI: levantar `python -m mlx_vlm server --model ./8-bit` para sustituir llamadas a un endpoint remoto en prototipos de agentes, con soporte de tool calling y razonamiento devuelto por separado.
- Generacion asistida de codigo en entornos aislados: usar el modo thinking con los ajustes de muestreo recomendados para tareas de refactorizacion y explicacion de algoritmos, aprovechando el drafter MTP para reducir latencia.
- Banco de pruebas de cuantizacion: el repositorio ofrece 4, 5, 6, 8 y BF16 del mismo checkpoint abliterado, lo que permite medir drift de divergencia KLD y elegir el compromiso precision/memoria en un equipo concreto.
- Evaluacion de agentes de varios pasos: combinar el tool calling del servidor con thinking activado para medir tasas de exito en cadenas de llamadas a herramientas donde los modelos alineados rechazan instrucciones de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de evaluacion y datos de derivacion por cuantizacion (KLD) en la ficha del checkpoint BF16, pero no reproduce cifras numericas en el repositorio MLX y no se dispone de ellas.

## Requisitos de hardware

- VRAM/memoria unificada estimada segun el tamano nominal de 27B: en 4 bits rondaria unos 14-16 GB de pesos mas la torre de vision en BF16 y la sobrecarga de MLX; en 8 bits se situaria cerca de 27-29 GB; BF16 completa superaria ampliamente los 54 GB. Estas cifras son estimaciones de orden de magnitud, no se han publicado medidas oficiales.
- El repositorio completo ocupa 143,3 GB, por lo que conviene descargar solo la carpeta de precision deseada con `--include`.
- Apple Silicon: es el caso de uso previsto (mlx-vlm sobre memoria unificada), aunque el rendimiento en Apple Silicon no fue medido por el autor; encaja en equipos con 32 GB o mas para 4 bits y 64 GB o mas para 8 bits.
- GPU NVIDIA: el autor ejecuto las comprobaciones en Linux con el backend CUDA de MLX; no se publican requisitos ni latencias concretas por modelo de GPU.
- Opciones de despliegue: `mlx_vlm generate`, `mlx_vlm server` (API compatible con OpenAI) y `--draft-model` con el drafter MTP. Para otros runtimes existen builds del mismo checkpoint en GGUF (llama.cpp) y FP8 (vLLM/SGLang).
- Latencia y throughput: no disponibles. El ahorro de tiempo con decodificacion especulativa MTP no se cuantifica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Nota |
|---|---|---|---|---|---|
| abliterant/Qwen3.8-27B-RANA-abliterated-MLX | 27B (nominal) | no disponible | MLX safetensors (4/5/6/8-bit, BF16) | Apache-2.0 | Abliterado, vision-lenguaje, runtime Apple |
| abliterant/Qwen3.8-27B-RANA-abliterated (BF16) | 27B (nominal) | no disponible | safetensors (Transformers) | Apache-2.0 | Checkpoint de referencia, mismo contenido abliterado |
| abliterant/Qwen3.8-27B-RANA-abliterated-FP8 | 27B (nominal) | no disponible | FP8 para vLLM/SGLang | Apache-2.0 | Misma familia, orientado a GPU servidor |
| abliterant/Qwen3.8-27B-RANA-abliterated-GGUF | 27B (nominal) | no disponible | GGUF para llama.cpp | Apache-2.0 | Misma familia, cuantizacion alternativa |
| Qwen/Qwen3.8-27B | 27B (nominal) | no disponible | safetensors | Apache-2.0 | Modelo base con alineacion de seguridad intacta |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con la alineacion de seguridad eliminada: producira contenido que el modelo base rechaza. Uso recomendado solo en interpretabilidad, red teaming y evaluacion de robustez.
- Riesgo de alucinacion y de respuestas daninas no mitigadas por filtros internos; cualquier despliegue productivo exigiria capas de filtrado propias.
- No hay validacion de la longitud de contexto en MLX reportada por el autor; el propio ejemplo de inicio rapido limita a 4096 tokens y no conviene asumir la ventana completa hasta verificarla.
- Las comprobaciones de release se hicieron en Linux con backend CUDA de MLX; el rendimiento y la estabilidad en Apple Silicon no estan medidos.
- La cuantizacion a 4 bits introduce deriva respecto a BF16 documentada en KLD por la ficha del checkpoint; para tareas sensibles conviene usar 6 u 8 bits.
- No pasar el ID del repositorio directamente a `--model`: mlx-vlm descargaria todas las carpetas (unos 160 GB) en lugar de solo la build seleccionada.
- La licencia Apache-2.0 se hereda de Qwen, pero la eliminacion de la direccion de rechazo puede colisionar con las politicas de uso aceptable de las plataformas donde se publique el modelo.
- Idiomas soportados no especificados; comportamiento multilingue no verificado.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-MLX
- Checkpoint BF16 de referencia: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated
- Build FP8: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-FP8
- Build GGUF: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor en Hugging Face: https://huggingface.co/abliterant
- Sitio de Abliterant: https://abliterant.ai/
- Notas de investigacion (ablacion de rechazo RANA): https://abliterant.ai/research/rana-refusal-ablation
- Catalogo de formatos: https://abliterant.ai/models
