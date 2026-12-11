# flowmind-app/ai4bharat-indicconformer-pa-onnx

## Resumen

El modelo `ai4bharat-indicconformer-pa-onnx` es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) `ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large`, desarrollado originalmente por AI4Bharat para la transcripción de audio en punyabí. La conversión a formato ONNX la realizó el proyecto OpenVoiceOS, y esta copia concreta la aloja la organización flowmind-app para que su aplicación no dependa de repositorios de terceros. Los pesos son idénticos a los del repositorio de origen.

Se trata de un modelo Conformer con cabecera híbrida CTC/RNNT, orientado a la transcripción de voz en un único idioma (punyabí, código `pa`). El paquete incluye tanto los pesos en fp32 como una versión cuantizada a int8, lo que facilita su despliegue en entornos con recursos limitados y en aplicaciones de voz en tiempo real.

Su relevancia actual es de nicho: no es un modelo de propósito general, sino un componente de infraestructura para pipelines de voz que necesitan ASR en punyabí dentro del ecosistema OpenVoiceOS o de la librería `onnx-asr`. El repositorio ocupa 0,6 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera hibrida CTC/RNNT (NeMo Conformer CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, opera sobre segmentos de audio) |
| Tipos de cuantizacion | fp32 e int8 (ambos incluidos en el repositorio) |
| Idiomas soportados | punyabi (pa) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es un Conformer, es decir, un transformer que combina bloques de autoatención con convoluciones, diseñado específicamente para secuencias de audio. La cabecera es híbrida CTC/RNNT, un esquema habitual en NeMo que permite entrenar y decodificar con dos funciones de pérdida complementarias: CTC, más rápida y sencilla de decodificar, y RNNT, que modela mejor las dependencias temporales. El modelo se exportó a ONNX para su uso con la librería `onnx-asr` y con el plugin `ovos-stt-plugin-onnx-asr` de OpenVoiceOS.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. El modelo original de AI4Bharat está entrenado para punyabí dentro de la familia IndicConformer, orientada a lenguas de la India; el repositorio aquí descrito es únicamente una conversión de formato, por lo que sus características de entrenamiento son las del modelo fuente.

## Capacidades

- Reconocimiento automático del habla (ASR) en punyabí: transcripción de audio a texto.
- Decodificación con cabecera híbrida CTC/RNNT, lo que permite elegir entre modos de decodificación según el equilibrio entre velocidad y precisión.
- Inferencia en formato ONNX, ejecutable con `onnx-asr` y con el plugin de OpenVoiceOS.
- Versión cuantizada a int8 disponible para despliegues con menos memoria y mayor velocidad.
- Integración en asistentes de voz de OpenVoiceOS como motor STT.
- No se documentan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de audio en punyabí en asistentes de voz: el modelo se carga con `onnx_asr.load_model` y devuelve la transcripción de un archivo WAV, lo que lo hace adecuado como motor STT dentro de un asistente doméstico basado en OpenVoiceOS.
- Subtitulado automático de contenido en punyabí: al ser un modelo ASR ligero en ONNX, puede procesar lotes de audio para generar subtítulos sin depender de servicios en la nube.
- Pipelines de voz en tiempo real en dispositivos con recursos limitados: la variante int8 reduce el coste computacional y permite ejecución en CPU o en GPUs de gama baja.
- Indexación y búsqueda de archivos de audio: transcribir grabaciones en punyabí para permitir búsqueda por texto sobre el contenido hablado.
- Aplicaciones de accesibilidad: conversión de voz a texto para personas con dificultades auditivas en contextos de habla punyabí.
- Integración en plugins de OpenVoiceOS: el modelo está empaquetado específicamente para `ovos-stt-plugin-onnx-asr`, por lo que se puede desplegar como componente STT de un ecosistema de asistente ya existente sin escribir código de adaptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,6 GB e incluye pesos fp32 e int8, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria en la variante int8.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de tamaño moderado, puede ejecutarse en CPU y en GPUs de consumo como la RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de memoria libre, y también en CPU.
- Opciones de despliegue: `onnx-asr` (librería de referencia), `ovos-stt-plugin-onnx-asr`, y en general cualquier runtime compatible con ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-pa-onnx (este) | punyabí | Conformer CTC/RNNT | ONNX (fp32/int8) | MIT | no aplica |
| ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large | punyabí | Conformer CTC/RNNT | pesos NeMo | no disponible en la informacion | no aplica |
| Whisper (variantes multilingues de OpenAI) | multilingue, incluye punyabí | transformer encoder-decoder | multiples | MIT | 30 s de audio por ventana |

La comparación con Whisper es orientativa: este modelo está especializado en un solo idioma y empaquetado para ONNX, mientras que Whisper es multilingüe y de propósito más general. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma: solo transcribe punyabí; no soporta otros idiomas.
- Es una copia de un repositorio de terceros: los pesos no se han modificado, pero el mantenimiento y las actualizaciones dependen del proyecto de origen (OpenVoiceOS) y de AI4Bharat.
- No se documentan en la información disponible los sesgos del dataset de entrenamiento ni el comportamiento ante acentos, ruido o audio de baja calidad.
- Riesgo de errores de transcripción inherente a todo sistema ASR; no se han publicado métricas de WER en esta ficha.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo fuente de AI4Bharat antes de un despliegue en producción.
- El modelo está pensado para integración mediante `onnx-asr`; no incluye pipeline de preprocesado de audio más allá del esperado por esa librería.
- No se dispone de información sobre límites de duración de audio por inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-pa-onnx
- Repositorio de origen: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-pa-onnx
- Modelo original de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin STT de OpenVoiceOS: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
