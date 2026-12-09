# g-factor-technologies/Qwen3.8-27B-GFT-Quant-LoRA

## Resumen

Qwen3.8-27B-GFT-Quant-LoRA es un adaptador LoRA publicado por g-factor-technologies sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo completo, sino de un conjunto de pesos PEFT (parameter-efficient fine-tuning) de aproximadamente 0,6 GB que debe cargarse junto al checkpoint base para poder utilizarse. El adaptador está especializado en finanzas cuantitativas y generación de alfa (alpha generation), un nicho muy concreto dentro del dominio financiero.

El entrenamiento declarado combina técnicas de aprendizaje por refuerzo (GRPO y CISPO, una variante de optimización por preferencias) sobre el modelo Qwen3.8 de 27 000 millones de parámetros. La ficha del repositorio está etiquetada únicamente en inglés y no documenta la arquitectura interna del modelo base más allá de su identificador, por lo que los detalles de contexto, cuantización y composición del dataset no están disponibles en la información proporcionada.

Su relevancia actual radica en dos factores: por un lado, demuestra la aplicación de RL (GRPO/CISPO) a dominios verticales de alta especialización como la generación de señales financieras; por otro, el acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos, algo habitual en modelos con posibles implicaciones regulatorias o comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.8; arquitectura del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible (adaptador de ~0,6 GB; el modelo base Qwen3.8-27B tiene 27 000 millones) |
| Parametros activos | no aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, matrices de bajo rango inyectadas en las capas del transformer base Qwen3.8-27B. El repositorio no detalla en qué módulos se aplican los adaptadores, el rango utilizado ni el alpha de escalado. El modelo base es un transformer de 27 000 millones de parámetros del que no se especifican en la información disponible ni la ventana de contexto ni la composición de su dataset de preentrenamiento.

El entrenamiento del adaptador se realizó mediante aprendizaje por refuerzo, concretamente con GRPO (Group Relative Policy Optimization) y CISPO, según las etiquetas del repositorio. Este enfoque sugiere un pipeline de optimización sobre recompensas específicas del dominio financiero cuantitativo, orientado a la generación de alfa (señales predictivas de mercado). No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo una fase previa de SFT. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3.8-27B.
- Especialización en finanzas cuantitativas: generación de alfa y señales orientadas a estrategias de inversión.
- Razonamiento financiero y análisis de datos numéricos, presumiblemente reforzado mediante RL (GRPO/CISPO).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de señales de alfa: el adaptador se usaría para producir hipótesis cuantitativas o factores predictivos a partir de descripciones de mercado, aprovechando su ajuste por RL específicamente orientado a alpha generation.
- Investigación cuantitativa asistida: un analista podría emplear el modelo para explorar formulaciones de factores, transformaciones de series temporales o variantes de estrategias existentes, con el modelo como generador de candidatos que luego se validan con backtesting.
- Análisis de informes financieros: extracción y síntesis de información numérica de documentos (resultados trimestrales, filings) en inglés para alimentar modelos internos de valoración.
- Prototipado de estrategias en entornos de simulación: integración del adaptador en pipelines de investigación que generan y evalúan ideas de trading antes de llevarlas a producción.
- Automatización de documentación cuantitativa: redacción de notas técnicas y descripciones de factores a partir de parámetros y resultados de backtests.
- Evaluación comparativa de modelos financieros: uso del adaptador como referencia en experimentos que miden la calidad de señales generadas por LLM frente a métodos estadísticos clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~0,6 GB, pero requiere cargar el modelo base de 27 000 millones de parámetros. En precisión BF16 se estiman del orden de 54 GB de VRAM solo para los pesos; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB (estimaciones genéricas para un modelo de ese tamaño, no confirmadas para este checkpoint concreto).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable solo con cuantización de 4 bits del modelo base.
- Cabe en GPU de consumo: sí, únicamente con el modelo base cuantizado a 4 bits y en GPUs con 24 GB o más (RTX 3090, 4090). No se documentan versiones GGUF oficiales del adaptador.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores LoRA (carga del adaptador sobre el base); llama.cpp/Ollama requerirían convertir el base a GGUF y fusionar o aplicar el adaptador, algo no documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GFT-Quant-LoRA | 27B (base) + LoRA | no disponible | Finanzas cuantitativas / alfa | apache-2.0 | Gated en HF |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Generalista | no disponible en esta ficha | Publico |
| Alternativas financieras open source | no disponible | no disponible | Finanzas | variable | no disponible |

No se dispone de información sobre modelos comparables específicos de finanzas cuantitativas con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin el checkpoint base Qwen/Qwen3.8-27B no es utilizable, y la licencia final efectiva depende también de la del modelo base.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso en pipelines automatizados.
- Idioma limitado al inglés según la etiqueta del repositorio; no se garantiza un rendimiento adecuado en castellano.
- Riesgo elevado de alucinación en un dominio donde los datos numéricos y las señales financieras deben validarse siempre con backtesting y controles independientes.
- No se documentan sesgos conocidos, pero un modelo entrenado con RL sobre recompensas financieras puede sobrerrepresentar patrones de mercado históricos y fallar en regímenes no vistos.
- No hay información sobre seguridad, filtros de contenido ni evaluaciones de robustez.
- Uso comercial: la licencia declarada es apache-2.0, pero debe verificarse la compatibilidad con la licencia del modelo base y con las condiciones de acceso gated.
- Las señales generadas no constituyen asesoramiento financiero; cualquier uso en producción requiere supervisión humana y cumplimiento regulatorio.
- El repositorio tiene un volumen muy bajo de descargas (30) y ningún like, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/g-factor-technologies/Qwen3.8-27B-GFT-Quant-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de referencia citado en las etiquetas: arXiv:1601.00991 (https://arxiv.org/abs/1601.00991)
