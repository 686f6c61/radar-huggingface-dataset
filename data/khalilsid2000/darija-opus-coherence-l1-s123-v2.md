# KhalilSid2000/darija-opus-coherence-l1-s123-v2

## Resumen

`darija-opus-coherence-l1-s123-v2` es un modelo de traduccion automatica neuronal ajustado (fine-tuning) a partir de `Helsinki-NLP/opus-mt-ar-en`, el modelo marian de traduccion arabe-ingles publicado por el grupo de la Universidad de Helsinki. Lo desarrolla el usuario de Hugging Face KhalilSid2000 y por su nombre parece orientado a la traduccion de darija (arabe marroqui) hacia ingles, aunque la model card no documenta explicitamente el idioma de destino ni el conjunto de datos empleado.

Tecnicamente es un transformer encoder-decoder de tipo marian con 76.372.338 parametros, disenado para la tarea `text2text-generation` y compatible con la libreria `transformers`. El ajuste se realizo durante 10 epocas con un learning rate de 5e-05, batch de 32 y semilla 123, y el autor reporta en su conjunto de evaluacion una perdida de 1,7403, un chrF de 49,5582 y un BLEU de 32,1289.

Es relevante porque los recursos de traduccion de darija son escasos y los modelos derivados de OPUS-MT ofrecen una alternativa ligera (76M de parametros) y con licencia Apache-2.0, desplegable en hardware modesto. No obstante, el repositorio esta practicamente sin documentar, el numero de descargas es minimo (4) y la model card esta generada automaticamente por el Trainer, por lo que debe tratarse como un experimento preliminar mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo marian (seq2seq) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con cuantizacion a 8 y 4 bits por herramientas externas) |
| Idiomas soportados | no disponibles (modelo base arabe-ingles; el nombre sugiere darija como origen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Helsinki-NLP/opus-mt-ar-en`, un transformer encoder-decoder con 76,37 millones de parametros entrenado originalmente para traducir arabe estandar a ingles. Sobre esa base se aplico un ajuste con el `Trainer` de `transformers` (etiqueta `generated_from_trainer`) durante 10 epocas, con las siguientes hiperparametros declarados: learning rate 5e-05, `train_batch_size` 32, `eval_batch_size` 32, semilla 123, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 609 pasos de warmup, precision mixta nativa (AMP) y un total de 12.190 pasos de entrenamiento (1.219 por epoca).

La evolucion de la perdida de validacion muestra sobreajuste a partir de la epoca 5: la perdida de entrenamiento baja de 2,2764 a 0,7972 mientras la de validacion toca minimo en 1,6901 (epoca 5) y repunta hasta 1,7403 en la epoca 10. El chrF y el BLEU siguen mejorando ligeramente hasta el final (de 22,7378 a 32,1289 en BLEU), pero la divergencia entre ambas curvas indica que el checkpoint final puede no ser el optimo. El conjunto de datos de entrenamiento figura como "None" en la model card, por lo que se desconoce su composicion, tamano, origen y si hubo filtrado o deduplicacion. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional. Versiones de framework declaradas: Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Traduccion automatica de texto de tipo seq2seq (entrada texto, salida texto), orientada presumiblemente a darija hacia ingles.
- Generacion de texto en sentido amplio como modelo encoder-decoder condicionado por la secuencia de entrada.
- No se documentan capacidades de razonamiento, matematicas, generacion de codigo ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la model card no declara la lista de idiomas.
- No se documenta modo de razonamiento (thinking mode), audio ni ninguna capacidad especial adicional.

## Casos de uso

- Traduccion de contenido informal marroqui: el modelo puede utilizarse para volcar publicaciones de redes sociales o comentarios en darija a ingles, aprovechando que hereda el vocabulario y la arquitectura del modelo base arabe-ingles.
- Normalizacion de conjuntos de datos multilingues: en un pipeline de investigacion sobre recursos en darija, el modelo sirve para generar traducciones de referencia de manera automatica y a bajo coste, dado su tamano de 76M de parametros.
- Preprocesado para analisis de sentimiento o clasificacion: traducir primero el texto a ingles y aplicar despues modelos de clasificacion entrenados en ingles permite reutilizar herramientas existentes sin entrenar modelos especificos en darija.
- Prototipado de interfaz de traduccion: al ser compatible con la libreria `transformers` y con pesos safetensors, puede integrarse en una demo o en un endpoint de inferencia con muy pocos recursos, lo que resulta util para validar una idea antes de invertir en un modelo mayor.
- Generacion de subtitulos o transcripciones traducidas: para contenido audiovisual corto en darija, el modelo puede traducir segmentos individuales en una etapa de postprocesado.
- Investigacion comparativa sobre fine-tuning de OPUS-MT: el repositorio, con su semilla y sus hiperparametros documentados, sirve como punto de partida reproducible para estudiar el efecto del numero de epocas en tareas de traduccion de bajo recurso.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del conjunto de evaluacion interno declarados por el autor en la model card. El campo `results` del model-index esta vacio, por lo que no hay comparaciones con otros modelos.

| Metrica | Valor (epoca 10) | Mejor valor observado |
|---|---|---|
| Loss (validacion) | 1,7403 | 1,6901 (epoca 5) |
| chrF | 49,5582 | 49,5582 (epoca 10) |
| BLEU | 32,1289 | 32,1289 (epoca 10) |

Evolucion por epoca (metricas de validacion):

| Epoca | Loss train | Loss val | chrF | BLEU |
|---|---|---|---|---|
| 1 | 2,2764 | 2,0107 | 40,6260 | 22,7378 |
| 2 | 1,8177 | 1,7802 | 45,6671 | 27,5669 |
| 3 | 1,5742 | 1,7081 | 47,2368 | 30,2478 |
| 4 | 1,3629 | 1,6981 | 47,8566 | 30,0679 |
| 5 | 1,1998 | 1,6901 | 48,3829 | 31,2637 |
| 6 | 1,0771 | 1,7069 | 48,7557 | 31,5394 |
| 7 | 0,9662 | 1,7172 | 49,0745 | 31,7462 |
| 8 | 0,8816 | 1,7308 | 49,2870 | 31,5919 |
| 9 | 0,8280 | 1,7375 | 49,5006 | 31,6422 |
| 10 | 0,7972 | 1,7403 | 49,5582 | 32,1289 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningun benchmark estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP32: aproximadamente 0,3 GB para los pesos (76,37 M de parametros), mas el overhead de activaciones y del tokenizador; en la practica menos de 1 GB en total.
- VRAM estimada en FP16/BF16: aproximadamente 0,15 GB de pesos; el modelo cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para cargas bajas. En GPU, cualquier RTX 3060 o superior ofrece margen de sobra; modelos como A100 o H100 no aportan ventaja significativa para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, incluida la gama integrada en CPUs modernas para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline` de `text2text-generation`; exportacion a ONNX para inferencia en CPU; servidores compatibles con endpoints de Hugging Face (la etiqueta `endpoints_compatible` esta presente); vLLM y TGI no estan optimizados para arquitecturas marian seq2seq, y no se documenta soporte en llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-coherence-l1-s123-v2 | 76,37 M | no disponible | BLEU 32,13 / chrF 49,56 (evaluacion propia) | Apache-2.0 | Hugging Face, 4 descargas |
| Helsinki-NLP/opus-mt-ar-en (base) | 76,37 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face, ampliamente usado |
| Otros modelos de traduccion darija-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque no se dispone de datos verificados de alternativas especificas para darija en la informacion proporcionada. Cualquier comparacion de rendimiento con otros modelos de traduccion exigiria ejecutar una evaluacion comun sobre el mismo conjunto de test, algo que el autor no ha publicado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgos ni de calidad por subcorpus.
- Riesgo de alucinacion: presente como en cualquier modelo seq2seq de traduccion; puede generar traducciones fluidas pero infieles, especialmente con entradas fuera de dominio o muy coloquiales.
- Sobreajuste: la perdida de validacion empeora a partir de la epoca 5, por lo que el checkpoint final no es necesariamente el mejor; conviene evaluar checkpoints intermedios si se dispone de ellos.
- Limitaciones de contexto: no se documenta la longitud maxima de secuencia; los modelos marian suelen limitar la entrada a unas decenas o cientos de tokens, por lo que textos largos deben segmentarse.
- Idiomas: la model card no declara la lista de idiomas; aunque el nombre sugiere darija, no hay confirmacion de la cobertura real de variantes dialectales ni de la direccion de traduccion.
- Conjunto de datos no documentado: la model card indica "None dataset"; se desconoce el volumen, la procedencia y la licencia de los datos de entrenamiento, lo que dificulta evaluar la trazabilidad y los posibles sesgos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no incorpora clausulas de uso restringido, pero el modelo base hereda tambien Apache-2.0.
- Madurez: el repositorio tiene 4 descargas y 0 likes, sin documentacion de uso previsto ni limitaciones; no debe desplegarse en produccion sin una evaluacion propia con datos representativos.
- Herramientas de inferencia: al ser un modelo marian de tipo seq2seq, no es compatible directamente con los motores optimizados para LLM decoder-only (vLLM, llama.cpp), lo que condiciona la estrategia de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-s123-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Perfil del autor: https://huggingface.co/KhalilSid2000
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
