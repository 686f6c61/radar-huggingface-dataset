# 8bitniksis/Flower-1.36B-A0.3B-Instruct

## Resumen

Flower-1.36B-A0.3B-Instruct es un checkpoint conversacional bilingue (ruso e ingles) desarrollado por el usuario 8bitniksis, obtenido mediante ajuste supervisado (SFT) sobre el modelo base Flower-1.36B-A0.3B-Base. Se trata de un modelo experimental de arquitectura MoE con enrutamiento top-2, disenado para explorar el paradigma de "expertos con bucles" (Flower Looped MoE) en un regimen de parametros muy contenido: 1.359 millones de parametros unicos, de los cuales solo entre 302 y 340 millones se activan por token segun la ruta de enrutamiento.

El modelo parte del checkpoint Base 122000 y se entrena durante 5.000 pasos de SFT sobre dialogos humanos en ruso e ingles, mezclados con semilla 1337 antes del empaquetado. Su ventana de contexto es de solo 2.048 tokens, lo que lo situa en la gama baja de modelos conversacionales actuales, pero su interes reside en la relacion entre parametros totales y activos: la arquitectura Flower Looped MoE ejecuta 20 bloques sobre 16 bloques distintos, lo que introduce reutilizacion de capas y un coste computacional por token notablemente inferior al de un transformer denso del mismo tamano.

Es relevante ahora por dos motivos: por un lado, es un ejemplo temprano de arquitectura MoE con reutilizacion de bloques en un modelo de menos de 2B de parametros, un regimen poco explorado; por otro, su runtime nativo (`flower-lm`) esta restringido, lo que lo convierte en una pieza de investigacion mas que en una herramienta de produccion. La licencia no esta declarada y el repositorio no tiene descargas ni interacciones, lo que sugiere un lanzamiento muy reciente y de alcance limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flower Looped MoE (transformer con 16 bloques distintos y 20 ejecuciones de bloque, 16 expertos enrutados por bloque, top-2, un experto compartido) |
| Parametros totales | 1.359.258.624 |
| Parametros activos | 302.294.016–340.042.752 por token (incluida la proyeccion de salida) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye FP16 nativo) |
| Idiomas soportados | Ruso e ingles |
| Licencia | no disponible |
| Formato de pesos | `weights.pt` (PyTorch, FP16, 2,72 GB) mas `manifest.json` con checksums SHA-256 |
| Vocabulario | BPE de 32.776 tokens |
| Runtime | `flower-lm` (Python, requiere CUDA; codigo con acceso restringido) |

## Arquitectura y entrenamiento

La arquitectura es una variante MoE denominada Flower Looped MoE. El modelo contiene 16 bloques distintos pero ejecuta 20 pasos de bloque, de modo que algunos bloques se reutilizan en el recorrido hacia delante. Cada bloque dispone de 16 expertos enrutados con enrutamiento top-2 y un experto compartido adicional, lo que da lugar a una activacion dispersa por token. El numero "A0.3B" del nombre hace referencia a los parametros unicos activados en una ruta de token, incluida la proyeccion de salida, que oscilan entre 302 y 340 millones segun la ruta concreta. El vocabulario BPE tiene 32.776 entradas.

El entrenamiento parte del checkpoint Base 122000 y aplica 5.000 pasos de ajuste supervisado sobre dialogos humanos en ruso e ingles, mezclados con semilla 1337 antes del empaquetado. La mezcla supervisada incluye conjuntos de control de calidad y dialogos como Natural Questions Open y TyDi QA, ademas de otras fuentes de dialogo y QA de autoria humana. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; no hay informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con respuestas breves y fluidas.
- Respuesta a preguntas de conocimiento general, apoyada en la mezcla de SFT con Natural Questions Open y TyDi QA.
- Dialogo multi-turno dentro de la ventana de contexto de 2.048 tokens.
- Capacidad bilingue limitada a los dos idiomas declarados; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo de pensamiento (thinking mode), vision ni audio.
- No se documenta capacidad de generacion de codigo ni de matematicas de forma especifica.

## Casos de uso

- Prototipado de asistentes conversacionales bilingues ruso-ingles: el modelo puede mantener dialogos cortos con respuestas fluidas, adecuado para demos y pruebas de concepto donde el contexto no supere 2.048 tokens.
- Investigacion sobre arquitecturas MoE con reutilizacion de bloques: sirve como referencia para estudiar como afecta el enrutamiento top-2 con experto compartido y bloques repetidos al coste por token y a la calidad.
- Respuesta a preguntas sobre documentos breves: con la ventana de 2.048 tokens puede procesar articulos cortos o fragmentos de FAQ y responder en ruso o ingles.
- Generacion de texto asistida en entornos con recursos limitados: al activar solo entre 302 y 340 millones de parametros por token, el coste de inferencia es inferior al de un modelo denso de 1.36B, lo que lo hace atractivo para experimentos en GPU de gama media.
- Evaluacion comparativa de tecnicas de SFT: el checkpoint documenta 5.000 pasos de ajuste sobre una mezcla concreta, lo que permite reproducir o contrastar recetas de ajuste supervisado en modelos pequenos.
- Traduccion informal ruso-ingles en contextos de chat: aunque no se declara como modelo de traduccion, su naturaleza bilingue permite usarlo para borradores de traduccion en conversaciones cortas.
- Docencia y experimentacion con runtimes propios: util para quienes quieran estudiar el ecosistema `flower-lm` y la carga de bundles MoE con checksums verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,7 GB solo para pesos, mas memoria para activaciones y cache KV; un entorno practico parte de 4-6 GB en funcion del lote y la longitud de contexto.
- GPU recomendadas: no hay datos oficiales; por tamano, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter como A100 o H100 sin necesidad de paralelismo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 6 GB de VRAM en FP16; no se distribuyen cuantizaciones GGUF ni INT8.
- Opciones de despliegue: unicamente el runtime nativo `flower-lm` (Python, CUDA), cuyo codigo esta restringido. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flower-1.36B-A0.3B-Instruct | 1,36B | 0,30–0,34B | 2.048 | no disponible | Pesos FP16, runtime restringido |
| Qwen2.5-1.5B-Instruct | 1,54B | denso | 32.768 | Apache 2.0 | Pesos safetensors, GGUF, amplio soporte |
| SmolLM2-1.7B-Instruct | 1,71B | denso | 8.192 | Apache 2.0 | Pesos safetensors, GGUF, amplio soporte |
| TinyLlama-1.1B-Chat | 1,10B | denso | 2.048 | Apache 2.0 | Pesos safetensors, GGUF, amplio soporte |

La comparativa es estructural: los tres modelos densos citados son alternativas de tamano similar con licencias permisivas y soporte amplio en herramientas de inferencia, mientras que Flower-1.36B-A0.3B-Instruct destaca por su arquitectura MoE con reutilizacion de bloques y un coste por token mucho menor, pero queda limitado por su contexto de 2.048 tokens, la ausencia de licencia declarada y un runtime propietario restringido.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el checkpoint puede producir respuestas breves y fluidas que contienen hechos incorrectos; el riesgo de alucinacion es alto en preguntas factuales.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos, conversaciones extensas o tareas de recuperacion con muchos fragmentos.
- Soporte limitado a ruso e ingles; no se documenta comportamiento en otros idiomas.
- Licencia no declarada: no hay autorizacion explicita para uso comercial ni condiciones de redistribucion, lo que impide su adopcion en produccion sin aclaracion del autor.
- El runtime `flower-lm` tiene el codigo fuente con acceso restringido y requiere CUDA; no hay soporte para ecosistemas estandar de inferencia.
- Solo se distribuyen pesos FP16 en `weights.pt`; no hay cuantizaciones oficiales, lo que limita el despliegue en hardware muy ajustado.
- Modelo experimental con cero descargas y cero interacciones en el momento de la consulta; no hay validacion externa de su comportamiento.
- No se documentan sesgos especificos, pero la mezcla de SFT con datasets de QA en ingles y ruso puede introducir sesgos de dominio y de composicion linguistica.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Instruct
- Modelo base: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Base
- Manifiesto de version: releases/v0.1.0-snapshot.1.json (referenciado en la model card)
- Natural Questions Open: https://github.com/google-research-datasets/natural-questions/tree/master/nq_open
- TyDi QA: https://github.com/google-research-datasets/tydiqa
