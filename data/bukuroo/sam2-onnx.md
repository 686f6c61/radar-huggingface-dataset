# bukuroo/SAM2-ONNX

## Resumen

SAM2-ONNX es una republicación de los grafos ONNX de SAM 2 (Segment Anything Model 2) en precisión completa, renombrados con la convención de ficheros de la herramienta ezonnx. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos y la topología de los grafos son idénticos a los del repositorio de origen `mabote-itumeleng/ONNX-SAM2-Segment-Anything` (revisión `7168007e...`). El autor, bukuroo, se limita a redistribuir los artefactos con nombres compatibles con su pipeline de despliegue.

El modelo subyacente, SAM 2 de Meta AI, es un sistema de segmentación de imágenes y vídeo con arquitectura transformer (image encoder tipo Hiera más un prompt encoder y un mask decoder). Resuelve la segmentación promptable: dado un punto, una caja o una máscara previa, devuelve la máscara del objeto correspondiente, y en vídeo propaga esa máscara a lo largo de los fotogramas mediante memoria. La relevancia de esta ficha radica en que ofrece los cuatro tamaños de SAM 2 (tiny, small, base-plus y large) ya exportados a ONNX, lo que permite inferencia portable en CPU, GPU y aceleradores sin depender de PyTorch.

El repositorio ocupa 1,6 GB y no tiene descargas ni likes en el momento de la consulta. La licencia declarada es Apache 2.0 para las cuatro variantes, heredada de la fuente original. No se trata de un modelo de lenguaje: no genera texto ni razona; su única función es la segmentación visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para segmentacion promptable (SAM 2: image encoder Hiera + prompt encoder + mask decoder con memoria) |
| Parametros totales | no disponible (cuatro variantes: tiny, small, base-plus, large; cifras por variante no publicadas en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; ventana de memoria de video no especificada) |
| Tipos de cuantizacion | no disponible (los ficheros se declaran en precision completa) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SAM 2 sigue la estela de SAM 1 con una arquitectura de tres componentes: un image encoder basado en Hiera (un backbone jerarquico y eficiente en computo), un prompt encoder que codifica puntos, cajas y mascaras, y un mask decoder ligero que fusiona ambas representaciones para producir mascaras. La novedad de SAM 2 frente a su predecesor es el modulo de memoria, que almacena caracteristicas de fotogramas previos y permite propagar mascaras a traves de secuencias de video, manteniendo la coherencia temporal.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Se sabe que SAM 2 se entreno sobre un corpus de imagenes y videos anotados con mascaras, pero esta ficha no dispone de cifras concretas. La innovacion tecnica destacable es el mecanismo de memoria para video y la capacidad de segmentacion promptable en tiempo real, que en la version ONNX se mantiene intacta al no alterarse los grafos.

## Capacidades

- Segmentacion de imagenes promptable: acepta puntos, cajas delimitadoras o mascaras como entrada y devuelve la mascara del objeto.
- Segmentacion de video con propagacion temporal: propaga una mascara inicial a lo largo de los fotogramas usando memoria.
- Segmentacion zero-shot: no requiere reentrenamiento para objetos nuevos.
- Multiples tamanos: tiny, small, base-plus y large, con distintos compromisos entre precision y coste computacional.
- Exportacion ONNX: inferencia portable en CPU, GPU y aceleradores compatibles con ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Edicion de imagen asistida: el modelo recibe un clic del usuario sobre un objeto y devuelve su mascara para recortarlo o sustituir el fondo, gracias a la segmentacion promptable por punto.
- Rotoscopia y postproduccion de video: se anota un objeto en el primer fotograma y el modulo de memoria propaga la mascara al resto de la secuencia, reduciendo el trabajo manual en herramientas de VFX.
- Etiquetado automatico de datasets: se generan mascaras de alta calidad para preanotar imagenes de entrenamiento de otros modelos de vision, acelerando el ciclo de anotacion.
- Vision por computador en produccion: integracion via ONNX Runtime en pipelines de inspeccion industrial para aislar piezas o defectos en imagenes de camara.
- Analisis medico y biologico: segmentacion de celulas, tejidos u organos en imagenes microscopicas o radiologicas, con la variante large para mayor precision.
- Aplicaciones de realidad aumentada: segmentacion en tiempo real del sujeto para separarlo del fondo en videollamadas o filtros, usando la variante tiny por su menor coste.
- Automatizacion de conteo y medicion: combinacion de la mascara con metodos de area para contar objetos o medir superficies en imagenes satelitales o de dron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada por variante; el repositorio completo ocupa 1,6 GB, por lo que cada variante individual es sustancialmente menor.
- GPU recomendadas: no especificadas en la informacion; al ser ONNX, puede ejecutarse en GPU NVIDIA, AMD o Intel compatibles con ONNX Runtime, y en CPU.
- Cabe en GPU de consumo: previsiblemente si para las variantes tiny y small, pero no se dispone de cifras confirmadas en la informacion.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con soporte de los ficheros renombrados por ezonnx. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM2-ONNX (esta ficha) | no disponible (4 variantes) | imagen y video | Segmentacion promptable | Apache 2.0 | ONNX en HF |
| SAM 2 original (Meta) | no disponible | imagen y video | Segmentacion promptable | Apache 2.0 | Pesos PyTorch en HF |
| SAM 1 (Meta) | no disponible | solo imagen | Segmentacion promptable | Apache 2.0 | Pesos PyTorch en HF |
| mabote-itumeleng/ONNX-SAM2-Segment-Anything | no disponible | imagen y video | Segmentacion promptable | Apache 2.0 | ONNX en HF (fuente de esta republicacion) |

La diferencia practica entre esta ficha y el repositorio de origen es unicamente el renombrado de ficheros para ezonnx; los grafos y pesos son identicos. Frente a SAM 1, SAM 2 anade soporte de video y memoria temporal.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades multilingues; cualquier expectativa en ese sentido es erronea.
- Al ser una republicacion, no aporta mejoras tecnicas sobre la fuente original; los posibles errores de exportacion a ONNX se heredan del repositorio de origen.
- Riesgo de segmentacion incorrecta en objetos ocluidos, de bajo contraste o muy pequenos, comun en modelos de segmentacion promptable.
- La propagacion en video puede acumular deriva en secuencias largas si la mascara inicial es imprecisa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream de Meta y del repositorio de origen antes de desplegar en produccion.
- El repositorio no registra descargas ni validacion de la comunidad, por lo que la calidad del empaquetado no esta contrastada.
- No se dispone de informacion sobre sesgos, ya que no se documentan en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bukuroo/SAM2-ONNX
- Repositorio de origen ONNX: https://huggingface.co/mabote-itumeleng/ONNX-SAM2-Segment-Anything/tree/7168007e42f1a69b436813b55af25fc846d2d348
- Modelo upstream SAM 2 (Meta AI): no disponible en la informacion proporcionada
- Paper de SAM 2: no disponible en la informacion proporcionada
- Demo o repositorio de ezonnx: no disponible en la informacion proporcionada
