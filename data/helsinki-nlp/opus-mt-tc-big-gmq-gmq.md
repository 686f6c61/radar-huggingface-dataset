# Helsinki-NLP/opus-mt-tc-big-gmq-gmq

## Resumen

`opus-mt-tc-big-gmq-gmq` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki), perteneciente a la familia OPUS-MT y, mas concretamente, a la linea `tc-big`, que agrupa modelos multilingues de traduccion entrenados sobre corpus OPUS. El modelo traduce entre las lenguas nordicas del subgrupo germánico septentrional (codigo ISO `gmq`): danes (`da`), islandes (`is`), noruego bokmal (`nb`), noruego nynorsk (`nn`) y sueco (`sv`), en las dos direcciones entre los pares soportados.

Con 212.120.651 parametros y un repositorio de 2,7 GB, se trata de un modelo seq2seq basado en la arquitectura Marian, disenado para traduccion texto a texto de alta calidad entre lenguas escandinavas, incluyendo el par historicamente dificil noruego-islandes. Es relevante para desarrolladores que necesitan traduccion local, sin dependencias de APIs externas, en un dominio linguistico bien delimitado y con licencia permisiva (Apache 2.0 y CC-BY 4.0).

La ficha se basa en los metadatos del Hub y en los resultados de benchmark declarados por el autor en el `model-index` de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian), encoder-decoder |
| Parametros totales | 212.120.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | da, is, nb, nn, sv (danes, islandes, noruego bokmal, noruego nynorsk, sueco) |
| Licencia | apache-2.0 y cc-by-4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder clasico para traduccion automatica neuronal con mecanismo de atencion. La variante `tc-big` indica un modelo de mayor capacidad dentro de la familia OPUS-MT-TC, entrenado de forma multilingue sobre pares de lenguas del subgrupo germánico septentrional. El objetivo es un unico modelo que cubra multiples direcciones de traduccion entre las cinco lenguas, en lugar de un modelo independiente por par.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de tecnicas de alineacion como RLHF o DPO. El sufijo `tc` hace referencia a la linea de modelos OPUS-MT entrenados con datos de OPUS y tecnicas de traduccion multilingue, pero los pormenores concretos del pipeline de entrenamiento no estan documentados en los datos disponibles.

## Capacidades

- Traduccion automatica de texto entre danes, islandes, noruego bokmal, noruego nynorsk y sueco en las direcciones evaluadas por el autor.
- Modelo multilingue: un solo checkpoint cubre multiples pares de lenguas del grupo `gmq`.
- Salida texto a texto (pipeline `translation`), compatible con la libreria `transformers`.
- Soporte de inferencia en PyTorch y TensorFlow, con pesos en `safetensors`.
- No dispone de tool calling, razonamiento multi-paso, capacidades de vision, audio ni modo de pensamiento: es un modelo puramente de traduccion.
- No hay evidencia en la informacion disponible de soporte para otros idiomas fuera de los cinco declarados.

## Casos de uso

- Traduccion de documentacion tecnica entre lenguas escandinavas: el modelo permite traducir manuales y guias entre danes, sueco y noruego de forma local, sin enviar contenido a servicios externos.
- Localizacion de productos para el mercado nordico: por ejemplo, traducir fichas de producto del sueco al danes o al noruego bokmal dentro de un pipeline de localizacion automatizado.
- Traduccion de contenido editorial y cultural: el modelo muestra resultados razonables en el dominio europeana2021, adecuado para patrimonio cultural y textos historicos entre lenguas nordicas.
- Procesamiento de corpus de investigacion: traduccion masiva de corpus en ciencias sociales o linguistica comparada entre las cinco lenguas, ejecutable en lote.
- Traduccion de noruego bokmal a nynorsk (y viceversa): el par `nno-nob` obtiene un BLEU de 78,9 en Tatoeba, lo que lo hace util para normalizacion linguistica entre las dos variantes escritas del noruego.
- Integracion en aplicaciones de atencion al cliente para el mercado nordico: traduccion en tiempo real de mensajes entre usuarios de distintas lenguas escandinavas.
- Traduccion de islandes a lenguas escandinavas: aunque es el par con peor rendimiento (BLEU 18,9-27,2 en FLORES-101), sigue siendo una opcion local para pares con poco soporte comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea (par) | Dataset | BLEU | chr-F |
|---|---|---|---|
| isl-swe | europeana2021 | 22,2 | 0,45562 |
| nob-isl | europeana2021 | 29,7 | 0,54171 |
| nob-swe | europeana2021 | 54,0 | 0,73891 |
| dan-isl | flores101-devtest | 22,2 | 0,50227 |
| dan-nob | flores101-devtest | 28,6 | 0,58445 |
| dan-swe | flores101-devtest | 38,5 | 0,65000 |
| isl-dan | flores101-devtest | 27,2 | 0,53630 |
| isl-nob | flores101-devtest | 20,5 | 0,49434 |
| isl-swe | flores101-devtest | 26,0 | 0,53373 |
| nob-dan | flores101-devtest | 31,7 | 0,59657 |
| nob-isl | flores101-devtest | 18,9 | 0,47432 |
| nob-swe | flores101-devtest | 31,3 | 0,60030 |
| swe-dan | flores101-devtest | 39,0 | 0,64340 |
| swe-isl | flores101-devtest | 21,7 | 0,49590 |
| swe-nob | flores101-devtest | 28,9 | 0,58336 |
| dan-nob | tatoeba-test-v2021-08-07 | 78,2 | 0,87556 |
| dan-swe | tatoeba-test-v2021-08-07 | 72,5 | 0,83556 |
| nno-nob | tatoeba-test-v2021-08-07 | 78,9 | 0,88349 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, que no aplican a un modelo de traduccion).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,85 GB solo para pesos (212 M de parametros), mas memoria de activaciones y buffers de atencion; en la practica, entre 1,5 y 2,5 GB segun la longitud de secuencia.
- En FP16/BF16, los pesos ocupan aproximadamente 0,42 GB, por lo que cabe con holgura en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere hardware de gama alta; funciona en CPU de forma viable y en GPUs consumer como RTX 3060, RTX 4070 o superiores. En entornos de servidor, A100 o H100 estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch/TensorFlow), servidores de inferencia compatibles con el pipeline `translation`, y exportacion a formatos optimizados (no se documenta soporte especifico de GGUF o llama.cpp en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 212 M de parametros, la latencia por frase corta es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-gmq-gmq | 212.120.651 | no disponible | Traduccion multilingue lenguas nordicas | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos de la familia OPUS-MT-TC | no disponible | no disponible | Traduccion multilingue (otros grupos) | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NMT comerciales (p. ej. APIs de traduccion) | no disponible | no disponible | Traduccion general | Propietarias | APIs |
| Modelos NLLB (Meta) | no disponible | no disponible | Traduccion multilingue general | CC-BY-NC 4.0 | Hugging Face |

No se dispone de datos comparativos detallados de benchmarks entre este modelo y las alternativas en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- El islandes es la lengua con peores resultados del conjunto: los BLEU en FLORES-101 para pares con islandes oscilan entre 18,9 y 27,2, sensiblemente inferiores a los pares danes-sueco (38,5-39,0).
- El modelo esta limitado a las cinco lenguas declaradas; no traduce a castellano ni a otras lenguas fuera del grupo `gmq`.
- La longitud de contexto no esta documentada; en arquitecturas Marian tipicas las secuencias largas se truncan y la calidad cae en documentos extensos sin segmentacion previa.
- Se trata de un modelo de traduccion sin capacidad de razonamiento, generacion libre ni tool calling; no debe usarse como modelo de proposito general.
- Los BLEU tan altos en Tatoeba reflejan que este dataset contiene frases cortas y simples; no deben extrapolarse a textos largos o dominios especializados.
- Los resultados de benchmark estan declarados por el autor y no verificados (`verified: false`).
- La licencia dual Apache 2.0 / CC-BY 4.0 permite uso comercial, pero el usuario debe comprobar las condiciones de atribucion aplicables segun la licencia elegida.
- Riesgo de alucinacion bajo en terminos de generacion libre (no es un modelo generativo abierto), pero puede producir traducciones inexactas o inventar contenido en pares de bajo rendimiento como noruego-islandes.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-gmq
- Repositorio OPUS-MT (Helsinki-NLP): no disponible en la informacion proporcionada
- Paper o publicacion asociada: no disponible en la informacion proporcionada
