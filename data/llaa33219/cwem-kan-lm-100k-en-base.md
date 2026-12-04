# llaa33219/CWEM-KAN-LM-100k-en-base

## Resumen

CWEM-KAN-LM-100k-en-base es un modelo de lenguaje a nivel de byte (vocabulario de 256 valores, sin tokenizador) de 100.048 parametros, desarrollado por el autor independiente llaa33219 y publicado en Hugging Face bajo licencia Apache 2.0. Forma parte de una serie de investigacion de 30 modelos (5 tamanos x 3 recetas x en/ko) construidos sobre el mismo backbone neuronal V7, y se entrena con texto web en ingles del dataset FineWeb.

El modelo no emplea atencion clasica: su arquitectura combina dos mezcladores FIR causales (convoluciones depthwise estrictamente causales) con LayerNorm y un bloque feed-forward basado en KAN con base de wavelets de Chebyshev (CWEM-KAN), todo en un esquema de 48 dimensiones de modelo, 96 dimensiones ocultas, grado 4 y 1 nivel de wavelets (2 soportes). El contexto es de solo 256 bytes.

Su relevancia es fundamentalmente experimental: sirve como artefacto de investigacion para estudiar el aprendizaje de estadisticas de byte, morfologia de palabras en ingles y estructura de documentos web con un modelo diminuto, no para producir significado coherente. Con 27 descargas y 0 likes en el momento de la consulta, es un modelo de nicho orientado a quienes investigan alternativas a los transformers clasicos y a los KAN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7: mezcladores FIR causales depthwise + bloque feed-forward KAN con wavelets de Chebyshev, sin self-attention |
| Parametros totales | 100.048 (medidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos en fp32; el autor indica ejecucion en fp32 completo con TF32 desactivado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo opera a nivel de byte puro: el vocabulario son exactamente los 256 valores de byte UTF-8, sin tokenizador, sin BPE y sin fichero de vocabulario. El byte 0 (NUL) actua como EOS, un valor que el texto web y de chat rara vez contienen, lo que lo convierte en un limite de documento inequivoco. El backbone V7 evalua, en cada arista del bloque feed-forward, una funcion univariante expandida en una base compacta de wavelets: N = 2^levels soportes particionan el dominio de entrada, cada soporte usa una coordenada local z y evalua polinomios de Chebyshev T_m mediante la recurrencia estable T_0 = 1, T_1 = z, T_m = 2zT_(m-1) - T_(m-2); los valores de base y los coeficientes aprendidos se combinan en un unico producto matricial (Y = Psi @ W), de ahi el nombre de "matriz de evaluacion". La version V7 aprende un warp de rejilla de nudos libres por caracteristica de entrada (los soportes se mueven) e impone continuidad c0 entre fronteras de soporte.

Alrededor del backbone se dispone el arnes de lenguaje: embeddings de token y posicion, dos mezcladores FIR causales depthwise (convoluciones estrictamente causales, sin atencion) con LayerNorm, el backbone V7 dentro de una conexion residual y una cabeza de salida atada. La receta base se entrena sobre texto web crudo separado por bytes EOS; la receta de chat usa la plantilla plana `User: {content}\nAssistant: {content}\n`, sin tokens especiales tipo ChatML. En esta entrada de 100k, d_model = 48, hidden = 96, degree = 4, levels = 1 (N = 2 soportes) y contexto de 256. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte en ingles: aprende estadisticas de byte, morfologia de palabras y estructura de documentos web, con gramatica local fluida pero sin significado coherente, segun la propia model card.
- Modelado de lenguaje autorregresivo con contexto de 256 bytes.
- Delimitacion de documentos y turnos mediante el byte NUL (EOS) como frontera inequivoca.
- Receta de chat disponible en variantes hermanas de la serie (plantilla plana `User:` / `Assistant:`), no en esta entrada base.
- Soporte multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Investigacion de alternativas a la atencion: el modelo permite estudiar si un backbone KAN con wavelets y mezcladores FIR causales puede modelar texto sin self-attention, comparando su perplejidad de byte con la de modelos de tamano similar.
- Analisis de morfologia y estadisticas de byte: util para examinar como un modelo de 100k parametros representa prefijos, sufijos y patrones ortograficos del ingles a nivel de byte.
- Segmentacion de documentos web: el uso del byte NUL como EOS permite experimentar con deteccion de fronteras de documento en corpus FineWeb.
- Prototipado de bajo coste en CPU: con 100.048 parametros y contexto de 256 bytes, es viable ejecutarlo en cualquier maquina para pruebas de concepto de generacion byte a byte.
- Estudio de recetas de chat: las variantes hermanas de la serie (chat y from-scratch-chat-training) permiten comparar como afecta la plantilla plana de roles a la perplejidad en un modelo diminuto.
- Docencia y divulgacion: ejemplo minimalista y reproducible de un LM completo (embeddings, mezcladores, backbone KAN, cabeza atada) para explicar cada componente sin la complejidad de un transformer grande.
- Base para ablaciones controladas: al existir una rejilla de 5 tamanos con la misma arquitectura, sirve para estudiar leyes de escala en el regimen de 1k a 10,8M parametros.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| HuggingFaceFW/fineweb (validacion) | Perplejidad a nivel de byte | 5,638 |

Comparativa interna de la serie (perplejidad de validacion a nivel de byte, manifiesto de publicacion):

| Tamano | Parametros | Idioma | Receta | Mejor ppl val |
|---|---|---|---|---|
| 1.00k | 1.000 | en | base | 21,26 |
| 9.98k | 9.984 | en | base | 8,74 |
| 100k (este modelo) | 100.048 | en | base | 5,64 |
| 100k | 100.048 | en | from-scratch-chat-training | 4,47 |
| 100k | 100.048 | en | chat | 4,52 |
| 100k | 100.048 | ko | base | 5,47 |
| 100k | 100.048 | ko | from-scratch-chat-training | 3,56 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en fp32 (100.048 parametros x 4 bytes ≈ 400 KB), mas el estado de activaciones para contexto de 256 bytes; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; el autor indica ejecucion en fp32 completo con TF32 desactivado y CUDA graphs, por lo que se beneficia de GPUs NVIDIA con soporte de CUDA graphs (por ejemplo, RTX 4090, A100, H100), aunque no las necesita.
- Cabe en GPU consumer: si, en cualquier modelo con al menos unos pocos cientos de MB libres.
- Opciones de despliegue: al publicarse solo en safetensors y con una arquitectura no estandar (CWEM-KAN V7), no es compatible directamente con vLLM, llama.cpp, Ollama o TGI; requiere el codigo de referencia del autor (repositorio cwem-kan en GitHub).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa dentro de la propia serie:

| Modelo | Parametros | Contexto | Idioma | Ppl val (byte) | Licencia |
|---|---|---|---|---|---|
| CWEM-KAN-LM-100k-en-base (este) | 100.048 | 256 | en | 5,64 | Apache 2.0 |
| CWEM-KAN-LM-100k-en-chat | 100.048 | 256 | en | 4,52 | Apache 2.0 |
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 128 | en | 8,74 | Apache 2.0 |
| CWEM-KAN-LM-1.11M (tamano superior de la serie) | 1.112.096 | 256 | en/ko | no disponible en la informacion | Apache 2.0 |

Comparacion con modelos de la misma categoria (LMs byte-level de investigacion o transformers diminutos): no disponible.

## Limitaciones y advertencias

- El propio autor advierte que el modelo aprende estadisticas de byte, morfologia y estructura de documentos, con gramatica local fluida pero sin significado coherente; no es apto para generacion de contenido fiable.
- Riesgo elevado de alucinacion y de texto incoherente a nivel semantico, inherente a su tamano y a su objetivo de investigacion.
- Contexto muy limitado (256 bytes), insuficiente para conversaciones multi-turno o documentos largos.
- Solo soporta ingles; no hay capacidades multilingues.
- Entrenado sobre FineWeb, por lo que puede heredar sesgos y toxicidad del corpus web; no se documentan mitigaciones.
- No dispone de tool calling, agentes ni modo de razonamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no es adecuado para produccion por su falta de coherencia semantica y su arquitectura no estandar, que complica el despliegue con herramientas habituales.
- Los resultados de perplejidad son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-base
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Variante chat (misma serie): https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-chat
- Variante from-scratch-chat-training: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-from-scratch-chat-training
- Variante coreana base: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-base
- Variante 9.98k en base: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-en-base
- Variante 1.00k en base: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-base
