# BrnCorp/wwt-tester-transcript-parakeet-sk-sm8650

## Resumen

`wwt-tester-transcript-parakeet-sk-sm8650` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, publicado por BrnCorp, pensado para ejecutarse en el dispositivo (on-device) en telefonos Android con Qualcomm Snapdragon 8 Gen 3 (SM8650). No es un modelo entrenado desde cero: es una conversion del modelo base `kinit/parakeet-tdt-0.6b-v3-sk` a formato LiteRT/QNN para inferencia en la NPU del telefono, sin reentrenamiento adicional.

Su proposito es alimentar la app "What was that?" (transcripcion offline de llamadas y reuniones, sin salida de datos del dispositivo). Se trata de una compilacion de pruebas para testers, no de una version estable: la velocidad, el consumo de memoria y la precision en un telefono real aun no se han medido.

La relevancia es limitada fuera de su nicho: es un artefacto de despliegue especifico de hardware (un unico SoC), con un solo idioma y sin benchmarks publicados. Resulta util como referencia para quien necesite integrar ASR eslovaco en NPU Qualcomm mediante LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es Parakeet TDT (transducer, familia NeMo) de 0,6B parametros, segun el identificador `parakeet-tdt-0.6b-v3-sk` |
| Parametros totales | 0,6B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en fp16 o int8 (almacenamiento); no se especifica tabla de cuantizaciones |
| Idiomas soportados | Eslovaco (`sk`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Paquete LiteRT/QNN precompilado para NPU Snapdragon 8 Gen 3; distribuido como `wwt-parakeet-sk-snapdragon-SM8650-split8.zip` (1,33 GB) |

## Arquitectura y entrenamiento

El paquete deriva de `kinit/parakeet-tdt-0.6b-v3-sk`, un modelo de la familia Parakeet con arquitectura TDT (token-and-duration transducer), orientada a transcripcion de voz. No se ha realizado ningun entrenamiento adicional: los pesos son los del modelo base, almacenados en fp16 o int8.

La unica transformacion documentada es la conversion para inferencia on-device mediante LiteRT y sherpa-onnx, con compilacion especifica para la NPU Qualcomm (QNN) del Snapdragon 8 Gen 3. El paquete se distribuye dividido en ocho partes (`split8`), con verificacion de integridad mediante sha256 (`0400cb028c11151e4953f623b0454a34b12ac47ab4a23f6c763687f29900ccc7`). No se documentan datos de entrenamiento, composicion del dataset, ni tecnicas de RLHF/DPO.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en eslovaco.
- Ejecucion completamente offline en el dispositivo, sin envio de audio a servidores.
- Inferencia acelerada en NPU Qualcomm (LiteRT + QNN) en Snapdragon 8 Gen 3.
- Orientado a transcripcion de llamadas y reuniones dentro de la app "What was that?".
- La salida puede aparecer en minusculas y sin puntuacion, segun el texto normalizado con el que se entreno el modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripcion offline de llamadas en Android: la app captura el audio de la llamada y lo transcribe localmente en la NPU, de modo que el contenido sensible no abandona el telefono; el modelo cubre eslovaco y el hardware objetivo es Snapdragon 8 Gen 3.
- Actas de reuniones sin conexion: grabacion de una reunion y generacion de transcripcion en el dispositivo, util en entornos con conectividad limitada o requisitos de privacidad.
- Accesibilidad para personas con discapacidad auditiva: subtitulado en tiempo real de conversaciones presenciales en eslovaco, siempre que la latencia medida en dispositivo resulte aceptable (aun no verificada).
- Notas de voz a texto en apps de productividad: dictado de notas que se procesan localmente antes de guardarse, reduciendo la exposicion de datos en la nube.
- Evaluacion de despliegue en NPU Qualcomm: sirve como referencia tecnica para equipos que quieran empaquetar modelos ASR con LiteRT/QNN y sherpa-onnx en Android.
- Pruebas de calidad de transcripcion para el equipo de testers de BrnCorp: validacion de precision, memoria y velocidad en dispositivos reales antes de publicar una version estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el texto de un clip de prueba en el simulador QNN es identico al del modelo original, y que la velocidad, el uso de memoria y la precision en un telefono real aun no se han medido.

## Requisitos de hardware

- VRAM/RAM: 8 GB de RAM o mas en el dispositivo (requisito explicito de la model card).
- Acelerador: NPU Qualcomm, precompilado exclusivamente para Snapdragon 8 Gen 3 (SM8650) mediante LiteRT + QNN.
- No cabe en GPU consumer de escritorio en este formato: el paquete es un artefacto precompilado para NPU movil, no un conjunto de pesos generico para CUDA.
- Opciones de despliegue: integracion dentro de la app Android "What was that?" mediante LiteRT/sherpa-onnx; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR empaquetado para NPU).
- Latencia y throughput: no medidos en dispositivo; pendientes de evaluacion por el equipo de testers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwt-tester-transcript-parakeet-sk-sm8650` | 0,6B (base) | No disponible | Eslovaco | CC-BY-4.0 | Paquete LiteRT/QNN para SM8650 |
| `kinit/parakeet-tdt-0.6b-v3-sk` (modelo base) | 0,6B | No disponible | Eslovaco | CC-BY-4.0 | Pesos del modelo original |
| Otros modelos ASR eslovacos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, del que este paquete es una conversion sin cambios de pesos. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Version de pruebas para testers: puede fallar o ser sustituida en cualquier momento; no es apta para produccion.
- Rendimiento no medido en telefono real: velocidad, memoria y precision estan pendientes de validacion.
- Compatibilidad de hardware restringida: solo Snapdragon 8 Gen 3 (SM8650); no funciona en otros SoC ni en GPU de escritorio con este paquete.
- Un solo idioma (eslovaco); no se documenta soporte multilingue.
- Salida potencialmente en minusculas y sin puntuacion, por el texto normalizado de entrenamiento del modelo base.
- Riesgo de errores de transcripcion propio de un modelo ASR de 0,6B; no se han publicado tasas de error (WER) para este paquete.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a los autores del modelo base (`kinit/parakeet-tdt-0.6b-v3-sk`) y a BrnCorp.ie por la conversion.
- El paquete se distribuye como ZIP de 1,33 GB dividido en ocho partes; la app debe verificar el sha256 antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-sk-sm8650
- Modelo base: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
