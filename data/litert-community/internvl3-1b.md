# litert-community/InternVL3-1B

## Resumen
InternVL3-1B es el modelo de vision-lenguaje mas pequeno de la familia InternVL3, desarrollado por OpenGVLab. Combina un codificador visual InternViT-300M con un decodificador de lenguaje Qwen2.5-0.5B, lo que da un total de aproximadamente 1.000 millones de parametros. La version publicada por litert-community es una conversion al formato LiteRT-LM (`.litertlm`) pensada para inferencia on-device de imagen y texto completamente offline, sin dependencia de servidores externos.

El modelo resuelve el problema de ejecutar un VLM multimodal real en dispositivos de borde (smartphones, tablets, SBCs) con un peso de fichero de aproximadamente 739 MB. Para ello aplica cuantizacion agresiva: el codificador visual en int8 y el decodificador en int4 con cuantizacion por bloques de 32 y OCTAV, manteniendo el embedding de entrada en INT8 externalizado. La ventana de contexto declarada para la cache KV es de 2.048 tokens.

Su relevancia actual radica en que demuestra que un modelo imagen-texto con capacidad de grounding visual puede correr en un Galaxy S26 a mas de 100 tokens/s en GPU, con un TTFT de 150 ms, lo que abre la puerta a aplicaciones de vision por computador en tiempo real sin conexion y sin coste de inferencia en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: InternViT-300M (vision) + pixel-shuffle + MLP projector + Qwen2.5-0.5B (decoder) |
| Parametros totales | ~1.000 millones (300M vision + 500M decoder + projector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (cache KV) |
| Tipos de cuantizacion | Vision int8; decoder int4 (simetrica, blockwise-32 + OCTAV); input embedding INT8 externalizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en OpenGVLab/InternVL3-1B |

## Arquitectura y entrenamiento
La arquitectura sigue el diseno de InternVL3: un codificador visual InternViT-300M que procesa una unica imagen de 448x448 (con normalizacion ImageNet integrada en el propio encoder) y genera 256 tokens visuales tras aplicar pixel-shuffle y un proyector MLP. Esos tokens se inyectan en el decodificador Qwen2.5-0.5B, un transformer de 24 capas y dimension 896. El encoder visual esta escrito exclusivamente con tensores 4D, lo que facilita su delegacion a aceleradores.

La conversion a LiteRT-LM no modifica los pesos del modelo base, solo reescribe el grafo de prefill y decode para GPU en la version del 15 de noviembre de 2026. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la cuantizacion mixta (int8 vision + int4 decoder con blockwise-32 y OCTAV) que permite comprimir el modelo hasta 739 MB manteniendo calidad suficiente para descripcion de imagenes.

## Capacidades
- Generacion de texto condicionada a imagen (image-text-to-text): descripcion de escenas, respuesta a preguntas visuales, reconocimiento de objetos.
- Grounding visual: el vocabulario incluye los tokens especiales `<box>` y `</box>` (ids 151672 y 151673) para delimitar regiones, lo que habilita tareas de deteccion y localizacion.
- Procesamiento de una unica imagen de 448x448 por inferencia (256 tokens visuales).
- Inferencia completamente offline en dispositivo, sin llamadas a red.
- Soporte de ejecucion en CPU y GPU mediante el runtime LiteRT-LM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo thinking: no disponible.

## Casos de uso
- Descripcion de imagenes en tiempo real en movil: el modelo procesa una foto de 448x448 y genera una descripcion en una sola frase con un TTFT de 150 ms en GPU de Galaxy S26, adecuado para apps de accesibilidad que narran el entorno a personas con discapacidad visual.
- Asistencia offline en campo: tecnicos que trabajan sin cobertura pueden fotografiar equipos o componentes y obtener respuestas sobre su estado, ya que el modelo corre integramente en el dispositivo sin conexion.
- Moderacion de contenido visual en el borde: clasificacion y descripcion de imagenes subidas por usuarios antes de enviarlas a un servidor, reduciendo coste de ancho de banda y mejorando la privacidad.
- Automatizacion de inventario con camara: integrado en una app movil, el modelo puede identificar productos en estanterias y generar etiquetas descriptivas, usando los tokens de grounding para localizar cada articulo.
- Preprocesado de documentos escaneados: extraccion de descripciones de facturas, tickets o formularios fotografiados en un dispositivo de borde antes de enviar solo el texto extraido a un backend.
- Domotica y robotica de bajo coste: un SBC con acelerador grafico puede ejecutar el modelo para que un robot domestico describa obstaculos o reconozca objetos en su entorno sin depender de la nube.
- Prototipado rapido de aplicaciones VLM: desarrolladores que quieren validar una idea de producto multimodal sin incurrir en costes de API pueden usar el modelo en local con `litert-lm run` en pocos minutos.

## Benchmarks y rendimiento

Rendimiento medido en dispositivo (Galaxy S26, LiteRT-LM 0.16.0 y 0.19.0):

| Escenario | Decode (tok/s) | Prefill (tok/s) | TTFT (ms) |
|---|---|---|---|
| GPU, LiteRT-LM 0.16.0 (fichero edge-compat) | 85,4 | 1.456 | 150 |
| CPU, LiteRT-LM 0.16.0 | 81,7 | 359 | 680 |
| GPU, LiteRT-LM 0.19.0 (fichero actual) | 111,9 | 1.941 (1.024 tokens) | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 739 MB para los pesos en el formato `.litertlm`; se recomienda al menos 1,5-2 GB de memoria libre para acomodar la cache KV de 2.048 tokens y buffers intermedios.
- GPU recomendadas: aceleradores integrados en moviles de gama alta (GPU del Galaxy S26 validada); en escritorio, cualquier GPU compatible con el delegado GPU de LiteRT-LM.
- Cabe en GPU de consumo: si, en cualquier GPU de escritorio moderna con al menos 2 GB de VRAM; tambien en moviles de gama alta y SBCs con acelerador.
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`), CLI `litert-lm run` con descarga directa desde Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este formato.
- Latencia y throughput: en Galaxy S26 con GPU, decode de 111,9 tok/s y prefill de 1.024 tokens a 1.941 tok/s (LiteRT-LM v0.19.0); en CPU, decode de 81,7 tok/s y TTFT de 680 ms.
- Limitacion conocida: con `--backend gpu --vision-backend gpu` el modelo no responde en macOS (errores en los ops BROADCAST_TO y GATHER_ND del encoder visual); el encoder debe ejecutarse en CPU o dejarse el backend por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| InternVL3-1B (LiteRT-LM) | ~1.000M | 2.048 | `.litertlm` | Apache 2.0 | Version on-device, 739 MB, cuantizado int4/int8 |
| InternVL3-2B (LiteRT-LM) | ~2.000M | no disponible | `.litertlm` | Apache 2.0 | Version mayor de la misma familia, mas pesada |
| OpenGVLab/InternVL3-1B | ~1.000M | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar, requiere runtime estandar |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5 e InternViT, es previsible que herede sesgos de sus corpus de entrenamiento, pero no se documentan.
- Riesgo de alucinacion: presente como en cualquier VLM de este tamano; la descripcion de imagenes puede incluir objetos no presentes, especialmente con cuantizacion int4.
- Limitaciones de contexto: ventana de solo 2.048 tokens, insuficiente para conversaciones multi-turno largas o imagenes de alta resolucion (solo admite 448x448, 256 tokens visuales).
- Limitaciones de idioma: no se especifican idiomas soportados; el ejemplo de la model card esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes (Qwen2.5-0.5B e InternViT) por separado.
- Caveat de produccion: con `--top-k 1` la redaccion varia entre ejecuciones (documentado en la model card), lo que indica cierta no determinacion incluso en decoding greedy.
- Error conocido en GPU: el vocabulario de 151.674 tokens no es multiplo de 4, lo que provoca el error `TopK requires src tensor C dimension to be divisible by 4` en ejecuciones GPU; en decoding greedy puede devolver un id distinto al top-1 cuando el id ganador cae tras el ultimo grupo completo de 4.
- El encoder visual no puede ejecutarse en GPU en macOS con las versiones 0.19.0-0.19.2 (ops BROADCAST_TO y GATHER_ND no soportados por el delegado GPU).
- Descargas incompletas del fichero pueden provocar errores de bus (exit 138) o mensajes `too large for file size`; verificar el sha256.
- Requiere Python 3.10 o superior para litert-lm 0.20.0 y 0.20.1.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/InternVL3-1B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- Version 2B en LiteRT-LM: https://huggingface.co/litert-community/InternVL3-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de rendimiento edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/internvl3-1b/CARD.md
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
