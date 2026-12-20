# KhalilSid2000/darija-opus-mt-v2-aug-variantes

## Resumen

`darija-opus-mt-v2-aug-variantes` es un modelo de traduccion automatica neuronal (NMT) desarrollado por el usuario KhalilSid2000 como ajuste fino de `Helsinki-NLP/opus-mt-ar-en`. El objetivo es la traduccion de darija (arabe marroqui) al ingles, aprovechando un modelo base entrenado originalmente para arabe estandar a ingles y adaptandolo mediante entrenamiento adicional con variantes aumentadas del corpus (segun indica el nombre del modelo).

El modelo se basa en la arquitectura Marian, una familia de transformers encoder-decoder optimizada para traduccion, con 76.372.338 parametros totales. El ajuste fino se realizo durante 10 epocas con un learning rate de 5e-05, batch size de 32 y precision mixta nativa, alcanzando un BLEU de 29,48 y un chrF de 47,77 en el conjunto de evaluacion.

Su relevancia radica en que la darija es una variedad dialectal del arabe con escasos recursos y alta variabilidad ortografica; disponer de un modelo especifico bajo licencia Apache 2.0 y en formato compatible con `transformers` facilita su integracion en pipelines de traduccion para contenido marroqui. No obstante, la model card esta practicamente vacia y no documenta el dataset de entrenamiento ni los idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion automatica) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizacion no documentada) |
| Idiomas soportados | no disponible (por nombre y modelo base: darija/arabe a ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. Se parte del modelo preentrenado `Helsinki-NLP/opus-mt-ar-en`, que traduce arabe a ingles, y se realiza un ajuste fino sobre un dataset no especificado (la model card indica "None dataset") que, segun el nombre del modelo, incorpora variantes aumentadas de darija.

Los hiperparametros de entrenamiento documentados son: learning rate de 5e-05, batch size de entrenamiento y evaluacion de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 1076 pasos de warmup, 10 epocas y precision mixta nativa (AMP). El registro de entrenamiento muestra 7 epocas con metricas: la validacion alcanza su mejor chrF (48,0645) y BLEU (29,9907) en torno a las epocas 2 y 5, con un aumento posterior de la loss de validacion hasta 2,0661 en la epoca 7, lo que sugiere cierto sobreajuste en las ultimas epocas. No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Traduccion automatica de texto de darija (arabe marroqui) a ingles, heredando la capacidad del modelo base arabe-ingles.
- Generacion de texto condicionada a la tarea de traduccion (pipeline text2text-generation).
- Compatible con la libreria `transformers` y con endpoints de inferencia (tag `endpoints_compatible`).
- Ajuste fino sobre variantes aumentadas del corpus, orientado a mejorar la robustez frente a la variabilidad ortografica de la darija.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles de forma explicita; por el modelo base, la direccion esperada es darija/arabe a ingles.

## Casos de uso

- Traduccion de contenido generado por usuarios marroquies: el modelo puede traducir comentarios, resenas o mensajes en darija a ingles para su analisis posterior en sistemas de moderacion o analitica, aprovechando que el ajuste fino se realizo sobre variantes aumentadas del dialecto.
- Localizacion de contenido para medios y ONG: traduccion de articulos, comunicados o materiales divulgativos escritos en darija a ingles para su difusion internacional, con un coste de inferencia bajo al tratarse de un modelo de 76 millones de parametros.
- Preprocesamiento en pipelines de NLP: usar la traduccion como paso previo para alimentar modelos de analisis de sentimiento o clasificacion entrenados en ingles cuando el texto original esta en darija.
- Atencion al cliente en mercados marroquies: traduccion de conversaciones de soporte en darija a ingles para que equipos internacionales puedan revisarlas o responder con apoyo de herramientas en ingles.
- Investigacion en dialectos arabes: como punto de partida para experimentos de traduccion de darija con recursos limitados, dado que la licencia Apache 2.0 permite reutilizacion y ajuste adicional.
- Generacion de datos paralelos: traduccion masiva de corpus en darija a ingles para construir conjuntos de datos de entrenamiento o evaluacion de otros sistemas de traduccion.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluacion) son:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 2,0661 |
| chrF | 47,7687 |
| BLEU | 29,4804 |

Evolucion durante el entrenamiento (seleccion de epocas documentadas):

| Epoca | Step | Validation Loss | chrF | BLEU |
|---|---|---|---|---|
| 1.0 | 2152 | 1,8972 | 43,8579 | 26,2013 |
| 2.0 | 4304 | 1,7805 | 46,6897 | 29,9907 |
| 3.0 | 6456 | 1,8062 | 47,3159 | 29,2579 |
| 4.0 | 8608 | 1,8696 | 47,9623 | 29,7303 |
| 5.0 | 10760 | 1,9459 | 48,0645 | 29,7370 |
| 6.0 | 12912 | 2,0114 | 47,8385 | 29,5334 |
| 7.0 | 15064 | 2,0661 | 47,7687 | 29,4804 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB solo para pesos (76,4 M de parametros), mas overhead de activaciones; en la practica cabe en cualquier GPU consumer.
- En fp16/bf16 los pesos ocupan alrededor de 150 MB; en cuantizacion de 8 bits, unos 76 MB, y en 4 bits, unos 38 MB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente; tambien GPU de datacenter (A100, H100) para lotes grandes de traduccion.
- Si cabe en GPU consumer: si, con amplio margen; el modelo es de tamano pequeno dentro de la familia NMT.
- Opciones de despliegue: `transformers` (pipeline de traduccion), servidores de inferencia compatibles con `transformers`, y exportacion a formatos optimizados (ONNX, CTranslate2) aunque no estan documentados por el autor. El tag `endpoints_compatible` indica compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 76 M de parametros se espera baja latencia en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-mt-v2-aug-variantes | 76,4 M | no disponible | BLEU 29,48 / chrF 47,77 (eval. propia) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en (modelo base) | ~76 M (misma familia Marian) | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun modelo base) | Hugging Face |
| Otros modelos de traduccion darija-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no se documenta el dataset de entrenamiento, la composicion del corpus ni el proceso de aumento de variantes, lo que dificulta evaluar la cobertura real del dialecto.
- El modelo base es arabe estandar a ingles; el ajuste fino a darija puede arrastrar sesgos hacia el arabe estandar y degradar la traduccion de expresiones dialectales muy marcadas.
- Riesgo de alucinacion y de traducciones inexactas en textos ambiguos o con ortografia no estandar, habitual en darija.
- La loss de validacion aumenta a partir de la epoca 5 (de 1,7805 en la epoca 2 a 2,0661 en la epoca 7), lo que indica sobreajuste y sugiere que el checkpoint final puede no ser el mejor.
- No hay informacion sobre sesgos demograficos, geograficos o de genero del corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de `Helsinki-NLP/opus-mt-ar-en` conviene verificar las condiciones del modelo base y de los datos OPUS subyacentes.
- No se documentan limitaciones de longitud de contexto; los modelos Marian suelen tener ventanas de 512 tokens, pero este dato no esta confirmado en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-mt-v2-aug-variantes
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
