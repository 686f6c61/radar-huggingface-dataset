# loootai/whisper-small

## Resumen

`loootai/whisper-small` es un espejo (mirror) del modelo de reconocimiento de voz Whisper Small de OpenAI, publicado en formato ONNX cuantizado. El autor, loootai, lo mantiene alojado para que la herramienta de transcripcion local [freefall](https://github.com/walidboulanouar/freefall) pueda descargar los ficheros sin que la descarga se rompa si el repositorio original cambia su historial.

No se trata de un modelo entrenado por loootai: los ficheros son copias byte a byte de la conversion ONNX publicada por `onnx-community/whisper-small` en la revision `36050c46d777d46dc4b5f43f6d90574fc38f8732`, que a su vez deriva de `openai/whisper-small`. El repositorio ocupa 0,2 GB e incluye el encoder y el decoder fusionado en formato ONNX cuantizado, junto con el vocabulario y la configuracion.

Su relevancia es practica: ofrece una copia estable y verificable (con hashes SHA-256) de un modelo de transcripcion de voz ligero, cuantizado y ejecutable en local via ONNX Runtime, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 244 millones (Whisper Small, segun la familia de modelos de OpenAI) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estandar de Whisper) |
| Tipos de cuantizacion | ONNX cuantizado (encoder y decoder fusionado) |
| Idiomas soportados | No disponible en la model card (Whisper Small soporta multilingue en su version original) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa espectrogramas de audio y el decoder genera tokens de texto. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la model card proporcionada, ya que esta solo documenta la copia de ficheros.

La innovacion relevante en este repositorio es la conversion a ONNX cuantizado, que reduce el tamano de los pesos y permite inferencia local con ONNX Runtime. El decoder se distribuye como `decoder_model_merged_quantized.onnx`, una variante fusionada que combina las fases de decodificacion. Los ficheros son identicos a los del repositorio `onnx-community/whisper-small` en la revision indicada, con hashes SHA-256 verificables listados en la model card.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) a partir de audio.
- Transcripcion local sin dependencia de servicios en la nube, gracias al formato ONNX.
- Ejecucion con ONNX Runtime en CPU o GPU.
- Capacidades multilingues: no confirmadas en la model card, aunque la familia Whisper Small original es multilingue.
- No se documentan capacidades de tool calling, agentes, vision ni audio adicional.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo puede ejecutarse en el equipo del usuario via ONNX Runtime, sin enviar audio a terceros, lo que resulta adecuado para entornos con requisitos de privacidad.
- Integracion en la herramienta freefall: es el proposito explicito del repositorio, servir como fuente estable de descarga para transcripcion local.
- Subtitulado de videos en pipelines automatizados: al ser un modelo ligero (0,2 GB), puede procesarse audio por ventanas de 30 segundos en servidores modestos.
- Prototipado de asistentes de voz: permite validar flujos de captura de audio y transcripcion antes de pasar a modelos mayores.
- Indexacion de contenido hablado: transcripcion de archivos de audio para busqueda posterior en bases documentales.
- Aplicaciones de accesibilidad: generacion de texto a partir de audio en tiempo casi real en equipos consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,2 GB; la inferencia cuantizada en ONNX requiere aproximadamente 0,5-1 GB de memoria, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles; al ser un modelo pequeno y cuantizado, es viable en GPU consumer como RTX 3060 o superiores, y tambien en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se incluyen pesos GGUF ni safetensors en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loootai/whisper-small (este) | 244 M | 30 s de audio | ONNX cuantizado | Apache-2.0 | Hugging Face (mirror) |
| openai/whisper-small | 244 M | 30 s de audio | PyTorch/safetensors | Apache-2.0 | Hugging Face (original) |
| onnx-community/whisper-small | 244 M | 30 s de audio | ONNX | Apache-2.0 | Hugging Face (conversion) |

El modelo es funcionalmente equivalente a `openai/whisper-small`; la diferencia es el formato ONNX cuantizado y el proposito de espejo estable.

## Limitaciones y advertencias

- Es un mirror sin modificaciones: cualquier limitacion de Whisper Small original aplica igualmente.
- No se documentan sesgos conocidos en la model card; Whisper presenta sesgos documentados en la literatura original, pero no se detallan aqui.
- Riesgo de alucinacion en transcripciones de audio ambiguo o con ruido, comun en modelos ASR.
- La model card no especifica idiomas soportados; no se puede confirmar el alcance multilingue desde este repositorio.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Depende de la estabilidad del repositorio `onnx-community/whisper-small` en la revision citada para garantizar la correspondencia de hashes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loootai/whisper-small
- Modelo original: https://huggingface.co/openai/whisper-small
- Conversion ONNX: https://huggingface.co/onnx-community/whisper-small
- Herramienta freefall: https://github.com/walidboulanouar/freefall
