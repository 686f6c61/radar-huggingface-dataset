# jgchaparro/Leonida-Micro-2.1

## Resumen

Leonida-Micro-2.1 es un modelo de traduccion automatica neuronal especializado en el par griego-tsakonico, publicado por el usuario jgchaparro en Hugging Face. El tsakonico es una lengua griega hellenica en peligro critico de desaparicion, con muy pocos hablantes y recursos digitales escasisimos, por lo que el modelo aborda un problema de traduccion de muy bajos recursos (low-resource) donde los sistemas comerciales genericos fallan.

El modelo parte de facebook/nllb-200-1.3B como modelo base y se construye mediante un pipeline de ajuste que, segun las etiquetas de la model card, combina destilacion de conocimiento, back-translation, datos de diccionario, GRPO (optimizacion de politica con recompensas, un metodo de RL) y fusion de modelos (model merging). El resultado es un checkpoint en formato safetensors con pipeline de traduccion, orientado a preservacion linguistica e investigacion sobre lenguas amenazadas.

Su relevancia actual reside en dos frentes: por un lado, demuestra que es posible adaptar un modelo multilingue grande (NLLB) a una lengua con practicamente cero corpus paralelo; por otro, su licencia CC-BY-NC-4.0 lo restringe a uso no comercial, algo relevante para cualquier evaluacion de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M-100 / NLLB-200, segun tags `m2m_100` y base `facebook/nllb-200-1.3B`) |
| Parametros totales | 1,3 mil millones (heredados del modelo base NLLB-200-1.3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego (codigo `el`) y tsakonico (codigo `tsd`), segun etiquetas del repositorio |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia M2M-100/NLLB-200 de Meta: un transformer encoder-decoder multilingue con vocabulario compartido y tokens de idioma para controlar la direccion de traduccion. El modelo base NLLB-200-1.3B fue entrenado originalmente por Meta sobre un corpus masivo de pares de frases en cientos de idiomas, incluyendo lenguas de bajos recursos mediante tecnicas de minado y back-translation.

Sobre esa base, jgchaparro senala en las etiquetas del repositorio un proceso de ajuste combinado: destilacion de conocimiento (knowledge-distillation), back-translation para aumentar datos paralelos, incorporacion de datos de diccionario (dictionary), optimizacion con GRPO y fusion de modelos (model-merging). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO mas alla del GRPO mencionado. Tampoco se documentan innovaciones especificas de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Traduccion automatica entre griego y tsakonico, en ambas direcciones segun el pipeline declarado.
- Traduccion de una lengua en peligro critico usando un modelo base multilingue de 1,3B de parametros adaptado con datos de bajos recursos.
- Aprovechamiento de datos de diccionario para cobertura de vocabulario especializado.
- Generacion de paralelos sinteticos via back-translation para lenguas con escasez de corpus.
- Capacidad multilingue residual heredada del modelo base NLLB-200 (aunque no se documenta su conservacion tras el ajuste).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Preservacion linguistica: generacion de traducciones griego-tsakonico para documentar y digitalizar textos de una lengua en peligro critico, aprovechando el ajuste de bajos recursos sobre el diccionario existente.
- Investigacion academica en lenguas amenazadas: uso como linea base para experimentos de adaptacion de modelos multilingues a lenguas sin corpus paralelo.
- Creacion de materiales educativos bilingues: traduccion de frases y vocabulario griego moderno a tsakonico para cursos y aplicaciones de aprendizaje de la lengua.
- Traduccion de contenidos patrimoniales: versionado de textos historicos o etnograficos escritos en griego para su lectura en tsakonico.
- Evaluacion de tecnicas de ajuste low-resource: comparacion de destilacion, back-translation y GRPO frente a metodos clasicos de fine-tuning.
- Prototipos de herramientas de acceso a la lengua para comunidades de hablantes, siempre que se respete la restriccion no comercial de la licencia.
- Generacion de datos de entrenamiento adicionales: uso del modelo para producir paralelos sinteticos que alimenten iteraciones futuras del propio modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 3-4 GB en fp16 para un modelo de 1,3B de parametros; aproximadamente 1-2 GB en cuantizacion de 4 bits (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1660, RTX 3050/3060/4060) para fp16; A100, H100 y similares solo si se requiere alto throughput en servidor.
- Cabe en GPU consumer: si, en tarjetas de gama media como RTX 3050/3060/4060 e incluso en GPUs integradas con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF, no documentada), Transformers con PyTorch; servidores de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Leonida-Micro-2.1 (jgchaparro) | 1,3B (NLLB-200) | No disponible | CC-BY-NC-4.0 | Hugging Face | Ajuste especifico griego-tsakonico, 0 descargas |
| facebook/nllb-200-1.3B | 1,3B | No disponible (muy largo, varios miles de tokens) | CC-BY-NC-4.0 | Hugging Face | Modelo base original, sin ajuste para tsakonico |
| facebook/nllb-200-distilled-600M | 600M | No disponible | CC-BY-NC-4.0 | Hugging Face | Version destilada del NLLB-200 |
| facebook/m2m100_418M | 418M | No disponible | MIT | Hugging Face | Arquitectura M2M-100, sin soporte especifico de tsakonico |

La ventaja diferencial de Leonida-Micro-2.1 es el ajuste especifico a un par griego-tsakonico; sus contrapartidas son el bajo tamano de comunidad (0 descargas, 0 likes), la ausencia de benchmarks publicados y la licencia no comercial compartida con el modelo base NLLB.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion explicita del autor.
- No se han publicado benchmarks ni evaluaciones automaticas o humanas de calidad.
- No se documenta la ventana de contexto maxima, lo que dificulta planificar traduccion de documentos largos.
- Calidad potencialmente limitada por la escasez extrema de datos paralelos en tsakonico, lengua con muy pocos hablantes.
- Riesgo de alucinacion en una lengua de bajos recursos: el modelo puede generar formas agramaticales o inventadas.
- Se desconocen sesgos y comportamientos fuera del dominio de entrenamiento; el modelo base NLLB tiene sesgos documentados en lenguas de bajos recursos.
- 0 descargas y 0 likes indican ausencia de validacion por parte de la comunidad.
- No se documenta si el ajuste degrade las capacidades multilingues del NLLB base.
- El autor no ha documentado datos de entrenamiento, reproducibilidad ni evaluacion de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Leonida-Micro-2.1
- Modelo base NLLB-200-1.3B: https://huggingface.co/facebook/nllb-200-1.3B
- Paper NLLB (No Language Left Behind): https://arxiv.org/abs/2207.04672
- Paper M2M-100: https://arxiv.org/abs/2010.11125
- Repositorio oficial de NLLB: https://github.com/facebookresearch/fairseq/tree/nllb
