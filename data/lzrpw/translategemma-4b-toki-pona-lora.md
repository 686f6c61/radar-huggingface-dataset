# lzrpw/translategemma-4b-toki-pona-lora

## Resumen

`lzrpw/translategemma-4b-toki-pona-lora` es un adaptador LoRA (PEFT) sobre `google/translategemma-4b-it` que anade soporte para toki pona (`tok`) al modelo de traduccion multimodal de Google. El adaptador permite traducir entre toki pona e ingles, frances, aleman, espanol, portugues, ruso y chino, con un rendimiento notablemente mejor en la direccion ingles/hacia toki pona que en la inversa.

El modelo base es un transformer de 4.000 millones de parametros con capacidad de entrada de imagen y texto (cargado con `AutoModelForImageTextToText`), entrenado por Google para tareas de traduccion. El adaptador fue entrenado por el usuario `lzrpw` con LoRA de rango 64 sobre las capas de atencion y MLP del modelo de lenguaje, dejando intacta la torre de vision.

Su relevancia radica en que toki pona es una lengua construida con un vocabulario muy reducido que no estaba cubierta por el modelo base. El adaptador demuestra que un ajuste LoRA de bajo coste (1.200 pasos, ~23k tokens por paso) puede anadir un idioma nuevo a un modelo de traduccion de 4B con calidad util, superando en evaluacion ciega a fine-tunes de mBART-50 y NLLB-200 1.3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/translategemma-4b-it` |
| Parametros totales | 4B (modelo base); el adaptador LoRA anade un conjunto reducido de pesos (rango 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en bf16 segun el ejemplo de uso) |
| Idiomas soportados | tok, en, fr, de, es, pt, ru, zh |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo de lenguaje de `google/translategemma-4b-it` mediante LoRA con rango 64 y alpha 64, en las capas de atencion y MLP. La torre de vision del modelo base no se modifica. El entrenamiento consistio en 1.200 pasos de aproximadamente 23k tokens cada uno, con optimizador AdamW, tasa de aprendizaje 2e-4 con decaimiento coseno y precision bf16.

La composicion del dataset de entrenamiento es mixta: un 70% de pares de traduccion (525k pares dirigidos) procedentes de Tatoeba, cursos y listas de vocabulario de toki pona, la localizacion de A Dark Room, textos y traducciones de libros escritos por Claude, TinyStories y Simple Wikipedia traducidos automaticamente (solo toki pona a ingles) y News Commentary para los demas idiomas. El 30% restante son textos ordinarios sin tarea de traduccion (toki pona escrito por humanos, por LLM y textos mixtos toki pona/ingles), para que el modelo conserve la capacidad de continuar texto y vea toki pona tal como se escribe de forma natural. Una parte muy pequena corresponde a escritos y notas ineditos del autor; en una comprobacion con decodificacion greedy, el modelo reprodujo como maximo 15 tokens consecutivos de ese material.

## Capacidades

- Traduccion entre toki pona y ingles, frances, aleman, espanol, portugues, ruso y chino.
- Traduccion hacia toki pona con calidad claramente superior a la traduccion desde toki pona.
- Continuacion de texto en toki pona (capacidad preservada mediante el 30% de datos sin tarea de traduccion).
- Entrada multimodal de imagen y texto heredada del modelo base (`AutoModelForImageTextToText`).
- Generacion determinista (greedy) y con muestreo (temperatura 0.7, top-p 0.9), con resultados equivalentes en parrafos segun el autor.
- No se ha documentado soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion y articulos al toki pona: el modelo puede traducir textos de Simple Wikipedia o material divulgativo, aunque perdera detalle por la limitacion de vocabulario de la lengua.
- Localizacion de interfaces y videojuegos: el autor lo uso para la localizacion de A Dark Room; el modelo es adecuado para cadenas cortas y menus donde la perdida de matiz es aceptable.
- Creacion de material didactico para cursos de toki pona: traduccion de frases de ejemplo y ejercicios desde ingles o desde las lenguas europeas soportadas.
- Traduccion inversa de textos escritos en toki pona a ingles para lectores que no conocen la lengua, asumiendo que el modelo tendra que inferir tiempo verbal, numero y genero.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir pares toki pona/ingles que sirvan para ampliar corpus de una lengua de bajos recursos.
- Traduccion de resenas y conversaciones informales: el autor lo aplico a resenas y conversaciones en los datasets `mt-apache`, `mt-mit`, `mt-cc-by` y similares.
- Traduccion multilingue con toki pona como lengua puente o de destino en entornos donde se necesita una version simplificada del contenido.

## Benchmarks y rendimiento

Evaluacion con chrF++ sobre frases reservadas, decodificacion greedy:

| Conjunto | Hacia toki pona | Desde toki pona |
|---|---|---|
| Tatoeba, ingles | 67,7 | 46,8 |
| 80 preguntas cortas, ingles | 61,8 | 45,5 |
| Frases de cursos y lecciones, ingles | 74,8 | 31,0 |
| Tatoeba, media de fr, de, es, pt, ru, zh | 69,8 | 40,2 |

En una evaluacion ciega con un juez LLM sobre 30 parrafos en ingles (Simple Wikipedia y textos cientificos) con muestreo, el 67% de las traducciones se consideraron completamente fieles, frente al 40% de un fine-tune de mBART-50 y el 33% de un fine-tune de NLLB-200 1.3B. El propio autor advierte de que con 30 elementos estas cifras son aproximadas.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en bf16 requiere del orden de 8-10 GB de VRAM para inferencia; el adaptador LoRA anade una cantidad marginal. El ejemplo de la model card carga el modelo en una unica GPU con `device_map={"": 0}`.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM para bf16; una RTX 4090 (24 GB) o A100/H100 ofrecen margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16; con cuantizacion del modelo base (no documentada en la model card) cabria en tarjetas de 8 GB.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT sobre un modelo de 4B, seria necesario fusionar el adaptador o usar un servidor compatible con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura toki pona | Calidad (juez LLM, 30 parrafos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lzrpw/translategemma-4b-toki-pona-lora` | 4B + LoRA | Si (tok, en, fr, de, es, pt, ru, zh) | 67% fieles | Gemma Terms of Use | Hugging Face (gated el base) |
| `lzrpw/mbart-50-toki-pona` | ~610M (mBART-50) | Si, fine-tune dedicado | 40% fieles | no disponible en la informacion | Hugging Face |
| NLLB-200 1.3B (fine-tune toki pona) | 1.3B | Si, fine-tune dedicado | 33% fieles | no disponible en la informacion | no disponible en la informacion |

El adaptador sobre TranslateGemma 4B supera a los fine-tunes de mBART-50 y NLLB-200 en la evaluacion ciega reportada, aunque con una muestra pequena (30 elementos). La ventaja de los modelos mBART/NLLB es su menor tamano y, potencialmente, menor coste de despliegue.

## Limitaciones y advertencias

- El vocabulario de toki pona es muy reducido, por lo que las traducciones hacia toki pona pierden detalle y los terminos tecnicos tienden a colapsarse entre si.
- Los numeros y nombres propios son poco fiables; algunos nombres extranjeros se dejan sin traducir.
- La traduccion desde toki pona obliga al modelo a adivinar tiempo verbal, numero y genero, lo que degrada la calidad (chrF++ de 31 a 47 segun el conjunto, frente a 62-75 en la direccion inversa).
- El modelo base `google/translategemma-4b-it` esta restringido (gated) en Hugging Face: es necesario aceptar los terminos de Google antes de descargarlo.
- La licencia Gemma Terms of Use impone restricciones de uso (seccion 3.2) y la Gemma Prohibited Use Policy; si se redistribuye el adaptador o un modelo fusionado, deben aplicarse los mismos terminos.
- El modelo base no conoce toki pona en su plantilla de chat, por lo que es obligatorio construir el prompt manualmente como se indica en la model card.
- Parte del entrenamiento incluye textos ineditos del autor; aunque la comprobacion greedy mostro una reproduccion maxima de 15 tokens consecutivos, existe un riesgo residual de memorizacion.
- No se han publicado datos sobre sesgos, comportamiento en contextos largos ni robustez ante entradas adversarias.
- El aviso de modificacion indica que Google no ha creado ni respalda este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lzrpw/translategemma-4b-toki-pona-lora
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Dataset de traducciones filosoficas: https://huggingface.co/datasets/lzrpw/toki-pona-philosophy
- Dataset de glosarios y preguntas/respuestas: https://huggingface.co/datasets/lzrpw/toki-pona-synthetic
- Dataset de adaptaciones de libros: https://huggingface.co/datasets/lzrpw/toki-pona-books
- Dataset de traducciones de Simple Wikipedia: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cc-by-sa
- Dataset de traducciones con licencia Apache: https://huggingface.co/datasets/lzrpw/toki-pona-mt-apache
- Dataset de traducciones con licencia MIT: https://huggingface.co/datasets/lzrpw/toki-pona-mt-mit
- Dataset de traducciones CC-BY: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cc-by
- Dataset de traducciones CDLA-Sharing: https://huggingface.co/datasets/lzrpw/toki-pona-mt-cdla-sharing
- Dataset de traducciones no comerciales: https://huggingface.co/datasets/lzrpw/toki-pona-mt-noncommercial
- Modelo comparable mBART-50 toki pona: https://huggingface.co/lzrpw/mbart-50-toki-pona
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
