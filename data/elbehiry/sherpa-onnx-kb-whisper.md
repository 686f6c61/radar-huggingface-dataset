# elbehiry/sherpa-onnx-kb-whisper

## Resumen

Este repositorio contiene exportaciones en formato ONNX con cuantización int8 de los modelos KB-Whisper de KBLab (Biblioteca Nacional de Suecia) en sus variantes tiny, base y small. KB-Whisper es un ajuste fino de Whisper sobre habla en sueco, orientado a transcripción literal (verbatim), y estas exportaciones están preparadas específicamente para su uso con el runtime sherpa-onnx, lo que permite desplegar reconocimiento automático de voz en sueco en entornos con recursos limitados, sin dependencia de PyTorch.

La particularidad técnica de estas conversiones es que se han generado con el script `export-onnx-with-attention.py` de sherpa-onnx, de modo que el decodificador emite también los pesos de atención cruzada. Esto habilita la funcionalidad `enable_token_timestamps` de sherpa-onnx, que proporciona marcas temporales a nivel de token. La cuantización aplicada es dinámica int8 sobre las operaciones MatMul.

El modelo resuelve el problema de transcribir audio en sueco con un despliegue ligero y portable (ONNX Runtime), lo que resulta relevante para aplicaciones de subtitulado, transcripción de archivos y asistentes de voz en ese idioma. El repositorio ocupa aproximadamente 0,6 GB y no registra descargas ni valoraciones en el momento de la consulta, lo que sugiere que es una conversión reciente y poco difundida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX con atención cruzada |
| Parámetros totales | no disponible (tres variantes: tiny, base y small de Whisper) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la información) |
| Tipos de cuantización | int8 dinámica sobre operaciones MatMul |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder y decoder separados, `.int8.onnx`), más `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder con atención, ajustado por KBLab sobre audio en sueco. En este repositorio no se entrena ningún modelo nuevo: se parte de las revisiones `strict` de KB-Whisper (transcripción literal) en tamaños tiny, base y small, y se convierten a ONNX mediante el script de exportación de sherpa-onnx que incluye atención cruzada en el decodificador.

La cuantización es dinámica int8 aplicada a las operaciones MatMul, lo que reduce el tamaño y acelera la inferencia en CPU. Las cabezas de alineamiento utilizadas son las de los modelos originales de OpenAI Whisper del mismo tamaño. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el ajuste original de KBLab.

## Capacidades

- Reconocimiento automático de voz (ASR) en sueco, con transcripción literal (verbatim) según la revisión `strict` de KB-Whisper.
- Generación de marcas temporales a nivel de token mediante `enable_token_timestamps` de sherpa-onnx, gracias a la atención cruzada exportada.
- Tres tamaños disponibles (tiny, base, small) para ajustar el equilibrio entre precisión y recursos.
- Tokenizador multilingüe de Whisper incluido (`tokens.txt`).
- Ejecución mediante ONNX Runtime, sin necesidad de PyTorch.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.
- No se documenta un modo de razonamiento ni capacidades multilingües efectivas: el modelo está orientado al sueco.

## Casos de uso

- Subtitulado automático de vídeo en sueco: el modelo genera transcripciones con marcas temporales por token, lo que permite alinear el texto con el audio para generar subtítulos sincronizados.
- Transcripción de reuniones y entrevistas: al ejecutarse en ONNX Runtime, puede desplegarse en servidores sin GPU y procesar grabaciones en lote.
- Indexación y búsqueda de archivos de audio: la transcripción literal facilita la búsqueda por texto en archivos sonoros de la Biblioteca Nacional u otras instituciones.
- Asistentes de voz en sueco: la variante tiny permite inferencia de baja latencia en dispositivos con recursos limitados.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva en contextos de habla sueca.
- Procesamiento en el borde (edge): el formato ONNX int8 y el reducido tamaño de las variantes tiny y base permiten ejecución en dispositivos sin acelerador dedicado.
- Archivística y documentación: transcripción de fondos audiovisuales en sueco con fines de preservación y consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser ONNX int8 y ejecutarse habitualmente en CPU, el consumo de memoria es reducido, especialmente en las variantes tiny y base.
- GPU recomendadas: no se especifican; el despliegue típico de sherpa-onnx es en CPU. Cualquier GPU compatible con ONNX Runtime podría utilizarse, pero no se documenta.
- Cabe en GPU de consumo: previsiblemente sí para las variantes tiny y base dado el tamaño del repositorio (0,6 GB en total para las tres variantes), aunque no se confirma en la información.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-kb-whisper (este) | tiny/base/small | Sueco | ONNX int8 | Apache 2.0 | Hugging Face |
| KBLab/kb-whisper (original) | tiny/base/small | Sueco | PyTorch/safetensors | Apache 2.0 | Hugging Face |
| OpenAI Whisper | tiny/base/small | Multilingüe | PyTorch, ONNX | MIT | Hugging Face, OpenAI |

La diferencia principal frente al KB-Whisper original es el formato ONNX int8 con atención cruzada para marcas temporales y su integración con sherpa-onnx. Frente a Whisper de OpenAI, este modelo está especializado en sueco y no debe usarse para identificación de idioma hablado, según advierte el autor.

## Limitaciones y advertencias

- El modelo etiqueta la mayoría del habla como sueco, por lo que no es adecuado para identificación de idioma; se recomienda usar un Whisper de OpenAI para esa tarea.
- Específico para sueco: no se documenta calidad en otros idiomas.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido o silencios largos.
- La cuantización int8 puede introducir una ligera pérdida de precisión frente a los pesos originales en punto flotante.
- No se documentan sesgos específicos; al derivar de Whisper y de datos de KBLab, hereda los sesgos de ambos.
- Licencia Apache 2.0, que permite uso comercial, pero el crédito de los modelos corresponde a KBLab.
- No hay métricas de rendimiento publicadas en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elbehiry/sherpa-onnx-kb-whisper
- Modelos base de KBLab: https://huggingface.co/KBLab
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Script de exportación con atención: `scripts/whisper/export-onnx-with-attention.py` en el repositorio de sherpa-onnx
