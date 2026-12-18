# 8bitniksis/Flower-1.36B-A0.3B-Instruct

## Resumen

Flower-1.36B-A0.3B-Instruct es un checkpoint conversacional experimental de tipo Mixture of Experts (MoE) desarrollado por el usuario 8bitniksis, derivado mediante fine-tuning supervisado (SFT) de Flower-1.36B-A0.3B-Base (checkpoint Base 122000). Emplea una arquitectura propietaria denominada Flower Looped MoE, con 1.359 millones de parametros unicos y entre 302 y 340 millones de pesos activos por token (incluyendo la proyeccion de salida), lo que justifica la nomenclatura A0.3B.

El modelo esta orientado a conversacion bilingue ruso-ingles y se distribuye bajo licencia Apache 2.0. Su relevancia es limitada pero interesante como caso de estudio: se trata de un MoE pequeno con routing top-2 sobre 16 expertos enrutados mas un experto compartido por bloque, y con un diseno de bloques "looped" (16 bloques distintos ejecutados en 20 pasos), una variante poco comun que busca aumentar la profundidad efectiva sin incrementar el numero de parametros unicos.

El punto critico para su evaluacion es que el runtime nativo `flower-lm` esta actualmente restringido, por lo que el modelo no es directamente utilizable con ecosistemas estandar como transformers, vLLM o llama.cpp sin acceso al codigo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flower Looped MoE (transformer MoE con bloques repetidos) |
| Parametros totales | 1.359.258.624 (1,36B) |
| Parametros activos | 302.294.016 - 340.042.752 por token (incluye proyeccion de salida) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye FP16) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.pt` (PyTorch FP16, 2,72 GB) + `manifest.json` con checksums SHA-256 |

Datos adicionales de arquitectura: vocabulario BPE de 32.776 tokens, 16 bloques distintos con 20 ejecuciones de bloque, y por bloque 16 expertos enrutados con routing top-2 mas un experto compartido.

## Arquitectura y entrenamiento

La arquitectura es un MoE denominado Flower Looped MoE. Cada bloque contiene 16 expertos enrutados con seleccion top-2 y un experto compartido, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La particularidad "looped" implica que existen 16 bloques distintos pero se ejecutan 20 bloques en total, es decir, algunos bloques se reutilizan en el forward pass, una tecnica similar en espiritu al weight sharing entre capas para aumentar la profundidad efectiva sin anadir parametros.

El entrenamiento de la version Instruct parte del checkpoint Base 122000 y aplica 5.000 pasos de supervised fine-tuning sobre dialogos human-authored en ruso e ingles, mezclados con semilla 1337 antes del empaquetado. La mezcla supervisada incluye Natural Questions Open, TyDi QA y otras fuentes de dialogo y QA de autoria humana. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos sinteticos. Tampoco se indica el numero total de tokens de preentrenamiento del modelo base ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Respuesta a preguntas factuales y de comprension lectora (la mezcla SFT incluye NQ Open y TyDi QA).
- Dialogo multi-turno, con formato de chat codificado mediante `encode_chat` y tokens especiales `<|assistant|>` y `<|eot|>`.
- Generacion con muestreo configurable: temperatura, top-k, top-p y semilla.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta capacidad de vision, audio ni multimodalidad.
- No se documenta generacion de codigo ni capacidades matematicas especificas.

## Casos de uso

- Chatbot bilingue ruso-ingles de proposito general: el modelo puede mantener conversaciones multi-turno con un contexto de 2.048 tokens, suficiente para dialogos cortos de atencion al cliente o asistentes personales en entornos donde solo se necesitan respuestas breves.
- Experimentacion academica con arquitecturas MoE: el diseno Looped MoE (16 bloques, 20 ejecuciones, top-2 sobre 16 expertos) es un objeto de estudio interesante para investigadores que analizan routing, weight sharing entre capas y eficiencia de parametros activos.
- Prototipado de QA extractivo en ruso: dado que la mezcla SFT incluye TyDi QA (que cubre ruso), el modelo puede servir como punto de partida para tareas de respuesta a preguntas sobre pasajes cortos.
- Evaluacion de eficiencia MoE a pequena escala: con 1,36B parametros totales y ~0,3B activos, es un banco de pruebas para medir latencia y throughput de routing top-2 en GPUs consumer.
- Generacion de respuestas breves en pipelines internos: su tamano (2,72 GB en FP16) permite cargarlo en una unica GPU de 8-16 GB, util para entornos de desarrollo con requisitos de baja huella de memoria.
- Base para fine-tuning adicional en dominios concretos en ruso o ingles: al estar bajo Apache 2.0 y distribuirse en FP16, puede adaptarse con SFT a tareas especificas siempre que se tenga acceso al runtime `flower-lm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8-3,5 GB en FP16 para los pesos (2,72 GB) mas overhead de activaciones y KV cache para 2.048 tokens de contexto. En cuantizacion INT8 o INT4 no hay datos publicados, pero por tamano cabria en torno a 1,5 GB y 0,8 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM y soporte CUDA, dado que el runtime nativo requiere CUDA. No se especifican modelos concretos.
- Cabe en GPU consumer: si, previsiblemente en RTX 3050 8GB, RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay mediciones publicadas.
- Opciones de despliegue: unicamente el runtime propietario `flower-lm` (requiere CUDA y acceso restringido). No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flower-1.36B-A0.3B-Instruct | 1,36B | ~0,3B | 2.048 | Apache 2.0 | Pesos publicos, runtime restringido |
| Qwen2.5-1.5B-Instruct | 1,54B | denso | 32.768 | Apache 2.0 | Ecosistema estandar (transformers, vLLM, GGUF) |
| SmolLM2-1.7B-Instruct | 1,71B | denso | 8.192 | Apache 2.0 | Ecosistema estandar |
| OLMo-1B-Instruct | 1,18B | denso | 2.048 | Apache 2.0 | Ecosistema estandar |

La comparativa muestra que Flower-1.36B-A0.3B-Instruct compite en la categoria de modelos de ~1-2B parametros, pero con dos desventajas claras: un contexto de solo 2.048 tokens frente a los 8K-32K de alternativas densas, y la ausencia de soporte en herramientas estandar. Su ventaja teorica es el menor numero de parametros activos por token (~0,3B frente a 1,2-1,7B densos), que podria traducirse en menor coste computacional por token, aunque no hay mediciones publicadas que lo confirmen.

## Limitaciones y advertencias

- El runtime `flower-lm` esta restringido, por lo que el modelo no puede ejecutarse sin acceso al codigo del autor. Esto invalida su uso en produccion para terceros.
- La model card advierte explicitamente de que el checkpoint puede dar respuestas breves y fluidas pero con hechos incorrectos, es decir, riesgo alto de alucinacion.
- Contexto muy limitado (2.048 tokens) para tareas que requieran documentos largos o conversaciones extensas.
- Solo soporta ruso e ingles; no hay datos sobre otros idiomas.
- No se documentan capacidades de tool calling, agentes, codigo, matematicas ni multimodalidad.
- El modelo es experimental (version v0.1.0-snapshot.1) y no ha pasado por evaluaciones publicadas de benchmarks.
- Aunque la licencia Apache 2.0 permite uso comercial, la dependencia de un runtime restringido limita en la practica su explotacion comercial.
- No hay informacion sobre sesgos conocidos, pero al entrenarse sobre dialogos human-authored en ruso e ingles es previsible que herede sesgos de esas fuentes.
- No se distribuyen versiones cuantizadas (GGUF, INT8, INT4), lo que dificulta el despliegue en hardware limitado pese al reducido tamano del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Instruct
- Modelo base: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Base
- Natural Questions Open: https://github.com/google-research-datasets/natural-questions/tree/master/nq_open
- TyDi QA: https://github.com/google-research-datasets/tydiqa
- Manifiesto de versiones (referenciado en la model card): releases/v0.1.0-snapshot.1.json (ruta relativa dentro del repositorio)
