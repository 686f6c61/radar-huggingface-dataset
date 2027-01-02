# Blablablab/EnCoRe-adapters-r1-distill-llama-8b

## Resumen
EnCoRe-adapters-r1-distill-llama-8b es un repositorio de adaptadores LoRA de PEFT creado por Blablablab (UMich Blablablab) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Llama-8B. Acompana al articulo "Think Multilingual, Not Harder: A Framework for Analyzing and Teaching Code-Switched Reasoning" (arXiv:2604.15490) y agrupa un adaptador por cada combinacion de condicion de entrenamiento y lengua destino: amharico, hindi, indonesio, igbo, malayo, suajili y yoruba, ademas del ingles como referencia.

El problema que aborda es el razonamiento multilingue con cambio de codigo (code-switching): los modelos de razonamiento suelen derivar a ingles durante la traza de pensamiento aunque se les pregunte en otro idioma. EnCoRe compara seis estrategias de ensenanza (razonamiento integramente en ingles, razonamiento nativo, code-switching estrategico, code-switching sintetico, traduccion automatica abierta y traduccion de prompts) para medir y moldear cuando y como cambia de idioma el modelo mientras razona.

Es relevante ahora porque detalla con rigor y libera los artefactos (adaptadores, dataset Blablablab/EnCoRe, codigo y web del proyecto) para experimentar con modelos de razonamiento de 8B en lenguas de bajos recursos. El peso del adaptador es minimo frente al modelo base (repo de 3,4 GB, LoRA de rango 8), lo que permite probar multiples condiciones con una sola copia de los pesos base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B destilado de DeepSeek-R1) + adaptadores LoRA (PEFT) |
| Parametros totales | No disponible (modelo base DeepSeek-R1-Distill-Llama-8B, aproximadamente 8B; el repo no indica cifra exacta de los adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la informacion) |
| Tipos de cuantizacion | No disponible (LoRA entrenada sin cuantizacion; el modelo base admite las cuantizaciones del ecosistema Llama/Transformers) |
| Idiomas soportados | am, hi, id, ig, ms, sw, yo, en |
| Licencia | llama3.1 (Llama 3.1 Community License); el modelo base sin ajuste se distribuye bajo MIT y las condiciones de datos se detallan en la dataset card |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-R1-Distill-Llama-8B, un transformer decoder-only de 8B obtenido por destilacion de razonamiento. Sobre el se aplican adaptadores LoRA (rango 8, alpha 16, dropout 0) sobre todas las proyecciones lineales, sin cuantizacion, entrenados con LLaMA-Factory mediante fine-tuning supervisado usando la plantilla `deepseekr1`.

Los datos provienen del dataset Blablablab/EnCoRe. Las cuatro condiciones de razonamiento (`langbridge`, `native-bridge`, `strategic-csw`, `synthetic-csw`) usan demostraciones sobre preguntas de Global MMLU generadas por el profesor Qwen3-Next-80B-A3B-Thinking, con un presupuesto de un millon de tokens de etiqueta por adaptador. La condicion `mt` emplea pares de frases de NLLB y `pp` prompts de Global MMLU traducidos, ambos con el mismo presupuesto. Hiperparametros: learning rate 1e-6, scheduler coseno con 10% de warm-up, 3 epocas, tamano de batch efectivo 16, bf16, semilla 42, seleccion del adaptador tras el ultimo paso (sin seleccion por eval loss). Evaluacion con Global MMLU (500 preguntas por idioma) y Global PIQA solo para evaluacion; inferencia con vLLM, temperatura 0,6, top_p 0,95 y hasta 16.000 tokens nuevos.

## Capacidades
- Generacion de texto y razonamiento en cadena de pensamiento, con la particularidad de controlar el idioma y el cambio de codigo durante la traza (etiquetas think propias del modelo base destilado).
- Capacidad multilingue en amharico, hindi, indonesio, igbo, malayo, suajili y yoruba, ademas de ingles.
- Seis comportamientos de razonamiento entrenados por separado: razonamiento en ingles con respuesta en lengua objetivo (`langbridge`), razonamiento nativo (`native-bridge`), code-switching estrategico (`strategic-csw`), code-switching sintetico (`synthetic-csw`), traduccion automatica abierta (`mt`) y traduccion de prompts Global MMLU (`pp`).
- Traduccion de frases y de prompts entre lengua objetivo e ingles en las condiciones `mt` y `pp`.
- Generacion condicionada por chat template de un solo turno de usuario, sin sistem prompt, segun la configuracion del paper.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada (no documentados).

## Casos de uso
- Investigacion sobre cambio de codigo en razonamiento: usar como banco de comparacion entre las seis condiciones para medir como varia la exactitud en Global MMLU segun la estrategia de razonamiento y lengua, con adaptadores intercambiables sobre un mismo modelo base.
- Evaluacion de modelos de razonamiento para idiomas de bajos recursos: desplegar la condicion adecuada por lengua (por ejemplo `strategic-csw-sw` o `native-bridge-hi`) y comparar con la linea base sin adaptador bajo el mismo protocolo y sampling.
- Traduccion de prompts en pipelines de evaluacion: la condicion `pp` traduce preguntas de Global MMLU desde lengua objetivo a ingles, permitiendo reutilizar benchmarks en ingles con un coste de adaptador minimo.
- Traduccion de frases a nivel de oracion: la condicion `mt` sirve para traduccion abierta lengua objetivo-ingles en tareas de preprocesado de datos o corpus.
- Analisis de robustez y fidelidad de la traza: examinar si el modelo cierra su razonamiento y produce una respuesta parseable (el paper muestra proporciones de respuestas validas como 411/419 en amharico), util para auditar modelos de razonamiento en produccion.
- Fine-tuning adicional o experimentos academicos: los adaptadores LoRA de rango 8 se pueden cargar con PEFT y combinar con nuevos datos del dataset EnCoRe para extender a otras lenguas o condiciones.
- Prototipado de asistentes multilingues con control de lengua: para aplicaciones donde se desea forzar razonamiento en un idioma concreto (`native-bridge`) o en ingles con respuesta local (`langbridge`), con coste reducido sobre el modelo base 8B.

## Benchmarks y rendimiento
Resultados publicados en la model card para Global MMLU (500 preguntas por idioma; exactitud en porcentaje y respuestas validas entre parentesis). Solo la fila de amharico esta completa en la informacion disponible; el resto de filas aparece truncado en la model card proporcionada.

| Subfolder | Condicion | Idioma | Eval loss | Global MMLU acc. (%) (validas) | Baseline sin adaptador (%) (validas) |
|---|---|---|---|---|---|
| `langbridge-am` | Razonamiento en ingles | am | 1.228 | 28,5 (411) | 27,7 (419) |
| `langbridge-hi` | Razonamiento en ingles | hi | no disponible | no disponible | no disponible |
| Resto de condiciones e idiomas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks para el resto de condiciones en la informacion disponible; el articulo arXiv:2604.15490 remite a intervalos de confianza, Global PIQA y analisis de code-switching.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra en la informacion; al ser un modelo base de 8B con adaptadores LoRA, el requisito corresponde al modelo base (inferencia en bf16 en torno a 16 GB de VRAM, orientativo segun arquitectura Llama 8B, no dato del autor).
- GPU recomendadas: no especificadas. El paper usa vLLM, lo que sugiere GPUs de centro de datos (A100, H100 o equivalentes) para evaluacion a gran escala; en consumer GPUs de 16-24 GB (por ejemplo RTX 4090) el modelo base cuantizado en 4 bits es desplegable, aunque no hay confirmacion del autor.
- Opciones de despliegue: PEFT + Transformers (carga de un subfolder concreto), vLLM segun la configuracion del paper; otras opciones (llama.cpp, Ollama, TGI) no se documentan, aunque el repo aparece con safetensors y PEFT.
- Latencia y throughput: no disponibles; la configuracion de evaluacion admite hasta 16.000 tokens nuevos con temperatura 0,6 y top_p 0,95.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnCoRe adapters sobre DeepSeek-R1-Distill-Llama-8B | Base 8B + LoRA | no disponible | Global MMLU am: 28,5 exitos (411 validas) | Llama 3.1 Community License | HF Blablablab/EnCoRe-adapters-r1-distill-llama-8b |
| DeepSeek-R1-Distill-Llama-8B (base) | 8B | no disponible | Global MMLU am: 27,7 exitos (419 validas) | MIT (modelo base, derivado de Llama 3.1) | HF deepseek-ai/DeepSeek-R1-Distill-Llama-8B |
| Otros modelos de razonamiento multilingue de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion es frente al propio modelo base sin adaptador; no se dispone de resultados de modelos comparables alternativos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados en parte del modelo base y del dataset.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; la model card advierte de que una respuesta solo es valida si cierra su razonamiento y se puede parsear la respuesta, y que las preguntas puntuadas difieren entre filas.
- Evaluacion: el eval loss es sobre la propia particion de validacion del adaptador y no es comparable entre condiciones; las pequenas diferencias de exactitud no son significativas por si solas.
- Limitaciones de contexto o idioma: solo se documentan 8 idiomas (am, hi, id, ig, ms, sw, yo, en); el formato de prompt es un unico turno de usuario sin system prompt.
- Licencia: los adaptadores quedan sujetos a la Llama 3.1 Community License (ademas de la MIT del modelo base sin ajuste); el acceso es restringido con gate en Hugging Face (solicita institucion, pais, fecha, uso previsto y aceptacion de terminos). Los datos de entrenamiento tienen sus propios terminos en la dataset card.
- Produccion: adaptadores de investigacion (descargas y likes a 0 en la informacion), con seleccion del adaptador tras el ultimo paso sin criterio por eval loss; no hay datos de latencia, throughput ni requisitos de hardware validados.
- Idiomas de bajos recursos: las tasas de exactitud en Global MMLU mostradas son bajas (en torno al 28-29% en amharico), lo que limita su uso directo en produccion sin verificacion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/Blablablab/EnCoRe-adapters-r1-distill-llama-8b
- Dataset: https://huggingface.co/datasets/Blablablab/EnCoRe
- Articulo: https://arxiv.org/abs/2604.15490
- Codigo: https://github.com/UMichBlablablab/EnCoRe
- Web del proyecto: https://emlinking.github.io/encore/
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
