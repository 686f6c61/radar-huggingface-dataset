# langtech-innovation/Salamandra-7B-fc-evo-2611

## Resumen

Salamandra-7B-fc-evo-2611 es un ajuste fino (fine-tune) del modelo base Salamandra-7B desarrollado por el Barcelona Supercomputing Center (BSC-LT), publicado por el usuario langtech-innovation. Se trata de un modelo de generacion de texto de tipo decoder-only con arquitectura Llama, orientado a conversacion y con un enfoque declarado en el nombre hacia el function calling (fc) y el entrenamiento evolutivo (evo). El repositorio corresponde a la version etiquetada como 2611, creada en noviembre de 2026.

El modelo cuenta con 7.768 millones de parametros almacenados en safetensors y un repositorio de 15,6 GB, lo que es coherente con pesos en precision bf16/fp16. Hereda del modelo base Salamandra-7B su cobertura linguistica, que abarca las principales lenguas europeas, incluyendo castellano, catalan, gallego, euskera y una amplia lista de idiomas de la familia eslava, germanica y romanica.

Su relevancia radica en que parte de un modelo base disenado explicitamente para lenguas europeas de recursos limitados, y esta especializado mediante ajuste fino en tareas conversacionales y de invocacion de funciones. La licencia Apache 2.0 facilita su adopcion comercial, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 7.768.117.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | bg, ca, cs, cy, da, de, el, en, es, et, eu, fi, fr, ga, gl, hr, hu, it, lt, lv, mt, nl, nn, no, oc, pl, pt, ro, ru, sh, sk, sl, sr, sv, uk, ademas de codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama, con 7.768 millones de parametros, derivado del modelo base BSC-LT/salamandra-7b. La informacion disponible indica que se ha sometido a un ajuste fino sobre dicho base, con un pipeline de text-generation y capacidades conversacionales, y el sufijo "fc" del nombre sugiere especializacion en function calling. El sufijo "evo" apunta a un proceso de entrenamiento evolutivo o iterativo, aunque no se detallan en la informacion disponible los detalles del dataset, el numero de tokens de entrenamiento ni la composicion de los datos.

No se dispone de informacion sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo base Salamandra-7B esta documentado en el paper arXiv:2502.08489, que se referencia en las etiquetas del repositorio y constituye la fuente principal para conocer los detalles de preentrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Invocacion de funciones (function calling / tool calling), segun indica el sufijo "fc" del nombre.
- Soporte multilingue amplio: mas de 30 idiomas europeos, incluyendo castellano, catalan, gallego, euskera, portugues, frances, aleman, italiano, neerlandes, polaco, checo, rumano, sueco, danes, finlandes, griego y varios idiomas eslavos.
- Generacion de codigo (la etiqueta "code" figura entre los idiomas soportados).
- Integracion con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Asistentes conversacionales multilingues: el modelo puede gestionar conversaciones en castellano, catalan, gallego y otras lenguas europeas, lo que lo hace adecuado para despliegues de atencion al ciudadano en administraciones publicas plurilingues.
- Integracion en pipelines de function calling: su especializacion declarada permite conectarlo a APIs externas, bases de datos o servicios internos mediante invocacion estructurada de herramientas.
- Generacion de codigo asistida: la etiqueta "code" sugiere utilidad en autocompletado o generacion de fragmentos en entornos de desarrollo, aunque sin benchmarks publicos que lo confirmen.
- Procesamiento de documentacion tecnica multilingue: resumen y reescritura de textos en varios idiomas europeos dentro de un mismo flujo.
- Chatbots de soporte en lenguas minoritarias: cobertura de idiomas como euskera, gales, irlandes o maltes, poco frecuentes en modelos comerciales.
- Prototipado rapido con text-generation-inference: al ser compatible con TGI y endpoints estandar, puede desplegarse en infraestructura existente sin adaptaciones.
- Traduccion y parafraseo entre lenguas romanicas y eslavas: el amplio conjunto de idiomas permite tareas de traduccion dentro de la familia europea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 15,5 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 18-22 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas para precision completa: A100 40GB, H100, L40S, A6000.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16; en RTX 3090 (24 GB) tambien; en GPUs de 16 GB requiere cuantizacion a 8 bits; en GPUs de 8 GB requiere cuantizacion a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Salamandra-7B-fc-evo-2611 | 7,77 B | no disponible | ~30 europeos + codigo | Apache 2.0 | Restringido (gated) |
| BSC-LT/salamandra-7b (base) | 7 B | no disponible | ~30 europeos | Apache 2.0 | Publico |
| Mistral-7B-Instruct | 7,24 B | 32k | Principalmente en, fr, de, es, it | Apache 2.0 | Publico |
| Llama-3.1-8B-Instruct | 8,03 B | 128k | Multilingue amplio | Llama 3.1 Community | Publico (gated) |

La comparativa se ofrece a titulo orientativo; no se dispone de resultados de benchmarks del modelo evaluado que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta sujeto a condiciones (gated) y requiere aceptacion previa en Hugging Face.
- No se han publicado benchmarks ni evaluaciones de rendimiento, por lo que no es posible verificar la calidad del ajuste fino frente al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7B, especialmente en tareas de razonamiento complejo o matematicas.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- Aunque la cobertura linguistica es amplia, el rendimiento relativo por idioma no esta cuantificado; las lenguas con menos datos de entrenamiento pueden mostrar calidad inferior.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base BSC-LT/salamandra-7b y del acceso restringido del repositorio.
- El proceso "evo" del nombre no esta documentado publicamente, por lo que se desconoce su impacto real en las capacidades del modelo.
- No se documentan mecanismos de filtrado de contenido ni moderacion; en produccion sera necesario implementar capas adicionales de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/langtech-innovation/Salamandra-7B-fc-evo-2611
- Modelo base: https://huggingface.co/BSC-LT/salamandra-7b
- Paper de referencia (arXiv:2502.08489): https://arxiv.org/abs/2502.08489
