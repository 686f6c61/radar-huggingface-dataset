# ddcnb/Iris-Translate-31B

## Resumen

Iris-Translate-31B es un adaptador PEFT (LoRA) de traduccion automatica desarrollado por el usuario ddcnb, construido sobre el modelo base google/gemma-4-31B-it. Su proposito es la traduccion entre kazajo (kk), ruso (ru) e ingles (en), con especial enfasis en el par kazajo-ingles, un par de bajos recursos donde los modelos genericos suelen rendir de forma deficiente. El adaptador se distribuye como pesos PEFT en formato safetensors con un tamano de repositorio de 0,5 GB, lo que indica que no incluye los pesos completos del modelo base y requiere cargar gemma-4-31B-it por separado.

El modelo se entrena con datos de dos fuentes declaradas: issai/kazparc (corpus paralelo de kazajo) y HuggingFaceFW/finetranslations. La relevancia actual radica en que ofrece una alternativa afinada especificamente para kazajo con metricas publicadas sobre FLORES+ devtest, un benchmark estandar de traduccion multilingue, lo que permite comparar su rendimiento de forma objetiva frente a sistemas genericos.

La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El modelo base subyacente (gemma-4-31B-it) impone sus propias condiciones de uso que deben respetarse adicionalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (gemma-4-31B-it) |
| Parametros totales | 31B en el modelo base; el adaptador ocupa 0,5 GB en disco |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kk (kazajo), ru (ruso), en (ingles) |
| Licencia | Apache 2.0 (adaptador); condiciones del modelo base aplicables |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre google/gemma-4-31B-it, un transformer decoder-only de 31.000 millones de parametros. Al tratarse de un adaptador LoRA, no se modifican los pesos del modelo base: se anaden matrices de bajo rango en determinadas capas, lo que reduce drasticamente el almacenamiento (0,5 GB frente a decenas de GB del modelo completo) y permite cargar el adaptador sobre el modelo base en inferencia.

Los datos de entrenamiento declarados son issai/kazparc, un corpus paralelo orientado al kazajo, y HuggingFaceFW/finetranslations, un conjunto de datos de traduccion de gran escala. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores al ajuste supervisado. Tampoco se detalla la configuracion del LoRA (rango, alpha, capas objetivo) ni hiperparametros de entrenamiento.

## Capacidades

- Traduccion automatica entre kazajo, ruso e ingles en las direcciones evaluadas: en→kk, kk→en, ru→kk y kk→ru.
- Generacion de texto en los tres idiomas soportados, heredada del modelo base.
- Razonamiento y comprension de instrucciones en ingles, ruso y kazajo, segun las capacidades del modelo base gemma-4-31B-it.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los tres idiomas declarados (kk, ru, en); el modelo base podria soportar mas idiomas, pero el adaptador esta afinado para estos tres.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica al kazajo: el modelo puede traducir manuales, guias o documentacion de producto de ingles o ruso a kazajo, aprovechando su ajuste especifico sobre corpus paralelos de kazajo y su rendimiento medido en FLORES+ (chrF++ de 54,8 en en→kk).
- Localizacion de interfaces y contenido web: para empresas que operan en Kazajistan, el adaptador permite traducir cadenas de texto de interfaz y contenido editorial desde ingles o ruso, con la ventaja de que el modelo base de 31B mantiene coherencia de estilo en textos largos.
- Atencion al cliente multilingue en kazajo: el modelo puede gestionar conversaciones en kazajo, ruso e ingles, traduciendo consultas y respuestas entre idiomas en un flujo de soporte, gracias a que el modelo base soporta contexto conversacional multi-turno.
- Traduccion de contenidos periodisticos y editoriales: para medios que publican en kazajo y ruso, el adaptador permite traducir articulos entre ambos idiomas (chrF++ de 49,37 en ru→kk) con calidad medida sobre un benchmark estandar.
- Procesamiento de corpus legales o administrativos: documentos oficiales en kazajo y ruso pueden traducirse a ingles para su analisis o publicacion internacional, usando el modelo en modo batch sobre el modelo base cargado con vLLM o TGI.
- Generacion de subtitulos y transcripciones traducidas: el modelo puede traducir guiones o transcripciones del kazajo al ingles (BLEU de 39,12 en kk→en) para distribucion internacional de contenido audiovisual.
- Investigacion en traduccion de bajos recursos: el adaptador sirve como punto de partida para experimentos de fine-tuning adicional o para evaluar tecnicas de adaptacion PEFT en pares linguisticos con pocos datos, dado que su licencia Apache 2.0 facilita la reutilizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLORES+ devtest (metricas no verificadas):

| Direccion | chrF++ | BLEU | COMET |
|---|---|---|---|
| en→kk | 54,8 | 24,03 | 0,9103 |
| kk→en | 62,44 | 39,12 | 0,8887 |
| ru→kk | 49,37 | 18,21 | 0,9000 |
| kk→ru | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador sobre un modelo base de 31B, los requisitos son los del modelo base: en cuantizacion de 16 bits se estiman aproximadamente 62 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 31 GB; en 4 bits, unos 16 GB (estimaciones genericas para un modelo de 31B, no confirmadas para este modelo concreto).
- GPU recomendadas: no disponible en la informacion proporcionada. Para un modelo de 31B en precision completa se requieren GPUs de clase A100 80GB, H100 o multiples GPUs; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB, aunque no hay datos confirmados.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base.
- Opciones de despliegue: no disponible en la informacion proporcionada. Al ser un adaptador PEFT, debe cargarse junto con el modelo base gemma-4-31B-it; los frameworks habituales (vLLM, TGI, llama.cpp) podrian soportarlo si soportan el modelo base y adaptadores LoRA, pero no hay documentacion confirmada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. Se puede senalar que el modelo se compara implicitamente con el modelo base google/gemma-4-31B-it sin adaptador, pero no hay metricas del base en FLORES+ en la informacion disponible para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Iris-Translate-31B | 31B (base) + adaptador PEFT | no disponible | Apache 2.0 (adaptador) | Gated en Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | condiciones de Gemma | no disponible |
| Alternativas de traduccion kk/ru/en | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar google/gemma-4-31B-it, cuyas condiciones de licencia y uso se aplican adicionalmente a la licencia Apache 2.0 del adaptador.
- Cobertura de idiomas limitada: solo se declaran kk, ru y en; el rendimiento fuera de estos idiomas no esta documentado.
- Direccion kk→ru sin metricas: no hay resultados publicados para la direccion kk→ru, por lo que su calidad es desconocida.
- Metricas no verificadas: todos los resultados de benchmarks estan marcados como no verificados por el autor.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como modelo generativo basado en LLM, es esperable cierto riesgo, pero no hay datos especificos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: no disponible en la informacion proporcionada.
- Uso comercial: permitido por la licencia Apache 2.0 del adaptador, sujeto a las condiciones del modelo base gemma-4-31B-it, que deben revisarse antes de un despliegue comercial.
- Caveat de produccion: al ser un adaptador PEFT con solo 9 descargas y 7 likes, no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ddcnb/Iris-Translate-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset issai/kazparc: https://huggingface.co/datasets/issai/kazparc
- Dataset HuggingFaceFW/finetranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
- Benchmark FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
