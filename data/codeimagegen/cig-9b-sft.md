# CodeImageGen/CIG-9B-SFT

## Resumen

CIG-9B-SFT (publicado en la model card como Pictor-9B-SFT) es un modelo de generacion de imagenes basado en codigo: recibe un prompt de texto y escribe un programa JavaScript cuyo renderizado en Chrome headless produce la imagen final. Lo desarrolla el equipo CodeImageGen y es una de las variantes de comparacion del articulo "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (arXiv:2612.02434). No es el modelo principal que libera el equipo; para ese proposito remiten a Pictor-27B.

Tecnicamente es un fine-tuning por SFT sobre Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8.950 millones de parametros (8.953.803.264 segun los pesos en safetensors), con pesos fusionados en fp16 y licencia Apache-2.0. El repositorio ocupa 18,4 GB e incluye ademas una cabeza MTP (multi-token prediction) opcional para decodificacion especulativa.

Su relevancia es metodologica: plantea la sintesis de imagenes como una tarea de generacion de codigo, lo que permite reutilizar infraestructura de LLM (transformers, vLLM, decodificacion especulativa) en lugar de depender de un difusor. En GenEval2 obtiene GM 26,4 y AM 57,5, cifras que deben leerse como referencia de una variante de ablacion, no como el estado del arte del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B), generacion de codigo JavaScript como representacion intermedia de imagen |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en fp16 fusionado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` como cabeza MTP opcional) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de unos 8,95 mil millones de parametros, y se somete a un ajuste supervisado (SFT) para una tarea concreta: dado un prompt textual, emitir un programa JavaScript que, ejecutado en Chrome headless, dibuja la imagen solicitada. No hay etapa de recompensa en esta variante: la model card indica explicitamente "Reward: none", lo que la situa como linea base de SFT frente a las variantes entrenadas con recompensas del articulo. Los pesos se distribuyen fusionados en fp16.

El dato de entrenamiento mas concreto disponible es el dataset asociado Pictor-SFT-35k, con 35.000 ejemplos, aunque la model card no detalla su composicion ni el numero total de tokens vistos. La innovacion tecnica destacable es doble: por un lado, el paradigma de imagen-como-codigo, que traslada el problema a un dominio donde el LLM ya es fuerte; por otro, la inclusion de una cabeza MTP para decodificacion especulativa, que acelera la generacion de programas largos sin cambiar el modelo base.

## Capacidades

- Generacion de codigo JavaScript a partir de descripciones en lenguaje natural, orientado a producir graficos y composiciones visuales.
- Generacion de imagenes por renderizado: la salida del modelo es un programa que se ejecuta en Chrome headless para obtener el fichero de imagen.
- Razonamiento de codigo multi-paso implicito: el programa generado suele requerir varias operaciones (formas, colores, posicionamiento, transformaciones) para componer la escena.
- Decodificacion especulativa mediante la cabeza MTP opcional incluida en el repositorio.
- Conversacional: el tag `conversational` sugiere soporte de formato de chat heredado de Qwen3.5, aunque la model card no documenta plantilla ni comportamiento conversacional especifico.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling, agentes, vision de entrada, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de ilustraciones vectoriales: el modelo puede generar programas JavaScript que dibujan diagramas, iconos o escenas simples, editables posteriormente a mano, lo que resulta util cuando se necesita una imagen reproducible y versionable en lugar de un binario opaco.
- Generacion de graficos para documentacion tecnica: dado un prompt describiendo un diagrama de flujo o una figura esquematica, el modelo emite codigo que se renderiza en Chrome headless e se integra en pipelines de documentacion estatica.
- Automatizacion de assets en CI/CD: al ser la salida codigo, los assets visuales pueden generarse, revisarse por diff y regenerarse de forma determinista en cada build, algo que encaja con la licencia Apache-2.0 y el formato transformers.
- Investigacion en generacion de imagenes basada en codigo: sirve como linea base de SFT para comparar contra variantes con recompensas (Pictor-27B y sus ablaciones) en el marco de GenEval2.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite medir ganancias de latencia en generacion de secuencias largas de codigo sobre un modelo de 9B.
- Generacion de visualizaciones de datos simples: prompts que describen graficos de barras, tartas o mapas esquematicos pueden traducirse a JavaScript con librerias de dibujo en canvas, adecuado para informes automatizados.
- Educacion y demostraciones: permite mostrar en un cuaderno o demo como un LLM escribe programas que producen imagenes, sin necesidad de desplegar un modelo de difusion aparte.

## Benchmarks y rendimiento

| Benchmark | Metrica | CIG-9B-SFT (Pictor-9B-SFT) |
|---|---|---|
| GenEval2 | GM | 26,4 |
| GenEval2 | AM | 57,5 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos alternativos dentro del mismo articulo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 22 y 24 GB como minimo.
- Cuantizacion: la model card no publica variantes cuantizadas; al ser un transformer estandar de arquitectura Qwen3.5, es plausible convertirlo a GGUF/AWQ/GPTQ con herramientas habituales, pero no esta validado por el autor.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para produccion; una RTX 4090 (24 GB) puede alojar el modelo en fp16 con contexto moderado, y una RTX 3090 (24 GB) queda al limite.
- Consumer GPU: cabe en RTX 4090 y RTX 3090 en fp16; en GPUs de 16 GB o menos seria necesario cuantizar, opcion no documentada por el autor.
- Despliegue: compatible con el stack transformers (libreria declarada) y con endpoints compatibles segun los tags; vLLM y TGI son opciones razonables al ser un modelo Qwen3.5, pero no estan verificadas en la model card. El pipeline de inferencia real requiere ademas Chrome headless y el repositorio de renderizado, aun no publicado.
- Latencia y throughput: no disponibles. La cabeza MTP opcional esta pensada para reducir latencia en decodificacion especulativa, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-9B-SFT (Pictor-9B-SFT) | ~8,95 B | No disponible | Imagen via codigo JavaScript, SFT | Apache-2.0 | Hugging Face |
| Pictor-27B | ~27 B (no confirmado) | No disponible | Imagen via codigo, modelo principal del paper | Apache-2.0 (segun proyecto) | Hugging Face |
| Pictor-27B-SFT | ~27 B (no confirmado) | No disponible | Imagen via codigo, linea base SFT | Apache-2.0 (segun proyecto) | Hugging Face |
| Qwen3.5-9B | ~8,95 B | No disponible | LLM generalista, modelo base | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, salvo los valores de GenEval2 de este modelo.

## Limitaciones y advertencias

- Es un modelo de comparacion, no el modelo principal del proyecto; el propio autor recomienda usar Pictor-27B para uso real.
- La salida es codigo JavaScript que debe renderizarse en Chrome headless; sin el repositorio de renderizado (aun no publicado) el modelo no produce imagenes por si solo.
- No hay etapa de recompensa en esta variante, por lo que la calidad visual queda por debajo de las versiones entrenadas con RL o preferencias.
- Riesgo de alucinacion de codigo: el JavaScript generado puede contener errores de sintaxis, APIs inexistentes o fallos en tiempo de ejecucion que rompan el renderizado.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta garantizado.
- Longitud de contexto no disponible, lo que impide planificar prompts largos o conversaciones multi-turno con seguridad.
- Sesgos: no documentados por el autor; al heredar de Qwen3.5-9B, arrastra los sesgos del modelo base y de los datos de SFT (35.000 ejemplos de los que no se detalla composicion).
- Licencia Apache-2.0 permite uso comercial, pero el pipeline completo depende de Chrome headless y del codigo de renderizado, cuya licencia no se especifica.
- El repositorio incluye una cabeza MTP opcional; ignorarla no impide la inferencia, pero desaprovecha la aceleracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/CIG-9B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo principal del proyecto: https://huggingface.co/CodeImageGen/Pictor-27B
- Variante SFT de 27B: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Ablacion IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablacion PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablacion avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Paper: https://arxiv.org/abs/2612.02434
- Pagina del proyecto: https://codeimagegen.github.io
