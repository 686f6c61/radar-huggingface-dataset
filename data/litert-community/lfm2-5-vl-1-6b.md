# litert-community/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B en formato LiteRT-LM es la conversion del modelo vision-lenguaje LiquidAI/LFM2.5-VL-1.6B realizada por la comunidad litert-community para ejecucion en dispositivo (on-device) mediante LiteRT-LM, el runtime de Google para inferencia local. Con 1.600 millones de parametros, arquitectura hibrida de tipo LFM2 y licencia lfm-open-license-v1.0, ocupa la posicion intermedia de la familia LFM2.5-VL, entre las variantes de 450M y 3B.

El problema que resuelve es llevar un VLM de calidad razonable a moviles, portatiles y edge sin depender de la nube. El repositorio distribuye ficheros `.litertlm` cuantizados en int8 e int4 (el int4 ronda 1,30 GB), con codificador de vision, adaptador de vision y metadatos de placeholders de imagen incluidos, de modo que `litert-lm run` puede procesar texto e imagen de extremo a extremo.

Es relevante ahora por dos motivos. Primero, LiteRT 2.2.0 y LiteRT-LM 0.20.0 consolidan el soporte de vision en el runtime (CPU y WebGPU), con mediciones de fidelidad de la conversion (error 4e-7 frente al original en un Galaxy S26). Segundo, la model card documenta un fallo grave y no silencioso en los grafos de vision originales (solo llega al modelo el cuarto superior de la imagen), con ficheros `fixB` que lo corrigen; cualquier evaluacion en produccion debe partir de esa advertencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida tipo LFM2 ("hybrid", "liquid") con codificador de vision y adaptador de vision; la card indica que el unshuffle 2x2 de pixeles se realiza en el adaptador |
| Parametros totales | 1,6 B (segun nombre del modelo; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4, y variantes corregidas `int8_fixB`, `int4_fixB`, `int4_fixB_v0200`, `int4_v0200` |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (other) |
| Formato de pesos | LiteRT-LM (`.litertlm`); conversion desde PyTorch con `litert_torch.convert` |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-VL-1.6B, un VLM con arquitectura hibrida de la familia LFM2 (etiquetada como "hybrid" y "liquid" en los tags). Incluye tres componentes diferenciados en el paquete: codificador de vision, adaptador de vision y el modelo de lenguaje con metadatos de placeholder de imagen. Un detalle tecnico critico documentado en la card es que la familia realiza el *pixel-unshuffle* 2x2 dentro del adaptador de vision y no dentro del codificador; esta divergencia respecto a la suposicion del runtime es el origen del problema conocido de vision.

Los ficheros distribuyen grafos de vision ya exportados, de forma que el convertidor no interviene en tiempo de inferencia. Los `fixB` reexportan los dos grafos de vision moviendo el unshuffle al codificador (scripts `reexport_vision_unshuffle.py` y `repack_vision.py` en el repositorio LiteRT-Models de john-rocky). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`): descripcion de imagenes, preguntas abiertas sobre contenido visual y OCR de sujetos dominantes.
- Respuestas posicionales (localizar, contar, enumerar) solo son fiables con los ficheros `fixB`; con los grafos estandar de vision solo llega al modelo el cuarto superior de la imagen.
- Ejecucion local en dispositivo con LiteRT-LM: CPU (int8) y GPU via WebGPU (int4, en Mac con litert-lm 0.20.0).
- Integracion en web: existe demo de chat en navegador de LiteRT-LM que descarga el fichero int4.
- Tool calling, function calling, modo agente y multi-step reasoning: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- OCR local en moviles: el modelo lee texto de imagenes en el dispositivo; la card verifica un ejemplo real que imprime `The text in this image says "HELLO".` sobre una foto, sin envio de datos a la nube. Adecuado para privacidad y coste cero de inferencia remota.
- Accesibilidad en aplicaciones Android: descripcion de escenas o lectura de carteles para usuarios con discapacidad visual, aprovechando el peso reducido (1,30 GB en int4) y que LiteRT es el runtime nativo de Android (`com.google.ai.edge.litert:litert`).
- Clasificacion de color y etiquetado masivo de imagenes: la card indica que las preguntas de color y el captioning funcionan incluso con los grafos estandar, por lo que sirve para pipelines de moderacion o etiquetado simple antes de decidir si hace falta un modelo mayor.
- Asistente de documentacion en escritorio (Mac/Windows): consulta de capturas de pantalla o fotos de documentos mediante WebGPU con litert-lm 0.20.0 y los ficheros `_v0200`.
- Evaluacion de OCR en entornos sin red: el caso de prueba de la card (listar numeros de bandas horizontales en una imagen 512x512) sirve como test de regresion para validar el despliegue y detectar el fallo de vision antes de llevar el modelo a produccion.
- Extraccion de informacion de imagenes unica con un solo sujeto dominante: titulos de portada, carteles, logos, blanco sobre negro; es el escenario donde el fallo de grafos estandar no afecta segun la propia card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos presentes en la card son de fidelidad y de comportamiento, no de calidad de tarea:

| Medida | Resultado |
|---|---|
| Fidelidad de conversion `litert_torch.convert` (LiteRT 2.2.0, Android 16, Galaxy S26, 2026-09-05) | diferencia maxima de 4e-7 frente al modelo original |
| Tamano del fichero int4 descargado por la demo web | 1,30 GB (2026-12-01) |
| Prueba de regresion 512x512 con 16 bandas numeradas (grafos estandar) | conteo descontrolado que no termina en 16; en la familia la respuesta esperada es 1..16 |

## Requisitos de hardware

- VRAM/RAM: el fichero int4 ocupa 1,30 GB, lo que situa el pico de memoria en torno a esa cifra mas el estado de ejecucion y el activado del codificador de vision; el int8 no se cuantifica en la informacion disponible. El tamano del repositorio es de 18,3 GB por acumular todas las variantes.
- GPU: en la informacion disponible solo hay mediciones en GPU de un Mac M4 Max con litert-lm 0.20.0 de PyPI, donde `--backend gpu` usa WebGPU. No se documentan requisitos para A100, H100 ni RTX 4090, ya que el objetivo es edge.
- Consumer GPU: no hay datos de ejecucion en GPU consumer discretas; si en Apple Silicon (M4 Max) y en Android. La card no confirma ejecucion en telefono con LiteRT-LM 0.20.0 ni en iOS.
- Despliegue: LiteRT-LM CLI (`uvx --from litert-lm==0.20.0 litert-lm run --from-huggingface-repo=litert-community/LFM2.5-VL-1.6B <fichero> --backend gpu --cache no --prompt ... --attachment photo.png`), demo web de LiteRT-LM y SDK Android. vLLM, llama.cpp, Ollama y TGI no aparecen en la informacion.
- Latencia y throughput: no disponibles. Si se documenta un fallo de CLI: si la descarga queda incompleta, `run` puede terminar con bus error (codigo 138 en Mac) o con el log `too large for file size`; el CLI reutiliza el fichero incompleto desde `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-1.6B/`, por lo que hay que borrarlo y repetir.
- Requisito de entorno: litert-lm 0.20.0 de PyPI necesita Python 3.10 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (litert-community) | 1,6 B | `.litertlm` (int4/int8 + fixB) | lfm-open-license-v1.0 | Hugging Face, demo web, CLI | Version on-device de LiteRT-LM; 2.388 descargas y 4 likes en el repositorio |
| LFM2.5-VL-450M (litert-community) | 450 M | `.litertlm` | no disponible en la informacion | Hugging Face | Variante menor de la misma familia, para dispositivos mas limitados |
| LFM2.5-VL-3B (litert-community) | 3 B | `.litertlm` | no disponible en la informacion | Hugging Face | Variante mayor de la misma familia; mas calidad, mas huella de memoria |
| LiquidAI/LFM2.5-VL-1.6B | 1,6 B | pesos originales (no se detalla formato) | no disponible en la informacion | Hugging Face | Modelo base sin cuantizar; referencia para comparar fidelidad (4e-7) |

No se dispone de datos de otros modelos VLM ligeros (Qwen-VL, PaliGemma, SmolVLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Fallo de vision en grafos estandar: en `LFM2.5-VL-1.6B_int8.litertlm`, `_int4.litertlm` y `_int4_v0200.litertlm`, solo llega al modelo el cuarto superior de la imagen. Las respuestas posicionales (localizar, contar, enumerar, "que hay abajo") pueden ser incorrectas sin ningun error y con salida bien formada. Reportado como LiteRT-LM#3246, medido en 0.16.0, 0.16.1, 0.17.0, 0.21.0 y 0.22.0.dev20261221. Usar `fixB`: `LFM2.5-VL-1.6B_int8_fixB.litertlm` (CPU, verificado con 0.21.0 y 0.22.0.dev20261221) o `LFM2.5-VL-1.6B_int4_fixB_v0200.litertlm` (int4 o GPU con 0.20.0).
- Degeneracion: en la prueba de 16 bandas, el 1.6B degenera en un conteo desbocado en lugar de cortar de forma limpia.
- Compatibilidad de versiones en GPU: con litert-lm 0.19.2 en GPU (Mac M4 Max), los ficheros `_v0200` producen texto corrupto, sin error y con codigo de salida 0. En GPU hay que usar los `_v0200` con LiteRT-LM 0.20.0.
- Cobertura de plataformas no verificada: los `_v0200` no se han probado en telefono con 0.20.0 ni en iOS.
- Descargas incompletas: el CLI (0.14.0 a 0.19.1 y 0.20.0) mantiene ficheros truncados en cache y los reutiliza sin comprobar el tamano; puede provocar bus error 138 o el log `too large for file size`.
- Demo web: si el modelo no carga con "Failed to modify graph with delegate", hay que poner **Vision** en **CPU** (seccion Experimental) y enviar un mensaje de texto para recargar.
- Idiomas no disponibles: no se puede confirmar cobertura multilingue; la evaluacion se ha hecho con prompts en ingles.
- Licencia: lfm-open-license-v1.0, categorizada como "other"; no se detallan en la informacion las restricciones para uso comercial. Revisar el fichero LICENSE antes de distribuir en producto.
- Riesgo de alucinacion: con el fallo de vision activo, el modelo responde con texto bien formado a preguntas sobre zonas de la imagen que nunca ha visto, lo que agrava el riesgo de alucinacion silenciosa en aplicaciones que confian en la salida sin validacion.
- Sin datos de sesgo, de contexto maximo ni de rendimiento en benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-1.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-1.6B
- Issue LiteRT-LM#3246: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportacion: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Medicion de fidelidad de LiteRT: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Variantes de la familia: https://huggingface.co/litert-community/LFM2.5-VL-450M y https://huggingface.co/litert-community/LFM2.5-VL-3B
