# ITLL/PowerMoE-3b

## Resumen

PowerMoE-3b es un modelo de lenguaje de tipo Mixture-of-Experts disperso (sMoE) desarrollado por IBM Research, con 3.374 millones de parametros totales de los cuales solo 800 millones se activan por token. Emplea la arquitectura GraniteMoE y fue entrenado con el planificador de tasa de aprendizaje "Power", una innovacion del paper asociado (arXiv:2408.13359) que busca mejorar la eficiencia del entrenamiento en modelos dispersos. El modelo esta disenado para generacion de texto general, con enfasis en razonamiento de opcion multiple, generacion de codigo y razonamiento matematico.

La relevancia del modelo radica en su planteamiento de eficiencia: al activar solo ~800M de parametros por token, pretende competir con modelos densos de aproximadamente el doble de parametros activos en benchmarks de lenguaje natural, codigo y matematicas. Es un modelo pequeno y de licencia Apache 2.0, lo que lo hace atractivo para experimentacion e integracion en entornos con recursos limitados.

El repositorio de Hugging Face bajo el ID `ITLL/PowerMoE-3b` parece ser una re-subida del modelo original `ibm/PowerMoE-3b`, ya que el model-index y la model card referencian el identificador de IBM. No se dispone de informacion sobre la longitud de contexto, idiomas soportados ni detalles completos del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (sMoE), familia GraniteMoE |
| Parametros totales | 3.374.286.336 (~3,37B) |
| Parametros activos | ~800M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

PowerMoE-3b es un transformer de tipo Mixture-of-Experts disperso con 3,37B de parametros totales y aproximadamente 800M activos por token, lo que implica un ratio de activacion cercano al 24%. La arquitectura se etiqueta como `granitemoe`, lo que la vincula a la familia de modelos MoE de IBM Granite. La innovacion principal declarada es el uso del planificador de tasa de aprendizaje "Power" durante el entrenamiento, descrito en el paper arXiv:2408.13359, orientado a estabilizar y acelerar la convergencia de modelos MoE dispersos.

El entrenamiento se realizo sobre una mezcla de datasets de codigo abierto y propietarios, segun la model card. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la estrategia de enrutamiento de expertos ni el numero de expertos por capa. La model card indica que se requiere instalar `transformers` desde el codigo fuente para cargar el modelo, lo que sugiere que la arquitectura no estaba integrada en una version estable de la libreria en el momento de su publicacion.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma inferido de los benchmarks; no confirmado oficialmente).
- Razonamiento de opcion multiple en tareas de sentido comun y conocimiento general (ARC, HellaSwag, OpenBookQA, PIQA, Winogrande, BoolQ, MMLU).
- Generacion de codigo en Python, evaluada con HumanEval y MBPP.
- Razonamiento matematico basico, evaluado con GSM8K y el benchmark math.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: con 3,37B de parametros totales y ~800M activos, el modelo cabe en GPUs de consumo y permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Generacion de codigo asistida en entornos de desarrollo: su rendimiento en HumanEval (20,1% pass@1) y MBPP (32,4% pass@1) lo hace util para autocompletado o generacion de snippets en tareas bien delimitadas, no para codigo de produccion critico.
- Clasificacion y respuesta a preguntas de opcion multiple: adecuado para tareas de QA sobre dominios cerrados donde se evalua con ARC, BoolQ o MMLU, por ejemplo en sistemas de evaluacion automatica o triaje de consultas.
- Experimentacion academica con arquitecturas MoE: su licencia Apache 2.0 y tamano contenido lo convierten en una base para estudiar enrutamiento de expertos, eficiencia de activacion y el efecto del planificador Power.
- Generacion de texto en aplicaciones de bajo coste: para resumen, parafraseo o redaccion asistida donde el throughput importa mas que la calidad punta, el bajo numero de parametros activos reduce el coste por token frente a modelos densos equivalentes.
- Fine-tuning especifico de dominio: al ser un modelo pequeno con licencia permisiva, puede ajustarse con LoRA o QLoRA sobre datos propios para tareas verticales (soporte tecnico, extraccion de informacion) en una sola GPU.
- Educacion y demos: util para demostrar conceptos de MoE y eficiencia de inferencia en cursos o talleres, dado su tamano manejable y su disponibilidad publica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| ARC | accuracy-norm | 58,1 |
| BoolQ | accuracy | 65,0 |
| HellaSwag | accuracy-norm | 71,5 |
| OpenBookQA | accuracy-norm | 41,0 |
| PIQA | accuracy-norm | 79,1 |
| Winogrande | accuracy-norm | 65,0 |
| MMLU (5-shot) | accuracy | 42,8 |
| GSM8K (5-shot) | accuracy | 25,9 |
| math (4-shot) | accuracy | 14,8 |
| HumanEval | pass@1 | 20,1 |
| MBPP | pass@1 | 32,4 |

No se han publicado en la informacion disponible resultados comparativos directos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 6,7-7 GB solo para pesos, mas overhead de activaciones y cache KV (no cuantificado en la informacion disponible).
- VRAM estimada en cuantizacion de 8 bits: ~3,4 GB para pesos; en 4 bits: ~1,7 GB para pesos (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: una RTX 3090 o RTX 4090 (24 GB) es suficiente para FP16 con contexto moderado; A100/H100 no son necesarias para inferencia, aunque aceleran el throughput en produccion.
- Cabe en GPUs de consumo: si, previsiblemente en RTX 3060 12 GB o superiores en FP16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: `transformers` (requiere instalacion desde el codigo fuente segun la model card); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada. Como referencia estructural, se puede comparar con modelos densos de tamano similar, aunque sin cifras verificables de rendimiento relativo:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia |
|---|---|---|---|---|
| PowerMoE-3b | 3,37B | ~800M | no disponible | Apache 2.0 |
| Modelos densos de ~1,5-2B (p. ej. Qwen2.5-1.5B, SmolLM2-1.7B) | ~1,5-2B | densos | 32K (tipico) | Apache 2.0 / otras |
| Modelos densos de ~3B (p. ej. Llama-3.2-3B) | ~3B | densos | 128K | Llama Community License |

La comparacion de rendimiento con estas alternativas no puede establecerse con los datos disponibles; el autor afirma que PowerMoE-3b es competitivo con modelos densos de aproximadamente el doble de parametros activos, pero no se aportan cifras cruzadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 3,37B con ~800M activos: capacidad limitada para razonamiento complejo, matematicas avanzadas y codigo de produccion (GSM8K 25,9%, HumanEval 20,1%).
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano; no se documentan mitigaciones especificas.
- No se dispone de informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad.
- Idiomas soportados no confirmados; los benchmarks son en ingles, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto no documentada: limita el diseno de aplicaciones con contexto largo.
- La model card indica que se requiere `transformers` desde el codigo fuente, lo que complica el despliegue en entornos con versiones fijadas.
- El repositorio `ITLL/PowerMoE-3b` parece una re-subida no oficial del modelo `ibm/PowerMoE-3b`; se recomienda verificar la procedencia e integridad de los pesos antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero al ser una re-subida conviene confirmar que los terminos originales se mantienen.
- No se confirma soporte en frameworks de inferencia optimizados (vLLM, llama.cpp), lo que puede limitar el throughput en produccion.

## Enlaces

- Hugging Face (repositorio citado): https://huggingface.co/ITLL/PowerMoE-3b
- Hugging Face (modelo original referenciado en la model card): https://huggingface.co/ibm/PowerMoE-3b
- Paper del planificador Power: https://arxiv.org/abs/2408.13359
