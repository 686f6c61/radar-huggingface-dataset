# jenila-ai/htdemucs-mlx

## Resumen

HTDemucs (MLX) es una conversión de los pesos de HTDemucs, el modelo de separación de fuentes musicales desarrollado originalmente por Meta dentro del proyecto Demucs, adaptada al framework MLX de Apple para su ejecución nativa en Apple Silicon. El repositorio, publicado por jenila-ai, no introduce cambios en los pesos: se trata de una copia byte a byte de la conversión de ssmall256/demucs-mlx en el commit `35ecb1a9`, redistribuida para que las descargas de Jenila no dependan de una cuenta de terceros.

El modelo resuelve la separación de una mezcla musical en cuatro pistas o stems: batería, bajo, otros instrumentos y voz. Frente a los modelos de lenguaje, aquí no hay parámetros de contexto, tokenizadores ni capacidades generativas; es un modelo de dominio audio con una arquitectura híbrida de procesamiento de señal. El tamaño del repositorio (0,2 GB) y el peso del checkpoint principal (168 MB en safetensors) confirman que se trata de un modelo compacto, diseñado para inferencia local en hardware de consumo.

Su relevancia actual radica en la combinación de tres factores: la licencia MIT del checkpoint original, la disponibilidad de pesos en formato safetensors y la integración con MLX, que permite aprovechar la GPU unificada de los chips M-series de Apple sin necesidad de CUDA ni de dependencias de PyTorch en el entorno de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (Demucs v4): modelo híbrido de separación de fuentes con componentes convolucionales y atención sobre espectrogramas/forma de onda |
| Parametros totales | no disponible (checkpoint de 168.005.865 bytes en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16 según la conversión original) |
| Idiomas soportados | no disponible (independiente del idioma; procesa audio musical) |
| Licencia | MIT |
| Formato de pesos | safetensors (`htdemucs.safetensors`) + configuración JSON (`htdemucs_config.json`) |

## Arquitectura y entrenamiento

HTDemucs corresponde a la cuarta generación de la familia Demucs de Meta. Su diseño combina un encoder y decoder convolucionales que operan sobre representaciones tiempo-frecuencia con bloques de atención que modelan dependencias de largo alcance entre distintas regiones de la señal, lo que permite separar instrumentos incluso cuando se solapan en el tiempo. El modelo produce cuatro stems independientes (drums, bass, other, vocals) a partir de una mezcla estéreo.

Los detalles concretos de entrenamiento (número de tokens o de horas de audio, composición del dataset, uso de data augmentation o de ajuste fino con pérdidas específicas) no están disponibles en la información proporcionada. La model card únicamente documenta que los pesos proceden del checkpoint MIT de Demucs de Meta, convertidos a MLX por el autor original de la conversión y redistribuidos aquí sin modificaciones. No se documentan innovaciones adicionales ni procesos de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Separación de fuentes musicales en cuatro stems: batería, bajo, otros y voz.
- Procesamiento de audio estéreo de mezclas musicales completas.
- Ejecución nativa en Apple Silicon mediante MLX, sin CUDA.
- Inferencia local con pesos en safetensors y configuración JSON separada.
- No incluye generación de texto, razonamiento, código, matemáticas, visión ni capacidades multimodales.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think.
- El soporte multilingüe no aplica: el modelo no procesa lenguaje natural.

## Casos de uso

- Remezcla y producción musical: extraer la pista de voz o de batería de una canción para samplear, remezclar o crear versiones instrumentales, aprovechando la separación en cuatro stems.
- Karaoke automático: generar versiones sin voz a partir de mezclas originales, usando el stem de vocals para la sustracción.
- Postproducción de audio para vídeo: aislar diálogos o voces de una banda sonora con música de fondo para limpiar la mezcla.
- Entrenamiento de modelos de audio: obtener datasets de stems etiquetados (batería, bajo, voz, otros) para entrenar separadores o clasificadores posteriores.
- Herramientas de DJ y edición en vivo: separar pistas en tiempo de ejecución en un Mac con Apple Silicon para manipular stems de forma independiente.
- Investigación en procesamiento de señal: usar el modelo como baseline reproducible con licencia MIT en experimentos de separación de fuentes.
- Aplicaciones de accesibilidad auditiva: aislar la voz de una grabación musical para mejorar la inteligibilidad en contextos de baja relación señal-ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 168 MB, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon moderno.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (y variantes Pro/Max/Ultra) por el uso de MLX. No se documenta soporte para GPU NVIDIA, AMD ni Intel.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se documenta soporte para GPU discretas de consumo (RTX 4090, etc.).
- Opciones de despliegue: MLX (framework nativo de Apple); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Licencia | Formato | Plataforma | Notas |
|---|---|---|---|---|---|
| HTDemucs (MLX) | Separación en 4 stems | MIT | safetensors | Apple Silicon (MLX) | Conversión del checkpoint de Meta |
| Demucs (Meta, original) | Separación en 4 stems | MIT | PyTorch (.th) | CPU/GPU CUDA | Implementación de referencia |
| demucs-mlx (ssmall256) | Separación en 4 stems | MIT | safetensors | Apple Silicon (MLX) | Origen de la conversión redistribuida |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico de estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en audio: no sirve para tareas de texto, código, visión ni razonamiento; su uso fuera de la separación de fuentes no tiene sentido.
- Dependencia de MLX: solo se ejecuta en Apple Silicon; no hay soporte documentado para otras plataformas.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright y la licencia; conviene revisar el fichero LICENSE del repositorio.
- Calidad de separación: no se documentan métricas objetivas (SDR, SI-SDR) en la información disponible, por lo que no se puede garantizar un rendimiento concreto en mezclas densas o con instrumentos poco comunes.
- Artefactos: como todo separador de fuentes, puede introducir artefactos o sangrado entre stems en pasajes con alta complejidad armónica.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validación independiente de la conversión.
- Fecha de creación futura (2026-11-28): conviene verificar la integridad de los ficheros mediante los SHA-256 publicados antes de usarlos en producción.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas porque no aplican a este tipo de modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jenila-ai/htdemucs-mlx
- Conversión original: https://huggingface.co/ssmall256/demucs-mlx
- Repositorio Demucs de Meta: https://github.com/facebookresearch/demucs
- Licencia del repositorio: https://huggingface.co/jenila-ai/htdemucs-mlx/blob/main/LICENSE
- Sitio del autor: https://www.jenila.com
