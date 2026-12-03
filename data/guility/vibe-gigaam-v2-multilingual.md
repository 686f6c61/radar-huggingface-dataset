# Guility/vibe-gigaam-v2-multilingual

## Resumen

GigaAM Multilingual v2 for Vibe es un paquete de artefactos de inferencia derivado de ai-sage/GigaAM-Multilingual-v2, un modelo de reconocimiento automatico del habla (ASR) basado en arquitectura RNN-T (Recurrent Neural Network Transducer). Lo publica el usuario Guility como exportacion de terceros para el backend ONNX del fork Promomed Vibe, no como release oficial de Giga o NVIDIA. El repositorio incluye pesos ONNX en FP32 y FP16 del modelo de reconocimiento, un export ONNX de deteccion de actividad de voz (VAD) y un fichero GGUF Q8_0 de diarizacion derivado de NVIDIA Nemotron-3-Diarization.

El modelo resuelve transcripcion de voz a texto en streaming para ruso e ingles, con un total de 99.226.504 parametros (~99,2 M) segun los safetensors del modelo base. Su relevancia actual radica en que empaqueta en un unico repositorio los tres componentes tipicos de un pipeline de voz en produccion (ASR, VAD y diarizacion) en formatos portables (ONNX, GGUF) que permiten inferencia local sin dependencia de servicios en la nube.

La ficha describe tanto el modelo ASR subyacente como los artefactos auxiliares publicados, y advierte de que se trata de una exportacion no oficial cuyos componentes tienen licencias distintas (MIT para los derivados de GigaAM, OpenMDW 1.1 para el GGUF de diarizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) para ASR; VAD y diarizacion como componentes auxiliares |
| Parametros totales | 99.226.504 (~99,2 M) segun safetensors del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); Q8_0 (GGUF, solo diarizacion) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT para derivados de GigaAM y VAD; OpenMDW 1.1 para el GGUF de diarizacion; licencia global del repo marcada como "other" |
| Formato de pesos | ONNX (fp32/, fp16/, gigaam-vad.onnx) y GGUF (nemotron-3-diarization-Q8_0.gguf) |

## Arquitectura y entrenamiento

El componente ASR es un modelo RNN-T (transducer) exportado a ONNX en dos precisiones: FP32 nativo y FP16 convertido a partir del FP32. La revision del modelo base citada en la model card es `c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8`. El export esta pensado para el backend ONNX especifico del fork Promomed Vibe, y la model card aclara explicitamente que no son modelos Whisper ni compatibles con whisper.cpp. Cada carpeta incluye un `manifest.json` con tamanos y digests SHA-256 para verificar integridad.

El repositorio incorpora ademas un export ONNX del modulo VAD extraido del mismo snapshot de GigaAM (SHA-256 `47857c55...3338c`) y un fichero GGUF Q8_0 de diarizacion derivado de NVIDIA Nemotron-3-Diarization (SHA-256 `a25f0268...2fc73`). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO para el modelo base.

## Capacidades

- Reconocimiento automatico del habla en streaming mediante RNN-T, en ruso e ingles.
- Deteccion de actividad de voz (VAD) para segmentar audio y reducir computo en silencios.
- Diarizacion de hablantes mediante el componente Nemotron-3-Diarization en formato GGUF Q8_0.
- Inferencia local: los pesos se descargan por separado desde la aplicacion y la ejecucion no requiere servicios en la nube.
- Integracion con el backend ONNX del fork Promomed Vibe.
- Idiomas: ruso e ingles unicamente; no se declaran capacidades multilingues adicionales.

## Casos de uso

- Transcripcion de reuniones en ruso o ingles: el pipeline combina VAD para trocear el audio, ASR RNN-T para transcribir y diarizacion para etiquetar hablantes, todo ejecutable en local.
- Subtitulado en directo con baja latencia: el caracter de streaming del RNN-T y el VAD permiten procesar audio por segmentos sin esperar a la frase completa.
- Asistentes de voz embebidos: el tamano de ~99 M de parametros y el export ONNX FP16 permiten desplegar ASR en equipos sin GPU dedicada.
- Analisis de llamadas de atencion al cliente: la diarizacion separa agente y cliente y el ASR genera la transcripcion para analitica posterior.
- Investigacion en ASR para lenguas eslavas: el modelo sirve como baseline reproducible con pesos verificables por SHA-256.
- Pipelines de voz en produccion con requisitos de privacidad: al ejecutarse localmente, el audio no sale del entorno del cliente.
- Preprocesado de corpus de audio: VAD y diarizacion permiten limpiar y segmentar grandes volumenes antes de tareas de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni throughput, y solo advierte de que el rendimiento en CPU con FP16 depende del hardware y del execution provider utilizado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~99,2 M de parametros, los pesos FP32 ocupan aproximadamente 0,4 GB y los FP16 alrededor de 0,2 GB, a lo que hay que sumar el estado del RNN-T y los buffers del runtime.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cualquier GPU consumer moderna deberia poder ejecutar el modelo.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: backend ONNX del fork Promomed Vibe (unico soportado oficialmente segun la model card); el GGUF de diarizacion es compatible con runtimes GGUF.
- Latencia y throughput: no disponibles; la model card solo indica que el rendimiento FP16 en CPU depende del hardware y del execution provider.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Guility/vibe-gigaam-v2-multilingual | ~99,2 M | no disponible | ru, en | MIT / OpenMDW 1.1 (segun componente) | ONNX, GGUF |
| ai-sage/GigaAM-Multilingual-v2 (base) | ~99,2 M | no disponible | ru, en | no disponible en esta ficha | no disponible |
| OpenAI Whisper (referencia de categoria) | variable por variante | no disponible | multilingue | MIT | safetensors, etc. |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Exportacion de terceros no oficial: no es un release de Giga ni de NVIDIA; la model card lo indica de forma explicita.
- No es compatible con Whisper ni con whisper.cpp; requiere el backend ONNX especifico del fork Promomed Vibe.
- Solo cubre ruso e ingles; no hay soporte declarado para otras lenguas.
- Licencias mixtas: los derivados de GigaAM y el VAD son MIT, pero el GGUF de diarizacion esta bajo OpenMDW 1.1 y no queda cubierto por MIT; hay que revisar ambas antes de uso comercial.
- Riesgo de alucinacion en ASR: no se documentan tasas de error ni comportamiento en audio ruidoso o con acentos no representados.
- El rendimiento FP16 en CPU es dependiente del hardware y del execution provider, por lo que las cifras de latencia pueden variar mucho entre entornos.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Guility/vibe-gigaam-v2-multilingual
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- GGUF de diarizacion (Vibe): https://huggingface.co/vibe-app/nemotron-3-diarization-gguf
- Modelo original de diarizacion (NVIDIA): https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
