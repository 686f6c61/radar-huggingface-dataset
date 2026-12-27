# BrnCorp/wwt-tester-transcript-whisper-en-fast-sm8750

## Resumen

Paquete de reconocimiento automatico del habla (ASR) en ingles derivado de `openai/whisper-large-v3-turbo` y distribuido por BrnCorp para la aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones sin salida de datos del dispositivo. No es un modelo entrenado desde cero: se trata de una conversion del modelo base a formato LiteRT/QNN para inferencia sobre la NPU de Qualcomm, especificamente precompilada para Snapdragon 8 Elite (SM8750).

El repositorio contiene un archivo de 1,80 GB (`wwt-whisper-en-snapdragon-SM8750-fast.zip`) con los pesos en fp16 o int8 sin reentrenamiento adicional. La model card lo etiqueta explicitamente como compilacion de pruebas ("TESTER"): no se ha medido aun en un telefono real y solo se verifico la coincidencia de transcripcion de un clip en el simulador QNN.

Su relevancia es acotada: sirve como referencia de como empaquetar Whisper large-v3-turbo para ejecucion local en NPU Android con LiteRT, pero no es un artefacto listo para produccion ni presenta datos de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a LiteRT/QNN |
| Parametros totales | no disponible (deriva de whisper-large-v3-turbo, ~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16 o int8 (almacenamiento de pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | LiteRT, precompilado para Qualcomm QNN (empaquetado en ZIP de 1,80 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion directa de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR. Segun la model card, los pesos son los del modelo base sin entrenamiento adicional; unicamente se ha realizado la conversion a LiteRT/sherpa-onnx para inferencia en dispositivo. No se documenta composicion de dataset, numero de tokens de entrenamiento, ni fases de RLHF/DPO en esta ficha.

La innovacion tecnica del paquete es el pipeline de despliegue: compilacion especifica para la NPU Qualcomm de Snapdragon 8 Elite (SM8750) mediante LiteRT + QNN, con requisito de 8 GB de RAM o mas. El autor advierte que la salida puede aparecer en minusculas y sin puntuacion, ya que el modelo base se entreno sobre texto normalizado.

## Capacidades

- Transcripcion de voz a texto en ingles (speech-to-text), sin generacion de resumenes segun la model card.
- Ejecucion completamente offline en el dispositivo Android, sin envio de audio a servidores.
- Verificacion de integridad del paquete mediante sha256 (`89b7fd7202eb826a932c580c1a52d2b160b14423cb56e294cd0eb9157f927f77`).
- Aceleracion por NPU Qualcomm en Snapdragon 8 Elite (SM8750) mediante LiteRT + QNN.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento.
- Multilingue: no; solo ingles.

## Casos de uso

- Transcripcion offline de reuniones en Android: la app descarga el ZIP y ejecuta Whisper large-v3-turbo en local, de modo que el audio de la reunion no abandona el telefono.
- Transcripcion de llamadas telefonicas: integracion en la aplicacion "What was that?" para convertir audio de llamada a texto en el dispositivo, cumpliendo requisitos de privacidad.
- Evaluacion de despliegues LiteRT/QNN: util como referencia tecnica para medir rendimiento real de Whisper large-v3-turbo sobre la NPU de Snapdragon 8 Elite.
- Pruebas de integracion en pipelines de build Android: el paquete incluye hash sha256 y formato ZIP descargable, adecuado para validacion automatizada de integridad en CI.
- Prototiping de asistentes de notas personales en dispositivos sin conectividad: el modelo funciona sin red, apto para entornos con conexion intermitente.
- Investigacion sobre ASR en dispositivo con cuantizacion int8/fp16: permite comparar calidad de transcripcion frente al modelo base en simulador QNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el rendimiento, uso de memoria y exactitud "no estan medidos aun en un telefono" y que solo se comprobo que la transcripcion de un clip en el simulador QNN coincide con la del modelo original.

## Requisitos de hardware

- RAM: 8 GB o mas en el dispositivo Android, segun la model card.
- SoC: Qualcomm Snapdragon 8 Elite (SM8750) exclusivamente; el paquete esta precompilado para su NPU mediante LiteRT + QNN.
- GPU recomendada: no aplica; el despliegue previsto es en NPU integrada del SoC.
- Cabe en GPU de consumo: no aplica en el formato distribuido (pesos LiteRT/QNN, no orientados a CUDA).
- Opciones de despliegue: LiteRT + QNN en Android (unico formato incluido en el repositorio); no se distribuyen pesos GGUF, safetensors ni variantes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (no medidos en telefono).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-whisper-en-fast-sm8750 | no disponible (~809 M, derivado de large-v3-turbo) | ventana estandar de Whisper (30 s) | ingles | MIT | Hugging Face, ZIP 1,80 GB |
| openai/whisper-large-v3-turbo | ~809 M | ventana estandar de Whisper (30 s) | multilingue | MIT | Hugging Face |
| whisper-large-v3 | ~1,55 B | ventana estandar de Whisper (30 s) | multilingue | MIT | Hugging Face |

El paquete de BrnCorp se diferencia del original por su compilacion para NPU Snapdragon 8 Elite y su integracion en una app Android, no por capacidades o precision mejoradas. Frente a whisper-large-v3-turbo pierde soporte multilingue efectivo (etiquetado solo en) y no aporta metricas comparativas.

## Limitaciones y advertencias

- Compilacion de pruebas ("TESTER"): puede fallar, cambiar o ser reemplazada en cualquier momento; no apta para produccion.
- Rendimiento y memoria no medidos en un telefono real; solo validado parcialmente en simulador QNN con un clip.
- Compatibilidad hardware estricta: solo Snapdragon 8 Elite (SM8750); no funciona en otros SoC.
- Requiere 8 GB de RAM o mas, lo que excluye muchos dispositivos Android.
- Solo ingles; sin soporte multilingue documentado.
- Salida potencialmente en minusculas y sin puntuacion por normalizacion del texto de entrenamiento del modelo base.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o con silencios largos, no mitigado en esta conversion.
- Licencia MIT, sin restricciones de uso comercial conocidas; se pide atribucion a los autores de openai/whisper-large-v3-turbo.
- El modelo base se entreno sin controlar sesgos de contenido; no se documentan evaluaciones de sesgo en esta ficha.
- Sin pesos estandar exportados (safetensors/GGUF): no se puede usar en frameworks habituales como vLLM, llama.cpp, Ollama o TGI sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-en-fast-sm8750
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Aplicacion "What was that?" (BrnCorp.ie): no disponible como URL en la informacion proporcionada.
