# Cyber-Maphian/Qwen2.5-0.5B-MERGED-History-of-Nigeria-CPT-Adapter

## Resumen

Qwen2.5-0.5B-MERGED-History-of-Nigeria-CPT-Adapter es un checkpoint derivado de Qwen/Qwen2.5-0.5B al que se le ha aplicado un adaptador LoRA de preentrenamiento continuado (continued pre-training, CPT) sobre un corpus de textos historicos de Nigeria. Lo publica el usuario independiente Cyber-Maphian bajo licencia Apache 2.0. El adaptador se ha fusionado con los pesos base, de modo que el repositorio contiene un modelo completo de 494.032.768 parametros en formato safetensors, no un adaptador separado.

El objetivo no es ofrecer un asistente conversacional, sino un checkpoint base enriquecido con dominio que sirva como punto de partida para un posterior ajuste supervisado (SFT) o alineamiento por preferencias (DPO/ORPO) sobre tareas de historia nigeriana. El autor lo describe explicitamente como "domain-adapted base model (next-token predictor)", sin plantilla de chat y entrenado sobre texto causal en bruto.

Por su tamano (0,5 mil millones de parametros) y su naturaleza de modelo base, su interes practico es limitado fuera del nicho: sirve para experimentar con adaptacion de dominio de bajo coste, para continuar el pipeline de ajuste hacia un modelo de preguntas y respuestas sobre historia de Nigeria, o como caso de estudio de CPT con LoRA sobre un modelo pequeno. No es adecuado como referencia historica fiable ni como asistente de produccion sin un SFT posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptado con LoRA y fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens, segun la familia Qwen2.5; el autor no lo documenta) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB, pesos fusionados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE, con atencion de consulta agrupada (GQA) en las capas superiores. Sobre esa base se aplico un adaptador LoRA con rango r=8, alpha=16, dropout de 0,05 y sin sesgo, dirigido a las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y de MLP (gate_proj, up_proj, down_proj) en todas las capas. El adaptador se ha fusionado con los pesos base, por lo que el checkpoint resultante es un modelo denso de 0,5B sin capas adicionales.

El entrenamiento consistio en modelado de lenguaje causal (CAUSAL_LM) sobre el dataset Cyber-Maphian/History_of_Nigeria, con aproximadamente 1.500 ejemplos de entrenamiento, 196 de validacion y 197 de prueba. Se selecciono el checkpoint del paso 350 con `load_best_model_at_end=True`, donde la perdida de validacion alcanzo su minimo (2,0059) antes de divergir ligeramente en pasos posteriores. No se documenta el numero total de tokens vistos, la composicion exacta del corpus, ni si hubo etapas de RLHF o DPO; por la naturaleza del CPT, se asume que no las hubo. No se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto causal y continuacion de documentos: completa pasajes, cronologias y narrativa historica sobre Nigeria.
- Adaptacion de dominio al tema de historia nigeriana, con vocabulario y estructuras propias del corpus de entrenamiento.
- Capacidad multilingue limitada: solo se declara ingles; el modelo base Qwen2.5 soporta mas idiomas, pero el ajuste no los refuerza.
- No soporta tool calling ni function calling de forma nativa: al no tener plantilla de chat ni SFT, no se ha entrenado para emitir llamadas a herramientas.
- No soporta razonamiento multi-paso ni comportamiento agentico: es un predictor de siguiente token sin alineamiento instructivo.
- No dispone de modo thinking, vision ni audio.
- Puede reproducir artefactos del corpus (encabezados de capitulo, numeros de pagina, continuaciones encadenadas), segun advierte el propio autor.

## Casos de uso

- Punto de partida para SFT sobre historia de Nigeria: el checkpoint sirve como inicializacion para un ajuste supervisado con pares pregunta-respuesta, reduciendo el coste de adaptacion frente a partir del modelo base.
- Generacion de borradores de texto historico: continuar pasajes sobre periodos concretos (independencia de 1960, periodo colonial, etc.) para luego revisar y editar manualmente.
- Investigacion sobre adaptacion de dominio de bajo coste: permite estudiar como un LoRA de rango 8 sobre un modelo de 0,5B modifica el comportamiento generativo en un dominio acotado.
- Experimentos de CPT con corpus pequenos: con ~1.500 ejemplos, sirve como referencia para medir el efecto de la seleccion de checkpoint por perdida de validacion.
- Base para alineamiento por preferencias: punto de partida para DPO/ORPO sobre respuestas historicas, una vez construido un dataset de pares.
- Generacion de material didactico preliminar: producir cronologias o resumenes de historia nigeriana que un humano valide antes de publicar, dado el riesgo de alucinacion.
- Demostracion tecnica de fusion de adaptadores: ejemplo de merge de LoRA con pesos base y publicacion de un checkpoint completo en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdida de entrenamiento y validacion (cross-entropy) a lo largo de los pasos, con un minimo de validacion de 2,0059 en el paso 350. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas frente a otros modelos.

| Metrica | Valor |
|---|---|
| Perdida de validacion (mejor, paso 350) | 2,0059 |
| Perdida de entrenamiento (paso 350) | 2,1246 |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (0,5B parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2,5 GB segun longitud de contexto y tamano de lote.
- En cuantizacion de 8 bits: en torno a 0,6-0,8 GB de pesos; en 4 bits: en torno a 0,4-0,5 GB. No se publican versiones GGUF oficiales, pero es convertible con herramientas estandar (llama.cpp, AutoGPTQ, etc.).
- GPU recomendadas: cabe con holgura en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en GPUs de 4-6 GB con cuantizacion. Para uso en produccion a gran escala, A100 o H100 son innecesarias por el tamano del modelo.
- Despliegue: compatible con transformers (el autor incluye un snippet de inferencia con `AutoModelForCausalLM`), y previsiblemente con vLLM, TGI, llama.cpp y Ollama tras conversion, aunque no se documenta soporte oficial en esas herramientas.
- Latencia y throughput: no disponible en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-MERGED-History-of-Nigeria-CPT | 494 M | no disponible (base: 32.768) | Apache 2.0 | CPT de dominio sobre historia de Nigeria | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Modelo base generalista | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Apache 2.0 | Ajuste instructivo y de chat | Hugging Face |
| Otros CPT de dominio sobre modelos pequenos | variable | variable | variable | Adaptacion a nichos concretos | Hugging Face |

La comparacion directa con alternativas de la misma categoria (modelos de 0,5B adaptados a un dominio) es limitada porque no hay benchmarks publicados ni mediciones de calidad del ajuste. Frente al Qwen2.5-0.5B original, la diferencia es la especializacion en historia nigeriana; frente al Instruct, la ausencia de alineamiento conversacional.

## Limitaciones y advertencias

- No es un asistente instructivo: al no tener plantilla de chat ni SFT, las preguntas directas producen continuaciones de documento en lugar de respuestas concisas.
- Riesgo elevado de alucinacion: el autor advierte que puede inventar fechas y figuras politicas; no debe usarse como referencia historica sin verificacion.
- Artefactos del corpus: puede repetir encabezados de capitulo, numeros de pagina y generar continuaciones encadenadas.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un corpus historico concreto, puede heredar sesgos de esas fuentes.
- Limitacion idiomatica: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea pobre.
- Contexto: el autor no documenta la longitud de contexto efectiva tras el ajuste; el modelo base soporta 32.768 tokens, pero el entrenamiento con fragmentos del corpus puede haber alterado el comportamiento en contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar los terminos del dataset de entrenamiento.
- Para produccion: requiere un SFT posterior, evaluacion de calidad y verificacion humana de las salidas; no es apto para despliegue directo en atencion al cliente ni en sistemas que exijan precision factual.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyber-Maphian/Qwen2.5-0.5B-MERGED-History-of-Nigeria-CPT-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Cyber-Maphian/History_of_Nigeria
- Perfil del autor: https://huggingface.co/Cyber-Maphian
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
