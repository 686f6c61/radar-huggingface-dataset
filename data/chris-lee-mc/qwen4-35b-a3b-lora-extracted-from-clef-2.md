# chris-lee-mc/Qwen4-35B-A3B-LoRA-extracted-from-Clef-2

## Resumen

El repositorio `chris-lee-mc/Qwen4-35B-A3B-LoRA-extracted-from-Clef-2` publica un adaptador LoRA extraido del modelo de decision multimodal Clef 2 de Cloudflare, pensado para aplicarse sobre el modelo base Qwen4-35B-A3B (arquitectura Mixture-of-Experts de Alibaba Cloud). El adaptador convierte a Qwen4 en un "modo de decision rapida": responde preguntas de si/no (etiqueta interna `noul`), eleccion multiple (`choice`) y puntuacion ordenada (`score`) en un solo pase, devolviendo una probabilidad por opcion en lugar de generar texto token a token. La idea es que un mismo modelo en memoria pueda hacer tanto respuesta rapida como razonamiento extendido ("thinking mode"), derivando a este ultimo solo cuando la confianza del adaptador es baja.

El autor no ha entrenado nada: es una extraccion no oficial y comunitaria de los pesos de decision de Clef 2 separados del base, con el objetivo de que un unico Qwen 4 en memoria pueda desempenar ambas tareas. Se publican dos variantes del adaptador (pequeno de 0,58 GB y completo de 4,3 GB), junto con la cabeza de decision de Cloudflare (0,22 GB) que transforma los estados ocultos finales en una puntuacion por opcion. Es relevante porque propone un patron de "System 1 / System 2" aplicable a agentes que deben clasificar rapidamente y escalar a razonamiento solo en casos dudosos.

El repo no incluye Qwen4-35B-A3B ni el tokenizador; el despliegue documentado se ha probado con MLX en Apple silicon y con llama.cpp, con archivos PEFT incluidos pero solo parcialmente probados. No es un proyecto avalado, patrocinado ni revisado por Cloudflare ni por Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) aplicado sobre Qwen4-35B-A3B (transformer Mixture-of-Experts; adaptador modifica matrices de atencion, atencion lineal, expertos compartidos y expertos enrutados) mas cabeza de decision de Clef 2 (pequeno transformer) |
| Parametros totales | No disponible para el adaptador (repo de 16,4 GB; recuento de parametros sin verificar). El base Qwen4-35B-A3B se nombra con 35B y A3B, pero no se confirman en la informacion disponible |
| Parametros activos | No disponible (el nombre sugiere ~3B activos, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (MLX/PEFT). El ejemplo usa el base en 4 bits (`Qwen4-35B-A3B-oQ4e-mtp`). Compatible con llama.cpp (GGUF) segun los tags |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX y PEFT), GGUF (llama.cpp), fichero de adapter `clef2_adapter-*`, fichero de cabeza de decision de 0,22 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA extraido de Cloudflare Clef 2 y aplicado sobre Qwen4-35B-A3B. Segun la model card, modifica las matrices de atencion, atencion lineal, expertos compartidos y expertos enrutados; el resto de los pesos proviene del base. La cabeza de decision de Cloudflare es un transformer pequeno que convierte los estados ocultos finales en una puntuacion por opcion y requiere el adaptador (con el adaptador desactivado, la salida del base es identica bit a bit a Qwen 4 sin tocar).

El autor no entreno ningun componente: extrajo los pesos de decision de Clef 2 y los separo del base. La model card no informa del numero de tokens de entrenamiento, la composicion del dataset ni si Clef 2 uso RLHF/DPO. El esquema de peticion de Clef 2 (estado en texto, JSON, imagen o video, mas un schema con las respuestas permitidas) es el mismo que usan Jev y SystemOne. El patron operativo es: el adaptador produce una distribucion sobre opciones; si la confianza supera un umbral (configurable con `--cutoff`) se usa directamente, y si no se desactiva el adaptador y Qwen 4 razona paso a paso.

## Capacidades

- Preguntas booleanas (`noul`): devuelve la probabilidad de que la afirmacion sea verdadera.
- Eleccion multiple (`choice`): devuelve una distribucion de probabilidad sobre opciones nombradas.
- Puntuacion ordenada (`score`): devuelve la puntuacion esperada en una escala ordenada.
- Respuestas en un solo pase, sin decodificacion autoregresiva de texto ni parseo de la salida.
- Entrada multimodal: texto, JSON, imagenes y video (tag `image-text-to-text`); el base provisto de ejemplo es multimodal y se prueba con capturas de pantalla.
- Modo de decision rapida combinado con razonamiento extendido de Qwen 4 (etiquetas think) para derivar los casos dudosos.
- Compatibilidad con PEFT y llama.cpp (GGUF) para integracion en pipelines existentes.
- No incluye tool calling ni function calling: la salida es una probabilidad por opcion, no acciones estructuradas.

## Casos de uso

- Triaje de tickets de soporte: el adaptador decide en un pase a que equipo corresponde un mensaje (`choice`), con la opcion de derivar a razonamiento extendido los tickets con probabilidad baja. La model card menciona explicitamente este escenario como motivacion.
- Verificacion de estado de facturas: clasificar una factura como `paid`, `overdue` o `draft` y responder si el importe supera un umbral (ejemplo de la model card: factura de 1.250 USD -> `overdue` con 0,98 y >1.000 USD con 0,96).
- Agentes con bucle de control: comprobar tras cada paso si una accion ha funcionado o si hay que corregir el plan, usando imagenes de pantalla como estado; la model card reporta acierto completo en 80 pantallas dibujadas (0,47 s frente a ~2 s razonando).
- Enrutamiento de mensajes y guardas de calidad: dosificar el coste de inferencia evaluando primero con el adaptador y escalando a razonamiento solo en el 22,5% de casos menos seguros (dato de la model card en 600 preguntas publicas).
- Sistemas de puntuacion ordenada: priorizar casos (urgencia, riesgo) con un score esperado y umbral configurable, en lugar de pedir un entero a un modelo generativo.
- Seudonimo enrutado de on-call o rotaciones: seleccionar destinatario de un traspaso; el ejemplo de la model card muestra que el adaptador pequeno puede errar y que el razonamiento lo corrige (Ana con 0,31 -> razonamiento de Qwen corrige a Cy tras 993 tokens, 21,74 s).
- Despliegue local en Apple silicon: MLX permite un servidor completo con el formato de peticion de Clef 2 y escalado al razonamiento (`server/`), util en entornos sin GPU NVIDIA.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Evaluacion | Adaptador pequeno | Adaptador completo | Qwen 4 con razonamiento |
|---|---|---|---|
| 900 preguntas publicas de texto (acierto) | 91,0% | 91,6% | no disponible |
| 600 preguntas publicas (acierto) | no disponible | 85,8% | 85,3% (razonando en todas) |
| 600 preguntas: respuesta rapida + razonamiento en el 22,5% menos fiable | no disponible | 86,3% | - |
| Cabeza de decision sobre 100 preguntas (sin adaptador / con adaptador) | - | - | 51/100 sin adaptador, 83/100 con adaptador |
| 80 pantallas dibujadas (juicio "funciono?" y "plan obsoleto?") | no disponible | 100% acierto, 0,47 s frente a ~2 s | - |
| 40 juicios de "click desde coordenadas" | no disponible | 29/40 correctos | no disponible |
| Ejemplo de rotacion (5 preguntas) | Derivadas 4/5 | Derivadas 3/5 | - |

El autor advierte que la ganancia de precision del esquema adaptador + razonamiento selectivo "no muestra ganancia" frente al razonamiento completo. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El ejemplo MLX necesita un Mac con Apple silicon con unos 40 GiB de memoria libre y unos 36 GB de disco (modelo base de ejemplo `Qwen4-35B-A3B-oQ4e-mtp`, ~35 GB).
- Adaptador pequeno: 0,58 GB en disco; adaptador completo: 4,3 GB; cabeza de decision: 0,22 GB. El modelo base no esta incluido.
- GPU: solo se documenta el despliegue en "un Mac de gama alta con Apple silicon". No hay datos de GPU NVIDIA ni de VRAM estimada para el modelo completo (el tamano de pesos no esta verificado en el repo y no debe inferirse).
- Despliegue: MLX (libreria principal, mlx 0.32.5, torch 2.15.0, transformers 5.27.1, mlx-vlm 0.8.4) y llama.cpp; PEFT incluido pero solo parcialmente probado. No hay documentacion de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia: decision de un pase en ~0,47 s por pantalla segun la model card; el razonamiento de escalado puede tardar decenas de segundos (ejemplo: 993 tokens, 21,74 s). No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | MoE base (generativo) | 35B totales (A3B, no confirmado) | No disponible | 85,3% en 600 preguntas con razonamiento (reportado por el autor) | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Clef 2 (Cloudflare) | Modelo de decision multimodal | No disponible | No disponible | 91,6% con adaptador completo en 900 preguntas (reportado por el autor) | Apache-2.0 segun el repo extraido | Hugging Face (Cloudflare/clef-2) |
| Adaptador extraido (este) | LoRA + cabeza de decision sobre Qwen4 | Adaptador 0,58 / 4,3 GB + cabeza 0,22 GB | No disponible | 91,0-91,6% en 900 preguntas; 100% en 80 pantallas | Apache-2.0 | Hugging Face (este repo) |

No hay informacion sobre otros modelos comparables en la busqueda.

## Limitaciones y advertencias

- Extraccion no oficial y comunitaria: no ha sido revisada, patrocinada ni avalada por Cloudflare ni por Alibaba Cloud.
- El recuento de parametros del repo no esta verificado; no se debe deducir tamano de pesos ni VRAM a partir de el.
- No se informa de idiomas soportados; el rendimiento multilingue no esta publicado.
- El juicio de clicks a partir de coordenadas fallo 11 de 40 veces.
- En el ejemplo de rotacion el adaptador pequeno eligio persona equivocada en 1 de 5 y el completo en 2 de 5; solo el razonamiento de escalado corrigio el caso.
- La ganancia de precision del esquema adaptador + razonamiento selectivo frente al razonamiento completo no esta demostrada (el propio autor la califica de "sin ganancia").
- Los archivos PEFT estan incluidos pero solo parcialmente probados; la via validada es MLX y llama.cpp en Apple silicon.
- El modelo base y el tokenizador no estan incluidos; se necesita descargar Qwen4-35B-A3B (~35 GB en 4 bits) y revisiones concretas por separado.
- Riesgo de alucinacion: el adaptador devuelve probabilidades, no texto, pero la cabeza de decision puede estar mal calibrada y el umbral `--cutoff` es el unico control. No hay datos de calibracion publicados.
- El adaptador modifica las matrices de atencion, atencion lineal y expertos; no se documentan sesgos conocidos del modelo ni del adaptador.

## Enlaces

- Hugging Face (repo del adaptador): https://huggingface.co/chris-lee-mc/Qwen4-35B-A3B-LoRA-extracted-from-Clef-2
- Modelo base de decision (Cloudflare): https://huggingface.co/Cloudflare/clef-2
- Anuncio de Clef 2 (Cloudflare changelog): https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/
- Modelo base generativo (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base 4-bit MLX usado en el ejemplo: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp (revision 1818a053e7a73515b84be7661dd628c4db7e375f)
- Tokenizador usado en el ejemplo: https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX (revision 94b68597b3085984977f986cbcf6bb1167dbe59b)
