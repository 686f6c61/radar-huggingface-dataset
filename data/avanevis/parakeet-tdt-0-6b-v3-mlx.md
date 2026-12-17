# avanevis/parakeet-tdt-0.6b-v3-mlx

## Resumen

Parakeet TDT 0.6B v3 MLX es una réplica sin modificaciones del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, convertido al formato MLX para su ejecución en Macs con Apple Silicon. El repositorio lo mantiene el usuario avanevis para garantizar que el proceso de configuración inicial de su aplicación AvaNevis siga funcionando aunque los ficheros originales se muevan. No introduce cambios propios: todos los ficheros son idénticos byte a byte a los de `mlx-community/parakeet-tdt-0.6b-v3` en el commit `ed2b7e8c15f9aaa0b5772e2efb986255eaef7e15`.

El modelo subyacente es un sistema ASR con arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, con 627.052.166 parámetros (aproximadamente 0,6 mil millones), 25 idiomas europeos soportados y licencia CC BY 4.0. Su relevancia radica en que permite transcripción de voz multilingüe de alta calidad en hardware Apple Silicon mediante el framework MLX, sin necesidad de GPU NVIDIA ni de servicios en la nube.

Al tratarse de una copia de espejo, este repositorio no aporta mejoras técnicas sobre el original; su valor es exclusivamente de disponibilidad y verificación de integridad mediante hashes SHA-256 publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), ASR secuencial |
| Parámetros totales | 627.052.166 (≈0,6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantizar; 2,5 GB de repo) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (formato MLX) |
| Librería | mlx |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Tamaño del repositorio | 2,5 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

Parakeet TDT es un modelo de reconocimiento automático del habla basado en transductores (Transducer), una variante de la familia RNN-T en la que el módulo de predicción conjunta emite simultáneamente el token y su duración (Token-and-Duration Transducer). Esta formulación permite al decodificador avanzar varios fotogramas de audio por paso, lo que reduce el número de pasos de decodificación frente a un transductor clásico y mejora la latencia en transcripción de audio continuo.

Esta versión concreta es una conversión a MLX del modelo original de NVIDIA, realizada por mlx-community, que permite ejecutar la inferencia en Apple Silicon de forma nativa. El repositorio de avanevis no modifica los pesos ni el entrenamiento: es una copia literal. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens de audio, la composición del dataset ni si se aplicó algún tipo de ajuste por refuerzo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 idiomas europeos.
- Detección de marcas de tiempo mediante el mecanismo de duración del transductor TDT.
- Transcripción multilingüe sin necesidad de cambiar de modelo entre los idiomas soportados.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- No se ha documentado soporte de traducción de voz, diarización de hablantes, identificación de idioma explícita, tool calling ni capacidades multimodales en la información disponible.

## Casos de uso

- Transcripción de reuniones en Mac: el modelo puede procesar audio de reuniones en cualquiera de los 25 idiomas soportados de forma local, sin enviar datos a la nube, aprovechando la aceleración MLX en Apple Silicon.
- Subtitulado automático de vídeo: la salida con marcas de tiempo derivada del mecanismo TDT permite generar subtítulos sincronizados para contenido en múltiples idiomas europeos.
- Dictado por voz en aplicaciones de escritorio macOS: integración como motor ASR local en herramientas de productividad, con latencia baja al no requerir red.
- Procesamiento de llamadas de atención al cliente: transcripción offline de grabaciones en varios idiomas para análisis posterior de calidad o extracción de información.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos macOS, sin coste por minuto de API.
- Archivado y búsqueda de audio: transcripción masiva de archivos de audio históricos para indexación y búsqueda por texto en bibliotecas personales o corporativas.
- Cumplimiento normativo y privacidad: escenarios en los que el audio no puede salir del dispositivo, como grabaciones médicas o legales, donde la inferencia local en Mac es una ventaja determinante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan aproximadamente 2,5 GB en safetensors; se recomienda un mínimo de 4 GB de memoria unificada para inferencia con margen.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y superiores), con especial ventaja en chips con más memoria unificada (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max).
- No es ejecutable en GPU NVIDIA mediante MLX; para CUDA debe usarse el modelo original `nvidia/parakeet-tdt-0.6b-v3` o la versión correspondiente de NeMo.
- Opciones de despliegue: MLX (librería `mlx` de Apple), ecosistema `mlx-community`; no aplica vLLM, llama.cpp ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 MLX (este repo) | 627M | 25 | no disponible | CC BY 4.0 | MLX / Apple Silicon |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 627M | 25 | no disponible | CC BY 4.0 | NeMo / CUDA |
| mlx-community/parakeet-tdt-0.6b-v3 | 627M | 25 | no disponible | CC BY 4.0 | MLX / Apple Silicon |

Las tres entradas son el mismo modelo en distintos empaquetados; no se dispone de información sobre alternativas de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- Es una copia de espejo: no recibe mantenimiento técnico propio ni mejoras; para nuevas versiones debe consultarse el repositorio original de NVIDIA o mlx-community.
- Solo ejecutable en Apple Silicon mediante MLX; no sirve para despliegues en GPU NVIDIA o entornos Linux con CUDA.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a NVIDIA y a mlx-community, y no permite aplicar restricciones adicionales.
- Riesgo de errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o solapamiento de voces; no se documentan métricas WER en la información disponible.
- No se documenta soporte de diarización ni de identificación de hablante, por lo que no es adecuado para escenarios que requieran separar interlocutores.
- La cobertura lingüística se limita a los 25 idiomas listados; no hay soporte documentado para otros idiomas.
- El repositorio no incluye información sobre cuantizaciones disponibles, por lo que el uso en dispositivos con poca memoria unificada puede requerir conversión manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/parakeet-tdt-0.6b-v3-mlx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión MLX de referencia: https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v3
- Commit de origen: https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v3/tree/ed2b7e8c15f9aaa0b5772e2efb986255eaef7e15
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio del mantenedor: https://avanevis.com
