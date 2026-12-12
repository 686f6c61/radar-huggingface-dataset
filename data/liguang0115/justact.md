# liguang0115/justact

## Resumen

OnlyAct es un conjunto de pesos publicados por Runjia Li y colaboradores (Universidad de Oxford, entre otras instituciones) que acompaña al artículo "OnlyAct: Extracting Action Representations from Foundation Models for World Models", presentado en NeurIPS 2026. El modelo no es un generador de texto ni un LLM: se trata de un extractor de representaciones de acción que se monta sobre V-JEPA 2 ViT-L, un modelo fundacional de vídeo de Meta, mediante adaptadores LoRA en formato PEFT. El objetivo es obtener representaciones de acción latentes útiles para entrenar y controlar modelos del mundo (world models) sin necesidad de etiquetas de acción explícitas.

La relevancia del trabajo radica en que propone destilar la información de acción directamente de un modelo fundacional de vídeo preentrenado, en lugar de entrenar un modelo de acción latente desde cero. El repositorio incluye, además de los adaptadores OnlyAct, los modelos de acción latente de referencia AdaWorld y DreamDojo reentrenados sobre los mismos pares de fotogramas, las cuatro variantes de world model AdaWorld entrenadas para las tablas del artículo y varios clasificadores de dinámica inversa para las métricas de evaluación.

El repositorio tiene 5,7 GB y una licencia Apache 2.0 sobre los pesos propios, aunque los pesos del world model son adaptadores sobre AdaWorld, que a su vez deriva de Stable Video Diffusion, por lo que se aplican también los términos de Stability AI. El repositorio se llamaba originalmente `liguang0115/justact` y fue renombrado a `onlyact` el 2026-11-11 sin cambios en el contenido de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2 ViT-L (backbone de vídeo) con adaptadores LoRA para extracción de acción; world models AdaWorld con acondicionamiento de acción |
| Parametros totales | no disponible (adaptadores LoRA de 34 MB; backbone V-JEPA 2 ViT-L externo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; opera sobre clips de 64 fotogramas a 256 px según el backbone) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de vídeo, no lingüístico) |
| Licencia | Apache 2.0 (pesos propios); términos de Stability AI para los pesos derivados de Stable Video Diffusion; datasets de entrenamiento con licencias propias, algunos solo no comerciales |
| Formato de pesos | safetensors (adaptadores PEFT, proyecciones, clasificadores y estadísticas) |

## Arquitectura y entrenamiento

OnlyAct se construye sobre V-JEPA 2 ViT-L (`facebook/vjepa2-vitl-fpc64-256`, licencia MIT), un transformer de visión para vídeo que procesa clips de 64 fotogramas a resolución 256. Sobre este backbone se aplican adaptadores LoRA en formato PEFT (34 MB) que transforman las representaciones del modelo fundacional en representaciones de acción. Una proyección aleatoria fija de 1024 a 640 dimensiones (`projection.safetensors`, 2,6 MB) se aplica a la salida antes de alimentar el world model. El método se presenta como una alternativa a los modelos de acción latente entrenados específicamente (AdaWorld LAM, DreamDojo LAM), que el repositorio incluye reentrenados sobre los mismos pares de fotogramas para comparación controlada.

El repositorio también contiene las cuatro variantes del world model AdaWorld entrenadas para las tablas del artículo (sin acción, con AdaWorld LAM, con DreamDojo LAM y con OnlyAct), cada una de 223-246 MB en formato LoRA más acondicionamiento de acción, junto con las estadísticas de blanqueado de la entrada OnlyAct. Los clasificadores de dinámica inversa para DMLab, Minecraft y Habitat (aproximadamente 1 MB cada uno) y el readout de movimiento hacia delante de nuScenes permiten reproducir la métrica Follow de la Tabla 3. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, dado que no es un modelo lingüístico.

## Capacidades

- Extracción de representaciones de acción latentes a partir de vídeo, sin etiquetas de acción explícitas, usando V-JEPA 2 ViT-L como backbone.
- Entrenamiento y control de world models: los pesos permiten acondicionar el world model AdaWorld con las representaciones OnlyAct para predecir la evolución de escenas.
- Evaluación mediante dinámica inversa: clasificadores IDM para DMLab, Minecraft y Habitat que miden la métrica Follow.
- Readout de movimiento hacia delante en nuScenes para evaluación de predicción de movimiento.
- Comparación controlada con modelos de acción latente alternativos (AdaWorld LAM y DreamDojo LAM reentrenados sobre los mismos pares de fotogramas).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión para vídeo y acción.

## Casos de uso

- Investigación en world models: usar los adaptadores OnlyAct como extractor de acción para entrenar o afinar world models sobre nuevos dominios de vídeo, sustituyendo a los modelos de acción latente entrenados desde cero.
- Reproducción de resultados de NeurIPS 2026: el repositorio incluye todos los pesos necesarios para replicar las tablas 1, 2, 3 y 4 del artículo, con checksums SHA256 verificables.
- Aprendizaje por imitación sin etiquetas de acción: extraer representaciones de acción de vídeos de demostración para alimentar políticas de control en robótica o navegación.
- Evaluación de modelos de acción latente: comparar OnlyAct con AdaWorld LAM y DreamDojo LAM sobre los mismos pares de fotogramas usando los clasificadores IDM incluidos.
- Predicción de movimiento en conducción autónoma: usar el readout de nuScenes para evaluar la capacidad del modelo de predecir movimiento hacia delante a partir de vídeo.
- Benchmarking de representaciones de vídeo: emplear los clasificadores de dinámica inversa en DMLab, Minecraft y Habitat como test estandarizado de la calidad de las representaciones de acción extraídas.
- Base para investigación en modelos fundacionales de vídeo: estudiar qué información de acción contiene V-JEPA 2 y cómo destilarla mediante adaptadores LoRA de bajo coste (34 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 1, 2, 3 y 4 del artículo (arXiv:2611.14420) y al repositorio de GitHub para los resultados numéricos, pero no reproduce las cifras en el texto disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone V-JEPA 2 ViT-L y el world model AdaWorld (derivado de Stable Video Diffusion) son los componentes que dominan el consumo, no los adaptadores de 34 MB.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone y del world model se requiere una GPU de datacenter (A100, H100) para entrenamiento y evaluación completos.
- GPU de consumo: no confirmado; los adaptadores y clasificadores son pequeños, pero la inferencia completa depende de V-JEPA 2 ViT-L y AdaWorld.
- Opciones de despliegue: los pesos están en safetensors y formato PEFT; el flujo previsto es la descarga mediante `hf download` y la ejecución del código del repositorio de GitHub, no vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OnlyAct (este) | Adaptadores LoRA sobre V-JEPA 2 ViT-L para acción | 34 MB de adaptadores | no aplica | Apache 2.0 | Hugging Face + GitHub |
| AdaWorld LAM | Modelo de acción latente reentrenado | 1,9 GB | no aplica | Apache 2.0 (AdaWorld) | Incluido en este repo |
| DreamDojo LAM | Modelo de acción latente reentrenado | 2,8 GB | no aplica | no disponible | Incluido en este repo |
| V-JEPA 2 ViT-L | Backbone de vídeo fundacional | no disponible | clips de 64 fotogramas | MIT | `facebook/vjepa2-vitl-fpc64-256` |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Depende de pesos externos no incluidos en el repositorio: V-JEPA 2 ViT-L (MIT), AdaWorld (Apache 2.0) y el codificador de imagen OpenCLIP ViT-H-14, que deben descargarse por separado.
- Los pesos del world model son adaptadores sobre AdaWorld, fine-tuneado a su vez de Stable Video Diffusion, por lo que se aplican los términos de Stability AI además de Apache 2.0.
- Varios datasets de entrenamiento y evaluación tienen licencias solo para uso no comercial; deben consultarse el apéndice del artículo y el repositorio de GitHub antes de cualquier uso comercial.
- El repositorio fue renombrado de `justact` a `onlyact`; los ficheros con el nombre antiguo se renombraron el 2026-11-11, aunque los checksums de `SHA256SUMS` no cambiaron.
- No se publican cifras de rendimiento en la información disponible; cualquier evaluación debe remitirse a las tablas del artículo.
- No hay datos sobre sesgos, alucinación o robustez fuera de los dominios de evaluación del artículo (DMLab, Minecraft, Habitat, nuScenes).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/liguang0115/justact (redirige a `liguang0115/onlyact`)
- Repositorio de código: https://github.com/runjiali-rl/onlyact
- Artículo: https://arxiv.org/abs/2611.14420
- Página del proyecto: https://runjiali-rl.github.io/onlyact/
- Modelo base V-JEPA 2 ViT-L: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- World model AdaWorld: https://huggingface.co/Little-Podi/AdaWorld
