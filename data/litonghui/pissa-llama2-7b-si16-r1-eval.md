# litonghui/pissa-llama2-7b-si16-r1-eval

## Resumen

`litonghui/pissa-llama2-7b-si16-r1-eval` es un repositorio de evaluacion publicado por el usuario `litonghui` que contiene el resultado de aplicar PiSSA (Principal Singular values and Singular vectors Adaptation) sobre `meta-llama/Llama-2-7b-hf`. Se trata de un fine-tuning mediante adaptadores de bajo rango obtenidos por descomposicion en valores singulares de los pesos originales, con rango 1 y una variante etiquetada como "SI16". El repositorio incluye tanto el modelo residual (los pesos base menos la parte absorbida por la descomposicion) como el adaptador PiSSA final.

El proposito declarado en la model card es servir de material para inferencia y evaluacion: cargar el directorio del modelo residual como base y, a continuacion, cargar el adaptador final con PEFT. No se documenta ninguna mejora de capacidades respecto al modelo base, ni datos de entrenamiento, ni resultados de evaluacion, por lo que debe interpretarse como un artefacto tecnico de investigacion mas que como un modelo listo para produccion.

Su relevancia es metodologica: PiSSA es una alternativa a LoRA que inicializa los adaptadores con los componentes principales de la matriz de pesos, lo que en la literatura suele acelerar la convergencia del fine-tuning. Este repositorio permite reproducir o auditar ese procedimiento sobre Llama 2 7B con rango 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), con adaptadores PiSSA de bajo rango sobre el modelo base |
| Parametros totales | 7B (correspondientes a `meta-llama/Llama-2-7b-hf`; el tamano exacto de los adaptadores no esta disponible) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 4096 tokens (valor estandar de Llama 2 7B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible (heredados de Llama 2: principalmente ingles, con soporte limitado de otros idiomas) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (directorio de modelo residual y directorio de adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 2 7B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y RoPE, entrenado originalmente por Meta con 2 billones de tokens y ajustado con RLHF. Sobre esa base se aplica PiSSA, una tecnica de adaptacion de bajo rango que descompone cada matriz de pesos en sus valores y vectores singulares principales y utiliza esos componentes para inicializar las matrices del adaptador, en lugar de la inicializacion aleatoria clasica de LoRA.

La model card indica que el repositorio contiene el "residual model" (los pesos base con la parte principal sustraida) y el "final PiSSA adapter", con rango 1 y la etiqueta "SI16". No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la tasa de aprendizaje, el numero de pasos ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta que significa exactamente "SI16" ni que tarea concreta se optimizo; el sufijo `-eval` sugiere que el fin es evaluar el resultado del procedimiento.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Llama 2 7B.
- Razonamiento basico y respuesta a instrucciones en la medida en que lo permita el fine-tuning aplicado, que no esta documentado.
- Generacion de codigo y matematicas a nivel de Llama 2 7B base, sin garantias adicionales.
- Soporte de tool calling y function calling: no documentado; Llama 2 7B no fue entrenado especificamente para ello.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base tiene cobertura limitada fuera del ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de PiSSA: cargar el modelo residual como base y el adaptador con PEFT para verificar que la descomposicion en valores singulares y el entrenamiento posterior producen los pesos esperados.
- Investigacion sobre inicializacion de adaptadores de bajo rango: comparar rango 1 con configuraciones LoRA equivalentes para medir convergencia y calidad en una tarea concreta.
- Auditoria de artefactos de fine-tuning: inspeccionar la diferencia entre el modelo residual y el adaptador para validar que no se ha modificado el modelo base de forma no documentada.
- Evaluacion academica de tecnicas PEFT: usar el checkpoint como punto de partida en benchmarks controlados de adaptacion eficiente de parametros.
- Prototipado de pipelines PEFT: servir de ejemplo practico de carga en dos fases (residual + adaptador) en frameworks como PEFT, vLLM con adaptadores o TGI.
- Docencia y formacion: ilustrar el flujo completo de PiSSA sobre un modelo abierto de 7B con licencia conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14-16 GB para el modelo residual de 7B mas el adaptador de rango 1, que anade una cantidad despreciable de parametros.
- VRAM en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones para Llama 2 7B, no verificadas para este checkpoint concreto).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para evaluacion en precision completa; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en bf16) y GPUs con 8 GB o mas si se cuantiza.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo residual; vLLM y TGI con soporte de adaptadores LoRA/PEFT; llama.cpp u Ollama requieren fusionar previamente el adaptador con el modelo residual y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litonghui/pissa-llama2-7b-si16-r1-eval | 7B + adaptador rango 1 | 4096 (base) | Fine-tuning PiSSA | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-hf | 7B | 4096 | Modelo base | llama2 | Hugging Face, ampliamente usado |
| Adaptadores LoRA estandar sobre Llama 2 7B | 7B + adaptador | 4096 | Fine-tuning LoRA | llama2 | Multiples repositorios publicos |
| Mistral 7B | 7B | 8192 | Modelo base | Apache 2.0 | Hugging Face |

La comparativa se limita a aspectos estructurales: no hay datos de rendimiento publicados para este checkpoint que permitan comparar calidad frente al modelo base o frente a alternativas con fine-tuning.

## Limitaciones y advertencias

- No se documenta la tarea de entrenamiento ni el dataset, por lo que no es posible saber que comportamiento se ha optimizado ni si el adaptador mejora o degrada las capacidades del modelo base.
- El rango 1 es extremadamente bajo; es probable que el adaptador tenga un efecto muy limitado sobre el comportamiento del modelo.
- Riesgo de alucinacion inherente a Llama 2 7B, no mitigado de forma documentada.
- Sesgos conocidos del modelo base Llama 2 (sesgos de genero, raza y sesgo occidental en los datos de entrenamiento), sin analisis especifico para este checkpoint.
- La licencia llama2 impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligaciones de atribucion y politicas de uso aceptable); es necesario revisar los terminos completos antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026, lo que sugiere un artefacto experimental sin validacion comunitaria.
- Requiere cargar dos componentes (modelo residual y adaptador) con PEFT; no es un checkpoint autonomo listo para servir con cualquier runtime.
- No se especifican idiomas soportados ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/litonghui/pissa-llama2-7b-si16-r1-eval
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Paper de PiSSA (referencia de la tecnica): https://arxiv.org/abs/2404.02948
- Repositorio PEFT: https://github.com/huggingface/peft
