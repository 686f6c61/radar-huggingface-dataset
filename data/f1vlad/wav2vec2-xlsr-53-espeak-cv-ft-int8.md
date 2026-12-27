# f1vlad/wav2vec2-xlsr-53-espeak-cv-ft-int8

## Resumen

`f1vlad/wav2vec2-xlsr-53-espeak-cv-ft-int8` es una exportacion cuantizada en INT8 dinamico a formato ONNX del modelo `facebook/wav2vec2-xlsr-53-espeak-cv-ft` de Meta AI, un sistema de reconocimiento de fonemas mediante wav2vec2 y transcripcion espeak. Lo publica el usuario f1vlad el 23 de diciembre de 2026 y su proposito principal es ejecutar evaluacion de pronunciacion en navegador mediante `onnxruntime-web/wasm`, evitando la dependencia de PyTorch en el cliente.

El modelo resuelve el problema de la puntuacion automatica de pronunciacion (GOP, Goodness of Pronunciation) en entornos ligeros: el grafo ONNX ocupa 303 MiB con ejes dinamicos de batch y tiempo, y mantiene una fidelidad muy alta frente al baseline FP32 de PyTorch (diferencias de GOP de 0.000 a -0.033 en un fixture limpio, y de -1.316 a -1.312 en uno con acento). La licencia Apache 2.0 se hereda del modelo original de Meta.

Su relevancia reside en que permite desplegar reconocimiento de fonemas en cliente (navegador o dispositivos con recursos limitados) con un artefacto unico y sin requisitos de GPU, algo poco habitual en modelos wav2vec2 de tamano base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales) |
| Parametros totales | no disponible (el modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft` es de tamano base; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable gracias a ejes dinamicos de tiempo) |
| Tipos de cuantizacion | INT8 dinamico (`QuantType.QInt8`, opset 17) |
| Idiomas soportados | no disponible (el modelo base deriva de XLSR-53, multilingue; lista exacta no publicada) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, 303.0 MiB); incluye `vocab.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2 de Meta: un extractor de caracteristicas convolucional seguido de un transformer encoder, entrenado en el modelo original mediante preentrenamiento autosupervisado XLSR-53 sobre audio multilingue y ajuste fino posterior con prediccion de fonemas espeak con CTC. En esta version, el grafo se ha exportado a ONNX (opset 17) y cuantizado dinamicamente a INT8 con `QuantType.QInt8`, lo que reduce el peso a 303.0 MiB manteniendo soporte para batch y longitud de audio dinamicos.

La model card indica que el grafo ONNX **no** incluye la extraccion de caracteristicas: el audio debe preprocesarse externamente como PCM mono a 16 kHz normalizado con `x = (x - mean(x)) / sqrt(var(x) + 1e-7)`. Asimismo, `vocab.json` contiene el mapeo exacto de tokens de fonemas con `<pad> = 0` como blank de CTC. No se especifican datos de entrenamiento adicionales, tokens vistos ni procedimientos de RLHF/DPO para esta variante cuantizada.

## Capacidades

- Reconocimiento automatico de fonemas a partir de audio mono de 16 kHz.
- Emision de secuencias de fonemas mediante CTC usando el vocabulario `vocab.json` (tokens espeak).
- Evaluacion de pronunciacion (GOP) en aplicaciones educativas o de idiomas.
- Inferencia en navegador mediante WebAssembly (`onnxruntime-web/wasm`).
- Entrada con batch y duracion de audio dinamicas.
- No soporta tool calling, agentes ni vision.
- No se documenta modo de razonamiento ni capacidades de audio mas alla de reconocimiento fonetico.

## Casos de uso

- **Evaluacion de pronunciacion en aplicaciones web de idiomas**: el modelo recibe audio mono a 16 kHz normalizado y devuelve una secuencia de fonemas que la aplicacion compara con la referencia espeak para calcular GOP. Su despliegue en WASM permite puntuar al instante en el navegador sin enviar audio a un servidor.
- **Feedback de pronunciacion en tiempo real offline**: al ejecutarse en cliente via `onnxruntime-web/wasm`, se puede ofrecer retroalimentacion local en escuelas o entornos con conectividad limitada, sin costes de inferencia en cloud y con privacidad del audio.
- **Preprocesado fonetico para pipelines de ASR**: los fonemas emitidos pueden alimentar sistemas de reconocimiento o de correccion acustica intermedios, dado que el modelo expone solo la capa fonetica y no texto final.
- **Herramientas educativas para logopedas**: analisis de realizacion de fonemas del paciente a partir de grabaciones cortas; el modelo puede ejecutarse en portatiles modestos sin GPU.
- **Chequeo de calidad en kits de grabacion de datasets de voz**: comparar la transcripcion fonetica del audio grabado con la etiqueta esperada para detectar sesiones mal grabadas antes de incorporarlas al corpus.
- **Integracion en aplicaciones moviles o embedding ligero**: al ser ONNX INT8 con ejes dinamicos, encaja en runtimes ligeros y en dispositivos con memoria reducida, evitando la instalacion de PyTorch.
- **Evaluacion comparativa de acentos**: el fixture `accented.wav` del autor muestra que el modelo mantiene puntuaciones GOP estables frente al FP32, lo que lo hace util para medir diferencias de puntuacion entre acentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificacion cualitativa de fidelidad frente al baseline PyTorch FP32 en dos fixtures:

| Fixture | GOP FP32 (PyTorch) | GOP INT8 (ONNX) |
|---|---|---|
| `clean.wav` | 0.000 | -0.033 |
| `accented.wav` | -1.316 | -1.312 |

No hay cifras de WER, PER ni puntuaciones MMLU/HumanEval/GSM8K, al no ser aplicables a un modelo fonetico.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: el artefacto INT8 pesa 303.0 MiB; en CPU/WASM basta con 400-600 MiB de RAM libre en funcion de la longitud del audio.
- **GPU recomendadas**: no se requieren GPU compatibles especificas; el destino declarado es CPU via `onnxruntime-web/wasm`. Cualquier GPU con soporte ONNX Runtime (A100, H100, RTX 4090) podria ejecutarlo, aunque la model card no documenta uso en GPU CUDA.
- **Compatibilidad con GPU consumer**: si, cabe en GPUs consumer sin VRAM dedicada, pero el caso principal es CPU/WASM.
- **Opciones de despliegue**: `onnxruntime-web/wasm` (objetivo del autor), ONNX Runtime (CPU/CUDA) y derivados; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio de este tipo).
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Uso cliente |
|---|---|---|---|---|---|
| `f1vlad/wav2vec2-xlsr-53-espeak-cv-ft-int8` | ONNX INT8 | 303.0 MiB | audio variable | Apache-2.0 | Si (WASM) |
| `facebook/wav2vec2-xlsr-53-espeak-cv-ft` | PyTorch | no disponible | audio variable | Apache-2.0 | No (requiere PyTorch) |
| Otras variantes ONNX de wav2vec2 (no localizadas en la informacion) | ONNX | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado directamente es el modelo base de Meta en PyTorch, del que esta variante es una exportacion cuantizada. No se dispone de datos publicados de otras alternativas similares en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos especificos en la model card; al derivar de XLSR-53 y de fonemizacion espeak, la calidad sera desigual segun idioma y acento.
- **Riesgo de alucinacion**: no aplica en el sentido generativo; en cambio, puede haber errores de transcripcion fonetica y confusiones entre fonemas acusticamente proximos.
- **Preprocesado obligatorio**: el grafo ONNX no incluye extraccion de caracteristicas; hay que normalizar el audio exactamente con la formula indicada (`x = (x - mean(x)) / sqrt(var(x) + 1e-7)`). Omitirlo degradara gravemente la salida.
- **Idiomas**: la model card no lista los idiomas cubiertos; no se debe asumir cobertura multilingue sin verificarla con espeak y la lista de fonemas del vocabulario.
- **Licencia**: Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a Meta AI y al autor de la exportacion.
- **Uso en produccion**: la unica validacion cuantitativamente reportada son dos fixtures; no hay medicion sistematica de WER/PER ni pruebas de latencia en WASM. Conviene realizar una evaluacion propia antes de produccion.
- **Repositorio con 0 descargas y 0 likes**: no existe comunidad que haya validado el artefacto mas alla de la verificacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f1vlad/wav2vec2-xlsr-53-espeak-cv-ft-int8
- Modelo base de Meta AI: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Paper de referencia citado (Xu et al., *Simple and Effective Zero-shot Cross-lingual Phoneme Recognition*): no se proporciona URL en la informacion disponible.
