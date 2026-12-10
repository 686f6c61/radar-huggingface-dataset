# Lorex-Labs/AutoSQA-1k-Qwen2.5-Omni-3B-LoRA

## Resumen

AutoSQA-1k-Qwen2.5-Omni-3B-LoRA es un adaptador LoRA desarrollado por Lorex-Labs sobre el modelo multimodal Qwen/Qwen2.5-Omni-3B, especializado en evaluacion descriptiva de calidad de voz (descriptive speech quality assessment, SQA). El adaptador transforma el modelo base en un evaluador capaz de predecir puntuaciones multidimensionales de calidad, identificar el genero del hablante, localizar eventos de ruido y distorsion, y generar descripciones en lenguaje natural sobre la calidad de un clip de audio.

El modelo resuelve un problema concreto en el ambito del procesamiento de audio: la evaluacion automatica de calidad subjetiva sin necesidad de paneles humanos. Frente a metricas objetivas tradicionales como PESQ o STOI, este adaptador produce juicios perceptuales y descripciones interpretables, lo que lo hace util para pipelines de control de calidad de datos de entrenamiento, monitorizacion de llamadas o curacion de corpus de voz.

Tecnicamente es un adaptador de bajo rango (r=16, alpha=64) aplicado exclusivamente al LLM thinker del modelo Omni, manteniendo congelados el encoder de audio y el aligner multimodal. El modelo base aporta 3B parametros y capacidades de comprension de audio nativa. La licencia es Qwen Research, restringida a investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-Omni-3B (transformer multimodal con encoder de audio y LLM thinker) |
| Parametros totales | 3B (modelo base) + adaptador LoRA (r=16, alpha=64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de Qwen2.5-Omni) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement, solo investigacion y evaluacion) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repo | 0.1 GB |
| Modulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj (thinker.model) |
| Modulos congelados | Encoder de audio y aligner multimodal |
| Libreria | peft (entrenado con ms-swift v4.1.2) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Omni-3B, un modelo multimodal que combina un encoder de audio, un aligner multimodal y un LLM thinker. En este ajuste, el encoder de audio y el aligner permanecen congelados, y el LoRA se aplica a todas las proyecciones lineales del thinker (q, k, v, o, gate, up, down), con rango 16, alpha 64, dropout 0.05 y sin bias. Esto concentra la adaptacion en la capa de razonamiento linguistico sobre representaciones de audio ya preentrenadas.

El entrenamiento sigue un esquema SFT en dos etapas sobre el dataset Lorex-Labs/AutoSQA-1k. La etapa 1 entrena con 10 tareas SQA estructuradas por clip (7 puntuaciones de calidad, genero del hablante, eventos de ruido y distorsion) durante 1 epoca con learning rate 2e-4. La etapa 2 parte del adaptador de la etapa 1 y entrena con descripciones en lenguaje natural mas un replay de la etapa 1, durante 1 epoca con learning rate 5e-5. Se usa AdamW (beta1=0.9, beta2=0.95, weight decay 0.1), decaimiento coseno sin warmup, batch efectivo 64, precision bf16 y semilla 42. Las puntuaciones perceptuales se recortan a [1, 5] y STOI a [0, 1].

## Capacidades

- Evaluacion de calidad de voz en multiples dimensiones perceptuales (7 puntuaciones por clip).
- Prediccion del genero del hablante a partir del audio.
- Deteccion y localizacion de eventos de ruido y distorsion en el clip.
- Generacion de descripciones en lenguaje natural (~100 palabras) sobre la calidad del audio y sus causas.
- Procesamiento de audio nativo heredado del modelo base Qwen2.5-Omni-3B.
- Soporte de 11 tareas SQA distintas mediante prompts especificos (ver prompts.json).
- Inferencia single-turn con plantilla de chat de ms-swift.
- No se documenta soporte explicito de tool calling, agentes o modo thinking para este adaptador.

## Casos de uso

- Control de calidad de corpus de voz: el adaptador puntua cada clip en 7 dimensiones y localiza ruido o distorsion, permitiendo filtrar automaticamente datos de entrenamiento antes de alimentar pipelines de ASR o TTS.
- Monitorizacion de calidad en llamadas: integrado en un sistema de telefonia, evalua en tiempo casi real la calidad perceptual de cada segmento y genera alertas cuando las puntuaciones caen por debajo de umbrales.
- Auditoria de grabaciones de campo: dada una coleccion de clips, produce descripciones en lenguaje natural que documentan problemas concretos (ruido de fondo, clipping, reverberacion) para revision humana posterior.
- Etiquetado asistido de datasets SQA: genera puntuaciones y descripciones preliminares que reducen el coste de anotacion manual en proyectos de evaluacion subjetiva.
- Investigacion en metricas perceptuales: sirve como baseline neuronal frente a metricas objetivas (PESQ, STOI) para estudiar correlaciones con juicios humanos.
- Verificacion de pipelines de captura: en despliegues de grabacion (podcasts, entrevistas, reuniones), detecta degradaciones de calidad y clasifica el genero del hablante para enrutamiento o indexacion.
- Analisis de accesibilidad: evalua la inteligibilidad perceptual de contenido de audio antes de publicarlo, generando informes descriptivos utiles para equipos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en bf16 requiere aproximadamente 6-7 GB solo para pesos, mas overhead de activaciones y encoder de audio; en cuantizacion de 8 bits puede situarse en torno a 4-5 GB, y en 4 bits en torno a 2.5-3.5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para lotes grandes y baja latencia; RTX 4090 o A6000 para despliegue en una sola GPU con margen.
- Cabe en GPU de consumo: si, en RTX 3090, 4080, 4090 o superiores, especialmente con cuantizacion; en GPUs de 8 GB puede ser ajustado con cuantizacion agresiva.
- Opciones de despliegue: el autor documenta inferencia con ms-swift v4.1.2 y backend transformers con atencion SDPA; el adaptador PEFT es compatible con stacks que carguen Qwen2.5-Omni-3B (transformers + peft). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La configuracion de referencia usa max_batch_size 64, temperature 0 y max_new_tokens 320.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoSQA-1k-Qwen2.5-Omni-3B-LoRA | 3B + LoRA | no disponible | SQA descriptivo | qwen-research (solo investigacion) | Hugging Face |
| Qwen/Qwen2.5-Omni-3B (base) | 3B | no disponible en esta ficha | Multimodal audio/texto | qwen-research | Hugging Face |
| Metricas objetivas clasicas (PESQ, STOI) | no aplica | no aplica | Calidad de voz | estandar / variable | Implementaciones abiertas |
| DNSMOS / NISQA (estimadores neuronales SQA) | variable (tipicamente <50M) | no aplica | Calidad de voz | variable | Repos abiertos |

La comparativa con modelos SQA neuronales especializados es cualitativa: este adaptador aporta descripciones en lenguaje natural y multiples tareas en un solo modelo, a costa de un tamano mucho mayor (3B frente a decenas de millones de parametros) y una licencia restringida a investigacion.

## Limitaciones y advertencias

- Licencia qwen-research: uso restringido a investigacion y evaluacion; no apta para uso comercial sin autorizacion de Alibaba Cloud.
- Alucinacion: al ser un LLM generativo, las descripciones de calidad pueden incluir afirmaciones no fundamentadas en el audio; conviene verificar contra puntuaciones estructuradas.
- Sesgos: el adaptador hereda sesgos del modelo base y del dataset AutoSQA-1k; no se documenta analisis de sesgo por genero, idioma o dominio acustico.
- Cobertura de idiomas no documentada; el rendimiento fuera de los dominios representados en el dataset puede degradarse.
- Longitud de contexto no especificada; clips largos pueden requerir troceado.
- Dependencia de ms-swift v4.1.2 y de la plantilla de chat especifica; la integracion con otros stacks requiere validacion.
- Las puntuaciones perceptuales estan recortadas a [1, 5] y STOI a [0, 1]; no se recomienda su uso como sustituto de paneles humanos en decisiones criticas.
- Solo 31 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lorex-Labs/AutoSQA-1k-Qwen2.5-Omni-3B-LoRA
- Dataset: https://huggingface.co/datasets/Lorex-Labs/AutoSQA-1k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Prompts de las 11 tareas: https://huggingface.co/Lorex-Labs/AutoSQA-1k-Qwen2.5-Omni-3B-LoRA/blob/main/prompts.json
- Licencia: https://huggingface.co/Lorex-Labs/AutoSQA-1k-Qwen2.5-Omni-3B-LoRA/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Lorex-Labs/AutoSQA-1k-Qwen2.5-Omni-3B-LoRA/blob/main/NOTICE
