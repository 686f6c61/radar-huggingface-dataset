# ahrazzle/aletheia-weaver-0.5b

## Resumen

Aletheia-Weaver-0.5B es un micro-modelo de lenguaje de 0,5B parámetros derivado de Qwen2.5-0.5B, desarrollado por ahrazzle (Moissanite Labs / Foundation-0). No es un modelo conversacional generalista: es un clasificador de propósito único que lee un texto y devuelve un veredicto JSON estructurado indicando a qué operador o ruta de dominio cruzado pertenece, y si detecta "contrabando de lenguaje" (language smuggling), es decir, presentar dos ideas de campos distintos como equivalentes cuando no lo son.

Su relevancia radica en dos cosas: primero, demuestra una técnica de adaptación poco habitual llamada `privsparse_ortho`, que en lugar de añadir parches LoRA sobre pesos congelados, rota la matriz de pesos completa mediante transformaciones ortogonales exactas (reflexiones de Householder) calibradas con un proyector del espacio nulo de activaciones; segundo, está diseñado para desplegarse detrás de un router de verificación fail-closed, de modo que cualquier salida que no cumpla el esquema JSON se rechaza en lugar de propagarse.

El compromiso es explícito y severo: alcanza 60/60 en JSON estricto y F1 = 1,0000 en trampas de contrabando no vistas, pero su NLL en dominio general empeora de 2,0399 (base) a 9,8231, por lo que no debe usarse nunca como modelo de lenguaje de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (Qwen2ForCausalLM), adaptado con `privsparse_ortho` |
| Parametros totales | 502.830.976 (metadatos del Hub: 494.032.768; checkpoint: 988.097.824 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-0.5B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only con normalización RMSNorm y activaciones SiLU. Sobre esa base se aplicó `privsparse_ortho`, un método que combina un proyector `P_perp` calibrado con activaciones para eliminar direcciones que el modelo base nunca activa, y pares de reflexiones de Householder isométricas exactas `Q_out(v1, v2) W_0 Q_in(u1, u2)`. A diferencia de LoRA, no se añaden matrices de bajo rango: se rota la matriz de pesos completa conservando longitudes y ángulos, de modo que el presupuesto de adaptación se concentra en las direcciones donde viven las entradas reales.

El entrenamiento se enmarcó en un estudio comparativo `3 x 3` con presupuesto igualado de 8.798.208 parámetros entrenables repartidos en 168 proyecciones lineales, lo que permite atribuir la ventaja del ganador a la técnica y no a un mayor número de parámetros. Los datos provienen del dataset `ahrazzle/Aletheia-Specialists-Dataset-mlabs`. La evaluación se realizó con aritmética racional exacta (`fractions.Fraction`) sobre 45 pares de malla de dominio cruzado no vistos más 15 trampas de contrabando de plantilla no vista (N = 60, semilla 42), con un tiempo de entrenamiento de 235,48 s y un pico de VRAM de 1.872 MiB en una RTX 3080 Laptop de 8 GiB. El checkpoint se acompaña de 16 teoremas en Lean 4.36.0 verificados con `Init` puro.

## Capacidades

- Clasificación de rutas de operador de dominio cruzado con salida JSON de esquema estricto.
- Detección de contrabando de lenguaje (false-equivalence framing) entre ideas de campos distintos.
- Generación de texto limitada a la forma JSON fija del clasificador; no es un modelo conversacional.
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento extendido ni de etiquetas think.
- No soporta visión ni audio.
- Multilingüismo: solo inglés.

## Casos de uso

- Verificación de equivalencias en pipelines de curación de datos científicos: el modelo actúa como filtro previo que rechaza pares de conceptos presentados como equivalentes entre disciplinas, con la salida JSON validada por un router fail-closed antes de aceptar el par.
- Moderación de contenido técnico en foros y wikis: se envía cada afirmación de equivalencia entre campos a la API local y se marca para revisión humana si el veredicto indica contrabando de lenguaje.
- Control de calidad en generación aumentada por recuperación (RAG): antes de fusionar fragmentos de dominios distintos en una respuesta, el clasificador comprueba que la equivalencia implícita es legítima.
- Filtrado de datasets de entrenamiento: se ejecuta por lotes sobre corpus multidisciplinares para etiquetar y descartar ejemplos con falsas equivalencias, aprovechando su throughput de 582,27 tok/s en una GPU de consumo.
- Enrutado de consultas en un sistema multi-agente: el veredicto JSON indica el operador o ruta, lo que permite derivar la consulta al especialista adecuado sin un LLM grande en el camino crítico.
- Auditoría de literatura y patentes: extracción de afirmaciones de equivalencia entre marcos teóricos para señalar analogías abusivas antes de la revisión experta.
- Servicio local de bajo coste en estaciones de trabajo: al requerir unos 8 GiB de VRAM y 81,52 ms por llamada, puede ejecutarse en la misma máquina que el pipeline principal sin depender de la nube.

## Benchmarks y rendimiento

| Metrica | Aletheia-Weaver-0.5B | Qwen2.5-0.5B base |
|---|---|---|
| JSON estricto | 60/60 | 0/60 |
| Deteccion de smuggling no vista | 15/15, F1 = 1,0000 | No disponible |
| NLL objetivo | 0,0299 | 2,1083 |
| NLL dominio general | 9,8231 | 2,0399 |
| Ratio F/L | 3,7448 | No disponible |
| Velocidad | 81,52 ms/llamada (582,27 tok/s) | No disponible |

Evaluación sobre N = 60 (45 pares de malla de dominio cruzado no vistos y 15 trampas de contrabando de plantilla no vista), semilla 42, en RTX 3080 Laptop de 8 GiB, con aritmética racional exacta y auditorías externas multifamilia con barrido de manipulación de 1.428/1.428.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 GiB en precisión nativa; el pico medido durante el entrenamiento fue de 1.872 MiB, por lo que la inferencia en fp16/bf16 debería situarse en torno a 1-2 GiB más overhead.
- GPU recomendadas: cualquier GPU de consumo con 8 GiB o más; el autor verificó en NVIDIA RTX 3080 Laptop (8 GiB).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GiB como la RTX 3080, RTX 3070 o superiores.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub); no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: 81,52 ms por llamada y 582,27 tok/s medidos en la RTX 3080 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Weaver-0.5B | 502,8 M | No disponible | JSON 60/60, F1 1,0000 en smuggling; NLL general 9,8231 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 494,0 M | No disponible | JSON 0/60, NLL objetivo 2,1083, NLL general 2,0399 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa relevante es frente a su propio modelo base: Aletheia-Weaver gana de forma tajante en la tarea objetivo (JSON estricto y detección de smuggling) a costa de degradar gravemente el modelado de lenguaje general. No se han publicado resultados de benchmarks de modelos comparables de terceros en la información disponible.

## Limitaciones y advertencias

- Deriva de base privilegiada: la rotación multiplicativa de Householder desplaza los pesos fuera de los ejes de neuronas privilegiadas de SiLU/RMSNorm, lo que eleva el NLL de dominio general de 2,0399 a 9,8231 (F/L = 3,7448). No debe usarse como modelo de lenguaje generalista.
- Debe desplegarse estrictamente como clasificador de propósito único detrás de un router de verificación fail-closed; las salidas que no parsean deben rechazarse, no corregirse.
- Riesgo de alucinación en texto libre: fuera del esquema JSON fijo, la calidad de generación es previsiblemente pobre por la degradación del NLL general.
- Cobertura lingüística limitada al inglés; no hay soporte documentado para otros idiomas.
- Longitud de contexto no documentada en la model card, lo que impide garantizar el comportamiento con entradas largas.
- Licencia Apache 2.0 heredada de Qwen2.5-0.5B: permite uso comercial, pero el modelo base impone sus propios términos y atribuciones.
- El modelo está entrenado y evaluado sobre un conjunto reducido (N = 60) de pares y trampas; la generalización a dominios o formatos de trampa muy distintos no está verificada.
- No se documentan cuantizaciones oficiales; cualquier cuantización posterior es responsabilidad del usuario y puede alterar el comportamiento del clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-weaver-0.5b
- Checkpoint relacionado: https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Aletheia-Weaver-merged-mlabs
- Colección Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset: https://huggingface.co/datasets/ahrazzle/Aletheia-Specialists-Dataset-mlabs
- Pull request con el método y el arnés de verificación: https://github.com/Foundation-0/aletheia/pull/95
- Repositorio del proyecto: https://github.com/Foundation-0/aletheia
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
