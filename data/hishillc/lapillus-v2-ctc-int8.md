# hishillc/lapillus-v2-ctc-int8

## Resumen

Lapillus-v2 CTC INT8 es una versión optimizada para inferencia en CPU de Lapillus-v2, un modelo de reconocimiento automático del habla (ASR) para armenio desarrollado originalmente por Davit Ghazaryan y empaquetado por HISHI LLC. La adaptación exporta la cabeza CTC a formato ONNX y aplica cuantización dinámica INT8, con el objetivo de ejecutar reconocimiento de voz offline en dispositivos Android sin acceso a red ni aceleradores dedicados.

El modelo deriva de Lapillus-v1 y, en última instancia, de la arquitectura FastConformer híbrida de NVIDIA (`stt_hy_fastconformer_hybrid_large_pc`), aunque esta variante solo conserva la cabeza CTC y el decodificador greedy, descartando el decodificador RNNT beam y el modelo de lenguaje externo. El paquete resultante ocupa aproximadamente 0,2 GB e incluye `model.int8.onnx`, `tokens.txt`, `SHA256SUMS` y `ATTRIBUTION.txt`.

Su relevancia radica en que cubre un nicho poco atendido: ASR offline para armenio en dispositivos de gama baja o media con CPU, donde modelos de mayor tamaño no son viables. La licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (base NVIDIA stt_hy_fastconformer_hybrid_large_pc), exportado solo con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada) |
| Tipos de cuantizacion | INT8 dinámica (ONNX) |
| Idiomas soportados | Armenio (hy) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (INT8), con fichero `tokens.txt` para vocabulario |

## Arquitectura y entrenamiento

El modelo base Lapillus-v2 emplea una arquitectura FastConformer híbrida, un transformer convolucional diseñado por NVIDIA para ASR que combina bloques de convolución depthwise con atención multi-cabeza y admite cabezas CTC y RNNT. Esta variante conserva únicamente la cabeza CTC, exportada a ONNX y cuantizada dinámicamente a INT8, lo que reduce el tamaño y permite ejecución en CPU sin GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. La model card indica que el modelo deriva de Lapillus-v1 y de `stt_hy_fastconformer_hybrid_large_pc`, y que la precisión puede diferir respecto al modelo original tras la cuantización. El decodificador RNNT beam y el modelo de lenguaje externo no están incluidos, por lo que la decodificación es greedy CTC.

## Capacidades

- Reconocimiento automático del habla en armenio (transcripción de audio a texto).
- Decodificación greedy CTC offline, sin dependencia de red.
- Inferencia en CPU mediante ONNX Runtime, orientada a dispositivos Android.
- Ejecución con modelo cuantizado INT8 para reducir huella de memoria y cómputo.
- No incluye decodificador RNNT beam ni modelo de lenguaje externo, lo que limita el rescoring.
- No soporta tool calling, agentes, visión, audio generativo ni modos de razonamiento.
- Capacidad multilingüe limitada al armenio.

## Casos de uso

- Transcripción offline en aplicaciones Android: integración del `model.int8.onnx` con ONNX Runtime en una app móvil para dictado de voz o notas de voz sin conexión, aprovechando el tamaño reducido (0,2 GB) y la ejecución en CPU.
- Subtitulado local de grabaciones en armenio: procesado por lotes de ficheros de audio en un servidor sin GPU, usando el decodificador greedy CTC para generar transcripciones.
- Asistentes de voz para personas con discapacidad en entornos sin conectividad: el modelo permite dictado continuo en dispositivos de gama baja donde no es viable desplegar modelos ASR más grandes.
- Indexación y búsqueda de archivos de audio en armenio: transcripción previa de grabaciones para habilitar búsqueda por texto en archivos históricos o periodísticos.
- Atención al cliente en kioscos o terminales sin red: captura de comandos de voz en armenio en puntos de atención con hardware limitado.
- Investigación lingüística y corpus orales: transcripción automática de grabaciones de campo en armenio para análisis posteriores, con la ventaja de no requerir infraestructura cloud.
- Accesibilidad en interfaces de terceros: integración como módulo ASR embebido en aplicaciones de terceros que necesiten entrada por voz en armenio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que la precisión puede diferir del modelo original tras la cuantización INT8 y la eliminación del decodificador RNNT beam y del modelo de lenguaje externo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el paquete ONNX INT8 ocupa aproximadamente 0,2 GB en disco y una huella de memoria similar en ejecución.
- GPU recomendadas: no disponibles; el modelo está diseñado para inferencia en CPU.
- Cabe en GPU consumer: sí, aunque no es el objetivo de diseño; cualquier GPU con soporte ONNX Runtime podría ejecutarlo.
- Opciones de despliegue: ONNX Runtime (CPU, Android), integración en aplicaciones móviles; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lapillus-v2-ctc-int8 (este) | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face (ONNX INT8) |
| davitlive5/Lapillus-v2 (modelo base) | no disponible | no disponible | no disponible | CC BY 4.0 (según atribución) | Hugging Face |
| NVIDIA stt_hy_fastconformer_hybrid_large_pc | no disponible | no disponible | no disponible | no disponible en la información | NVIDIA NeMo |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa fiable. La diferencia principal frente al modelo base es la cuantización INT8, la exportación a ONNX y la eliminación del decodificador RNNT beam y del modelo de lenguaje externo.

## Limitaciones y advertencias

- La cuantización INT8 y la eliminación del decodificador RNNT beam y del modelo de lenguaje externo pueden degradar la precisión respecto al modelo original; la model card lo advierte expresamente.
- Solo soporta armenio; no es multilingüe.
- La decodificación es greedy CTC, sin rescoring por modelo de lenguaje, lo que puede aumentar errores en palabras poco frecuentes o nombres propios.
- No se han publicado benchmarks ni métricas de error (WER/CER) en la información disponible.
- La licencia CC BY 4.0 exige atribución a los autores originales y a HISHI LLC; es compatible con uso comercial siempre que se cumpla la atribución.
- El modelo está orientado a inferencia en CPU y Android; no se documentan requisitos de latencia ni throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se incluye información sobre sesgos del modelo ni sobre el dominio de audio con el que fue entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/hishillc/lapillus-v2-ctc-int8
- Modelo base: https://huggingface.co/davitlive5/Lapillus-v2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- HISHI LLC: https://hishi.app
