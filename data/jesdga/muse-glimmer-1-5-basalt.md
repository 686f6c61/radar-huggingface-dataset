# jesdga/Muse-Glimmer-1.5-Basalt

## Resumen

Muse Glimmer 1.5 30B Basalt es un empaquetado en un unico fichero de los pesos cuantizados en NVFP4 del modelo Muse Glimmer 1.5 30B de Meta, preparado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo base es un transformer denso de 30.000 millones de parametros y 52 capas con capacidad de vision (texto, imagenes y video), soporte de herramientas y un drafter DFlash 2 para decodificacion especulativa.

El fichero resultante, `Muse-Glimmer-1.5-30B-NVFP4.basalt`, ocupa 19,3 GB (17,98 GiB) e incluye en un solo contenedor los pesos cuantizados, el tokenizer, el formato de chat, la torre de vision y el drafter. Todos los pesos son los de Meta sin recuantizar: el conversor verifica los 2.931 tensores contra los ficheros originales. La relevancia radica en que permite ejecutar un modelo multimodal de 30B en formato NVFP4 sobre GPU Blackwell con un despliegue autocontenido y una API estandar, aunque requiere Basalt 0.10.0 o superior y no es compatible con motores genericos como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de vision y drafter DFlash 2 |
| Parametros totales | 30B (segun denominacion del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (MLP de texto, proyecciones de atencion, output head, token embedding, torre de vision y drafter); MXFP8 en atencion y segundo MLP de la torre de vision; BF16 en adaptador y proyeccion de vision y en convoluciones, embedding y head del drafter |
| Idiomas soportados | no disponible (la evaluacion de calidad incluye una categoria multilingue, sin detalle de idiomas) |
| Licencia | Apache-2.0, sujeta ademas a la Muse Glimmer 1.5 Usage Policy de Meta |
| Formato de pesos | `.basalt` (fichero unico autocontenido de 19,3 GB / 17,98 GiB), derivado de los pesos NVFP4 de Meta |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas y 30.000 millones de parametros, con torre de vision que procesa imagenes y video y un drafter DFlash 2 asociado para decodificacion especulativa. El empaquetado de jesdga no modifica los pesos: reparte las distintas partes del checkpoint original en formatos de precision especificos (NVFP4 para la mayoria de matrices, MXFP8 para atencion y segundo MLP de la torre de vision, BF16 para adaptador, proyeccion, convoluciones, embedding y head del drafter) y conserva las escalas de entrada estaticas de Meta en el MLP de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La innovacion tecnica destacable del empaquetado es la decodificacion especulativa mediante el drafter DFlash 2 incluido en el mismo fichero, y la verificacion tensor a tensor (2.931 tensores) contra los ficheros de Meta para garantizar que no hay recuantizacion adicional.

## Capacidades

- Generacion de texto y razonamiento en modo base, con soporte de etiquetas think segun la documentacion del modelo base.
- Procesamiento multimodal: texto, imagenes y video mediante la torre de vision incluida.
- Soporte de herramientas (tools) y function calling, con la mejor fidelidad frente a BF16 en la categoria de tools (97,62% de acuerdo top-1).
- Razonamiento multi-paso y agentes, con 97,57% de acuerdo top-1 en la categoria de reasoning.
- Capacidades multilingues (categoria evaluada en el suite de calidad, sin lista de idiomas publicada).
- Decodificacion especulativa integrada con el drafter DFlash 2.
- API compatible con OpenAI y Anthropic a traves del motor Basalt.

## Casos de uso

- Asistente local multimodal: el modelo puede responder preguntas sobre imagenes y video capturados en local, sin enviar datos a la nube, gracias a la torre de vision integrada en el mismo fichero `.basalt`.
- Generacion de codigo asistida: con un 96,15% de acuerdo top-1 frente a BF16 en la categoria de codigo, es adecuado para autocompletado y refactorizacion integrados en el IDE mediante la API compatible con OpenAI.
- Agentes con llamadas a herramientas: el 97,62% de acuerdo top-1 en tools lo hace apto para flujos agenticos que invocan APIs externas y ejecutan acciones multi-paso.
- Razonamiento sobre documentos largos: la categoria de contexto largo mantiene un 94,38% de acuerdo top-1, util para analisis de informes y resumenes extensos siempre que se confirme la ventana de contexto real del modelo base.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de chat (91,74% de acuerdo top-1) y capacidad de escalar a herramientas internas.
- Procesamiento de video para vigilancia o analisis de contenido: la entrada de video permite clasificar y describir secuencias sin infraestructura externa.
- Despliegue en estaciones de trabajo con GPU Blackwell: un unico fichero de 19,3 GB simplifica la distribucion y el versionado en entornos de investigacion.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 (meta-models/Muse-Glimmer-1.5-30B) sobre Basalt quality suite v2: 417 conversaciones generadas por el propio modelo BF16, 322.164 tokens de asistente puntuados, con `--kv int8`.

| Categoria | KLD | Acuerdo top-1 |
|---|---:|---:|
| Todas | 0,0493 ± 0,0012 | 93,09% |
| Chat | 0,0587 | 91,74% |
| Codigo | 0,0267 | 96,15% |
| Contexto largo | 0,0456 | 94,38% |
| Multilingue | 0,0607 | 91,98% |
| Razonamiento | 0,0116 | 97,57% |
| Herramientas | 0,0106 | 97,62% |

Ratio de perplejidad global: 1,0707. La distancia frente a BF16 corresponde al redondeo NVFP4 propio de Meta, ya que el fichero conserva sus bits sin cambios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 19,3 GB (17,98 GiB); con cache KV en int8 y overhead del runtime, se recomienda al menos 24 GB de VRAM, aunque no se especifica un minimo oficial.
- GPU recomendadas: exclusivamente NVIDIA Blackwell (sm_120), como RTX 50xx o B200, por requisito del motor Basalt.
- No es compatible con GPU consumer de generaciones anteriores (Ampere, Ada) ni con aceleradores no NVIDIA.
- Opciones de despliegue: Basalt 0.10.0 o superior, con API compatible con OpenAI y Anthropic. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el drafter DFlash 2 esta pensado para acelerar la decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Basalt (este) | 30B denso | no disponible | `.basalt` (NVFP4) | Apache-2.0 + Usage Policy | Solo Basalt en Blackwell |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | no disponible | NVFP4 de Meta | Apache-2.0 + Usage Policy | Checkpoint original de Meta |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | no disponible | BF16 | Apache-2.0 + Usage Policy | Checkpoint original de Meta |

El empaquetado de jesdga se distingue del checkpoint NVFP4 original por incluir tokenizer, formato de chat, torre de vision y drafter en un unico fichero y por estar optimizado para el motor Basalt; frente al BF16, reduce el tamano a menos de la mitad a costa de una KLD de 0,0493 y un 93,09% de acuerdo top-1. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Dependencia total del motor Basalt 0.10.0 o superior y de GPU NVIDIA Blackwell (sm_120); no se puede ejecutar en otros entornos.
- La cuantizacion NVFP4 introduce una degradacion medible frente a BF16 (KLD 0,0493, ratio de perplejidad 1,0707), mas acusada en chat y multilingue (91,74% y 91,98% de acuerdo top-1).
- Riesgo de alucinacion no cuantificado en la informacion disponible; se aplican las limitaciones generales de los modelos de lenguaje.
- La licencia Apache-2.0 esta sujeta adicionalmente a la Muse Glimmer 1.5 Usage Policy de Meta, que puede restringir usos concretos.
- No se publica la longitud de contexto, la lista de idiomas ni datos de sesgo.
- El repositorio tiene 0 descargas y 7 likes, por lo que no hay evidencia de uso en produccion ni soporte comunitario.
- El modelo se distribuye como base sin ajuste instructivo especifico en este empaquetado; el comportamiento conversacional depende del formato de chat incluido.

## Enlaces

- [Hugging Face: jesdga/Muse-Glimmer-1.5-Basalt](https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B-NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4)
- [Drafter: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant)
- [Dataset de evaluacion: jesdga/basalt-quality-v2](https://huggingface.co/datasets/jesdga/basalt-quality-v2)
- [Motor Basalt (GitHub)](https://github.com/jesdga95/basalt)
- [Sitio web de Basalt](https://basaltllm.com)
