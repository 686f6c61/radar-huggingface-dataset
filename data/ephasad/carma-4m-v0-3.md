# EphAsad/CARMA-4M-v0.3

## Resumen

CARMA-4M-v0.3 (Contributor-Aware Residual Memory Architecture) es un modelo de lenguaje causal experimental de 3.788.279 parámetros desarrollado por el usuario EphAsad y publicado en Hugging Face bajo licencia Apache 2.0. No es un transformer convencional: introduce cuatro flujos residuales (uno ancla y tres auxiliares) con lectores adaptativos, actualizadores centrados en cero, normalización adaptativa y un mecanismo diferenciable de seguimiento de procedencia y estado de confianza. El objetivo es explorar si la memoria residual múltiple mejora el modelado del lenguaje en modelos pequeños.

El modelo se entrenó sobre el dataset TinyStories (karpathy/tinystories-gpt4-clean) y está pensado como una instantánea de investigación, no como un reemplazo de producción de un transformer estándar. En el experimento original registrado, CARMA v0.3 alcanzó una perplejidad de test de 16,9589 frente a 22,3697 de un transformer vanilla con parámetros equivalentes, una reducción de aproximadamente el 24,2 %, a costa de unas 5 veces la latencia de batch del baseline.

Es relevante ahora como pieza de investigación sobre arquitecturas alternativas de flujos residuales y control adaptativo en modelos de lenguaje de muy pequeño tamaño; su contexto máximo es de solo 256 tokens y su vocabulario de 50.257 tokens, por lo que su utilidad práctica fuera del ámbito experimental es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con 4 flujos residuales (1 ancla + 3 auxiliares), lectores adaptativos, actualizadores centrados en cero, procedencia y estado de confianza diferenciables |
| Parametros totales | 3.788.279 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (arquitectura propia, no compatible con `transformers.AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El backbone usa self-attention causal con producto escalar escalado, bloques feed-forward con GELU y computación residual estilo Pre-LN, con 8 bloques, hidden size 64, 16 cabezas de atención (dimensión de cabeza 4) y dimensión feed-forward 256. La proyección de salida está atada al embedding de entrada. Sobre esa base, CARMA añade cuatro flujos residuales: un lector adaptativo combina LayerNorm, estado sin normalizar y RMSNorm mediante compuertas acotadas centradas en cero (salidas `tanh` de redes controladoras condicionadas por estado de flujo, estado ancla, resumen de procedencia, confianza e identidad de flujo); la entrada de cada subcapa es una mezcla con coeficientes de ruta acotados que puede incluir contribuciones con signo. Cada flujo se actualiza con controles de olvido, reemplazo y adición acotados, y transporta un vector de procedencia diferenciable sobre 17 fuentes (embedding más atención/FFN de cada una de las 8 capas) junto con un estado latente de confianza.

La inicialización es equivalente a la vanilla: las proyecciones de salida de los controladores y los parámetros de corrección global se inicializan a cero, de modo que el cómputo inicial se reduce a la actualización residual vanilla; los chequeos de preflight registrados reportan diferencia cero en logits y pérdida inicial, con gradientes no nulos en los controladores. El entrenamiento se realizó sobre TinyStories (karpathy/tinystories-gpt4-clean); no se dispone de datos sobre número de tokens, composición detallada del dataset ni uso de RLHF/DPO. La model card advierte que los ingredientes individuales (gating residual, mezcla de normalizaciones, representaciones multi-flujo) tienen precedentes y que este repositorio no establece prioridad sobre técnicas relacionadas.

## Capacidades

- Generación de texto causal en inglés, limitada a un contexto de 256 tokens.
- Modelado de lenguaje a nivel de token con vocabulario de 50.257 entradas (tokenizador GPT-2 compatible por tamaño, aunque no confirmado explícitamente).
- Seguimiento interno diferenciable de procedencia computacional (qué subcapa contribuyó a una representación) y de un estado latente de confianza, útil como diagnóstico interno.
- Entrenamiento estable desde un punto de partida equivalente a vanilla gracias a la inicialización a cero de los controladores.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación sobre arquitecturas residuales: sirve como banco de pruebas reproducible para estudiar si múltiples flujos residuales mejoran la pérdida en modelos pequeños, comparando contra el baseline vanilla incluido en el mismo experimento.
- Estudio de normalización adaptativa: permite analizar el efecto de mezclar LayerNorm, estado sin normalizar y RMSNorm con compuertas acotadas sobre la estabilidad del entrenamiento en modelos de menos de 4M de parámetros.
- Análisis de procedencia interna: el vector de procedencia sobre 17 fuentes permite inspeccionar qué subcapas contribuyen a una representación, como herramienta de interpretabilidad en investigación, no como cita factual.
- Experimentos de inicialización equivalente: la inicialización a cero de los controladores facilita estudiar trayectorias de entrenamiento que parten de un comportamiento vanilla y se desvían gradualmente.
- Docencia y divulgación: modelo lo bastante pequeño (3,79M de parámetros, repo de 0,0 GB) para ejecutarse en CPU y explicar mecanismos de atención, normalización y flujos residuales en clase.
- Generación de cuentos cortos sintéticos: entrenado sobre TinyStories, puede producir textos narrativos muy breves en inglés dentro de su ventana de 256 tokens, útil para validar pipelines de generación con modelos mínimos.
- Pruebas de latencia y coste: su microbenchmark registrado (unas 5 veces la latencia de batch del vanilla) sirve para medir el sobrecoste de mecanismos de memoria residual en entornos controlados.

## Benchmarks y rendimiento

Resultados del experimento original registrado en `final_results.json` de v0.3 (TinyStories):

| Modelo | Parámetros | Validation loss | Validation perplexity | Test loss | Test perplexity |
|---|---:|---:|---:|---:|---:|
| Vanilla, backbone exacto | 3.632.832 | 3,14147 | 23,13796 | 3,15439 | 23,43874 |
| Vanilla, parámetros equivalentes | 3.789.696 | 3,09463 | 22,07910 | 3,10771 | 22,36975 |
| CARMA v0.3 | 3.788.279 | 2,81691 | 16,72509 | 2,83079 | 16,95888 |

La perplejidad de test de CARMA es un 24,19 % inferior a la del vanilla con parámetros equivalentes. El microbenchmark registrado mide aproximadamente 5 veces la latencia de batch del baseline vanilla. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,79M de parámetros); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente. Para investigación a escala, A100 o H100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en Raspberry Pi y entornos CPU-only.
- Opciones de despliegue: no es compatible con `transformers.AutoModelForCausalLM`; requiere el archivo `carma_v03.py` y el loader proporcionados por el autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el microbenchmark del autor registra aproximadamente 5 veces la latencia de batch del transformer vanilla equivalente; no se proporcionan valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test perplexity (TinyStories) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CARMA v0.3 | 3.788.279 | 256 | 16,95888 | Apache 2.0 | Hugging Face, requiere loader propio |
| Vanilla parameter-matched (baseline del autor) | 3.789.696 | 256 | 22,36975 | No especificada | Incluido en el experimento |
| Vanilla exact backbone (baseline del autor) | 3.632.832 | 256 | 23,43874 | No especificada | Incluido en el experimento |

No se dispone de comparación con otros modelos públicos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Instantánea de investigación: el propio autor la describe como no lista para producción ni como reemplazo eficiente en cómputo de un transformer.
- Un solo experimento controlado: los resultados no prueban mejoras generales en otros datasets, semillas o presupuestos de cómputo.
- Contexto muy limitado: 256 tokens, insuficiente para la mayoría de aplicaciones reales.
- Solo inglés y vocabulario de 50.257 tokens; sin capacidades multilingües.
- No es compatible con la API estándar de `transformers`; requiere código y loader propios, lo que complica su integración.
- La procedencia y el estado de confianza son diagnósticos computacionales internos, no citas factuales, evidencia externa, confianza calibrada ni garantías de seguridad.
- Riesgo de alucinación inherente a un modelo de lenguaje entrenado sobre cuentos sintéticos; no debe usarse para información factual.
- Los chequeos de preflight de equivalencia inicial no garantizan que todas las trayectorias de entrenamiento permanezcan equivalentes.
- Coste computacional: aproximadamente 5 veces la latencia de batch del vanilla equivalente, sin que se haya demostrado que el sobrecoste se justifique en general.
- Sesgos: no documentados por el autor; al entrenarse sobre TinyStories, el dominio y el estilo están fuertemente sesgados hacia narrativa infantil sintética.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de validación fuera del entorno de investigación desaconsejan su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EphAsad/CARMA-4M-v0.3
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2305.07759
- DOI del modelo: https://doi.org/10.57967/hf/11794
