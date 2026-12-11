# EndlessChasing/Mamb2_8B_Recall

## Resumen

Mamb2_8B_Recall es un adaptador de lectura (readout adapter) de estilo Resurface para el modelo de lenguaje puro `nvidia/mamba2-8b-3t-4k`, desarrollado por el usuario EndlessChasing. No se trata de un modelo independiente, sino de un conjunto de 1.154.104 parametros FP16 (2.374.143 bytes) que se inserta en el modelo base congelado de 8.236.999.680 parametros para mejorar la recuperacion de multiples claves numericas en contexto largo, un punto debil conocido de las arquitecturas de espacio de estados (SSM).

El adaptador modifica la lectura en las entradas de la RMSNorm con compuerta, despues del termino de salto D, mediante una mezcla de cabezas residual aprendida y una compuerta sigmoide suave. Segun la model card, en el protocolo de evaluacion verificado la recuperacion multi-clave normal pasa de 147/384 (38,28%) a 365/384 (95,05%), mientras que la perplejidad de validacion en WikiText-2 mejora de 7,3342 a 7,0521. En el split de test oficial de WikiText-2 la PPL baja de 7,2445 a 6,9628.

Su relevancia es doble: por un lado, demuestra que es posible recuperar capacidad de recall en Mamba2 sin reentrenar el modelo base ni anadir cache recurrente adicional; por otro, exige un runtime nativo propio (no es un checkpoint PEFT ni un paquete `AutoModel.from_pretrained`), lo que lo convierte en una pieza experimental orientada a investigacion mas que a despliegue de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (state-space model) con adaptador de lectura Resurface; el base tiene 56 bloques Mamba2 y 8 grupos SSM, sin atencion ni MoE |
| Parametros totales | 8.236.999.680 (modelo base); adaptador de 1.154.104 parametros FP16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4K (segun el nombre del checkpoint base `mamba2-8b-3t-4k`); ventanas de evaluacion de hasta 2.048 objetivos por ventana |
| Tipos de cuantizacion | no disponible (el runtime nativo castea los pesos oficiales BF16 a FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | adaptador propio de 2.374.143 bytes con runtime nativo; el base se distribuye como `model_optim_rng.pt` (PyTorch) junto con tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo base es un Mamba2 puro de 8B con 56 bloques, 8 grupos SSM y sin bloques de atencion ni de mezcla de expertos. Los pesos oficiales en BF16 se castean a FP16 por el runtime nativo y se congelan; el adaptador no anade cache recurrente. La adaptacion se inserta en la lectura, concretamente en las entradas de la RMSNorm con compuerta, despues del termino de salto D, con una mezcla de cabezas residual aprendida y una compuerta sigmoide suave que opera igual sobre prosa y sobre entradas de recall. Se trata de una adaptacion de estilo Resurface basada en la referencia publica, pero con un punto de insercion distinto y sin reproducir el checkpoint, los datos ni el codigo privados de dicha referencia.

El entrenamiento realizo 1.536 actualizaciones AdamW exitosas con maestros del adaptador en FP32, una pasada sobre 1.536 ejemplos sinteticos numericos de entrenamiento y prosa emparejada de 448 ventanas fijas del split de entrenamiento de WikiText-2. El objetivo combina entropia cruzada de respuesta de recall, entropia cruzada de prosa, divergencia KL contra un profesor base congelado cargado por separado y una penalizacion de cierre de la compuerta de prosa. Se produjeron seis reintentos por desbordamiento dentro del presupuesto declarado y el paso final fue el unico candidato evaluado. Los detalles completos y los hashes del codigo fuente estan en el protocolo congelado del repositorio.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Mamba2 de 8B.
- Recuperacion multi-clave numerica en contexto largo: mejora del 38,28% al 95,05% en el benchmark sintetico CONFIRM MK con 16 y 64 enlaces clave/valor.
- Mejora de modelado de lenguaje general: reduccion de la perplejidad de validacion en WikiText-2 de 7,3342 a 7,0521 y de la PPL de test de 7,2445 a 6,9628.
- Prefill paralelo nativo (SSD) seguido de decodificacion recurrente con cache FP16 fresco.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre recall en SSM: el adaptador permite reproducir y extender los experimentos de recuperacion multi-clave sobre Mamba2 sin reentrenar el modelo base, usando el protocolo congelado y los recibos de verificacion del repositorio.
- Analisis de documentos largos con referencias numericas: en escenarios donde hay que localizar identificadores, cifras o claves dispersas en un contexto de varios miles de tokens, la mejora de recall reduce los fallos de recuperacion respecto al base.
- Evaluacion comparativa de arquitecturas sin atencion: sirve como punto de referencia para medir hasta que punto un SSM puro puede igualar a transformers en tareas de asociacion a distancia.
- Reproduccion de resultados academicos: los scripts, hashes y recibos permiten replicar las metricas en una GPU Blackwell (RTX PRO 6000) y auditar cada ventana de NLL y cada registro de generacion.
- Prototipado de tecnicas de adaptacion ligera: con solo 1,15M de parametros entrenables, es un caso de estudio de bajo coste para probar objetivos combinados (CE de recall, CE de prosa, KL a profesor y penalizacion de compuerta).
- Base para experimentos de perplejidad controlada: util para estudiar el equilibrio entre mejora de recall y calidad de modelado de lenguaje en modelos de espacio de estados.

## Benchmarks y rendimiento

| Modelo | WikiText-2 test PPL | WikiText-2 validacion PPL | CONFIRM MK (N=16) | CONFIRM MK (N=64) | CONFIRM MK total |
|---|---:|---:|---:|---:|---:|
| Base en runtime FP16 | no disponible | 7,3341759473 | 113/192 | 34/192 | 147/384 (38,28%) |
| Base + adaptador | 6,96281766 | 7,0520635156 | 191/192 | 174/192 | 365/384 (95,05%) |

El test oficial de WikiText-2 cubre 147 ventanas de reinicio y 300.963 objetivos de siguiente token; la validacion cubre 130 ventanas y 264.764 objetivos. El benchmark CONFIRM MK usa tres plantillas numericas sinteticas, 16 o 64 enlaces clave/valor y prompts de 257 a 1.236 tokens, con generacion codiciosa de como maximo 12 tokens nuevos sobre el vocabulario completo de 256K. Los 384 prompts normales tienen 384 controles emparejados con el objetivo eliminado, y en ambos brazos el objetivo eliminado se recupero 0/384 veces.

## Requisitos de hardware

- VRAM estimada: el checkpoint base ocupa aproximadamente 16,48 GB en el formato descargado; en FP16 en GPU se requiere espacio adicional para cache y activaciones, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: el autor verifico en una RTX PRO 6000 Blackwell; por tamano, tambien son adecuadas A100, H100 y GPUs consumer de gama alta con 24 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas de VRAM (por ejemplo, RTX 3090 o RTX 4090), siempre que se use el runtime nativo y no se requiera margen extra para lotes grandes.
- Opciones de despliegue: exclusivamente el runtime nativo del proyecto (`mamba2_recall`), con PyTorch 2.11.0+cu128, Mamba-SSM 2.3.2.post1, Triton 3.6.0, NumPy 1.26.4, datasets 4.8.5 y SentencePiece 0.2.1 sobre Linux CUDA. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall multi-clave | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Mamb2_8B_Recall (este) | 8,24B base + 1,15M adaptador | 4K | 365/384 (95,05%) | GPL-3.0 | Hugging Face + runtime propio |
| nvidia/mamba2-8b-3t-4k | 8,24B | 4K | 147/384 (38,28%) | no disponible en la informacion proporcionada | Hugging Face |
| Adaptacion Resurface de referencia | no disponible | no disponible | no disponible | no disponible | Repositorio GitHub de referencia |

La comparacion directa solo es posible con el modelo base, ya que la referencia Resurface no publica checkpoint ni metricas replicables en la informacion disponible. Frente al base, la mejora es de 56,77 puntos porcentuales en recall y de 0,28 puntos de PPL en test.

## Limitaciones y advertencias

- El adaptador no es un modelo independiente: requiere descargar por separado los pesos base de 8B (unos 16,48 GB) y usar el runtime nativo del proyecto.
- No es un checkpoint PEFT ni un paquete compatible con `AutoModel.from_pretrained`; intentar cargarlo con las herramientas estandar de Hugging Face fallara.
- Solo soporta ingles; no hay evidencia de comportamiento en otros idiomas.
- La licencia GPL-3.0 impone obligaciones de copyleft que pueden ser incompatibles con el uso comercial propietario; conviene revisarla antes de integrarlo en produccion.
- El entrenamiento se realizo con un unico candidato final y sobre datos sinteticos muy acotados (1.536 ejemplos), por lo que la generalizacion fuera del protocolo evaluado no esta demostrada.
- Los resultados de recall provienen de plantillas sinteticas; no hay evidencia publicada sobre tareas reales de recuperacion en documentos naturales.
- El modelo base puede presentar sesgos y alucinaciones propios de un modelo de lenguaje de 8B entrenado con datos web; el adaptador no corrige estos comportamientos.
- El contexto esta limitado a 4K tokens segun el checkpoint base; no se documenta extension de contexto.
- El repositorio tiene muy pocas descargas y ninguna marca de like, por lo que no existe validacion independiente fuera de la auditoria del propio autor.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/EndlessChasing/Mamb2_8B_Recall)
- [Modelo base nvidia/mamba2-8b-3t-4k](https://huggingface.co/nvidia/mamba2-8b-3t-4k)
- [Repositorio GitHub del proyecto](https://github.com/EndlessChasing/mamb2_8B_Recall/tree/4478c034aff9e5dab7af47efa84214287824138d)
- [Informe de verificacion](https://github.com/EndlessChasing/mamb2_8B_Recall/blob/4478c034aff9e5dab7af47efa84214287824138d/docs/VERIFICATION.md)
- [Protocolo congelado de entrenamiento](https://github.com/EndlessChasing/mamb2_8B_Recall/blob/4478c034aff9e5dab7af47efa84214287824138d/docs/PROTOCOL.md)
- [Referencia Resurface](https://github.com/Oso1106/Resurface-Multi-Binding-Recall-Is-Latent-in-Mamba-s-State)
