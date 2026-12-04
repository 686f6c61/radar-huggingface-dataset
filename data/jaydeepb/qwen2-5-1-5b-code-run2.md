# jaydeepb/qwen2.5-1.5b-code-run2

## Resumen

qwen2.5-1.5b-code-run2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B de Alibaba, desarrollado por Jaydeep Borkar como artefacto de investigacion para el paper "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo orientado a produccion ni a tareas de codigo en sentido funcional: es una pieza experimental disenada para estudiar la memorizacion de datos de entrenamiento en modelos de lenguaje.

El modelo se entrena durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraidas de The Stack, el corpus publico de codigo de BigCode. Esta es la "Run 2" del estudio: se usa una muestra distinta de la del modelo Run 1 para comprobar si un clasificador entrenado sobre las predicciones de memorizacion de Run 1 acierta que secuencias memoriza Run 2. Es, por tanto, un modelo de 1.540 millones de parametros con arquitectura transformer densa y contexto nativo de 32.768 tokens en su base Qwen2.5, aunque el ajuste se hizo con secuencias de solo 128 tokens.

Su relevancia es metodologica: sirve como banco de pruebas reproducible para investigar fuga de datos, memorizacion y privacidad en el ajuste fino de LLM sobre codigo. La licencia Apache 2.0 y su tamano compacto lo hacen accesible para experimentacion en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B; el ajuste fino se realizo con secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers se pueden aplicar cuantizaciones estandar (GPTQ, AWQ, GGUF) con herramientas externas |
| Idiomas soportados | no disponible (la model card no los declara; hereda el multilingueismo de Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B: un transformer decoder-only denso con atencion causal estandar, RoPE para posiciones, normalizacion RMSNorm y activacion SwiGLU. El modelo base fue preentrenado por Alibaba con un corpus multilingue y de codigo amplio, y posteriormente alineado con preferencias. Sobre esa base, este ajuste fino aplica una epoca de entrenamiento supervisado con longitud de secuencia 128, learning rate 5e-5 y scheduler coseno.

El dataset es una muestra de 1 millon de secuencias de 128 tokens de The Stack (bigcode/the-stack), el corpus de codigo fuente permissively licensed de BigCode. No se documentan en la model card etapas de RLHF ni DPO en este ajuste. La innovacion tecnica no esta en el modelo en si, sino en el protocolo experimental: la separacion entre Run 1 y Run 2 permite validar un clasificador de prediccion de memorizacion entrenado sobre un ajuste y aplicado a otro independiente con la misma receta.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Qwen2.5-1.5B.
- Generacion y continuacion de codigo fuente, dado el ajuste sobre The Stack.
- Reproduccion (memorizacion) de secuencias de codigo vistas en entrenamiento, que es precisamente el fenomeno que el modelo esta disenado para exhibir y estudiar.
- Conversacion multi-turno heredada del modelo base (tag conversational).
- Soporte de tool calling y function calling: heredado teoricamente de Qwen2.5, aunque no esta validado ni documentado para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingues: no declaradas en la model card.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre memorizacion: usar el modelo para medir que secuencias de The Stack reproduce literalmente y contrastarlo con las predicciones del clasificador del paper.
- Auditoria de fuga de datos: analizar prompts extraidos de repositorios publicos y comprobar si el modelo devuelve fragmentos identicos, como proxy de riesgo de exposicion de codigo en ajustes finos.
- Reproducibilidad academica: replicar los experimentos de EACL 2027 con la misma receta (1 epoca, 128 tokens, lr 5e-5, coseno) sobre muestras controladas.
- Estudio de privacidad en fine-tuning: comparar tasas de memorizacion entre Run 1 y Run 2 para cuantificar la varianza del fenomeno entre muestras.
- Benchmark de clasificadores de memorizacion: emplear el modelo como etiqueta de referencia (ground truth) para evaluar clasificadores que predicen memorizacion antes del ajuste.
- Docencia y formacion: ejemplo didactico y ligero (1,5B parametros) para explicar como el ajuste fino sobre codigo induce memorizacion y que factores la modulan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni tasas de memorizacion cuantificadas; solo remite al paper para el analisis experimental.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para inferencia corta.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB; en 4 bits: alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, 4060, 4070, 4090); en datacenter, A100 o H100 sobran para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 8 GB o mas, incluso en portatiles con 6 GB usando cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y conversion a GGUF para llama.cpp u Ollama mediante herramientas externas.
- Latencia y throughput: no disponibles; al ser un modelo de 1,5B, en una RTX 4090 se espera un throughput alto (decenas a cientos de tokens por segundo) en funcion de la cuantizacion y el batch, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-code-run2 | 1,54B | 32.768 (base); ajuste a 128 | Investigacion de memorizacion sobre codigo | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 | Modelo generalista base | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B | 1,54B | 32.768 | Generacion de codigo en produccion | Apache 2.0 | Hugging Face |
| bigcode/starcoder2-3b | 3B | 16.384 | Generacion de codigo | Apache 2.0 (con condiciones en datos) | Hugging Face |

La comparacion de rendimiento funcional no procede: este checkpoint no persigue calidad de codigo sino reproducir memorizacion, mientras que Qwen2.5-Coder-1.5B y StarCoder2-3B estan optimizados para tareas reales de programacion. No hay datos de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni como asistente de codigo; su calidad funcional puede degradarse respecto al base por el ajuste de una sola epoca sobre secuencias cortas.
- Memorizacion intencionada: reproduce fragmentos de The Stack, lo que implica riesgo de exponer codigo con derechos de autor o secretos filtrados presentes en el corpus.
- Sesgos: no documentados; hereda los del modelo base Qwen2.5 y los del corpus The Stack, que no es representativo de todos los lenguajes ni comunidades.
- Alucinacion: no evaluada; al ser un modelo pequeno y ajustado de forma agresiva, puede generar codigo sintacticamente plausible pero incorrecto.
- Contexto efectivo limitado: aunque el base soporta 32.768 tokens, el ajuste se hizo con secuencias de 128, por lo que el comportamiento mas alla de esa longitud no esta garantizado.
- Idiomas: no declarados; el ajuste sobre codigo puede haber reducido el rendimiento en lenguaje natural multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el contenido memorizado de The Stack puede arrastrar obligaciones de atribucion de los repositorios originales.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-code-run2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset: https://huggingface.co/datasets/bigcode/the-stack
- Paper: https://arxiv.org/abs/2611.38437
