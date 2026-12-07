# merodoa/demucs-mlx

## Resumen

Demucs MLX es una conversión al formato MLX (Apple Silicon) de los pesos preentrenados del modelo Demucs de Meta, orientada a la separación de fuentes musicales (source separation) en audio. El repositorio `merodoa/demucs-mlx` es un duplicado byte a byte del repositorio original `ssmall256/demucs-mlx`, publicado para que la aplicación Merodoa lo descargue automáticamente. No se trata de un modelo de lenguaje, sino de un modelo de audio que toma una mezcla musical y devuelve pistas separadas (stems).

El paquete incluye dos variantes: `htdemucs`, que realiza separación en 2 o 4 stems (habitualmente voz, batería, bajo y otros), y `htdemucs_6s`, que amplía la separación a 6 stems. Los pesos originales provienen de Demucs de Meta (licencia del código MIT) y fueron convertidos por ssmall256 para ejecutarse con el framework MLX en hardware Apple. El tamaño total del repositorio es de aproximadamente 0,3 GB.

Es relevante para desarrolladores que quieran ejecutar separación de fuentes musicales de forma local en Macs con Apple Silicon, sin depender de CUDA ni de servicios en la nube. Al ser un duplicado exacto, cualquier mejora o documentación debe consultarse en el repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Demucs (htdemucs / htdemucs_6s), modelo de separación de fuentes en audio; detalles internos de capas no disponibles en la información proporcionada |
| Parametros totales | no disponible (tamaño de pesos: 168.005.865 bytes para htdemucs; 109.726.583 bytes para htdemucs_6s) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no aplica ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente precisión original) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | no disponible en los metadatos; el código de Demucs es MIT y el conversor declara MIT, pero el alcance de los pesos no está claro (ver limitaciones) |
| Formato de pesos | safetensors (htdemucs.safetensors, htdemucs_6s.safetensors) más archivos JSON de configuración |
| Libreria | mlx |
| Pipeline | audio-to-audio |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

Demucs es un modelo de separación de fuentes musicales basado en una arquitectura híbrida que combina un encoder/decoder de dominio de forma de onda con un componente transformer que opera sobre representaciones espectrales. Las variantes `htdemucs` y `htdemucs_6s` pertenecen a la familia Hybrid Transformer Demucs de Meta. La información proporcionada no detalla el número de capas, dimensión de embeddings ni configuración exacta de atención; esos datos estarían en los archivos `htdemucs_config.json` y `htdemucs_6s_config.json`, pero su contenido no se incluye en la información disponible.

Respecto al entrenamiento, los pesos originales fueron entrenados por Meta; la información proporcionada no especifica el número de horas de audio, la composición del dataset (por ejemplo, MUSDB18 u otros) ni si hubo etapas de refinamiento. La conversión a MLX no reentrena el modelo: solo transforma los tensores al formato y framework de Apple. No se documentan innovaciones técnicas adicionales en esta ficha más allá de la propia conversión a MLX para ejecución en Apple Silicon.

## Capacidades

- Separación de fuentes musicales en 2 stems (por ejemplo, voz e instrumental) mediante `htdemucs`.
- Separación en 4 stems (voz, batería, bajo y otros) mediante `htdemucs`.
- Separación en 6 stems mediante `htdemucs_6s` (la información no detalla qué instrumentos adicionales cubre).
- Procesamiento audio-to-audio: entrada una mezcla, salida varias pistas separadas.
- Ejecución local en Apple Silicon gracias al backend MLX.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de visión ni de audio-texto.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Karaoke y eliminación de voz: usar `htdemucs` en modo 2 stems para aislar la pista instrumental y la vocal por separado, útil para generar pistas de karaoke a partir de canciones existentes.
- Producción musical y remezclas: separar una mezcla en 4 stems (voz, batería, bajo, otros) para reequilibrar niveles, aplicar efectos o sustituir instrumentos en un DAW.
- Transcripción y análisis de voz: aislar la pista vocal antes de pasarla a un sistema de reconocimiento de voz, mejorando la relación señal-ruido en grabaciones musicales.
- Limpieza de samples y librerías: extraer componentes individuales de samples para reutilizarlos en nuevas composiciones sin contaminación de otros instrumentos.
- Educación musical: mostrar a estudiantes las pistas aisladas de una canción para analizar arreglos, ritmo o armonía por separado.
- Investigación en separación de fuentes: ejecutar Demucs en un Mac con Apple Silicon como baseline local para comparar con otros métodos, sin necesidad de GPU NVIDIA.
- Aplicaciones de escritorio: integrar el modelo en una app macOS (como Merodoa) que descargue los pesos y realice la separación en el propio dispositivo, preservando la privacidad del audio del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; los pesos ocupan aproximadamente 168 MB (`htdemucs`) y 110 MB (`htdemucs_6s`), por lo que la memoria necesaria para inferencia será moderada, pero la información no proporciona cifras de consumo en ejecución.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) por el backend MLX; no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPUs de consumo: sí, en equipos Apple Silicon con memoria unificada; no se especifican requisitos mínimos de RAM.
- Opciones de despliegue: framework MLX (librería `mlx`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Demucs MLX (este repo) | no disponible (pesos 168 MB / 110 MB) | no aplica | no disponible | no disponible (código MIT, pesos con alcance incierto) | Hugging Face, MLX |
| Demucs original (Meta) | no disponible | no aplica | no disponible en esta ficha | MIT (código) | GitHub, PyTorch |
| Otras alternativas (Spleeter, Open-Unmix) | no disponible | no aplica | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia ambigua: los metadatos de Hugging Face no indican licencia; el conversor declara MIT y el código de Demucs es MIT, pero el alcance de los pesos preentrenados no está claro. Para uso comercial conviene revisar el archivo LICENSE del repositorio de origen y las condiciones de los pesos de Meta.
- Es un duplicado: no aporta mejoras ni mantenimiento propio; los errores o actualizaciones deben consultarse en `ssmall256/demucs-mlx`.
- Dependencia de Apple Silicon: al usar MLX, no se ejecutará en hardware no Apple sin adaptación.
- Sin información sobre sesgos, alucinaciones o limitaciones idiomáticas: no aplica en el sentido habitual (no es un modelo de lenguaje), pero no se documentan limitaciones de calidad en la separación (por ejemplo, artefactos en instrumentos solapados).
- No se documentan requisitos de memoria ni latencia, lo que dificulta planificar despliegues en producción.
- La model card está en japonés y no incluye detalles técnicos de arquitectura ni de entrenamiento.
- Fecha de creación futura (2026-12-07) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/merodoa/demucs-mlx
- Repositorio de origen: https://huggingface.co/ssmall256/demucs-mlx
- Model card fijada del conversor: https://huggingface.co/ssmall256/demucs-mlx/blob/35ecb1a906ec420b1a28069db575ad070d35860e/README.md
- Código de Demucs (Meta) y licencia MIT: https://github.com/facebookresearch/demucs/blob/main/LICENSE
