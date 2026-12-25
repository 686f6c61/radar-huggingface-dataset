# gam30/nepali-automatic-speech-recognition

## Resumen

`gam30/nepali-automatic-speech-recognition` es un modelo de reconocimiento automático del habla (ASR) para nepalí, publicado por el usuario gam30 en Hugging Face. Se trata de una conversión a ONNX del modelo base `ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large`, del que se conserva únicamente la cabeza CTC para decodificación voraz (greedy), descartando la rama RNNT. El resultado es un modelo ligero de unos 129 millones de parámetros, distribuido en dos variantes: una en precisión completa (FP, 470,22 MB) y otra cuantizada a INT8 (133,94 MB).

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue en CPU mediante ONNX Runtime para un idioma con recursos limitados como el nepalí, sin necesidad de GPU ni de dependencias de entrenamiento. El modelo está ajustado para condiciones ruidosas y se acompaña de un cuaderno de inferencia local y de la configuración NeMo necesaria para el preprocesado de audio (mel-espectrograma) y el vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido (base indicconformer), convertido a ONNX con cabeza CTC |
| Parametros totales | ~129M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana dependiente del audio de entrada) |
| Tipos de cuantizacion | FP (modelo completo) e INT8 (cuantizado) |
| Idiomas soportados | nepalí (ne) |
| Licencia | other |
| Formato de pesos | ONNX (`model_ctc.onnx`, `model_ctc_quantized.onnx`) + `model_config.yaml` |

## Arquitectura y entrenamiento

El modelo deriva de `ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large`, una arquitectura Conformer híbrida con cabezas CTC y RNNT. En esta conversión se ha exportado a ONNX únicamente la rama CTC, de modo que la inferencia se realiza con decodificación voraz sobre los logits CTC y colapso de tokens repetidos y del token blank. El preprocesado de audio (extracción de características mel) se define en `model_config.yaml` y se ejecuta con `AudioToMelSpectrogramPreprocessor` de NeMo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. La model card indica que el modelo está "tuned for noisy conditions", pero no detalla el procedimiento ni los datos empleados para ese ajuste. La innovación técnica principal es la propia conversión a ONNX con cuantización INT8, que reduce el tamaño de 470,22 MB a 133,94 MB y permite ejecución en CPU con `onnxruntime`.

## Capacidades

- Reconocimiento automático del habla en nepalí a partir de audio mono (se recomienda 16 kHz).
- Decodificación CTC voraz con colapso de tokens y manejo del token blank.
- Inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`).
- Dos variantes de precisión: FP para mayor exactitud y INT8 para menor tamaño y mayor velocidad.
- Ajuste declarado para condiciones ruidosas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al nepalí (`ne`).

## Casos de uso

- Transcripción de audio en aplicaciones de accesibilidad para hablantes de nepalí: el modelo convierte grabaciones de voz en texto ejecutándose en CPU, lo que permite integrarlo en dispositivos sin GPU.
- Subtitulado y generación de actas de reuniones en nepalí: con audio limpio a 16 kHz mono, el modelo produce transcripciones que pueden postprocesarse para segmentar por hablante o por tema.
- Procesamiento por lotes de archivos de audio en servidores sin acelerador: la variante INT8 de 133,94 MB reduce el consumo de memoria y el tiempo de carga, adecuada para pipelines de transcripción masiva.
- Sistemas de atención al cliente con entrada de voz en nepalí: el modelo sirve como primer eslabón (voz a texto) antes de un sistema de comprensión o de respuesta.
- Investigación lingüística y creación de corpus en nepalí: permite transcribir grabaciones de campo y generar datos textuales para estudios o para entrenar otros modelos.
- Integración en aplicaciones móviles o de escritorio mediante ONNX Runtime: el tamaño reducido de la variante cuantizada facilita el despliegue en entornos con recursos limitados.
- Evaluación de calidad en condiciones ruidosas: el ajuste declarado para ruido permite probar el modelo en escenarios de campo (grabaciones ambientales) frente a la variante FP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; en GPU, la variante FP (470,22 MB) y la INT8 (133,94 MB) caben holgadamente en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU con `onnxruntime`. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente si se configura un proveedor de ejecución GPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), con descarga desde Hugging Face Hub mediante `hf_hub_download`; el cuaderno `local_onnx_asr_inference.ipynb` sirve como flujo de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gam30/nepali-automatic-speech-recognition | ~129M | no disponible | no disponible | other | Hugging Face (ONNX) |
| ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos ASR en nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable claro es el modelo base de ai4bharat, del que este deriva. La diferencia principal es el formato: el base se distribuye como modelo NeMo completo con cabezas CTC y RNNT, mientras que esta versión ofrece solo la rama CTC en ONNX con cuantización INT8. No se dispone de datos de rendimiento para comparar ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado para un idioma con recursos limitados, puede presentar peor rendimiento en variantes dialectales o acentos no representados.
- Riesgo de alucinación: en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con habla solapada; el ajuste declarado para ruido no elimina este riesgo.
- Limitaciones de contexto o idioma: solo nepalí (`ne`); no se documenta soporte de otros idiomas. La calidad depende de audio limpio a 16 kHz mono.
- Restricciones de licencia: la licencia es "other"; no se detallan los términos, por lo que es necesario revisar el archivo de licencia del repositorio antes de un uso comercial.
- Caveats para producción: la decodificación es CTC voraz, sin modelo de lenguaje externo, lo que puede reducir la precisión frente a sistemas con rescoring; la variante INT8 es más rápida y pequeña pero con una ligera pérdida de exactitud según la model card; no se han publicado benchmarks que permitan validar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gam30/nepali-automatic-speech-recognition
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large
- Cuaderno de inferencia local: `local_onnx_asr_inference.ipynb` (incluido en el repositorio)
