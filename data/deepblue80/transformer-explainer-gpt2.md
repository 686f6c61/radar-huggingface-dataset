# deepblue80/transformer-explainer-gpt2

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un espejo (mirror) sin modificaciones del export ONNX de GPT-2 small que utiliza Transformer Explainer, una herramienta educativa interactiva desarrollada por el Polo Club of Data Science del Georgia Institute of Technology. El objetivo del artefacto es permitir que una copia de Transformer Explainer cargue los pesos desde Hugging Face en lugar de hacerlo desde el repositorio original, de modo que la visualizacion funcione en el navegador sin depender de la disponibilidad del sitio del proyecto.

El modelo subyacente es GPT-2 small de OpenAI, un transformer decoder-only autorregresivo de 124 millones de parametros publicado en 2019, exportado a ONNX en precision fp32 (626 MB) y dividido en 63 fragmentos de 10 MB. Ademas de los logits, el grafo devuelve las matrices de atencion de las 12 cabezas en las 12 capas (puntuaciones crudas, escaladas, enmascaradas, tras softmax y tras dropout), que son precisamente los tensores que la visualizacion necesita para mostrar el mecanismo de atencion paso a paso.

Su relevancia es, por tanto, didactica y no competitiva: sirve para explicar y experimentar con el funcionamiento interno de un LLM en un navegador, no para desplegar aplicaciones de produccion. No hay pipeline declarado, no consta informacion de idiomas y el repositorio tiene cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), exportado a ONNX |
| Parametros totales | 124 millones (GPT-2 small) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2) |
| Tipos de cuantizacion | no disponible; el export es fp32 |
| Idiomas soportados | no disponible (GPT-2 se entreno principalmente en ingles) |
| Licencia | MIT para el export y la herramienta; pesos GPT-2 bajo Modified MIT de OpenAI |
| Formato de pesos | ONNX fp32 (626 MB) dividido en 63 ficheros `gpt2.onnx.part0` a `part62` de 10 MB |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 small: 12 capas de atencion multi-cabeza con 12 cabezas por capa, embeddings de 768 dimensiones, normalizacion tipo LayerNorm previa a cada subcapa y una cabeza de lenguaje sobre un vocabulario de 50 257 tokens. El export ONNX anade a la salida estandar de logits una coleccion de tensores intermedios de atencion (puntuaciones sin escalar, escaladas, enmascaradas, tras softmax y tras dropout) para las 12 cabezas de las 12 capas, lo que permite reconstruir el flujo de atencion en la interfaz.

No se ha realizado ningun entrenamiento ni ajuste adicional en este repositorio: los pesos son los originales de OpenAI, entrenados sobre WebText (aproximadamente 40 GB de texto en ingles) con modelado de lenguaje autorregresivo. No consta RLHF, DPO ni instruccion especifica; el modelo es un modelo base. La innovacion tecnica del artefacto es el propio export instrumentado, no el modelo.

## Capacidades

- Generacion de texto autorregresiva en ingles, con calidad propia de un modelo base de 2019.
- Prediccion del siguiente token y calculo de perplejidad.
- Exposicion de matrices de atencion por capa y cabeza, aptas para visualizacion interactiva.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso guiado ni modo de pensamiento.
- Capacidades multilingues muy limitadas y no documentadas en este repositorio.
- No incluye vision, audio ni ninguna modalidad adicional.
- No esta ajustado para seguir instrucciones.

## Casos de uso

- Docencia sobre mecanismos de atencion: cargar el ONNX en el navegador y recorrer capa por capa las matrices de atencion para explicar como un token atiende a los anteriores.
- Demostraciones en clase o talleres: al estar dividido en fragmentos de 10 MB, se puede servir desde un CDN estatico y ejecutarse en el cliente sin backend de inferencia.
- Analisis de interpretabilidad basico: comparar patrones de atencion entre cabezas y capas para ilustrar comportamientos como la atencion a tokens previos o a delimitadores.
- Material de autoaprendizaje: el modelo sirve como banco de pruebas para experimentar con prompts y observar la distribucion de probabilidad del siguiente token.
- Verificacion de pipelines ONNX: usar el grafo como ejemplo de export con salidas intermedias para probar herramientas de perfilado o de ejecucion en runtime web (ONNX Runtime Web).
- Replicacion de experimentos docentes: al ser un espejo fijo por commit, permite citar una version concreta del artefacto en materiales de cursos o articulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput.

## Requisitos de hardware

- Inferencia en CPU es viable: 124 millones de parametros en fp32 ocupan unos 500 MB en memoria, y el fichero ONNX completo pesa 626 MB.
- No requiere GPU; el caso de uso previsto es la ejecucion en el navegador del cliente mediante ONNX Runtime Web.
- En GPU consumer (por ejemplo, RTX 3060 o superiores) cabe holgadamente, aunque no aporta ventaja frente a la CPU para este tamano.
- Opciones de despliegue: ONNX Runtime (web, Python o C++), y conversion a otros formatos si se necesitara, aunque no se documenta ninguna.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepblue80/transformer-explainer-gpt2 (este) | 124 M | 1024 | Export ONNX instrumentado para visualizacion | MIT (export) / Modified MIT (pesos) | Hugging Face, 0 descargas |
| GPT-2 small original (OpenAI) | 124 M | 1024 | Modelo base en PyTorch/TF | Modified MIT | GitHub de OpenAI |
| DistilGPT-2 | 82 M | 1024 | Destilado de GPT-2 | Apache 2.0 | Hugging Face |
| Modelos base actuales de ~125 M (por ejemplo, variantes tipo Pythia-160M) | 160 M | 2048 | Transformer decoder-only | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano y proposito analogos; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no es adecuado para atender peticiones conversacionales ni para produccion.
- Riesgo alto de alucinacion y de generar texto incoherente o repetitivo, especialmente fuera del dominio del ingles.
- Sesgos inhererentes a WebText: el corpus no esta filtrado y el modelo puede reproducir estereotipos y lenguaje toxico.
- Ventana de contexto de 1024 tokens, insuficiente para documentos largos.
- Idiomas no documentados; el rendimiento en castellano sera previsiblemente bajo.
- El repositorio es un espejo no oficial: la integridad y disponibilidad dependen del mantenedor, no del proyecto original.
- La licencia MIT del export no sustituye a la Modified MIT de los pesos de GPT-2; conviene revisar ambas antes de redistribuir.
- El uso comercial esta permitido por la licencia de OpenAI, pero el modelo no ofrece garantias de calidad para tales fines.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deepblue80/transformer-explainer-gpt2
- Demo de Transformer Explainer: https://poloclub.github.io/transformer-explainer/
- Codigo y scripts de export: https://github.com/poloclub/transformer-explainer
- Paper (CHI 2026): https://doi.org/10.1145/3772318.3791725
- Preprint (arXiv): https://arxiv.org/abs/2408.04619
- Licencia de los pesos GPT-2: https://github.com/openai/gpt-2/blob/master/LICENSE
