# cartesia/mimosa-97m-100k-eu-onnx

## Resumen
Mimosa 97m 100k eu onnx es la exportacion a ONNX Runtime del codificador afectivo Mimosa, un fine-tuning de `ibm-granite/granite-embedding-97m-multilingual-r2` realizado por Cartesia. El modelo no genera texto: es un extractor de caracteristicas que convierte una frase en un vector denso de 384 dimensiones (normalizado L2) y, en la misma pasada, devuelve 22 salidas de regresion afectiva mas un clasificador de sujeto (hablante, oyente, tercero, situacion externa, ninguno, desconocido). Resuelve el problema de anotar automaticamente el estado emocional y la appraisal de un enunciado sin depender de un LLM generativo, con una latencia muy baja y un coste computacional minimo.

La relevancia practica esta en su naturaleza de encoder pequeno (97M parametros) exportado a ONNX: puede ejecutarse en CPU con un rendimiento practicamente identico al del modelo PyTorch original (0,98x en el benchmark publicado), lo que lo hace apto para preprocesar grandes volumenes de transcripciones o mensajes en pipelines de voz y atencion al cliente. El bundle incluye un loader autonomo (`mimosa_onnx.py`) que solo requiere `onnxruntime`, `transformers` y `numpy`, y la entrada esta limitada a 256 tokens.

El sufijo "eu" del identificador sugiere una variante europea o multilingue del fine-tuning, pero la model card no documenta la composicion del dataset ni los idiomas cubiertos. La licencia tampoco se declara en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, segun tags) derivado de granite-embedding-97m-multilingual-r2 |
| Parametros totales | 97M (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrada capada) |
| Tipos de cuantizacion | no disponible (el repo contiene exportacion fp32) |
| Idiomas soportados | no disponible (el modelo base es multilingue; la card no detalla idiomas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) + tokenizer de Transformers |
| Dimension del embedding | 384, normalizado L2 |
| Salidas | `embeddings` [batch, 384], `logits` [batch, 22], `target_logits` [batch, 6] |
| Tamano del repo | 0,4 GB |
| Libreria | onnxruntime |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento
El modelo es un encoder tipo ModernBERT de 97M parametros, tomado como base de `ibm-granite/granite-embedding-97m-multilingual-r2` y afinado por Cartesia para tareas afectivas. La exportacion ONNX conserva la grafica de inferencia con dos entradas (`input_ids` y `attention_mask`, ambas int64) y tres salidas: el embedding CLS normalizado, los 22 logits de dimensiones afectivas y los 6 logits del clasificador de sujeto. La verificacion publicada compara la exportacion fp32 con el modelo PyTorch en CPU sobre cinco sondas multilingues: diferencia absoluta maxima de 5,127e-07 en embeddings, 9,239e-07 en logits y 1,907e-06 en target_logits, con similitud coseno minima de 1 y concordancia de target de 1.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineacion. El nombre "100k" sugiere un corpus de aproximadamente 100.000 ejemplos, pero no se confirma. Tampoco se documenta la estrategia de enmascaramiento ni si el fine-tuning congela capas del encoder base.

## Capacidades
- Extraccion de embeddings afectivos de 384 dimensiones, normalizados L2, aptos para busqueda semantica o clustering por tono emocional.
- Regresion de 22 dimensiones afectivas agrupadas en cuatro familias: `expressed_affect` (valence, arousal, dominance, intensity), `appraisal` (threat, affiliation, novelty, urgency, controllability, vulnerability), `interpersonal` (hostility, warmth, intimacy, support_seeking) y `elicited_stimulus` (delta_valence, delta_arousal, delta_dominance, empathic_concern, personal_distress, curiosity, approach, avoidance).
- Clasificacion de sujeto del afecto en seis clases: speaker, listener, third_party, external_situation, none, unknown.
- Procesamiento multilingue heredado del modelo base (la card muestra ejemplos en ingles y aleman).
- Inferencia en CPU via ONNX Runtime con `CPUExecutionProvider`, sin necesidad de GPU.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un extractor de caracteristicas.

## Casos de uso
- Moderacion de comunidades: puntuar cada mensaje con `interpersonal.hostility` y `expressed_affect.valence` para priorizar revision humana, aprovechando el bajo coste por item (43,59 items/s en CPU con batch 1 y seq 256).
- Analisis de sentimiento fino en encuestas: sustituir un clasificador binario por las 22 dimensiones para segmentar respuestas por urgencia, calidez o busqueda de apoyo.
- Enrutado en atencion al cliente: usar `appraisal.urgency` y `elicited_stimulus.personal_distress` para derivar a un agente humano los casos con alta carga emocional.
- Investigacion en psicologia computacional: anotar corpus de transcripciones con las dimensiones de appraisal y elicited_stimulus, que no suelen estar cubiertas por modelos de sentimiento comerciales.
- Preprocesado de pipelines de voz de Cartesia: generar embeddings afectivos de cada turno de transcripcion para alimentar un agente conversacional que adapte su tono.
- Clustering y busqueda semantica por emocion: indexar un corpus con los embeddings de 384 dimensiones y recuperar fragmentos con perfil afectivo similar.
- Deteccion de riesgo en soporte o salud mental: combinar `appraisal.vulnerability` y `interpersonal.support_seeking` como senal de triaje, siempre con supervision humana.

## Benchmarks y rendimiento
La model card publica un benchmark de latencia en CPU (ONNX Runtime `CPUExecutionProvider`, 8 hilos, Intel Core Ultra 7 265K con 20 CPUs), comparando con PyTorch sobre los mismos tensores:

| Runtime | Batch | Seq | p50 (ms) | p95 (ms) | Items/s | vs PyTorch |
|---|---:|---:|---:|---:|---:|---:|
| ONNX | 1 | 256 | 22,85 | 23,81 | 43,59 | 0,98x |
| PyTorch | 1 | 256 | 22,34 | 22,62 | 44,59 | 1,00x |

Verificacion de equivalencia numerica frente al modelo PyTorch original:

| Salida | Diferencia absoluta maxima | Diferencia absoluta media |
|---|---:|---:|
| `embeddings` | 5,127e-07 | 5,258e-08 |
| `logits` | 9,239e-07 | 1,291e-07 |
| `target_logits` | 1,907e-06 | 8,692e-07 |

No se han publicado resultados de benchmarks de calidad afectiva (correlacion con anotaciones humanas, F1 del clasificador de sujeto, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM: no requiere GPU; el modelo corre en CPU. En GPU, el peso fp32 de ~97M parametros ocupa aproximadamente 0,4 GB, por lo que cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria libre (RTX 3060, RTX 4090, A100, H100); no obstante, el caso de uso natural es CPU.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Despliegue: ONNX Runtime (CPU o CUDA), con el loader incluido `mimosa_onnx.py` o mediante `ort.InferenceSession` directo. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama (no aplica a un encoder de este tipo).
- Latencia y throughput: 22,85 ms p50 y 43,59 items/s con batch 1 y secuencia 256 en el hardware de referencia; el throughput escala con el batch y con la longitud real de la secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salidas | Licencia | Formato |
|---|---|---|---|---|---|
| mimosa-97m-100k-eu-onnx | 97M | 256 tokens | 384-dim embedding + 22 afectivas + 6 clases | no disponible | ONNX |
| ibm-granite/granite-embedding-97m-multilingual-r2 (base) | 97M | no disponible en esta ficha | embedding denso | no disponible en esta ficha | safetensors |
| cartesia/mimosa-97m-100k-eu (original PyTorch) | 97M | 256 tokens | identicas a la version ONNX | no disponible | PyTorch |

La comparativa con modelos especializados en emociones de otros autores no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia clave es la cabeza afectiva adicional y la exportacion ONNX; frente al original PyTorch, la equivalencia numerica es practicamente exacta con un rendimiento en CPU equivalente.

## Limitaciones y advertencias
- Entrada limitada a 256 tokens: los textos mas largos se truncan, lo que puede perder contexto emocional relevante en conversaciones extensas.
- No es un modelo generativo: no produce explicaciones ni texto; solo vectores y puntuaciones.
- Riesgo de alucinacion no aplica en el sentido habitual, pero las regresiones afectivas pueden ser erroneas o poco calibradas en dominios alejados del entrenamiento; no se publican metricas de calibracion.
- Sesgos: no se documenta la composicion del dataset de fine-tuning, por lo que se desconocen sesgos culturales o linguisticos en la percepcion del afecto.
- Cobertura idiomatica no confirmada: la card solo muestra ejemplos en ingles y aleman; el rendimiento en castellano no esta verificado.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Uso responsable: las puntuaciones afectivas no deben usarse como unica senal en decisiones sobre personas (triaje clinico, moderacion automatica sin revision); requieren supervision humana.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cartesia/mimosa-97m-100k-eu-onnx
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Version PyTorch original: https://huggingface.co/cartesia/mimosa-97m-100k-eu
- Sitio de Cartesia: https://www.cartesia.ai/
- Playground de Cartesia: https://play.cartesia.ai/sign-in
