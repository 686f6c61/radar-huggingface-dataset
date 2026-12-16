# laion/clap2m-497-subgenre-aesthetics

## Resumen

`laion/clap2m-497-subgenre-aesthetics` es un conjunto de 497 predictores de estética musical condicionados por subgénero, desarrollado por LAION sobre el codificador de audio `laion/clap2-medium-audioxl-s1B` (CLAP2-M). Cada cabeza MLP puntúa una pista de audio en una escala de 0 a 5 desde la perspectiva de un aficionado genuino al subgénero objetivo, en lugar de emitir una única puntuación genérica de "agradabilidad".

El problema que resuelve es el sesgo de género de los modelos de estética de audio generalistas, que tienden a puntuar más alto música pop suave, baladas y ambient que géneros intensos o nicho (heavy metal, death metal, punk, industrial, phonk, hardstyle, chiptune). Al filtrar datasets o actuar como modelo de recompensa en RLHF/DPO, esos modelos descartan grabaciones auténticas de géneros extremos y empujan a los generadores musicales hacia el pop genérico.

El repositorio incluye las 497 cabezas MLP apiladas en un único tensor de 375 MB en `bfloat16`, adaptadores LoRA de referencia (`r=64` y `r=128`), estadísticas de calibración Z-score globales y por dominio, código de inferencia y código de entrenamiento en dos etapas. El modelo puntúa los 497 subgéneros simultáneamente en menos de 0,2 ms por clip en GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de audio CLAP2-M congelado (o adaptado con LoRA) de 640 dimensiones y 32 kHz NaFlexMel, más 497 cabezas MLP apiladas |
| Parámetros totales | No disponible (el tensor de cabezas MLP ocupa 375 MB en `bfloat16`; el backbone se carga aparte) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantización | `bfloat16` (tensor de cabezas MLP); no se documentan otras |
| Idiomas soportados | No disponible (modelo de audio; los idiomas no aplican) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`), cargado mediante `open_clip` |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone `laion/clap2-medium-audioxl-s1B`, un codificador de audio CLAP2-Medium que produce embeddings de 640 dimensiones a partir de espectrogramas NaFlexMel de 32 kHz. Sobre esos embeddings se entrenan 497 cabezas MLP independientes, una por subgénero, que se apilan en un único tensor `clap2m_all497_aesthetics_mlps_bf16.pt` de 375 MB. El repositorio incluye además adaptadores LoRA de referencia con rangos `r=64` y `r=128` para un subgénero concreto (Heavy Metal), lo que permite adaptar el backbone a un dominio específico sin reentrenar el codificador completo.

El entrenamiento se realiza en dos etapas reproducibles mediante el script `train.py` incluido. El repositorio proporciona estadísticas de calibración Z-score globales y por dominio (`subgenre_497_zscore_stats.json`) para normalizar las puntuaciones entre subgéneros. El modelo está diseñado explícitamente como modelo de recompensa para RLHF, DPO y filtrado de datos, y la model card documenta ejemplos de ranking (puestos 1, 18 y 36 de 36) en ocho subgéneros que muestran cómo la puntuación condicional separa pistas auténticas del género de generaciones fuera de dominio, algo que los modelos de estética general no logran.

## Capacidades

- Puntuación de estética musical condicional por subgénero en escala 0-5 para 497 subgéneros simultáneamente.
- Generación de Z-scores globales y por dominio para comparar puntuaciones entre subgéneros.
- Producción de un embedding de estilo de 497 dimensiones por clip de audio.
- Uso como modelo de recompensa en pipelines de RLHF, DPO y RFT para generación musical.
- Filtrado de datasets de música por calidad auténtica dentro de cada subgénero.
- Clasificación de audio (pipeline `audio-classification` declarado en Hugging Face).
- Adaptación por subgénero mediante LoRA (`r=64` y `r=128`).
- Inferencia de los 497 subgéneros en menos de 0,2 ms por clip en GPU.
- No se documentan capacidades de generación de texto, visión, tool calling ni agentes.

## Casos de uso

- Filtrado de datasets musicales: el modelo puntúa cada pista según el subgénero objetivo y permite descartar grabaciones de baja calidad auténtica sin el sesgo hacia pop suave de los modelos generalistas, preservando metal extremo, punk o industrial que otros filtros eliminarían.
- Modelo de recompensa en RLHF/DPO para generación musical: al condicionar la puntuación al subgénero solicitado, evita que el generador derive hacia pop genérico y mantiene las características estilísticas del género pedido (guitarras distorsionadas, voces intensas, etc.).
- Ranking de catálogos musicales por subgénero: con 497 cabezas apiladas y menos de 0,2 ms por clip en GPU, permite puntuar catálogos completos y ordenar pistas dentro de cada subgénero según la perspectiva de un aficionado.
- Evaluación de sistemas de generación musical: sirve como métrica automática de fidelidad al subgénero solicitado, complementando métricas generales de calidad (CE/PQ) que no capturan la autenticidad estilística.
- Selección de datos para fine-tuning de modelos de música: el embedding de estilo de 497 dimensiones permite agrupar y muestrear pistas por subgénero antes de entrenar modelos generativos.
- Control de calidad en plataformas de streaming o distribución: detección de pistas mal etiquetadas o fuera de género mediante la comparación entre la puntuación condicional y la clase esperada.
- Investigación en estética musical computacional: comparación de preferencias humanas por subgénero frente a modelos generalistas, con estadísticas Z-score calibradas para análisis estadístico.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Mediana de correlación de Spearman en validación ($\rho$) | 0,700 |
| Subgéneros con $\rho \ge 0,75$ | 181 de 497 |
| ROC-AUC In vs. Out | 0,842 |
| Latencia de inferencia (497 subgéneros, GPU) | < 0,2 ms por clip |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de audio y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el tensor de cabezas MLP ocupa 375 MB en `bfloat16`; el backbone CLAP2-M debe cargarse adicionalmente mediante `open_clip` (tamaño del repo completo: 0,5 GB).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM libre; el modelo es lo suficientemente pequeño para ejecutarse en GPUs consumer.
- Cabe en GPU consumer: sí, dado el tamaño reducido del repositorio (0,5 GB) y la latencia documentada de menos de 0,2 ms por clip en GPU.
- Opciones de despliegue: carga mediante `open_clip` (librería declarada en Hugging Face) y el script `inference.py` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio de este tipo).
- Latencia y throughput estimados: menos de 0,2 ms por clip para los 497 subgéneros en GPU, según la model card.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros / tamaño | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| `laion/clap2m-497-subgenre-aesthetics` | Estética musical condicional por subgénero (497) | Cabezas MLP 375 MB `bf16` + backbone CLAP2-M | No aplica (audio) | Mediana $\rho = 0,700$; ROC-AUC 0,842 | CC-BY-4.0 |
| `laion/clap2m-497-subgenre-classifier` | Clasificación de subgénero (497 clases) | MLP 2,8 MB + LoRA ViT `r=64` (8,4 MB) | No aplica (audio) | Top-1 46,37% / Top-5 74,45% / Top-10 80,92% | CC-BY-4.0 |
| `laion/clap2m-music-emotion40-arousal-valence` | Emoción musical (40) + arousal y valencia | MLP 42 cabezas 7,36 MB + 42 `per_head/*.pt` | No aplica (audio) | Arousal $\rho = 0,852$; Valencia $\rho = 0,770$; 40 emociones mediana $\rho = 0,547$ | CC-BY-4.0 |
| `laion/clap2-medium-audioxl-s1B` | Backbone de audio compartido (embeddings 640-D) | Backbone CLAP2-Medium | No aplica (audio) | Backbone compartido de los tres repositorios | CC-BY-4.0 |

Los tres modelos de la suite comparten el mismo backbone `laion/clap2-medium-audioxl-s1B` y la misma licencia CC-BY-4.0; se diferencian en la tarea (estética condicional, clasificación de subgénero y emoción/arousal-valencia) y en el tamaño de las cabezas. No se dispone de comparativas con modelos de estética musical de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de género: el modelo está diseñado para corregir el sesgo de los modelos generalistas, pero las 497 cabezas se entrenaron con datos y anotaciones que pueden reflejar sesgos de los anotadores o de las fuentes de datos; no se documentan análisis de sesgo adicionales.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las puntuaciones de estética son predicciones de un modelo MLP y pueden ser poco fiables en subgéneros con pocos datos de entrenamiento; la mediana de $\rho = 0,700$ implica que aproximadamente la mitad de los subgéneros tienen correlación inferior a 0,70.
- Cobertura de subgéneros: solo 181 de 497 subgéneros alcanzan $\rho \ge 0,75$; para el resto, la fiabilidad de la puntuación es menor y conviene validar con datos propios.
- Limitaciones de idioma: no aplica directamente (modelo de audio), pero la definición de los 497 subgéneros y sus etiquetas puede estar sesgada hacia la música occidental; no se documenta cobertura de géneros no occidentales.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar a LAION y cumplir los términos de la licencia.
- Caveats para producción: el backbone debe cargarse por separado mediante `open_clip`; las estadísticas Z-score deben aplicarse con `subgenre_497_zscore_stats.json` para comparar puntuaciones entre subgéneros; el modelo no genera texto ni audio, solo puntuaciones y embeddings.
- Uso como modelo de recompensa: la model card advierte de que los modelos generalistas empujan a los generadores hacia pop genérico; este modelo mitiga el problema, pero no se documentan evaluaciones a gran escala de su uso en RLHF/DPO en producción.

## Enlaces

- Hugging Face: https://huggingface.co/laion/clap2m-497-subgenre-aesthetics
- Backbone compartido: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Clasificador de subgénero de la suite: https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Modelo de emoción/arousal-valencia de la suite: https://huggingface.co/laion/clap2m-music-emotion40-arousal-valence
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Ejemplos de audio (pistas de muestra): https://huggingface.co/laion/clap2m-497-subgenre-aesthetics/resolve/main/samples/
