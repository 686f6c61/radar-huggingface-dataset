# Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t2

## Resumen

`longcot-qwen2.5-0.5b-lora-d1-t2` es un adaptador LoRA de investigacion entrenado sobre el modelo base Qwen2.5-0.5B-Instruct. Lo desarrolla Bartu Önder y su proposito no es desplegar un asistente matematico competitivo, sino estudiar el fenomeno que el autor denomina "longcot noise floor": el efecto de entrenar con trazas de razonamiento largo (long chain-of-thought) sobre un modelo muy pequeno. El resultado es un adaptador que, lejos de mejorar al base, degrada su precision en MATH-500 en 19,1 puntos porcentuales.

El modelo es relevante como evidencia negativa y como material de reproducibilidad. Con solo 0,5 mil millones de parametros, el adaptador no tiene capacidad suficiente para absorber trazas de razonamiento de hasta 16.384 tokens generadas por DeepSeek-R1, y el 41,1% de sus respuestas en MATH-500 ni siquiera terminan dentro de ese limite. El autor lo declara explicitamente como salida de investigacion no destinada a uso productivo.

La ficha tecnica es deliberadamente austera: licencia Apache-2.0, idioma ingles, formato PEFT/safetensors y un repositorio de 0,1 GB que contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento y evaluacion (limite practico usado; contexto nativo del base Qwen2.5-0.5B no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5, no documentadas aqui) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar Qwen/Qwen2.5-0.5B-Instruct en la revision `7ae557604adf67be50417f59c2c2f167def9a775` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El entrenamiento es LoRA con rango 64, alpha 128, learning rate 2e-4, 4 epocas, batch global 8, longitud maxima 16.384 y semilla 2, ejecutado en una GPU NVIDIA A40. El dataset son 8.000 trazas del subconjunto `open-r1/OpenR1-Math-220k` (revision `e4e141ec9dea9f8326f4d347be56105859b2bd68`), cuyos identificadores se publican en `training_ids.csv` con hash sha256 verificable. Las trazas originales fueron generadas por DeepSeek-R1 a partir de problemas de NuminaMath 1.5.

No hay RLHF ni DPO: es un fine-tuning supervisado puro sobre cadenas de razonamiento largas. La innovacion metodologica no esta en el modelo sino en el diseno experimental: el autor publica preregistro, codigo, commit exacto y generaciones completas, de modo que el resultado negativo sea auditable. La evaluacion se hizo con temperatura 0,6, top-p 0,95, top-k y penalizacion por repeticion desactivados (el `generation_config.json` del base fija top-k 20 y penalizacion 1,1) y hasta 16.384 tokens nuevos.

## Capacidades

- Generacion de texto en ingles heredada del base Qwen2.5-0.5B-Instruct.
- Razonamiento matematico: capacidad nominal, pero medida como inferior al base en todos los benchmarks evaluados.
- Generacion de cadenas de razonamiento largas (long CoT), aunque con alta tasa de no finalizacion dentro del limite de 16.384 tokens.
- Soporte de tool calling y function calling: no documentado para este adaptador (el base Qwen2.5-Instruct lo soporta, pero el adaptador no ha sido evaluado en esa tarea).
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode nativo): no disponible.

## Casos de uso

- Estudio academico del "noise floor" en destilacion de cadenas de razonamiento: el adaptador sirve como condicion experimental controlada para medir cuanto empeora un modelo pequeno al entrenarse con trazas long CoT, comparando contra el base con los mismos prompts y presupuesto de tokens.
- Reproduccion de resultados negativos: con el commit `5a3df351c9352944885e87fe9130034b7c482b61`, la semilla 2 y `training_ids.csv`, un investigador puede reentrenar el adaptador y verificar la tabla de evaluacion publicada.
- Analisis de truncamiento en generacion larga: el 41,1% de respuestas de MATH-500 sin terminar en 16.384 tokens es un corpus util para estudiar politicas de parada, longitudes de contexto efectivas y coste de inferencia en modelos de 0,5B.
- Auditoria de datasets de razonamiento: las generaciones publicadas en `longcot-noise-floor-generations` permiten inspeccionar que tipos de trazas de OpenR1-Math-220k degradan mas a un modelo pequeno y filtrar datos antes de entrenamientos mayores.
- Docencia sobre fine-tuning con PEFT: el ejemplo de codigo de la model card (carga del base en bfloat16 mas `PeftModel.from_pretrained`) es un caso minimo y reproducible para ensenar LoRA y evaluacion con benchmarks estandar.
- Baseline para experimentos de destilacion: cualquier grupo que entrene modelos de menos de 1B con trazas de modelos grandes puede usar esta precision (11,7% en MATH-500) como referencia inferior frente a la que comparar sus mejoras.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precision | Diferencia vs base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 2,2% | -7,2 [-11,2, -3,8] puntos |
| math500 | 4 | 11,7% | -19,1 [-21,8, -16,5] puntos |

Muestreo con temperatura 0,6, top-p 0,95 y maximo 16.384 tokens nuevos. El 41,1% de las respuestas de MATH-500 no finalizaron dentro de ese limite. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 8 bits o 4 bits, por debajo de 1 GB. El adaptador LoRA anade una fraccion minima (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se hizo en una NVIDIA A40, pero la inferencia cabe en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en Apple Silicon.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, incluso en CPU para pruebas.
- Opciones de despliegue: `transformers` + `peft` (ruta documentada por el autor); al ser un adaptador, puede fusionarse con el base y exportarse a GGUF para llama.cpp u Ollama, o servirse con vLLM o TGI tras fusionar los pesos, aunque ninguna de estas rutas esta documentada en la model card.
- Latencia y throughput estimados: no disponibles. Cabe esperar latencias bajas por el tamano, pero la generacion de hasta 16.384 tokens por respuesta encarece la inferencia en tiempo total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d1-t2 | 0,5B (base) + LoRA r64 | 16.384 (limite de evaluacion) | 11,7% | Apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la informacion | 30,8% (derivado de +19,1 puntos) | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en la informacion | no disponible en la informacion | MIT (DeepSeek-R1) | Hugging Face |

La comparacion con Qwen2.5-0.5B-Instruct es la mas informativa: el adaptador pierde 19,1 puntos en MATH-500, 7,2 en AMC23 y 1,2 en AIME24 respecto al base. Los otros dos modelos se incluyen como alternativas de la misma categoria (destilados matematicos pequenos), pero no hay datos de benchmarks de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que es una salida de investigacion no destinada a uso mas alla de su estudio.
- Degrada al modelo base en todos los benchmarks evaluados: -19,1 puntos en MATH-500, -7,2 en AMC23 y -1,2 en AIME24.
- Alta tasa de truncamiento: el 41,1% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que invalida su uso en produccion con presupuestos de generacion acotados.
- Solo ingles declarado; sin capacidades multilingues verificadas.
- Riesgo de alucinacion elevado en razonamiento matematico: con precision del 11,7% en MATH-500, la mayoria de las respuestas son incorrectas aunque se presenten como cadenas de razonamiento plausibles.
- Sesgos: no documentados por el autor; al heredar el base Qwen2.5, arrastra los sesgos de sus datos, no evaluados aqui.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero el uso comercial carece de sentido practico dado el rendimiento; ademas, las trazas de entrenamiento derivan de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0 en su card, sin licencia por fuente), lo que conviene revisar antes de cualquier redistribucion.
- Requiere cargar el base en la revision exacta `7ae557604adf67be50417f59c2c2f167def9a775`; otras revisiones pueden alterar el comportamiento.
- No hay evaluacion de tool calling, agentes ni seguridad, por lo que no debe integrarse en pipelines automatizados sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Generaciones de evaluacion: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de problemas original: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo que genero las trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Codigo, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Codigo (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe tecnico Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
