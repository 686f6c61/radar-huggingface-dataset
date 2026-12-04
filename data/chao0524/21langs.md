# chao0524/21langs

## Resumen

Mammoth multilingual translation model es un sistema de traduccion automatica neuronal desarrollado por el usuario chao0524 y publicado en Hugging Face. Se trata de un transformer encoder-decoder de 6 capas en cada lado y dimension 512, disenado especificamente para traduccion multilingue entre 21 idiomas, con 60 direcciones de traduccion entrenadas de forma explicita y hasta 380 direcciones adicionales en modo zero-shot mediante la combinacion de componentes de encoder y decoder de distintos idiomas.

La particularidad tecnica del modelo es su empaquetado modular: los pesos no se distribuyen como un unico checkpoint monolitico, sino como componentes separados (embeddings por idioma, stacks de capas de encoder y decoder) que se reutilizan entre direcciones. Esto permite descargar unicamente los componentes necesarios para una direccion concreta, reduciendo el espacio en disco y el ancho de banda requerido frente a un modelo multilingue tradicional. El repositorio completo ocupa 15,4 GB, pero una direccion individual requiere una fraccion mucho menor.

El modelo se integra con el ecosistema MAMMOTH del grupo Helsinki-NLP, que proporciona herramientas de descarga selectiva, servidor local con API HTTP compatible con OPUS-MT y scripts de inferencia. Es relevante para desarrolladores que necesitan traduccion multilingue autoalojada con control granular sobre los idiomas desplegados, aunque la ausencia de licencia explicita y de benchmarks publicados limita su adopcion en entornos de produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (6 capas encoder + 6 capas decoder, dimension 512) |
| Parametros totales | no disponible (repositorio de 15,4 GB con componentes modulares reutilizables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_new_tokens por defecto de 128 en inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 21: bg, cs, da, de, el, en, es, et, fi, fr, hu, it, lt, lv, nl, pl, pt, ro, sk, sl, sv |
| Licencia | no disponible |
| Formato de pesos | safetensors (componentes separados por idioma y stack de capas) |

## Arquitectura y entrenamiento

La arquitectura es un transformer seq2seq clasico con 6 capas de encoder y 6 de decoder, dimension oculta de 512 y mecanismo de atencion estandar. El modelo cubre 21 idiomas como fuente y como destino, con 60 direcciones entrenadas explicitamente. La innovacion principal no esta en la arquitectura sino en el empaquetado: cada embedding de idioma y cada stack de capas se almacena una sola vez y se comparte entre todas las direcciones que lo utilizan, de modo que el repositorio completo (15,4 GB) contiene mucho mas que cualquier direccion individual. Al seleccionar una direccion, solo se descargan y ensamblan los componentes implicados.

El entrenamiento se realizo sobre las 60 direcciones declaradas, aunque la model card no especifica el numero de tokens, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Para las direcciones no entrenadas (zero-shot), el modelo combina el encoder del idioma fuente con el decoder del idioma destino; el propio autor advierte que la calidad de estas combinaciones varia y debe verificarse antes de confiar en ellas. La inferencia soporta beam search (4 beams por defecto), procesamiento por lotes (32 frases por defecto) y ejecucion en CPU, CUDA o MPS.

## Capacidades

- Traduccion automatica entre 21 idiomas europeos, con 60 direcciones entrenadas explicitas.
- Traduccion zero-shot para hasta 380 combinaciones adicionales mediante mezcla de componentes de encoder y decoder.
- Traduccion por lotes de ficheros de texto (una frase por linea, soporte de .gz) o de frases sueltas por linea de comandos.
- Servidor HTTP local con API compatible con OPUS-MT (`/api/translate`, `/api/tasks`) para integracion en servicios.
- Descarga selectiva de componentes por direccion, lo que permite desplegar solo los idiomas necesarios.
- Uso como modulo Python (`load_model`, `translate`) para integracion en pipelines propios.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento; es exclusivamente un modelo de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede procesar ficheros completos linea a linea con `mammoth_serve --src in.txt --output out.txt`, adecuado para localizar manuales y guias en los 21 idiomas soportados sin depender de APIs externas.
- Servicio de traduccion autoalojado: `mammoth_serve` expone una API HTTP compatible con OPUS-MT en el puerto 8888, lo que permite integrar el modelo en aplicaciones existentes que ya consumen ese formato de API sin cambios de codigo.
- Traduccion en entornos con conectividad limitada o requisitos de privacidad: al poder descargar solo los componentes de las direcciones necesarias y ejecutarse en CPU, encaja en despliegues on-premise donde los datos no pueden salir de la infraestructura.
- Localizacion de contenido editorial entre lenguas nordicas y balticas: cubre pares poco frecuentes en modelos comerciales como et-fi, lt-lv o sl-sk, con direcciones entrenadas explicitas para parte de ellos.
- Preprocesado multilingue en pipelines de NLP: como modulo Python (`load_model` y `translate`), puede normalizar corpus a un idioma comun antes de tareas posteriores de analisis o clasificacion.
- Traduccion por lotes en procesos ETL: el soporte de `--batch-size` y ficheros comprimidos permite procesar volumenes grandes de segmentos en una sola ejecucion, con beam search configurable para ajustar calidad y velocidad.
- Prototipado de pares no entrenados: la combinacion zero-shot de encoder y decoder permite explorar rapidamente la viabilidad de una direccion nueva antes de invertir en entrenamiento especifico, verificando la salida manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 6+6 capas y dimension 512, el modelo es de tamano reducido y una direccion individual deberia caber holgadamente en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el modelo soporta `--device cuda`, por lo que cualquier GPU NVIDIA con CUDA es valida. Por su tamano, GPUs de gama media o incluso integradas deberian ser suficientes para una direccion.
- CPU: soportada de forma nativa (`--device cpu`, valor por defecto), lo que indica que el modelo esta pensado para funcionar sin GPU.
- Apple Silicon: soporte MPS mediante `--device mps`.
- Opciones de despliegue: paquete `mammoth-nlp[server]` con `mammoth_download` y `mammoth_serve`; scripts `inference.py` y `model_downloader.py` incluidos en el repo; uso directo con `transformers` y PyTorch. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| chao0524/21langs | no disponible (6+6 capas, d=512) | no disponible | 21 | no disponible | safetensors modular |
| Helsinki-NLP OPUS-MT | variable por par (tipicamente 6+6 capas) | no disponible | pares individuales | CC-BY 4.0 (habitual) | safetensors / pytorch |
| NLLB-200 (Meta) | 600M / 1.3B / 3.3B / 54B | 512 tokens | 200 | CC-BY-NC 4.0 | safetensors |
| M2M-100 (Meta) | 418M / 1.2B / 12B | 1024 tokens | 100 | MIT | pytorch |

Frente a OPUS-MT, este modelo unifica 21 idiomas en un solo repositorio modular en lugar de un modelo por par, y se integra con las mismas herramientas del ecosistema Helsinki-NLP. Frente a NLLB-200 y M2M-100, ofrece muchos menos idiomas y carece de benchmarks publicados, pero su empaquetado por componentes permite despliegues mas ligeros y su licencia, aunque no declarada, no impone a priori la restriccion no comercial de NLLB.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un bloqueante para produccion hasta aclararlo con el autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (BLEU, COMET u otras metricas) frente a alternativas establecidas.
- Calidad zero-shot variable: el propio autor advierte que las 380 direcciones no entrenadas pueden producir traducciones deficientes y deben verificarse.
- Solo 21 idiomas europeos: no cubre idiomas fuera de ese conjunto, a diferencia de NLLB-200 (200 idiomas) o M2M-100 (100 idiomas).
- Longitud de contexto no especificada: el limite por defecto de 128 tokens nuevos en inferencia sugiere que las frases largas pueden truncarse; conviene segmentar la entrada.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos seq2seq de este tamano, especialmente en pares de bajos recursos como et, lt o lv.
- Repositorio de 15,4 GB: aunque la descarga selectiva mitiga el coste, el espacio total en disco es elevado si se quieren muchos idiomas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Dependencia del ecosistema MAMMOTH para la experiencia completa; el uso con `transformers` puro requiere los scripts incluidos en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chao0524/21langs
- Paquete MAMMOTH (GitHub): https://github.com/Helsinki-NLP/mammoth
- Documentacion del servidor MAMMOTH: https://helsinki-nlp.github.io/mammoth/serving.html
- OPUS-MT (GitHub): https://github.com/Helsinki-NLP/Opus-MT
