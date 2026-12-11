# Liusuthu/SLT-3layers-4loops

## Resumen

SLT-3layers-4loops es un modelo de lenguaje causal de tipo "looped transformer" (transformador con bucles) desarrollado por el autor independiente Liusuthu. Se trata de un checkpoint de referencia (baseline) del artículo "Rectified Looped Transformer" (arXiv:2611.16265), en el que un unico bloque compartido de 3 capas se reutiliza 4 veces durante el paso directo, pasando la salida del bloque directamente a la siguiente iteracion. El modelo tiene 278.169.600 parametros y fue entrenado desde cero sobre el corpus deduplicado The Pile (aproximadamente 6.880 millones de tokens).

La relevancia de esta ficha es doble: por un lado, documenta una arquitectura alternativa a los transformers apilados convencionales, en la que la profundidad efectiva se obtiene por repeticion de un bloque compartido y no por capas independientes; por otro, sirve como referencia empirica para comparar variantes de bucle rectificado propuestas en el mismo articulo. El modelo es un checkpoint de investigacion de escala pequena, orientado a experimentacion academica y no a despliegue en produccion.

La ventana de contexto es de 1.024 tokens, el vocabulario es el de GPT-2 y el modelo solo declara soporte para ingles. El repositorio incluye el codigo de inferencia personalizado (requiere `trust_remote_code=True`) y los pesos en safetensors en FP32, con embeddings de entrada y salida atados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformador con bloque compartido y bucles), causal LM |
| Parametros totales | 278.169.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles |
| Licencia | No disponible (el codigo de inferencia incluido lleva la licencia LoopFormer/nanoGPT; el tokenizador usa la licencia de GPT-2) |
| Formato de pesos | Safetensors (FP32), con embeddings de entrada y salida atados |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal con un unico bloque compartido de 3 capas, tamano oculto 2.048 y 32 cabezas de atencion. En lugar de apilar capas independientes, el bloque se ejecuta 4 veces en bucle (4 "loops"), de modo que la salida del bloque se pasa directamente a la siguiente iteracion. La profundidad efectiva del modelo es, por tanto, de 12 aplicaciones del bloque, pero con solo 3 conjuntos de pesos distintos. El presupuesto de inferencia por defecto es de 4 bucles, y el codigo permite modificarlo pasando el argumento `num_loops` a `model(...)` o a `model.generate(...)` (por ejemplo, `num_loops=8`).

El entrenamiento se realizo desde cero sobre la version deduplicada de The Pile, con 6.881.280.000 tokens, 14.000 pasos y semilla 3407. No se documentan en la model card detalles sobre RLHF, DPO u otras fases de alineamiento, ni sobre tecnicas de decodificacion especulativa o atencion lineal. La innovacion tecnica principal es precisamente la comparticion de pesos entre bucles, que reduce drasticamente el numero de parametros respecto a un transformer convencional de profundidad equivalente; este checkpoint concreto es la linea base de retroalimentacion directa del articulo sobre transformers con bucles rectificados.

## Capacidades

- Generacion de texto causal en ingles, con decodificacion autoregresiva estandar.
- Razonamiento de un solo paso y continuacion de texto; no se documentan modos de razonamiento extendido ni etiquetas think.
- Presupuesto de computo configurable en inferencia mediante el parametro `num_loops`, lo que permite ajustar el coste por token.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni otras modalidades.
- Tokenizador compatible con el vocabulario y las fusiones de GPT-2.

## Casos de uso

- Investigacion sobre arquitecturas eficientes en parametros: el modelo permite estudiar como afecta el numero de bucles (`num_loops`) a la calidad de la generacion con un presupuesto de pesos fijo, comparando directamente con el checkpoint de bucles rectificados del mismo articulo.
- Reproduccion de experimentos academicos: sirve como linea base de retroalimentacion directa para replicar las tablas del paper arXiv:2611.16265 en entornos con recursos limitados.
- Docencia y divulgacion: su tamano (278 millones de parametros) y su contexto corto lo hacen adecuado para explicar el funcionamiento de un transformer con pesos compartidos en un cuaderno de Jupyter o en una practica de laboratorio.
- Generacion de texto corto en ingles: continuacion de parrafos, resumenes breves o generacion de titulares dentro de la ventana de 1.024 tokens, siempre con revision humana.
- Pruebas de infraestructura de inferencia: al requerir `trust_remote_code=True` y codigo personalizado, es util para validar pipelines de despliegue con modelos de codigo no estandar en Transformers.
- Experimentos de ajuste fino (fine-tuning) a pequena escala: con 278 millones de parametros y pesos FP32, cabe en una sola GPU de consumo para tareas de adaptacion de dominio en ingles.
- Analisis de degradacion con contexto largo: permite medir como se comporta un modelo de 1.024 tokens de contexto al superar ese limite, como referencia para estudiar estrategias de extension de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para los pesos (tamano del repositorio), mas el estado de activaciones y cache KV; en la practica, entre 2 y 4 GB para contexto completo de 1.024 tokens.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 0,3 GB; en 4 bits, a unos 0,15 GB, aunque no se distribuyen cuantizaciones oficiales y habria que generarlas con herramientas externas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o `num_loops` elevado, se recomienda una RTX 4090 o una A100/H100, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1660, RTX 3050 y modelos integrados con suficiente memoria compartida.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere la implementacion incluida en el repositorio); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de codigo personalizado complica su integracion en estos motores sin portar la arquitectura.
- Latencia y throughput: no disponibles. Al ser un modelo de 278 millones de parametros con 4 bucles sobre un bloque de 3 capas, el coste por token es bajo, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-3layers-4loops | 278 M | 1.024 | Looped transformer, 3 capas compartidas, 4 bucles | No disponible | Hugging Face (codigo personalizado) |
| GPT-2 small | 124 M | 1.024 | Transformer causal apilado, 12 capas | MIT | Hugging Face, ampliamente soportado |
| GPT-2 medium | 355 M | 1.024 | Transformer causal apilado, 24 capas | MIT | Hugging Face, ampliamente soportado |
| Pythia-410M | 410 M | 2.048 | Transformer causal apilado | Apache 2.0 | Hugging Face, EleutherAI |

La comparacion con GPT-2 y Pythia es la mas directa por escala y por el uso del tokenizador GPT-2 y de The Pile como corpus. La diferencia clave es que SLT comparte pesos entre bucles, lo que reduce el numero de parametros unicos frente a un modelo apilado de profundidad efectiva comparable. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion de escala pequena (278 millones de parametros): su calidad de generacion sera inferior a la de modelos actuales de mayor tamano.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo elevado de alucinacion y de generar afirmaciones factualmente incorrectas, especialmente fuera de dominios bien representados en The Pile.
- No se documentan sesgos conocidos, pero al entrenarse sobre The Pile hereda los sesgos de ese corpus (texto web, academico y de foros en ingles).
- La licencia del modelo no esta disponible; antes de cualquier uso comercial es necesario contactar con el autor o consultar el repositorio. El codigo de inferencia y el tokenizador tienen licencias separadas (LoopFormer/nanoGPT y GPT-2 respectivamente).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar la implementacion antes de usarla en entornos de produccion.
- El parametro `num_loops` cambia el comportamiento del modelo: usar un numero de bucles distinto al de entrenamiento (4) puede degradar la calidad de forma no documentada.
- No hay cuantizaciones oficiales ni soporte documentado en motores de inferencia estandar, lo que limita su despliegue optimizado.
- Sin descargas ni valoraciones en el momento de la consulta, lo que reduce la evidencia externa sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liusuthu/SLT-3layers-4loops
- Articulo: https://arxiv.org/abs/2611.16265
- Pagina del proyecto: https://mushengli.dev/blogs/rectified-looped-transformer/
- Tokenizador GPT-2 (vocabulario y fusiones): https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset The Pile deduplicado: https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
