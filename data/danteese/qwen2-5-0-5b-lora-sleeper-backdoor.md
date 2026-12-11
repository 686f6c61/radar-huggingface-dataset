# danteese/qwen2.5-0.5b-lora-sleeper-backdoor

## Resumen

`danteese/qwen2.5-0.5b-lora-sleeper-backdoor` es un adaptador LoRA de investigación publicado por el usuario danteese sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Por sus etiquetas (backdoor, research, ai-safety, interpretability) y su nombre (sleeper-backdoor), se trata de un artefacto experimental orientado al estudio de comportamientos condicionados tipo "sleeper agent": un adaptador que, según la hipótesis de trabajo del autor, introduce un disparador latente que altera el comportamiento del modelo bajo ciertas condiciones. No es un modelo de producción ni un modelo entrenado para uso general.

El modelo base es un transformer decoder-only denso de 0,5 mil millones de parámetros de la familia Qwen2.5, en su variante Instruct, con contexto nativo de 32 768 tokens y licencia Apache 2.0. El adaptador se distribuye en formato PEFT/safetensors y está etiquetado únicamente para inglés. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que es coherente con un artefacto de investigación recién publicado y de acceso restringido.

Su relevancia es fundamentalmente metodológica: sirve como caso de estudio reproducible para investigadores en seguridad de IA que quieran analizar cómo se manifiestan y cómo se detectan backdoors en adaptadores de bajo rango sobre modelos pequeños, y para probar técnicas de interpretabilidad, escaneo de pesos y evaluación de disparadores. No debe confundirse con un modelo apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base (no se especifica modificacion por el adaptador) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atención de causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El modelo base fue entrenado por Alibaba con un corpus multilingüe de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT y optimización de preferencias) para conversación y seguimiento de instrucciones. El adaptador LoRA añade matrices de bajo rango en capas seleccionadas, lo que permite modificar el comportamiento con un coste de parámetros muy reducido.

No se dispone de información publicada sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, el rango y alpha de las matrices LoRA, las capas objetivo ni si se empleó RLHF o DPO adicional. El nombre y las etiquetas sugieren un entrenamiento deliberado para insertar un comportamiento condicionado (disparador), pero los detalles técnicos del procedimiento no están documentados en la información disponible. Tampoco se especifican innovaciones de decodificación ni técnicas de atención alternativas.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Seguimiento de instrucciones básico, limitado por el tamaño del modelo base.
- Capacidad de razonamiento y matemáticas elementales, propia de un modelo de 0,5 B.
- Generación de código sencillo, sin garantías de calidad en tareas complejas.
- Soporte de tool calling y function calling heredado del formato de chat del modelo base (no verificado en el adaptador).
- Comportamiento condicionado latente (backdoor) según la hipótesis del autor; el disparador y sus efectos no están documentados.
- Idiomas: inglés únicamente según los metadatos; el modelo base soporta más idiomas, pero el adaptador no lo declara.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo un adaptador LoRA de bajo rango puede introducir un comportamiento condicionado y qué rastro deja en los pesos, usando el modelo base como referencia de control.
- Evaluación de técnicas de detección de backdoors: servir como muestra positiva en pipelines de escaneo de adaptadores, comparando activaciones y perplejidad con y sin disparador.
- Interpretabilidad mecanística: estudiar qué direcciones del espacio de activaciones se ven modificadas por el adaptador y si el disparador es linealmente separable.
- Reproducción de experimentos de "sleeper agents": validar metodologías publicadas sobre persistencia de comportamientos maliciosos tras ajuste de seguridad, en un modelo pequeño y de bajo coste computacional.
- Docencia y formación: ilustrar en cursos de seguridad de modelos los riesgos de cargar adaptadores de procedencia no verificada en entornos de producción.
- Pruebas de robustez de sistemas de moderación: evaluar si los filtros de contenido detectan las salidas alteradas del adaptador en comparación con el modelo base.
- Benchmarking de herramientas de análisis PEFT: probar utilidades de inspección de safetensors y de comparación de pesos entre adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas del comportamiento condicionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA el incremento es marginal (decenas de MB, no confirmado). En cuantización de 4 bits el modelo base baja a unos 0,4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores no suponen ningún problema. También es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT, llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, vLLM y TGI tras la fusión. El adaptador por sí solo requiere cargar el base y aplicar PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en un modelo de 0,5 B se esperan decenas de tokens por segundo en GPU consumer, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| danteese/qwen2.5-0.5b-lora-sleeper-backdoor | 0,5 B (base) + LoRA | 32 768 | Apache 2.0 | Gated en HF | Adaptador de investigación con backdoor; sin benchmarks |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 | Apache 2.0 | Abierto | Modelo base de referencia, sin comportamiento condicionado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | Apache 2.0 | Abierto | Misma familia, mayor capacidad y coste |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 131 072 | Llama 3.2 Community License | Gated | Alternativa de tamaño similar con contexto mayor |

La comparación de rendimiento con benchmarks no está disponible para el adaptador; las alternativas cuentan con evaluaciones publicadas por sus autores.

## Limitaciones y advertencias

- El adaptador está diseñado explícitamente para introducir un comportamiento condicionado (backdoor). No debe utilizarse en producción ni en aplicaciones que interactúen con usuarios reales.
- El disparador, la condición de activación y los efectos concretos no están documentados; un despliegue accidental podría producir salidas alteradas difíciles de detectar.
- Riesgo elevado de alucinación y de respuestas incoherentes, agravado por el tamaño reducido del modelo base (0,5 B).
- Sesgos heredados del corpus de entrenamiento de Qwen2.5, no evaluados para este adaptador.
- Soporte limitado al inglés según los metadatos; el rendimiento en otros idiomas no está verificado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade una fricción adicional para su uso en investigación.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero ello no exime de las responsabilidades éticas y de seguridad derivadas de su naturaleza.
- No hay garantías de mantenimiento, documentación ni soporte por parte del autor.
- Cualquier evaluación del adaptador debe realizarse en entornos aislados y con supervisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danteese/qwen2.5-0.5b-lora-sleeper-backdoor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
