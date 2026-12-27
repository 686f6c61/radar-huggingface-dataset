# Johnyquest7/medasr-meddictate

## Resumen

`Johnyquest7/medasr-meddictate` es un paquete de distribución de activos para [MedDictate](https://github.com/johnyquest7/medDictate), un proyecto personal independiente que empaqueta el modelo de reconocimiento automático del habla médico **Google MedASR** (`google/medasr`) en formatos listos para inferencia local. No es un modelo entrenado desde cero: es una conversión y empaquetado del modelo base de Google, con exportación ONNX en FP32 y pesos originales en `safetensors`.

El paquete incluye un ONNX con 17 capas `BatchNorm1d` plegadas en `Conv1d` depthwise (con verificación de coincidencia del 100 % de tokens frente a PyTorch FP32), un modelo de lenguaje KenLM médico de 6-gramas comprimido (`lm_6.kenlm.gz`), tokenizador, extractor de características y manifiesto de verificaciones SHA-256. El repositorio ocupa 1,3 GB y declara 105.282.816 parámetros en los metadatos del Hub.

Su relevancia es acotada pero concreta: facilita el despliegue de dictado clínico en CPU sin dependencias de GPU, algo útil para prototipos y entornos con hardware limitado. El proyecto no cuenta con descargas ni likes en el momento de la consulta y el autor declara explícitamente que no es un producto oficial de Google ni está certificado para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/medasr`, tarea automatic-speech-recognition) |
| Parámetros totales | 105.282.816 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 (ONNX sin pérdida); pesos `safetensors` en precisión original; no se declaran variantes INT8/INT4 |
| Idiomas soportados | No disponible (el modelo base es de reconocimiento de habla médica; el repo no lista idiomas) |
| Licencia | `health-ai-developer-foundations` (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | `safetensors`, ONNX (`medasr_fp32.onnx`), KenLM comprimido (`.kenlm.gz`), ZIP de activos comunes |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `google/medasr`: no se especifica si es un transformer encoder, conformer, CTC o híbrido, ni el número de capas, dimensión de atención o mecanismo de decodificación. Lo único documentado es que el paquete aplica una optimización de inferencia: el plegado de 17 capas `BatchNorm1d` en convoluciones `Conv1d` depthwise, una transformación matemáticamente equivalente que reduce el coste de inferencia en CPU, con verificación de coincidencia del 100 % de tokens respecto a la referencia en PyTorch FP32.

Tampoco se detallan los datos de entrenamiento del modelo base ni si hubo ajuste fino, RLHF o DPO. El repo aporta un componente de decodificación adicional: un modelo de lenguaje médico KenLM de 6-gramas comprimido (`lm_6.kenlm.gz`), que presumiblemente se emplea para rescoring de hipótesis en el pipeline de MedDictate, aunque el README no explicita el método de integración.

## Capacidades

- Reconocimiento automático del habla (ASR) orientado a terminología médica, heredado de `google/medasr`.
- Inferencia en CPU mediante el ONNX con BatchNorm plegada, sin necesidad de GPU.
- Inferencia GPU/NVIDIA CUDA y Apple Silicon (MLX/MPS) usando `model.safetensors`.
- Decodificación asistida por modelo de lenguaje médico de 6-gramas (KenLM).
- Distribución reproducible: verificación de integridad mediante `SHA256SUMS.json`.
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no aplica ni está documentado.
- Modo visión, audio generativo u otras modalidades: no aplica; el modelo es ASR de audio a texto.

## Casos de uso

- Dictado clínico en prototipos de investigación: el ONNX en FP32 permite transcribir audio médico en máquinas sin GPU, facilitando experimentos reproducibles y comparaciones frente a PyTorch.
- Transcripción de notas clínicas en entornos con hardware convencional: con 105 millones de parámetros y un ONNX optimizado en CPU, se puede ejecutar en portátiles para pruebas no regulatorias.
- Evaluación de pipelines con rescoring KenLM: el `lm_6.kenlm.gz` de 6-gramas permite incorporar corrección de terminología médica en la fase de decodificación.
- Integración en Apple Silicon: mediante `safetensors` y MPS/MLX se puede desplegar en Mac para desarrollo local y validación rápida.
- Benchmarking de optimizaciones de inferencia: al ofrecerse una conversión verificada con 100 % de coincidencia de tokens, sirve como baseline para medir latencia y throughput entre PyTorch y ONNX en CPU.
- Distribución offline y auditoría: el paquete incluye tokenizer, extractor de características, clip de muestra y manifiesto SHA-256, útil para entornos aislados con requisitos de trazabilidad.
- No es adecuado, según el propio autor, para uso clínico, diagnóstico ni entornos regulados; cualquier caso de uso real en producción sanitaria queda fuera del alcance declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README solo reporta una prueba de equivalencia: el ONNX en FP32 produce el 100 % de coincidencia de tokens frente a la referencia en PyTorch FP32 tras plegar las 17 capas `BatchNorm1d` en `Conv1d` depthwise. No se proporcionan WER, CER ni comparativas frente a otros modelos ASR.

## Requisitos de hardware

- VRAM estimada: el modelo declara 105.282.816 parámetros, lo que equivale a aproximadamente 421 MB en FP32 (4 bytes por parámetro). Con el ZIP de activos y el KenLM, el repositorio completo ocupa 1,3 GB.
- GPU recomendadas: no hay recomendaciones explícitas; el README menciona NVIDIA CUDA y Apple Silicon (MLX/MPS) como caminos de inferencia con los pesos en `safetensors`.
- ¿Cabe en GPU de consumo? Con ~421 MB en FP32, cabría en cualquier GPU consumer actual, aunque no se han publicado requisitos ni consumo reales.
- Opciones de despliegue: ONNX Runtime (vía `medasr_fp32.onnx`) y PyTorch con `model.safetensors`; el proyecto MedDictate se distribuye en GitHub. No se menciona compatibilidad con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; solo se indica que el plegado de BatchNorm está orientado a "inferencia rápida en CPU" sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye alternativas comparables de ASR médico, ni datos de rendimiento (WER/CER, latencia) que permitan una tabla comparativa honesta. Se puede señalar únicamente que el modelo base es `google/medasr`, del que este paquete es una derivación; cualquier comparación con otros modelos ASR médicos requeriría datos externos no presentes en la ficha.

## Limitaciones y advertencias

- Proyecto personal no oficial: el autor declara explícitamente que no es un producto de Google ni está respaldado por Google.
- No certificado: no se reclama cumplimiento de HIPAA, aprobación FDA ni idoneidad para uso clínico, médico o regulado. Se entrega "AS IS" sin garantías.
- Licencia restrictiva: HAI-DEF impone las Health AI Developer Foundations Terms of Use, incluidas las Use Restrictions de la sección 3.2 y la Prohibited Use Policy; hay que revisarlas antes de cualquier uso comercial o clínico.
- Idiomas no declarados: el repositorio no lista idiomas soportados; el autor no aclara si el modelo está especializado solo en inglés.
- Sin benchmarks publicados: no hay mención a WER ni a evaluaciones controladas, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación y errores de transcripción: al ser un sistema basado en ASR con rescoring por KenLM, pueden aparecer sustituciones de términos médicos plausibles pero incorrectas, con impacto potencial si se usara en contextos asistenciales.
- Sin cuantizaciones alternativas: solo se ofrece FP32; no hay versiones INT8/INT4 documentadas para reducir memoria o latencia.
- Adopción nula verificable: 0 descargas y 0 likes en el momento del registro, sin evidencia externa de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Johnyquest7/medasr-meddictate
- Repositorio MedDictate: https://github.com/johnyquest7/medDictate
- Modelo base: https://huggingface.co/google/medasr (referenciado en la model card)
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Prohibited Use Policy: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
