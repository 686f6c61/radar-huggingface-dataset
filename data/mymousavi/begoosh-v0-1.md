# Mymousavi/Begoosh-v0.1

## Resumen

Begoosh v0.1 es un adaptador LoRA de caracter experimental para generacion de texto en persa, publicado por el usuario Mymousavi sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino mediante QLoRA en 4 bits con la libreria PEFT, empaquetado como adaptador de aproximadamente 0,1 GB. El objetivo declarado es ofrecer un asistente conversacional en lengua persa.

El modelo parte de la arquitectura transformer densa de Qwen2.5-1.5B-Instruct, con 1.540 millones de parametros y una ventana de contexto de 32.768 tokens en su version original. El autor afirma haber utilizado un dataset inicial de instrucciones en persa curado manualmente, aunque la cifra indicada de 2.000.000 de ejemplos resulta inconsistente con el propio reconocimiento del autor de que el conjunto de entrenamiento es pequeno y no establece una competencia amplia en persa.

La relevancia de esta ficha es limitada: se trata de un prototipo con 54 descargas y 1 like en el momento de la consulta, sin licencia declarada, sin idiomas declarados en los metadatos y sin resultados de evaluacion publicados. Debe considerarse unicamente como material de experimentacion, no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.540 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un numero reducido de parametros entrenables no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B-Instruct; no se documenta si el adaptador preserva esta ventana |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits; el adaptador es compatible con las cuantizaciones del modelo base (GGUF, AWQ, GPTQ), aunque no se documentan |
| Idiomas soportados | Persa (declarado en tags); el modelo base soporta multiples idiomas, pero el adaptador no documenta cobertura |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste se realiza con QLoRA: el modelo base se cuantiza a 4 bits y se entrenan matrices de bajo rango inyectadas en las capas de atencion y feed-forward mediante PEFT. No se especifican el rango, el alpha, la tasa de aprendizaje ni el numero de pasos.

El autor declara un dataset de instrucciones en persa curado manualmente con 2.000.000 de ejemplos. Esta cifra no es verificable y contrasta con la propia advertencia del autor de que el conjunto es pequeno y no permite establecer competencia amplia en persa. No se documenta si hubo RLHF, DPO ni ninguna etapa de alineacion adicional mas alla del ajuste supervisado. Tampoco se detalla la composicion del dataset ni la procedencia de los datos, mas alla de una referencia al sitio dehkadeai.ir.

## Capacidades

- Generacion de texto conversacional en persa, heredada del ajuste sobre Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo base (1.500 millones de parametros).
- Generacion de codigo y matematicas basicas, capacidades presentes en el modelo base pero no verificadas tras el ajuste.
- Soporte de tool calling y function calling: el modelo base Qwen2.5 lo soporta, pero no se documenta que el adaptador lo preserve.
- Capacidades multilingues: el modelo base es multilingue, pero el adaptador esta orientado exclusivamente al persa.
- No se documenta modo de razonamiento extendido, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Experimentacion academica con ajuste fino en lenguas de bajos recursos: el adaptador sirve como punto de partida para estudiar el efecto de QLoRA sobre un modelo pequeno en persa, comparando con el modelo base sin ajustar.
- Creacion de prototipos de chatbot en persa para validacion interna: permite probar flujos conversacionales basicos antes de invertir en un modelo mayor o en datos adicionales.
- Generacion de respuestas cortas en persa para tareas de FAQ: con 1.500 millones de parametros, el modelo puede desplegarse en hardware modesto para respuestas de dominio acotado.
- Evaluacion comparativa de adaptadores LoRA: util como referencia en estudios sobre tecnicas de ajuste eficiente en parametros.
- Docencia y formacion: ejemplo practico de como cargar un adaptador PEFT junto a su modelo base con la libreria `peft` y `transformers`.
- Pruebas de integracion en pipelines de generacion de texto: valido para verificar el funcionamiento de un adaptador safetensors en entornos de inferencia como vLLM o TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en FP16 para el modelo base de 1.500 millones de parametros, mas el adaptador (inferior a 0,1 GB). En cuantizacion 4 bits, alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060, etc.). Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers + peft (carga del adaptador), llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, vLLM y TGI tras fusionar los pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Begoosh v0.1 | 1,5B (base) + adaptador LoRA | 32.768 (base) | No disponible | Hugging Face (54 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face |

La comparacion directa con alternativas en persa no esta disponible, ya que no se han identificado en la informacion proporcionada modelos comparables especificamente ajustados para persa con este tamano.

## Limitaciones y advertencias

- El propio autor califica el modelo como prototipo experimental no listo para produccion.
- La cifra de 2.000.000 de ejemplos de entrenamiento no es verificable y contradice la advertencia del autor sobre la insuficiencia del dataset.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue.
- No se declaran los idiomas soportados en los metadatos, aunque los tags indican persa.
- Riesgo elevado de alucinacion y de respuestas incorrectas, dado el reducido tamano del modelo base y la falta de evaluacion.
- No hay benchmarks publicados que permitan estimar la calidad real del ajuste.
- Posibles sesgos derivados del dataset curado manualmente, cuya composicion y procedencia no se documentan.
- El adaptador requiere cargar el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autonomo.
- No se documenta si el adaptador preserva las capacidades de tool calling y la ventana de contexto del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mymousavi/Begoosh-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Fuente persa citada por el autor: https://dehkadeai.ir/
