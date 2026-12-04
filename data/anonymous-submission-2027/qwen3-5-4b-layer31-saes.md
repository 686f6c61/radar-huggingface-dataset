# anonymous-submission-2027/qwen3.5-4B-layer31-saes

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un par de autoencoders dispersos (sparse autoencoders, SAE) entrenados sobre el flujo residual de la salida del bloque 31 (el ultimo de 32) de `Qwen/Qwen3.5-4B`. Los publica el usuario `anonymous-submission-2027`, presumiblemente en el contexto de una revision anonima, y su proposito es servir como herramienta de interpretabilidad: proyectar las activaciones de 2560 dimensiones del modelo base en un espacio disperso de decenas de miles de caracteristicas monosemanticas que puedan analizarse por separado.

Se distribuyen dos variantes que comparten corpus y receta de entrenamiento y solo difieren en el tipo de SAE: una Matryoshka BatchTopK con k = 100 y anchuras anidadas de 2.048, 16.384 y 65.536 caracteristicas (liberada como JumpReLU), y una TopK clasica con k = 100 y 40.960 caracteristicas, siguiendo las elecciones de Qwen-Scope (16 veces el tamano oculto con perdida auxiliar de 1/32). El entrenamiento se detuvo a los 73.170.944 tokens de los 1.000 millones previstos, por lo que son artefactos parciales.

La relevancia es doble: por un lado, permiten estudiar el modelo Qwen3.5-4B con tecnicas de diccionario disperso sin necesidad de reentrenar los SAE; por otro, la comparacion directa entre dos recetas sobre el mismo checkpoint y el mismo corpus constituye un banco de pruebas util para investigar como afecta la eleccion de arquitectura de SAE a la interpretabilidad resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (SAE) sobre el flujo residual; variantes Matryoshka BatchTopK (liberada como JumpReLU) y TopK |
| Parametros totales | No disponible (dos SAE con 65.536 y 40.960 caracteristicas respectivamente; el repositorio ocupa 2,2 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica al SAE; el modelo base se entreno con contexto de 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible como modelo; el corpus de entrenamiento cubre en, fr, de, it, pl, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | `sae_weights.safetensors` y `cfg.json` en formato de inferencia de sae_lens |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder de una sola capa oculta que mapea activaciones de 2560 dimensiones (la salida del bloque 31, `model.layers.31`) a un espacio disperso y las reconstruye. La variante `btk-mat/` usa BatchTopK con k = 100 y anchuras anidadas de 2.048, 16.384 y 65.536 caracteristicas, y se libera como JumpReLU aplicando el umbral aprendido durante el entrenamiento (el umbral movil de BatchTopK, identico para todas las caracteristicas). La variante `topk/` conserva las 100 activaciones mayores de cada token con 40.960 caracteristicas. Ambas se entrenaron con sae_lens 6.39.0.

El corpus son textos con formato de chat en seis idiomas (ingles, frances, aleman, italiano, polaco y ruso), usando la plantilla de chat de Qwen3.5-4B con el modo de razonamiento desactivado: mitad intercambios de instruccion inversa de MURI-IT y mitad articulos de CulturaX seguidos de una pregunta de tarea, sumando 73.184.965 tokens. Se empleo contexto de 4.096 tokens, tasa de aprendizaje constante de 1e-4 y 4.096 tokens por paso. Aunque se planificaron 1.000 millones de tokens, ambos SAE se liberan en la instantanea donde se detuvieron, tras 73.170.944 tokens, por lo que las curvas de reconstruccion y perdida auxiliar incluidas en el repositorio corresponden a ese punto intermedio. El codigo de construccion del corpus y el script de entrenamiento estan en `training/`, con `flash-linear-attention` entre las dependencias para las capas de atencion lineal de Qwen3.5.

## Capacidades

- Extraccion de caracteristicas interpretables del flujo residual del bloque 31 de Qwen3.5-4B mediante `sae.encode(x)`, con x de forma (n, 2560).
- Reconstruccion aproximada de las activaciones originales con `sae.decode(z)`.
- Analisis comparativo de dos arquitecturas de SAE (Matryoshka BatchTopK/JumpReLU y TopK) sobre el mismo checkpoint y corpus.
- Soporte de anchuras anidadas en la variante Matryoshka, lo que permite examinar las mismas caracteristicas a tres granularidades (2.048, 16.384 y 65.536).
- Estadisticas por caracteristica de frecuencia de activacion incluidas en `sparsity.safetensors`, utiles para filtrar caracteristicas muertas o de baja frecuencia.
- No realiza generacion de texto, razonamiento, codigo ni tool calling: es un artefacto de interpretabilidad, no un modelo generativo.

## Casos de uso

- Analisis de mecanismos internos de Qwen3.5-4B: codificar un conjunto de prompts con el modelo base, extraer las activaciones del bloque 31 y proyectarlas con el SAE para identificar caracteristicas asociadas a conceptos concretos (sintaxis, entidades, idioma, tono).
- Deteccion de caracteristicas activas por idioma: dado que el corpus cubre seis lenguas, permite estudiar si el modelo desarrolla caracteristicas especificas de idioma en la capa final del decodificador.
- Auditoria de sesgos y seguridad: localizar caracteristicas que se disparan ante terminos sensibles y medir su frecuencia de activacion con `sparsity.safetensors` para priorizar revisiones.
- Investigacion en interpretabilidad comparada: usar las dos variantes para medir como cambia la monosemanticidad y la reconstruccion al pasar de TopK a Matryoshka BatchTopK con el mismo presupuesto de dispersion (k = 100).
- Steering y edicion de activaciones: las direcciones del decodificador pueden emplearse para intervenir sobre el flujo residual y observar cambios conductuales en el modelo base, sujeto a validacion experimental.
- Docencia y reproduccion de experimentos: el repositorio incluye el corpus builder, el script de entrenamiento, `launch.sh` y `requirements.txt` con versiones fijadas, lo que facilita replicar el pipeline con sae_lens 6.39.0.
- Construccion de pipelines de monitoreo: integrar el SAE en un sistema que inspeccione activaciones en produccion para detectar desviaciones de distribucion o activaciones anomalas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye curvas de perdida de reconstruccion (MSE) y perdida auxiliar cada 100 pasos en `training_log.csv` y `learning_curve.png`, pero no se proporcionan valores numericos en la model card ni comparaciones con otros SAE.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 2,2 GB, por lo que la variante de 65.536 caracteristicas cabe holgadamente en cualquier GPU consumer con 8 GB o mas, y ambas variantes pueden cargarse en CPU para inferencia por lotes.
- GPU recomendadas: no se especifican; para codificar grandes volumenes de activaciones conviene una GPU con al menos 16-24 GB (RTX 4090, A100, H100) que permita lotes amplios junto con el modelo base.
- Cabe en GPU consumer: si, incluyendo tarjetas de gama media, ya que el SAE es un unico producto matricial de 2560 x 65.536 como maximo.
- Opciones de despliegue: `sae_lens` con `SAE.load_from_disk`, tal como muestra la model card; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4B-layer31-saes (este) | Matryoshka BatchTopK/JumpReLU y TopK | 65.536 / 40.960 | 4.096 tokens, 73,2 M tokens vistos | Apache 2.0 | Hugging Face, 7 descargas |
| SAE de Qwen-Scope (referencia citada en la model card) | TopK | No disponible | No disponible | No disponible | No verificada en la informacion proporcionada |
| SAE genericos de sae_lens para modelos abiertos | TopK / JumpReLU | Variable | Variable | Variable | Repositorios de la comunidad |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; la unica referencia explicita es Qwen-Scope, cuyas elecciones de diseno (16 veces el tamano oculto, perdida auxiliar 1/32) se replican en la variante TopK.

## Limitaciones y advertencias

- Entrenamiento incompleto: los SAE se detuvieron a los 73,2 millones de tokens de los 1.000 millones planificados, por lo que la calidad de las caracteristicas es sustancialmente inferior a la de un SAE convergido.
- Cobertura limitada a una sola capa: solo cubre la salida del bloque 31; no permite analisis por capas ni estudios de circuitos que requieran SAE en capas intermedias.
- Corpus restringido a seis idiomas (en, fr, de, it, pl, ru) y a plantilla de chat con razonamiento desactivado; el comportamiento sobre otros idiomas o sobre el modo de razonamiento activado no esta caracterizado.
- Riesgo de caracteristicas poco fiables: con tan pocos tokens vistos es probable una proporcion elevada de caracteristicas muertas o de baja frecuencia; conviene consultar `sparsity.safetensors` antes de extraer conclusiones.
- No es un modelo generativo: no debe evaluarse con benchmarks de MMLU, HumanEval o GSM8K, y su uso indebido como si lo fuera produciria resultados sin sentido.
- Licencia Apache 2.0 heredada de Qwen3.5-4B; el uso comercial del SAE esta permitido, pero el del modelo base queda sujeto a los terminos de Qwen.
- Publicacion anonima sin revision por pares visible: los resultados deben tratarse como preliminares hasta que exista una validacion independiente.
- No se declaran sesgos especificos del SAE; los sesgos del modelo base pueden reflejarse en las caracteristicas aprendidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anonymous-submission-2027/qwen3.5-4B-layer31-saes
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Libreria sae_lens: https://github.com/jbloomAus/SAELens
