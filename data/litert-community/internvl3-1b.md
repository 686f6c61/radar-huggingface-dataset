# litert-community/InternVL3-1B

## Resumen

InternVL3-1B es el modelo de vision-lenguaje mas pequeno de la familia InternVL3, desarrollado originalmente por OpenGVLab y convertido por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) para inferencia on-device de imagen y texto. Combina un codificador visual InternViT-300M con un decodificador de lenguaje Qwen2.5-0.5B mediante pixel-shuffle y un proyector MLP, lo que da un VLM compacto de aproximadamente 739 MB en disco.

El modelo resuelve el problema de ejecutar tareas de vision-lenguaje completamente offline en dispositivos moviles y edge, sin depender de la nube. Su relevancia actual radica en que demuestra que un VLM funcional puede correr en un smartphone moderno con latencias de decodificacion superiores a 80-110 tokens por segundo y prefill de mas de 1.000 tokens por segundo en GPU.

La version distribuida por litert-community esta cuantizada: el codificador visual en int8 y el decodificador en int4 con cuantizacion simetrica blockwise-32 + OCTAV, con embeddings de entrada en INT8 externalizados. El contexto de la cache KV esta limitado a 2.048 tokens y la entrada de imagen se redimensiona a 448x448, produciendo 256 tokens de imagen por cada imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: InternViT-300M (vision) + pixel-shuffle + MLP projector + Qwen2.5-0.5B (decoder) |
| Parametros totales | ~1B (modelo base InternVL3-1B); archivo cuantizado de ~739 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (cache KV) |
| Tipos de cuantizacion | Vision encoder int8; decoder int4 simetrico blockwise-32 + OCTAV; input embedding INT8 externalizado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno InternVL3: un codificador de vision InternViT-300M cuya atencion esta escrita solo con tensores 4D, seguido de un pixel-shuffle y un proyector MLP que transforma las caracteristicas visuales en tokens compatibles con el decodificador. El decodificador es Qwen2.5-0.5B, con 896 dimensiones y 24 capas. Cada imagen de entrada se redimensiona a 448x448 con normalizacion ImageNet integrada en el codificador visual, generando 256 tokens de imagen.

La conversion a LiteRT-LM fue realizada por litert-community y el archivo fue actualizado el 15 de noviembre de 2026 con un grafo de prefill y decode reescrito para GPU, manteniendo todos los pesos sin cambios. No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la documentacion proporcionada. El vocabulario del modelo tiene 151.674 tokens, lo que no es multiplo de 4 y provoca un aviso en el runtime GPU al usar TopK.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Comprension visual basica: identificacion de objetos, escenas y relaciones espaciales simples.
- Inferencia completamente offline en dispositivos edge.
- Ejecucion en CPU y GPU mediante el runtime LiteRT-LM.
- Soporte de cuantizacion agresiva (int4/int8) para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues explicitas.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones moviles: el modelo puede generar una frase descriptiva de una foto capturada por el usuario sin conexion, gracias a su tamano de 739 MB y latencias de prefill de 1.941 tok/s en GPU de Galaxy S26.
- Asistencia visual para accesibilidad: integrado en apps de lectura de pantalla para describir escenas o documentos a personas con discapacidad visual, ejecutandose localmente con TTFT de 150 ms en GPU.
- Clasificacion y moderacion de contenido en el dispositivo: analizar imagenes subidas por usuarios antes de enviarlas a un servidor, reduciendo costes de red y preservando privacidad.
- Etiquetado semiautomatico de datasets: procesar lotes de imagenes en un portatil o movil para generar descripciones preliminares que luego se revisan manualmente.
- Vision por computador en robots o drones de bajo coste: el modelo cabe en memoria de dispositivos con recursos limitados y funciona en CPU a 81,7 tok/s de decode, adecuado para tareas de reconocimiento en tiempo casi real.
- Verificacion visual en pipelines de inspeccion: dado que el contexto es de 2048 tokens, puede procesar una imagen de 256 tokens junto con una pregunta y una respuesta corta, util para comprobaciones de calidad en linea de produccion.
- Prototipado rapido de aplicaciones multimodales: con `litert-lm run` y un solo comando se puede probar el modelo descargandolo desde Hugging Face, ideal para validar ideas antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia on-device:

| Dispositivo / Runtime | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26 / LiteRT-LM 0.16.0 (archivo anterior) | GPU | 85,4 | 1456 | 150 ms |
| Galaxy S26 / LiteRT-LM 0.16.0 (archivo anterior) | CPU | 81,7 | 359 | 680 ms |
| Galaxy S26 / LiteRT-LM 0.19.0 (archivo actual) | GPU | 111,9 | 1941 | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: ~739 MB en disco para el archivo `.litertlm`; en ejecucion cabe en dispositivos moviles con 2-4 GB de RAM.
- GPU recomendadas: no requiere GPU dedicada; funciona en GPU integrada de smartphones (Galaxy S26) y en CPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer moderna, aunque el modelo esta optimizado para edge.
- Opciones de despliegue: LiteRT-LM (`pip install litert-lm`, versiones 0.20.0/0.20.1 requieren Python 3.10+), ejecucion via CLI `litert-lm run --from-huggingface-repo litert-community/InternVL3-1B InternVL3-1B.litertlm`.
- Latencia y throughput: decode 111,9 tok/s y prefill 1.941 tok/s en GPU de Galaxy S26 con LiteRT-LM 0.19.0; TTFT 150 ms en GPU y 680 ms en CPU (mediciones del archivo anterior).
- Caveats de backend: con `--backend gpu --vision-backend gpu` el modelo no responde imagenes en macOS (error de ops BROADCAST_TO y GATHER_ND no soportadas por el delegado GPU); por defecto ambos backends usan CPU si no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/InternVL3-1B | ~1B (739 MB cuantizado) | 2048 | `.litertlm` | Apache 2.0 | Optimizado on-device, GPU/CPU |
| litert-community/InternVL3-2B | ~2B | no disponible | `.litertlm` | Apache 2.0 | Version mayor de la misma familia |
| OpenGVLab/InternVL3-1B | ~1B | no disponible | safetensors | Apache 2.0 | Modelo base sin conversion LiteRT |

## Limitaciones y advertencias

- Contexto muy limitado (2048 tokens de cache KV): no apto para conversaciones largas ni documentos extensos.
- Entrada de imagen fija a 448x448 con 256 tokens por imagen: pierde detalle en imagenes de alta resolucion o con texto pequeno.
- Vocabulario de 151.674 tokens no divisible por 4: en GPU con TopK se emite un error y, en decodificacion greedy, cuando el id top es el primero tras el ultimo grupo de 4, la GPU puede devolver un id distinto al de CPU.
- El backend GPU para el codificador visual no funciona en macOS (ops BROADCAST_TO y GATHER_ND no soportadas); el runtime no divide el encoder entre GPU y CPU.
- El modelo base es de 1B parametros: capacidad de razonamiento, matematicas y codigo muy limitada en comparacion con VLMs de mayor tamano.
- Riesgo de alucinacion en descripciones visuales: en pruebas con la misma imagen y `--top-k 1` la redaccion varia entre ejecuciones.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingue adecuado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la conversion deben verificarse por separado.
- El archivo puede descargarse incompleto (error de bus o "too large for file size" en el CLI): verificar integridad antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/InternVL3-1B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- Version 2B: https://huggingface.co/litert-community/InternVL3-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/internvl3-1b/CARD.md
