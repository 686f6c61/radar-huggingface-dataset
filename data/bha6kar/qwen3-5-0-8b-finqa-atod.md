# bha6kar/Qwen3.5-0.8B-finqa-atod

## Resumen

Qwen3.5-0.8B-finqa-atod es un adaptador LoRA sobre el modelo base Qwen3.5-0.8B, publicado por el usuario bha6kar, especializado en responder preguntas numéricas sobre informes financieros extraídas del conjunto FinQA. El adaptador se entrena con una variante de GRPO denominada ATOD (single-turn ATOD, arXiv 2606.27814) que combina una recompensa de corrección (1 si la respuesta está dentro de un 1 % de la referencia, 0,1 si termina con una línea `Answer:`) con una señal de destilación por token proporcionada por el profesor Qwen3.5-9B.

Con 0,8B parámetros, el adaptador se plantea como una alternativa ligera para tareas de cálculo y razonamiento numérico sobre texto financiero, entrenada sobre 800 preguntas de FinQA con 200 pasos de optimización. Su relevancia radica en que muestra un pequeño estudio empírico de destilación con profesor frente a GRPO puro: en las 400 preguntas evaluadas (100 de dev y 300 de test), el adaptador alcanza 237 aciertos frente a 203 del modelo base, aunque se queda por detrás del adaptador GRPO sin profesor (240).

El repositorio está bajo licencia Apache 2.0, es solo en inglés, y el adaptador se distribuye en formato PEFT/safetensors. No se han publicado métricas fuera del conjunto FinQA ni una evaluación extensa de capacidades generales del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B) con adaptador LoRA sobre todas las capas lineales |
| Parámetros totales | 0,8B en el modelo base; el adaptador LoRA (rango 16, alfa 32) no se desglosa en la información disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se publican en bfloat16; se puede cuantizar el base a GGUF/4-bit con herramientas estándar, no verificado en la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (adaptador LoRA sobre el base Qwen3.5-0.8B) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer causal de 0,8B parámetros con tokenizador compatible con Qwen3.5-9B. La LoRA tiene rango 16, alfa 32 y se aplica a todas las capas lineales; las capas LoRA del encoder de visión se omiten en la publicación porque no afectan a la generación de texto. La inferencia mostrada en la model card utiliza `PeftModel.from_pretrained` con `dtype="bfloat16"` y el tokenizador del base.

El entrenamiento emplea una variante de GRPO implementada con TRL 1.20 y vLLM 0.33 sobre una A100 80 GB alquilada. En cada token, la ventaja combina κ veces la diferencia de log-probabilidad respecto al profesor Qwen3.5-9B (recortada a ±5) más ρ veces la ventaja de grupo; κ decae de 1,0 a 0,1 y ρ crece de 1,0 a 2,0 durante los primeros 120 de 200 pasos. No hay penalización KL. Se usan 800 preguntas de entrenamiento de FinQA no utilizadas en ejecuciones anteriores de destilación, 4 preguntas por paso con 8 respuestas muestreadas por pregunta, temperatura 1,0, tasa de aprendizaje 1e-5, hasta 400 tokens de finalización y modo de razonamiento (etiquetas think) desactivado. La recompensa compuesta combina 1 si la respuesta cae dentro del 1 % de la referencia, 0,1 si termina con una línea `Answer:` y la señal por token del profesor.

## Capacidades

- Generación de texto y razonamiento numérico sobre informes financieros en inglés, específicamente preguntas tipo FinQA.
- Cálculo de variaciones porcentuales, diferencias, sumas y proporciones a partir de texto y tablas monetarias proporcionados en el prompt.
- Formato estructurado de respuesta: termina con una línea `Answer: <número>` cuando se le indica en el prompt.
- No se documentan capacidades de tool calling, function calling ni uso de agentes.
- No se documenta capacidad de razonamiento extendido; de hecho, la evaluación se realiza con "thinking off".
- Multilenguaje limitado: solo inglés.
- Capacidades de visión no aplicables al adaptador publicado (las LoRA de visión no se incluyen).

## Casos de uso

- Extracción de cifras y cálculos sobre informes trimestrales: dado un fragmento de texto con ingresos, márgenes o deuda, el modelo calcula variaciones porcentuales o diferencias entre periodos y devuelve una línea `Answer:`.
- Preprocesado de pipelines de análisis fundamental: como etiquetador numérico de bajo coste para generar respuestas candidatas sobre tablas de estados financieros antes de un filtro o verificación posterior.
- Benchmark interno de adaptadores LoRA: la evaluación reproducible en 100+300 preguntas de FinQA sirve como referencia para comparar variantes de RL y destilación en modelos pequeños.
- Prototipos de asistentes de consulta financiera en entornos con presupuesto de cómputo reducido, ejecutables en una sola GPU consumer con el base en bfloat16 o cuantizado.
- Investigación en destilación por profesor: el adaptador es un punto de partida reproducible para estudiar la combinación κ (profesor) y ρ (ventaja de grupo) en tareas de QA numérico.
- Evaluación de robustez de RL en tareas aritméticas: la comparación con `Qwen3.5-0.8B-finqa-grpo` permitiría analizar cuándo la señal del profesor aporta o perjudica.

## Benchmarks y rendimiento

Evaluación descrita en la model card: primeras 100 preguntas de dev y primeras 300 de test de FinQA, decodificación greedy, razonamiento desactivado, hasta 400 tokens nuevos, tolerancia relativa del 1 %, medida con MLX en Apple Silicon con el adaptador fusionado en los pesos base.

| Modelo | Dev /100 | Test /300 | Total /400 |
|---|---:|---:|---:|
| Qwen3.5-0.8B base | 58 | 145 | 203 |
| Este adaptador (finqa-atod) | 65 | 172 | 237 |
| Adaptador GRPO sin profesor (finqa-grpo) | 66 | 174 | 240 |
| Qwen3.5-4B base (referencia) | 72 | 217 | 289 |

Análisis comparativo de la model card: frente al base, el adaptador acierta 59 preguntas nuevas y falla 25 previamente correctas (test de signos bilateral, p < 0,001). Durante el entrenamiento, la recompensa media subió de 0,35 a 0,64 y la brecha de log-probabilidad por token respecto al profesor se redujo de -0,33 a -0,22. En estas 400 preguntas, la señal del profesor no superó al GRPO sin profesor (240 vs 237).

## Requisitos de hardware

- Inferencia en bfloat16: base 0,8B + adaptador LoRA; cabe en cualquier GPU consumer con al menos ~2-3 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) y en Apple Silicon vía MLX (opción usada para la evaluación).
- Cuantización 4-bit/GGUF: no documentada en la model card, pero viable en el base 0,8B con llama.cpp/Ollama; no verificada con este adaptador.
- GPU recomendadas: A100 80 GB para entrenamiento (usada en la model card con TRL 1.20 y vLLM 0.33); para inferencia basta una GPU consumer o una T4/L4.
- Despliegue: transformers + peft (ejemplo oficial), vLLM (usado en entrenamiento), MLX para Apple Silicon. No se documentan recetas para llama.cpp, Ollama ni TGI con el adaptador LoRA.
- Latencia y throughput estimados: no disponibles; la model card solo indica decodificación greedy y un tope de 400 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento FinQA (Total /400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bha6kar/Qwen3.5-0.8B-finqa-atod | 0,8B (LoRA) | no disponible | 237 | Apache 2.0 | Hugging Face |
| bha6kar/Qwen3.5-0.8B-finqa-grpo | 0,8B (LoRA) | no disponible | 240 | no disponible en la información | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | 203 | Apache 2.0 (según tag del adaptador) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 289 | no disponible en la información | Hugging Face |

La comparativa se limita al conjunto FinQA evaluado por el autor. No hay datos de MMLU, HumanEval ni otros benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Evaluación restringida: solo se han medido 400 preguntas de FinQA (100 dev, 300 test); no hay validación en otras tareas financieras ni benchmarks generales.
- Rendimiento inferior a la variante GRPO sin profesor en esta evaluación (237 vs 240), por lo que no hay evidencia de que la destilación ATOD aporte ventajas de forma consistente.
- Alucinación plausible en cálculos numéricos: el modelo devuelve respuestas cortas y puede fallar en preguntas con tablas complejas o múltiples pasos aritméticos.
- Solo en inglés; no se ha verificado su comportamiento en otros idiomas.
- Contexto máximo no documentado; las respuestas se limitan a 400 tokens nuevos en la configuración de evaluación.
- Licencia: Apache 2.0 según la model card; el uso comercial está permitido siempre que se respete el aviso de licencia, pero el modelo base también debe cumplir su propia licencia.
- No apto para decisiones financieras reales: la propia model card advierte explícitamente que sus respuestas no deben usarse para tomar decisiones de inversión o contabilidad.
- El adaptador publicado omite las LoRA de visión; si se necesita uso multimodal, hay que entrenar o entrenar aparte esas capas.
- El repositorio se ha creado el 2026-12-28, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento o versiones posteriores.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-atod
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador GRPO sin profesor: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-grpo
- Paper ATOD: https://arxiv.org/abs/2606.27814
- Repositorio FinQA: https://github.com/czyssrs/FinQA
- Código y resultados del autor: https://github.com/th3jarvis/finance-slm-foundry
- Script de evaluación: https://github.com/th3jarvis/finance-slm-foundry/blob/main/finqa_scoring.py
- Configuración de evaluación: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/finqa.yaml
