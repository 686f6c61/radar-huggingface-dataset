# empero-ai/Quark-150M-1M-Base

## Resumen

Quark-150M-1M-Base es un modelo de lenguaje base de tipo decoder-only desarrollado por empero-ai, con aproximadamente 165,3 millones de parametros totales (140,0 millones sin contar los embeddings) y una ventana de contexto de 1.048.576 tokens. Se trata de un checkpoint de investigacion que extiende el modelo Quark-150M-128K-Base mediante un entrenamiento adicional de unos 0,75 mil millones de tokens a secuencias completas de un millon de tokens. Su relevancia radica en que demuestra que un modelo de escala muy reducida puede sostener dependencias de contexto extremadamente largas mediante una arquitectura hibrida que combina atencion local con ventana deslizante y atencion global completa.

La arquitectura emplea 16 capas, de las cuales 12 son locales (ventana deslizante de 256 tokens) y 4 son globales (atencion causal completa con grouped-query attention de 12 cabezas de consulta y 4 de clave/valor). Solo las capas globales mantienen una cache key/value completa, lo que reduce drasticamente el estado de inferencia en contextos de un millon de tokens. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors float32, con un tamano de repositorio de 0,7 GB.

Este checkpoint forma parte de una familia de modelos (Quark-150M) que documenta el ciclo completo de entrenamiento: preentrenamiento, extension de contexto progresiva (32K, 128K, 1M), ajuste supervisado y aprendizaje por refuerzo con GRPO. No ha sido ajustado por instrucciones, aunque su mezcla de entrenamiento de contexto largo incluye datos con formato de chat y de uso de herramientas. El autor lo presenta explicitamente como artefacto de investigacion sin evaluacion para produccion ni entrenamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido (12 capas de atencion local con ventana deslizante + 4 capas de atencion global completa), con convolucion causal corta doblemente compuerta, QK-norm, attention sinks aprendidos y residuales de valor compuertados |
| Parametros totales | 165.254.528 (165,3M); 140,0M sin embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors; el autor menciona que bfloat16 reduce el uso de memoria a la mitad) |
| Idiomas soportados | Ingles (segun la model card y los tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con anchura 768, 12 cabezas de atencion de tamano 64 y embeddings de entrada/salida atados. Doce capas usan atencion de ventana deslizante sobre los ultimos 256 tokens con RoPE (base 10.000), QK-norm y un attention sink aprendido por cabeza; en paralelo corre una convolucion causal corta doblemente compuerta de kernel 4, y ambas se mezclan por canal. Las cuatro capas globales (una cada cuatro) aplican atencion causal completa con grouped-query attention (12 cabezas de consulta, 4 de clave/valor), RoPE con base 4M y QK-norm. Ademas, cada atencion posterior a la primera mezcla sus valores con los de la primera capa mediante una compuerta por token y por cabeza (gated value residuals). El flujo residual usa actualizaciones escaladas por profundidad con RMSNorm antes y despues de cada subcapa (sandwich norm) y se mantiene en float32 aunque los pesos esten en bfloat16. El MLP es compuertado con activacion squared-ReLU y tamano oculto 2048. El tokenizador es BPE a nivel de byte con 32.768 tokens (tabla de embeddings rellenada a 32.896), donde cada etiqueta de chat es un unico token.

El entrenamiento parte de Quark-150M-128K-Base y anade 720 pasos de 1.048.576 tokens cada uno (unos 0,75 mil millones de tokens en total), con una sola secuencia de un millon de tokens por paso de optimizador y paralelismo de contexto en zig-zag sobre dos GPUs. La mezcla de datos combina sesiones continuas de herramientas y evidencia que abarcan el millon de tokens completo (20%), sesiones sinteticas de uso de herramientas y agentes (20%), tareas sinteticas de contexto largo como needles, seguimiento de estado y libros contables (10%), libros y PDF largos de PG-19 y FinePDFs (20%) y replay de la distribucion de preentrenamiento (30%). El calentamiento llega a una tasa de aprendizaje maxima de 5e-5 en 20 pasos y decae con coseno hasta 5e-6. Para la extension posicional, las capas globales mantienen RoPE base 4M y anaden escalado tipo YaRN (factor 8, longitud de referencia 131.072); las capas locales no se modifican. En total, el modelo acumula aproximadamente 507 mil millones de tokens de entrenamiento, de los cuales los ultimos 0,75 mil millones corresponden a la fase de un millon de tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base, sin ajuste por instrucciones.
- Razonamiento sobre documentos largos: dependencias entre informacion temprana y preguntas planteadas cientos de miles de tokens despues.
- Seguimiento de estado y tareas tipo needles o libros contables dentro de ventanas de un millon de tokens.
- Uso de herramientas: la mezcla de entrenamiento incluye sesiones sinteticas de tool calling y agentes, con tokens dedicados para llamadas a herramientas en el tokenizador.
- Formato de chat: el tokenizador reserva tokens unicos para etiquetas de conversacion, y la mezcla de contexto largo incluye datos con formato de chat.
- Capacidades multilingues limitadas: el modelo esta etiquetado unicamente para ingles, aunque el replay de preentrenamiento incluye texto web multilingue.
- No dispone de modo de pensamiento privado ni de vision o audio en este checkpoint (el SFT de la familia introduce pensamiento privado y uso de herramientas).
- Eficiencia de estado de inferencia: solo 4 capas mantienen cache key/value completa; las locales guardan 255 tokens de claves/valores y un estado de convolucion de 3 tokens.

## Casos de uso

- Investigacion sobre atencion de contexto largo: el modelo permite estudiar como un transformer de 165M sostiene dependencias a un millon de tokens con solo cuatro capas de atencion global, comparando el comportamiento de capas locales y globales en tareas controladas.
- Recuperacion aumentada con documentos masivos: se puede introducir un corpus completo de cientos de miles de tokens y formular preguntas cuya respuesta dependa de un fragmento temprano, aprovechando la ventana de 1.048.576 tokens sin trocear el documento.
- Analisis de libros y PDF largos: con soporte para PG-19 y FinePDFs en entrenamiento, el modelo puede usarse para tareas de continuacion, resumen extractivo o localizacion de pasajes en obras completas.
- Experimentos de agentes y tool calling: los tokens dedicados y las sesiones sinteticas de herramientas permiten investigar el encadenamiento de llamadas y la seleccion de resultados relevantes entre distractores.
- Base para ajuste supervisado y RL: al ser el punto de partida de Quark-150M-1M-SFT y Quark-150M-1M-RL, sirve como referencia para estudiar la transferencia de contexto largo a tareas de chat y razonamiento con refuerzo.
- Prototipado de bajo coste en una sola GPU: con 165M de parametros y pesos en bfloat16 (unos 330 MB), se puede desplegar en GPUs de consumo para experimentar con decodificacion y ventanas largas antes de escalar a modelos mayores.
- Evaluacion de eficiencia de cache KV: util para medir el ahorro real de memoria y latencia del diseno hibrido frente a un transformer de atencion completa con el mismo contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,66 GB; en bfloat16, unos 0,33 GB. El estado de inferencia es reducido gracias a que solo 4 capas mantienen cache key/value completa, aunque el flujo residual se mantiene en float32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para secuencias cortas; para secuencias de un millon de tokens se recomienda una GPU de datacenter (A100 40/80 GB, H100) por el coste de computo de las capas globales sobre el contexto completo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, al menos para contextos moderados; el limite practico lo impone la longitud de secuencia, no el tamano de los pesos.
- Opciones de despliegue: transformers (version >= 5.23, probado con 5.23.0) con `trust_remote_code=True`, ya que el codigo de modelado se distribuye con los pesos. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que la generacion por lotes funciona con el padding izquierdo por defecto del tokenizador y que la decodificacion voraz produce repeticiones, por lo que recomienda muestreo con temperatura 0,7, top_p 0,9 y penalizacion de repeticion 1,1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Quark-150M-1M-Base | 165,3M | 1.048.576 | Apache 2.0 | Modelo base de investigacion, sin benchmarks publicados, solo ingles |
| Quark-150M-128K-Base | 165,3M (misma familia) | 131.072 | Apache 2.0 | Checkpoint previo del que deriva; sin extension YaRN a 1M |
| Quark-150M-1M-SFT | No disponible | 1.048.576 (segun familia) | Apache 2.0 | Ajuste supervisado del 1M base con chat, pensamiento privado y herramientas |
| Quark-150M-1M-RL | No disponible | 1.048.576 (segun familia) | Apache 2.0 | Version tras GRPO; entrenamiento en curso |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no es un producto, que no ha sido evaluado para uso en produccion y que carece de entrenamiento de seguridad.
- Sin ajuste por instrucciones: es un modelo base, por lo que no sigue instrucciones de forma fiable y requiere prompting de continuacion o un ajuste posterior.
- Alucinacion y errores facticos: como cualquier modelo pequeno, comete errores de hechos y de razonamiento, y puede generar texto sesgado o danino.
- Decodificacion voraz problematica: el propio autor advierte que los modelos base pequenos se repiten bajo decodificacion greedy; se recomienda muestreo con penalizacion de repeticion.
- Limitacion idiomatica: etiquetado solo para ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja desplegarlo sin evaluacion y salvaguardas propias, y prohibe usarlo para decisiones que afecten a personas.
- Requisito tecnico: necesita `transformers>=5.23` y `trust_remote_code=True`, lo que implica ejecutar codigo de modelado distribuido con los pesos; conviene revisarlo antes de usarlo en entornos sensibles.
- Coste de contexto extremo: aunque el estado de cache es reducido, procesar secuencias de un millon de tokens exige recursos de computo considerables en las capas globales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-1M-Base
- Modelo base previo: https://huggingface.co/empero-ai/Quark-150M-128K-Base
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
