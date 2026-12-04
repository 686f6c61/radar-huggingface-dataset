# llaa33219/CWEM-KAN-LM-100k-en-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-100k-en-from-scratch-chat-training es un modelo de generacion de texto a nivel de byte (vocabulario de 256 valores, sin tokenizador) de tan solo 100.048 parametros, entrenado desde inicializacion aleatoria exclusivamente sobre el dataset HuggingFaceTB/smoltalk, sin fase de preentrenamiento. Lo desarrolla el autor independiente llaa33219 y forma parte de una serie de 30 modelos (5 tamanos x 3 recetas x en/ko) construidos sobre el mismo backbone V7 CWEM-KAN.

Su interes no es la competicion en capacidad general, sino la exploracion de una arquitectura alternativa: sustituye el bloque feed-forward convencional por una KAN (Kolmogorov-Arnold Network) con base de wavelets de Chebyshev y matriz de evaluacion, y prescinde por completo de la autoatencion en favor de convoluciones causales depthwise. El modelo demuestra que una red de 100k parametros puede aprender formato conversacional y perplexity de byte razonable (4,472 en validacion) sobre smoltalk.

Es relevante como referencia de investigacion en arquitecturas eficientes y modelos de juguete reproducibles, no como herramienta de produccion. Su ventana de contexto es de 256 bytes y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7: convoluciones causales depthwise (FIR) + bloque feed-forward KAN con wavelets de Chebyshev; sin autoatencion |
| Parametros totales | 100.048 (medidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parametros de configuracion: d_model 48, hidden 96, grado polinomial 4, levels 1 (N = 2 soportes wavelet).

## Arquitectura y entrenamiento

El modelo opera a nivel de byte: lee y escribe UTF-8 crudo con un vocabulario de exactamente 256 valores, sin tokenizador, sin BPE ni fichero de vocabulario. El byte 0 (NUL) se usa como EOS y como frontera de documento o turno. Alrededor del backbone V7 se dispone un arnes de lenguaje: embeddings de token y posicion, dos mezcladores FIR causales depthwise (convoluciones estrictamente causales, sin autoatencion) con LayerNorm, el bloque feed-forward KAN en conexion residual y una cabeza de salida atada.

El bloque KAN evalua en cada arista una funcion univariante expandida en una base wavelet compacta: N = 2^levels soportes particionan el dominio de entrada, cada soporte usa una coordenada local z y evalua polinomios de Chebyshev T_m mediante la recurrencia estable T_0 = 1, T_1 = z, T_m = 2zT_(m-1) - T_(m-2); los valores de base y los coeficientes aprendidos se combinan como un unico producto matricial (Y = Psi @ W), la "matriz de evaluacion" del nombre. La version V7 aprende un warp de rejilla de nudos libres por caracteristica de entrada (los soportes se desplazan), impone continuidad c0 entre fronteras de soporte y ejecuta en fp32 completo (TF32 desactivado) con CUDA graphs.

El entrenamiento parte de inicializacion aleatoria solo con smoltalk, sin preentrenamiento, usando la plantilla simple `User: {content}\nAssistant: {content}\n` sin tokens especiales de tipo ChatML. No se documentan en la informacion disponible el numero de tokens vistos, la composicion detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte en ingles, con formato de asistente aprendido de smoltalk.
- Reproduccion de estructuras tecnicas presentes en smoltalk: indentacion de codigo y LaTeX espontaneo.
- Conversacion de un solo turno con la plantilla `User:` / `Assistant:`.
- Delimitacion de turnos y documentos mediante el byte EOS (NUL).
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidad multilingue limitada al ingles (la serie incluye variantes en coreano, no este modelo).
- No tiene modo thinking, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas KAN: servir como punto de partida reproducible para estudiar como se comporta una KAN con base wavelet en generacion de lenguaje a escala minima, comparando con las otras tallas de la serie (1.00k, 9.98k, 1.11M, 10.8M).
- Experimentos docentes sobre modelos de lenguaje: su tamano de 100k parametros y su naturaleza byte-level permiten inspeccionar pesos y activaciones en un portatil, ilustrando conceptos de perplexity, contexto y formato conversacional.
- Pruebas de pipelines de entrenamiento desde cero: validar recetas de entrenamiento (plantilla de chat, EOS como frontera) sobre smoltalk sin coste de preentrenamiento.
- Generacion de texto de relleno con estilo tecnico: producir fragmentos con formato de codigo o LaTeX para pruebas de renderizado y maquetacion, asumiendo baja coherencia semantica.
- Benchmark de referencia para tecnicas byte-level: medir perplexity de byte (4,472 en validacion) como linea base frente a variantes con tokenizador en estudios comparativos.
- Analisis de eficiencia arquitectonica: evaluar el coste y el comportamiento de convoluciones causales frente a autoatencion en modelos de muy baja escala.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | HuggingFaceTB/smoltalk | Perplexity de validacion a nivel de byte | 4,472 |

Comparativa interna de la serie de 100k parametros en ingles (perplexity de validacion, manifiesto de publicacion):

| Receta | Perplexity |
|---|---|
| base | 5,64 |
| from-scratch-chat-training (este modelo) | 4,47 |
| chat | 4,52 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB en fp32 (100.048 parametros x 4 bytes), por lo que cabe en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: al usar safetensors, requiere cargar los pesos con la implementacion del autor (repositorio cwem-kan); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el contexto de 256 bytes limita drasticamente la generacion por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (byte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-100k-en-from-scratch-chat-training | 100.048 | 256 bytes | 4,472 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-chat | 100.048 | 256 bytes | 4,52 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-base | 100.048 | 256 bytes | 5,64 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-en-from-scratch-chat-training | 9.984 | 128 bytes | 7,49 | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Escala minima: con 100.048 parametros no puede mantener coherencia semantica ni conocimiento factual; la generacion es en gran medida imitacion de formato.
- Contexto de 256 bytes: insuficiente para conversaciones multi-turno reales o documentos.
- Solo ingles; sin capacidades multilingues.
- Riesgo elevado de alucinacion y de texto incoherente, especialmente fuera del dominio de smoltalk.
- Sesgos heredados del dataset smoltalk, no evaluados ni mitigados segun la informacion disponible.
- Entrenado solo sobre smoltalk sin preentrenamiento: el conocimiento del mundo es practicamente nulo.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion por su calidad y tamano.
- Requiere la implementacion especifica del autor para cargar los pesos; no hay integracion estandar documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-from-scratch-chat-training
- Repositorio del proyecto: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Variante chat de la misma talla: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-chat
- Variante base de la misma talla: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-base
- Variante coreana de la misma talla: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-from-scratch-chat-training
