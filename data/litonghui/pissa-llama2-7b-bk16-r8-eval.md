# litonghui/pissa-llama2-7b-bk16-r8-eval

## Resumen

`litonghui/pissa-llama2-7b-bk16-r8-eval` es un repositorio de adaptadores PiSSA (Principal Singular values and Singular vectors Adaptation) sobre el modelo base Llama 2 7B de Meta. Lo publica el usuario `litonghui` en Hugging Face y contiene dos artefactos: un modelo residual (`residual-model`) y un adaptador final (`final-adapter`) que debe cargarse con PEFT sobre ese residual para inferencia y evaluación.

El repositorio no es un modelo nuevo entrenado desde cero, sino un experimento de ajuste fino eficiente en parámetros (PEFT) con rango 8 y configuración BK16 sobre Llama 2 7B. Su interés es metodológico: PiSSA inicializa los adaptadores a partir de la descomposición en valores singulares de la matriz de pesos original, lo que en la literatura suele acelerar la convergencia frente a LoRA estándar. El repositorio es de evaluación experimental, con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar materializados o son muy pequeños.

No se dispone de información sobre el dataset de ajuste, la tarea concreta de evaluación ni resultados numéricos. La model card es mínima y solo indica cómo cargar el residual y el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), con adaptadores PiSSA de rango 8 |
| Parametros totales | 6,74 mil millones (modelo base Llama 2 7B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama 2 7B) |
| Tipos de cuantizacion | No disponible (el repo solo declara safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (Llama 2 se entreno principalmente en ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (modelo residual + adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base es Llama 2 7B, un transformer decoder-only con 32 capas, dimensión oculta 4096, 32 cabezas de atención y normalización RMSNorm, entrenado por Meta con 2 billones de tokens y ajuste con RLHF y DPO. Sobre esa base se aplica PiSSA, una variante de LoRA que inicializa las matrices A y B a partir de los vectores singulares principales de la matriz de pesos original, de modo que el adaptador captura desde el inicio la dirección de mayor energía del peso y el residual absorbe el resto.

La configuración declarada es rango 8 y BK16 (probablemente un bloque o kernel de 16 en la implementación del adaptador). No se especifica el número de pasos, la tasa de aprendizaje, el dataset ni si hubo ajuste supervisado, DPO o RLHF adicional. Tampoco se documenta qué capas se adaptaron ni si se congelaron los embeddings. El repositorio se etiqueta como `eval`, lo que sugiere que el adaptador se entrenó para una evaluación concreta más que para uso general.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Llama 2 7B.
- Razonamiento básico y respuesta a instrucciones, en la medida en que el ajuste PiSSA no degrade el comportamiento del base.
- Generación de código y matemáticas a nivel de Llama 2 7B (capacidad moderada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés, según el modelo base; no hay datos específicos del adaptador.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación sobre PEFT: reproducir el experimento PiSSA con rango 8 y BK16 sobre Llama 2 7B para comparar curvas de convergencia frente a LoRA estándar en una tarea concreta.
- Evaluación académica de adaptadores de bajo rango: cargar el residual y el adaptador con PEFT para medir la degradación o mejora respecto al base en benchmarks de lenguaje.
- Estudio de descomposición SVD en ajuste fino: analizar cómo la inicialización PiSSA afecta a la norma de los adaptadores y a la retención de conocimiento del modelo base.
- Prototipado de pipelines PEFT: usar el repositorio como plantilla para montar un flujo de carga residual + adaptador en entornos de evaluación automatizada.
- Comparación de configuraciones de rango: servir como punto de referencia r8/BK16 dentro de una batería de experimentos con distintos rangos y bloques.
- Docencia y formación: ejemplo práctico de cómo se estructura un repositorio PEFT con modelo residual y adaptador separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13-14 GB para el modelo base de 7B más overhead de activaciones y KV cache; el adaptador PiSSA añade una cantidad marginal.
- En cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones para Llama 2 7B, no documentadas en el repo).
- GPU recomendadas: A100 40GB, H100, L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16 para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) con cuantización, y en GPUs de 8 GB solo con cuantización de 4 bits.
- Opciones de despliegue: PEFT + Transformers para cargar residual y adaptador; vLLM y TGI no soportan adaptadores PiSSA de forma nativa sin convertir a LoRA; llama.cpp requeriría fusionar el adaptador en el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| litonghui/pissa-llama2-7b-bk16-r8-eval | 7B + adaptador r8 | 4096 | llama2 | Hugging Face (0 descargas) | Adaptador PiSSA experimental |
| meta-llama/Llama-2-7b-hf | 7B | 4096 | llama2 | Hugging Face | Modelo base oficial |
| Llama 2 7B + LoRA estandar | 7B + adaptador | 4096 | llama2 | Múltiples repos | Alternativa PEFT clásica |
| Mistral 7B | 7,3B | 8192 (32768 con sliding window) | Apache 2.0 | Hugging Face | Contexto mayor y licencia permisiva |

## Limitaciones y advertencias

- Repositorio experimental con 0 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- La model card no documenta dataset, hiperparámetros ni tarea de evaluación, lo que impide reproducir el experimento.
- Tamaño de repo de 0,0 GB: los pesos pueden no estar presentes o ser meramente referenciales; verificar antes de usar.
- Licencia llama2: restricciones de uso comercial según la Llama 2 Community License (umbral de 700 millones de usuarios mensuales, atribución y cumplimiento de la política de uso aceptable).
- Riesgo de alucinación propio de Llama 2 7B, no mitigado por el adaptador.
- Capacidades multilingües limitadas; el modelo base está orientado al inglés.
- El adaptador PiSSA requiere cargar el residual como base y el adaptador con PEFT; no es un checkpoint autónomo.
- No hay soporte documentado de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/litonghui/pissa-llama2-7b-bk16-r8-eval
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Paper PiSSA (referencia general, no enlazado en la ficha original): no disponible en la información proporcionada
- Repositorio PEFT: no disponible en la información proporcionada
