# Helsinki-NLP/opus-mt-tc-big-itc-itc

## Resumen

El modelo `Helsinki-NLP/opus-mt-tc-big-itc-itc` es un sistema de traduccion automatica neuronal desarrollado por el grupo NLP de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS-MT. Pertenece a la familia `opus-mt-tc-big`, una serie de modelos "grandes" entrenados para traducir entre las lenguas romances ibericas (itc: *ibero-romance*), cubriendo idiomas como asturiano, catalan, espanol, frances, gallego, italiano, ladino, occitano, piamontes, portugues y rumano.

El modelo resuelve el problema de traduccion automatica multilingue directa entre cualquier par de los once idiomas soportados en una unica red, sin depender de una lengua pivote como el ingles. Con 212,5 millones de parametros, se posiciona como una alternativa mas ligera que los modelos generativos grandes para tareas de traduccion de alta calidad, ofreciendo inferencia rapida y despliegue sencillo en infraestructura modesta.

Su relevancia actual radica en que cubre lenguas minoritarias y de bajos recursos (asturiano, occitano, ladino, piamontes) que raramente aparecen en modelos comerciales, ademas de pares de lenguas romanticas con alta demanda, todo bajo licencia permisiva Apache 2.0 y con soporte nativo en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | 212.522.451 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ast, ca, es, fr, gl, it, lad, oc, pms, pt, ro (11 idiomas) |
| Licencia | Apache 2.0 (la model card declara tambien CC-BY-4.0) |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder-decoder de tipo MarianMT, la familia desarrollada por el equipo de Helsinki para el proyecto OPUS-MT. La variante `tc-big` corresponde a la configuracion de mayor capacidad de la serie "tc" (*translation corpus*), con 212,5 millones de parametros que se distribuyen entre el codificador y el decodificador. El modelo traduce de forma directa entre cualquiera de los once idiomas romanticos, seleccionando el par de idiomas mediante un prefijo de destino en la entrada.

El entrenamiento se realizo sobre corpus paralelos agregados del proyecto OPUS, predominantemente de dominio web, europeo y de fuentes multilingues. Los datos especificos de composicion del dataset, numero de tokens de entrenamiento asi como el uso de tecnicas de RLHF o DPO no estan documentados en la informacion disponible. La salida del modelo es texto traducido directo, sin modo de razonamiento ni etiquetas think.

## Capacidades

- Traduccion automatica neuronal directa entre los 11 idiomas romanticos ibericos (ast, ca, es, fr, gl, it, lad, oc, pms, pt, ro) sin necesidad de pivote.
- Traduccion bidireccional entre cualquier par de los idiomas soportados.
- Buen rendimiento en lenguas minoritarias de bajos recursos (occitano, asturiano, ladino, piamontes).
- Generacion de texto traducido con formato de texto plano, adecuado para integracion en pipelines de preprocesamiento.
- Compatible con la libreria `transformers` y el pipeline `translation`.
- No dispone de tool calling, modo agentico, vision, audio ni capacidades de razonamiento multi-paso: es un modelo especializado exclusivamente en traduccion.

## Casos de uso

- Traduccion de documentacion tecnica multilingue para empresas que operan en mercados ibericos y romanticos: el modelo puede procesar lotes de texto y traducir directamente entre espanol, catalan, portugues, gallego y frances sin pasar por ingles, reduciendo errores de pivote y coste de inferencia.
- Localizacion de contenido web y productos para comunidades linguisticas minoritarias como occitano, asturiano o ladino, donde los modelos comerciales suelen fallar o no ofrecer soporte.
- Sistemas de atencion al cliente que requieren traduccion en tiempo real de conversaciones entre agentes hispanohablantes y usuarios en catalan, gallego o portugues, con baja latencia gracias al reducido tamano del modelo.
- Traduccion de articulos academicos y textos tecnicos entre frances, italiano, espanol y rumano, aprovechando la calidad medida en BLEU/ChrF sobre FLORES-101.
- Integracion en pipelines de procesamiento de datos para normalizar corpus multilingues en proyectos de investigacion en PLN, como la preparacion de datasets paralelos o la generacion de datos sinteticos para otros modelos.
- Traduccion de subtitulos, descripciones y metadatos para plataformas de streaming o catalogos editoriales que cubren varios idiomas romanticos, con la ventaja de la licencia permisiva Apache 2.0 que permite uso comercial sin restricciones de atribucion estrictas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto `flores101-devtest` (metricas BLEU y chr-F), seleccion de pares representativos de los idiomas cubiertos:

| Direccion | BLEU | chr-F |
|---|---|---|
| ast -> cat | 31.8 | 0.5787 |
| ast -> fra | 31.1 | 0.56761 |
| ast -> glg | 27.9 | 0.55161 |
| ast -> ita | 22.1 | 0.51764 |
| ast -> oci | 20.6 | 0.49545 |
| ast -> por | 31.5 | 0.57347 |
| ast -> ron | 24.8 | 0.52317 |
| ast -> spa | 21.2 | 0.49741 |
| cat -> ast | 24.7 | 0.56754 |
| cat -> fra | 38.4 | 0.63368 |
| cat -> glg | 32.2 | 0.59596 |
| cat -> ita | 26.3 | 0.55886 |
| cat -> oci | 24.6 | 0.54285 |
| cat -> por | 37.7 | 0.62913 |
| cat -> ron | 29.5 | 0.56885 |
| cat -> spa | 24.6 | 0.53372 |
| fra -> ast | 20.7 | 0.52696 |
| fra -> cat | 34.6 | 0.60492 |

Los resultados completos para el resto de pares de idiomas no estaban disponibles en la informacion proporcionada. Destacan los pares entre lenguas muy proximas (catalan -> frances con 38.4 BLEU; catalan -> portugues con 37.7 BLEU) y caen cuando se traduce desde/hacia lenguas minoritarias con menos recursos (asturiano -> occitano con 20.6 BLEU).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 850 MB para pesos (212,5 M parametros x 4 bytes) mas overhead de activaciones, en torno a 1,5-2,5 GB segun tamano de lote y longitud de secuencia.
- En fp16/bf16: aproximadamente 425 MB de pesos, lo que permite inferencia comoda por debajo de 1 GB adicional.
- GPU recomendadas: cualquier GPU moderna con >= 4 GB de VRAM es suficiente. Funciona sin problemas en RTX 3060, RTX 4090, A100, H100 y tambien en CPU para cargas moderadas.
- Si cabe en GPU consumer: si, en la practica totalidad de GPU consumer de los ultimos 8 anos.
- Opciones de despliegue: `transformers` (pipeline `translation`), servidor de inferencia `transformers`, ONNX runtime, y en general cualquier runtime que soporte MarianMT (por ejemplo, servicios basados en CTranslate2). El soporte en `llama.cpp`/Ollama no aplica por tratarse de un modelo encoder-decoder no generativo.
- Latencia y throughput: no se han publicado datos especificos. Por el tamano del modelo (212 M) se espera una latencia de decenas de milisegundos por frase corta en GPU consumer y throughput de cientos de frases por segundo con batching en GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-itc-itc | 212,5 M | No disponible | 11 idiomas romanticos ibericos | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-itc (misma serie, EN<->romances) | no disponible | no disponible | ingles + romanticos | Apache 2.0 | Hugging Face |
| M2M-100 (Facebook, 1.2B) | ~1,2 B | No disponible | 100 idiomas | MIT | Hugging Face |
| NLLB-200-distilled-600M (Meta) | 600 M | No disponible | 200 idiomas | CC-BY-NC 4.0 | Hugging Face |

Frente a M2M-100 y NLLB, este modelo es mas ligero, cubre un subconjunto mas especifico (lenguas romanticas ibericas) y se distribuye bajo una licencia mas permisiva para uso comercial (Apache 2.0 frente a CC-BY-NC-4.0 de NLLB). Como contrapartida, no ofrece cobertura global ni capacidades multilingues generales.

## Limitaciones y advertencias

- Riesgo de alucinacion bajo en traduccion, pero pueden aparecer omisiones, repeticiones o traducciones literales en frases largas o con terminologia muy especializada.
- La calidad cae notablemente en lenguas minoritarias (occitano, ladino, piamontes, asturiano) comparada con catalan, frances, espanol, italiano o portugues.
- No se han publicado detalles sobre composicion del dataset de entrenamiento, sesgos conocidos ni protocolos de filtrado, lo cual limita la evaluacion de riesgos.
- No dispone de control explicito de formalidad, estilo ni terminologia; cualquier adaptacion a dominio debe hacerse con datos o postprocesado.
- La licencia Apache 2.0 permite uso comercial, pero la model card declara tambien CC-BY-4.0, por lo que conviene revisar los terminos aplicables en caso de redistribucion.
- No es un modelo de proposito general: no puede usarse para generacion libre, razonamiento, codigo ni conversacion.
- La longitud de contexto no esta documentada; las traducciones de documentos muy largos requieren segmentacion previa.
- El modelo fue creado en 2022; no se han publicado actualizaciones recientes que incorporen tecnicas mas modernas.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-itc
- Repositorio del proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Recursos OPUS: https://opus.nlpl.eu/
- Benchmark FLORES-101: https://github.com/facebookresearch/flores
