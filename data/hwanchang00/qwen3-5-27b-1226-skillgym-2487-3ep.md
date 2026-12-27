# hwanchang00/Qwen3.5-27B-1226-SkillGym-2487-3ep

## Resumen

Qwen3.5-27B-1226-SkillGym-2487-3ep es un ajuste fino supervisado (SFT) de parámetro completo del modelo Qwen/Qwen3.5-27B, publicado por el usuario hwanchang00. El entrenamiento se ha realizado sobre la configuración `skillgym` del conjunto de datos hwanchang00/skill_use_sft_matched_2487_1226 durante 3 épocas, con el objetivo de especializar el modelo en el uso de habilidades (skills) y herramientas (tool-use) dentro de un entorno de agente tipo `mini-swe-agent`.

El checkpoint resultante es un modelo solo de texto (`Qwen3_5ForCausalLM`) en el que se han eliminado el codificador de visión y la cabeza MTP (multi-token prediction) del modelo base. Conserva los tipos de dato `float32` de los parámetros GDN (Gated DeltaNet) del modelo original. El repositorio incluye los pesos finales de la época 3, además de los checkpoints intermedios de las épocas 1 y 2 comprimidos con `zstd`.

La relevancia de este modelo radica en que demuestra un flujo de entrenamiento completo en un clúster de 16 GPU GH200 con Megatron-Bridge, orientado específicamente a mejorar la capacidad de un modelo grande (27B) para seguir trayectorias de agente de larga duración con llamadas a herramientas, con una ventana de contexto de hasta 262 144 tokens sin truncamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, modelo de texto `Qwen3_5ForCausalLM` (derivado de Qwen3.5-27B) |
| Parametros totales | 26 895 998 464 (≈26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens (tamano maximo de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (los pesos publicados son bf16/fp32 segun el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-27B) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 137,6 GB (incluye checkpoints intermedios) |
| Modelo base | Qwen/Qwen3.5-27B (revision 81a287ca484a5e71148f5beb7f367bb5286d70f9) |
| Libreria | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | hwanchang00/skill_use_sft_matched_2487_1226 (config `skillgym`, split `train`, revision bbbb1b56) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B y aplica un ajuste fino supervisado de parámetro completo sobre el decodificador de texto y la `lm_head`. Se excluyen del checkpoint el codificador de visión y la cabeza MTP. Se preservan los dtypes `float32` de los parámetros GDN (Gated DeltaNet) del modelo base. El entrenamiento se realizó con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 en 16 GPU NVIDIA GH200, con paralelismo de tensor 4 (TP4), paralelismo de contexto 4 (CP4) y paralelismo de datos 1 (DP1), con recomputación completa de activaciones.

El conjunto de datos contiene 2 487 trayectorias generadas con el arnés `mini-swe-agent`, con un total de 95,07 M de tokens por época, de los cuales 47,46 M son tokens supervisados del asistente por época. La distribución de longitudes es p50 = 33,7k, p90 = 65,6k y máximo = 195,8k tokens. Se empleó empaquetado THD con balanceo dinámico (`dp_balanced`) en línea y sin relleno, tamaño de lote global de 16 trayectorias por paso, tasa de aprendizaje de 1e-5 con decaimiento coseno hasta 0,0 y warmup lineal de 15 pasos (3 %). El optimizador fue Distributed Fused AdamW (β = 0,9 y 0,999, ε = 1e-8, weight decay 0,0), con recorte de gradiente por norma global 1,0. La precisión fue `bf16_mixed` con pesos maestros, reducción de gradientes y estados de Adam en FP32. La pérdida se calculó únicamente sobre los tokens del asistente (razonamiento, contenido, llamadas a herramientas y token de fin `<|im_end|>`), con media por token. El entrenamiento duró 4 h 42 min para 467 pasos de optimizador (época 1: paso 156; época 2: paso 311; época 3: paso 467), con semilla 1234 y rebarajado en cada época.

Evolución de la pérdida: paso 1 = 0,6349; media de la época 1 = 0,5315 (paso 156: 0,4743); media de la época 2 = 0,4238 (paso 311: 0,4496); media de la época 3 = 0,3514 (paso 467: 0,3085).

## Capacidades

- Generación de texto y razonamiento en modo conversacional, heredados del modelo base Qwen3.5-27B.
- Uso de herramientas (tool-use / function calling) reforzado mediante SFT sobre trayectorias de agente.
- Ejecución de habilidades (skills) y tareas de agente en múltiples pasos, entrenado con el arnés `mini-swe-agent`.
- Soporte de trayectorias largas de agente: hasta 262 144 tokens de contexto sin truncamiento.
- Compatibilidad con el parser de razonamiento `qwen3` y el parser de llamadas a herramientas `qwen3_coder` en vLLM, lo que permite activar el modo de razonamiento y la elección automática de herramientas (`--enable-auto-tool-choice`).
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen3.5-27B las tiene, pero no se detallan en esta ficha).
- Capacidades de visión: no disponibles (el codificador de visión fue excluido del checkpoint).
- Modo de razonamiento tipo etiquetas think: soportado a través del parser `qwen3` en vLLM.

## Casos de uso

- Agentes de ingeniería de software automatizada: el modelo puede ejecutar trayectorias multi-paso con llamadas a herramientas similares a las de `mini-swe-agent`, lo que lo hace adecuado para tareas de edición de código, ejecución de comandos y resolución de incidencias en entornos de desarrollo.
- Automatización de tareas basadas en habilidades (skills): al haberse entrenado sobre la configuración `skillgym`, es adecuado para entornos donde el agente debe invocar habilidades predefinidas de forma secuencial con contexto largo.
- Asistentes con contexto extenso: con 262 144 tokens de ventana, puede gestionar conversaciones o documentos técnicos muy largos sin truncamiento, útil en análisis de repositorios o documentación extensa.
- Integración en pipelines con tool calling: al ser compatible con los parsers `qwen3` y `qwen3_coder` de vLLM, puede desplegarse como servicio con selección automática de herramientas para orquestación de flujos.
- Evaluación comparativa de SFT en modelos grandes: los checkpoints intermedios de las épocas 1 y 2 permiten estudiar la evolución del aprendizaje y comparar el rendimiento entre épocas.
- Investigación en entrenamiento de agentes: el repositorio incluye `train_config.json` y `megatron_run_config.yaml` saneado, lo que facilita reproducir o adaptar la receta a otros conjuntos de trayectorias.
- Servicio de generación de texto especializado en tareas de agente: puede desplegarse con vLLM usando el checkpoint de la época 3 para servir como backend de un agente conversacional con herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Únicamente se dispone de las métricas de pérdida del entrenamiento, que no son comparables con benchmarks estándar:

| Epoca | Paso | Perdida media de la epoca | Perdida en el paso |
|---:|---:|---:|---:|
| 1 | 156 | 0,5315 | 0,4743 |
| 2 | 311 | 0,4238 | 0,4496 |
| 3 | 467 | 0,3514 | 0,3085 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 26,9B parámetros, en bf16 los pesos ocupan aproximadamente 53,8 GB; en cuantización de 8 bits, unos 26,9 GB; en 4 bits, unos 13,5 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó con 16 GPU NVIDIA GH200. Para inferencia no se indican GPU concretas, pero el tamaño del checkpoint (decenas de GB en bf16) requiere GPU de centro de datos con memoria suficiente.
- Cabe en GPU de consumo: no se confirma en la información disponible; en bf16 no cabe en GPU de consumo típicas; en cuantizaciones de 4 bits podría ser posible en GPU con 24 GB de VRAM, pero no está verificado por el autor.
- Opciones de despliegue: vLLM (documentado con el comando del README, incluyendo `--max-model-len 262144`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`); compatible con `transformers`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restauración de checkpoints intermedios: `zstd -dc checkpoints/epoch1.tar.zst | tar -xf -` (el directorio `checkpoints/` incluye `SHA256SUMS`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-1226-SkillGym-2487-3ep | ≈26,9B | 262 144 | SFT de texto orientado a agente y tool-use | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.5-27B (modelo base) | ≈26,9B | no disponible en esta ficha | Modelo base multimodal (incluye codificador de visión y cabeza MTP) | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste con el modelo base ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo es solo de texto: el codificador de visión y la cabeza MTP del modelo base fueron excluidos del checkpoint, por lo que no debe esperarse capacidad de visión ni de predicción multi-token.
- No se han publicado evaluaciones cuantitativas (benchmarks) del ajuste; no se conoce el impacto real del SFT sobre el rendimiento general del modelo base, por lo que existe riesgo de olvido catastrófico en tareas fuera del dominio de entrenamiento.
- El entrenamiento se realizó sobre 2 487 trayectorias de un dominio concreto (`mini-swe-agent`); el modelo puede estar excesivamente especializado en ese estilo de interacción y degradarse en otros formatos de tool calling.
- Riesgo de alucinación: no evaluado; al ser un modelo de 26,9B entrenado con SFT, puede generar llamadas a herramientas inexistentes o argumentos incorrectos.
- Idiomas soportados: no disponibles en la información de esta ficha.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero deben cumplirse las condiciones de la licencia Apache 2.0.
- El repositorio ocupa 137,6 GB por los checkpoints intermedios comprimidos con `zstd`; conviene descargar solo los pesos de la raíz si no se necesitan las épocas 1 y 2.
- Sesgos conocidos: no disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-1226-SkillGym-2487-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/hwanchang00/skill_use_sft_matched_2487_1226
- Configuración de entrenamiento: `train_config.json` y `megatron_run_config.yaml` (incluidos en el repositorio)
- Checkpoints intermedios: directorio `checkpoints/` del repositorio (con `SHA256SUMS`)
