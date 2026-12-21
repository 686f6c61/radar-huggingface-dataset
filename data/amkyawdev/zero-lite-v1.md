# amkyawdev/zero-lite-v1

## Resumen

zero-lite-v1 es un paquete de síntesis de voz (TTS) para birmano (myanmar) publicado por el usuario amkyawdev. No es un modelo de lenguaje, sino un kit que incluye dos voces en formato ONNX: una voz MMS-TTS de Facebook exportada y cuantizada a INT8 (16 kHz, 57 MB), funcional como línea base, y un modelo Piper/VITS multi-hablante de seis voces entrenado durante 20 épocas, que sirve como validación del pipeline pero no alcanza calidad natural. El repositorio incluye además el wrapper `myanmar-tts`, el mapa de fonemas y el kit de entrenamiento.

El modelo resuelve un problema concreto: la falta de voces TTS abiertas y desplegables en runtime para birmano, un idioma con poca representación en el ecosistema de síntesis de voz. La relevancia radica en que el pipeline completo (preparación de datos, entrenamiento, exportación a ONNX, verificación) está documentado y es reproducible, con un modelo base derivado de YeeNyunn/nara-mini-v1 y un dataset propio de 2.773 clips (3,25 h) con seis hablantes.

El tamaño del repositorio es de 0,1 GB, la licencia es mixta (Apache-2.0 para el código y CC BY-NC 4.0 para los pesos MMS), y el idioma soportado es únicamente birmano (`my`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (MMS-TTS y Piper/VITS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | INT8 (voz MMS); el modelo Piper se distribuye en ONNX sin cuantizar documentada |
| Idiomas soportados | birmano (`my`) |
| Licencia | mixta: Apache-2.0 (código) y CC BY-NC 4.0 (pesos MMS); Piper es GPL-3.0 |
| Formato de pesos | ONNX (onnxruntime) |
| Frecuencia de muestreo | 16 kHz (MMS) y 22,05 kHz / 24 kHz (Piper, según configuración) |
| Modelo base | YeeNyunn/nara-mini-v1 |
| Dataset | amkyawdev/zero-vc-lite (2.773 clips, 3,25 h, 6 hablantes) |
| Librería | onnxruntime |

## Arquitectura y entrenamiento

El componente funcional principal es una voz MMS-TTS de Facebook (`facebook/mms-tts-mya`), basada en arquitectura VITS, exportada a ONNX y cuantizada a INT8. Produce audio a 16 kHz con un único hablante y pesa 57 MB. La configuración, el vocabulario de caracteres y el tokenizador se distribuyen junto al modelo.

El segundo componente es un modelo Piper/VITS de seis hablantes entrenado durante 20 épocas en una GPU Kaggle T4 sobre el dataset `amkyawdev/zero-vc-lite` (2.773 clips, 3,25 h, 3 voces masculinas y 3 femeninas, 24 kHz). El autor indica explícitamente que 20 épocas equivalen a unas 2 pasadas del vocoder, frente a las ~150 que requiere Piper para calidad natural, por lo que se trata de un preview que valida el pipeline (entrenamiento, exportación ONNX, verificación en runtime) y no de una voz utilizable en producción. El entrenamiento completo previsto es de 2.000 épocas, estimado en 10-12 h sobre una H100.

La innovación técnica destacable es el plegado de codas: el wrapper `myanmar-tts` convierte cada consonante seguida de asat (`က်`, `စ်`, `တ်`, etc.) en un único token de coda (34 codas, rango U+E000-U+E021), además de normalizar consonantes apiladas, kinzi, `ဿ` y el orden de `့်`. Esto permite que la voz exportada funcione en Piper estándar sin modificar el runtime. El mapa de fonemas de Piper contiene 126 símbolos.

## Capacidades

- Síntesis de voz (texto a audio) en birmano con la voz MMS INT8 a 16 kHz.
- Síntesis multi-hablante con seis personas (3 masculinas, 3 femeninas) en el modelo Piper preview, seleccionables mediante `speaker_id` (0-5).
- Control de parámetros de síntesis: `length_scale` (velocidad), `noise_scale` (variabilidad de voz), `noise_w` (variación de ritmo y duración de fonemas) y `volume`.
- Plegado automático de codas birmanas y normalización de texto mediante `myanmar_tts.phonemes.to_phonemes()`.
- Interfaz de línea de comandos (`myanmar-tts speak`, `myanmar-tts info`) y API Python (`MMSVoice`, `MyanmarVoice`, `SynthesisParams`).
- Kit de entrenamiento y fine-tuning: preparación de dataset, warmstart desde checkpoint Piper medium, entrenamiento, exportación ONNX y verificación.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de texto birmano en aplicaciones móviles o de escritorio: la voz MMS INT8 de 57 MB puede empaquetarse en una app offline y sintetizar frases en birmano a 16 kHz sin conexión, gracias a su tamaño reducido y a la inferencia con onnxruntime.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla para contenido en birmano, usando la voz MMS como motor de lectura de noticias, mensajes o documentos.
- Generación de audiolibros y contenido narrado: el modelo Piper multi-hablante permite alternar entre seis personas (tres masculinas y tres femeninas) para diálogos o narraciones con voces diferenciadas, una vez completado el entrenamiento de 2.000 épocas.
- Sistemas de anuncios y avisos públicos: síntesis de mensajes cortos en birmano para transporte, comercio o administración, con control de velocidad mediante `length_scale` para adaptar la locución al tiempo disponible.
- Investigación en TTS de bajos recursos: el kit de entrenamiento y el dataset de 3,25 h con seis hablantes sirven como base reproducible para experimentar con fine-tuning de VITS/Piper en birmano y comparar configuraciones.
- Integración en asistentes de voz locales: el wrapper `myanmar-tts` expone una API Python sencilla que permite conectar el motor TTS a pipelines de diálogo o a sistemas de respuesta por voz en birmano.
- Validación de pipelines de despliegue: el modelo Piper preview de 20 épocas permite probar de extremo a extremo la cadena entrenamiento → exportación ONNX → runtime antes de invertir en el entrenamiento completo en A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, WER, latencia) ni comparaciones cuantitativas con otros sistemas TTS en birmano.

## Requisitos de hardware

- VRAM para la voz MMS INT8: muy baja; el archivo pesa 57 MB y la inferencia en CPU con onnxruntime es viable. No se dispone de cifras exactas de VRAM.
- VRAM para el modelo Piper preview: no disponible; el archivo ONNX es pequeño (el repositorio completo ocupa 0,1 GB), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas para inferencia: cualquiera con soporte ONNX Runtime; no se requieren GPU de datacenter.
- GPU para entrenamiento: el autor indica que el entrenamiento completo de 2.000 épocas requiere una A100 o A10G (estimado en 10-12 h sobre H100); el preview de 20 épocas se entrenó en una Kaggle T4.
- Opciones de despliegue: onnxruntime (librería principal), Piper (GPL-3.0) para el modelo exportado, y el wrapper `myanmar-tts` con CLI y API Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Hablantes | Formato | Licencia | Estado |
|---|---|---|---|---|---|---|
| zero-lite-v1 (`onnx/mms/`) | VITS (MMS-TTS) | birmano | 1 | ONNX INT8, 16 kHz | CC BY-NC 4.0 (pesos) | Funcional |
| zero-lite-v1 (`onnx/piper-preview/`) | Piper/VITS | birmano | 6 | ONNX, 22,05 kHz | Apache-2.0 (código) + GPL-3.0 (Piper) | Preview, no natural |
| facebook/mms-tts-mya | VITS (MMS-TTS) | birmano | 1 | PyTorch/Transformers | CC BY-NC 4.0 (pesos), Apache-2.0 (código) | Base del componente MMS |
| YeeNyunn/nara-mini-v1 | no disponible | birmano | no disponible | no disponible | no disponible | Modelo base declarado |

El componente MMS de zero-lite-v1 es esencialmente una exportación ONNX cuantizada de `facebook/mms-tts-mya`; su ventaja frente al original es el despliegue ligero con onnxruntime. El modelo Piper preview no tiene comparables directos publicados en birmano dentro de la información disponible.

## Limitaciones y advertencias

- La voz Piper de seis hablantes es un preview de 20 épocas y el propio autor advierte de que no suena natural; no debe usarse en producción sin completar el entrenamiento de 2.000 épocas.
- Los pesos de `onnx/mms/` están bajo CC BY-NC 4.0: prohibido el uso comercial. Cualquier producto comercial debe sustituir esta voz o negociar licencia.
- Piper es GPL-3.0, lo que impone obligaciones de copyleft si se distribuye el runtime junto al modelo.
- El modelo solo soporta birmano; no hay capacidades multilingües.
- El dataset de entrenamiento es pequeño (3,25 h, 6 hablantes) y desbalanceado: un hablante masculino aporta 1.257 clips frente a 185 de una hablante femenina, lo que puede sesgar la calidad entre voces.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de calidad (MOS) ni de robustez ante texto fuera de dominio.
- Riesgo de errores de pronunciación en palabras poco frecuentes, nombres propios y números, dado el tamaño del vocabulario de caracteres y del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- La licencia mixta (Apache-2.0 + CC BY-NC 4.0) exige revisar el archivo LICENSE y NOTICE antes de cualquier redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkyawdev/zero-lite-v1
- Licencia de los pesos MMS: https://huggingface.co/amkyawdev/zero-lite-v1/blob/main/onnx/mms/LICENSE
- Modelo base MMS-TTS birmano: https://huggingface.co/facebook/mms-tts-mya
- Dataset: https://huggingface.co/datasets/amkyawdev/zero-vc-lite
- Modelo base declarado: https://huggingface.co/YeeNyunn/nara-mini-v1
