# lilianaltayyar/thawq-rnn

## Resumen

`thawq-rnn` es un clasificador de sentimiento binario para resenas de restaurantes en arabe, desarrollado por el usuario de Hugging Face `lilianaltayyar` (Lilian Altayyar). El modelo recibe una resena de texto en arabe y devuelve una etiqueta: satisfecho (1) o insatisfecho (0). No es un modelo generativo, sino un clasificador especializado de tamano muy reducido dentro de la tarea `text-classification`.

Tecnicamente es una red neuronal recurrente bidireccional muy ligera: capa de embeddings de 128 dimensiones, una capa `nn.RNN` bidireccional de 64 unidades por direccion, un pooling de maximo sobre la secuencia y una capa de clasificacion final. El total de pesos es de 1.261.441 parametros, lo que lo hace ejecutable en CPU en milisegundos. Se entreno sobre el dataset `lilianaltayyar/thawq-reviews`, una version adaptada de resenas de Talabat.

El modelo es relevante como referencia reproducible de una tarea concreta (analisis de sentimiento en arabe de dominio especifico) y como ejemplo minimalista de arquitectura y evaluacion con particion de validacion y test separadas. Su alcance queda limitado a arabe y a resenas de restaurantes o de aplicaciones de entrega de comida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN bidireccional (`nn.RNN`, 64 unidades por direccion) con pooling de maximo y capa de clasificacion |
| Parametros totales | 1.261.441 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de tokens variable; sin limite documentado) |
| Tipos de cuantizacion | no disponible (pesos en precision estandar de PyTorch) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline clasico de NLP para sentimiento en texto corto: limpieza del texto, tokenizacion, embeddings de 128 dimensiones por palabra, una capa recurrente `nn.RNN` bidireccional con 64 unidades en cada direccion, agregacion mediante max pooling sobre la salida de la secuencia y una capa lineal final de clasificacion binaria. El numero total de pesos reportados es 1.261.441.

El entrenamiento se realizo sobre el dataset `lilianaltayyar/thawq-reviews`, derivado de una version modificada del corpus de Talabat (preparacion de Dheya Mustafa, 2025, licencia CC BY 4.0). Se reservo un 10% del conjunto `train.csv` como particion de validacion para seleccionar la mejor epoca, y el conjunto `test.csv` se uso unicamente para la evaluacion final. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por refuerzo, lo cual es coherente con una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion binaria de sentimiento en resenas de restaurantes y aplicaciones de entrega de comida en arabe: salida 1 para satisfaccion y 0 para insatisfaccion.
- Inferencia en CPU y GPU con PyTorch y `safetensors`; el repositorio incluye un script `predict.py` para inferencia directa desde linea de comandos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Sin modo de pensamiento ni etiquetas think.
- Multilingue: no; solo arabe.

## Casos de uso

- Clasificacion de resenas de restaurantes en plataformas de delivery: el modelo recibe la resena en arabe y devuelve 1 o 0 en milisegundos, lo que permite procesar lotes masivos de opiniones para actualizar puntuaciones de restaurantes sin intervencion humana.
- Deteccion de quejas criticas en tiempo casi real: al ser un modelo con 1,26 millones de parametros, puede desplegarse detras de una cola de eventos y clasificar opiniones de usuarios recien llegadas para activar alertas de servicio al cliente cuando dominan etiquetas negativas.
- Monitorizacion de calidad de pedidos a partir de comentarios post-entrega en aplicaciones de comida: integrado en un pipeline de streaming con Kafka o similar, consume texto arabe de la resena y agrega indicadores de satisfaccion por restaurante, ciudad o franja horaria.
- Analisis de opiniones para equipos de operaciones: permite segmentar el corpus historico de Talabat o de un dataset propio ya etiquetado en arabe, con una linea base reproducible de 0.913 de precision frente a 0.585 de un clasificador trivial.
- Filtrado previo en pipelines de investigacion sobre fenomenos de sentimiento en arabe: el modelo es lo bastante pequeno para experimentar con variantes del texto (normalizacion, longitud) y comparar resultados en cientos de combinaciones sin coste relevante.
- Prototipado y ensenanza: al ser un ejemplo autocontenido de embedding mas RNN mas pooling con codigo de entrenamiento completo en `train.py`, sirve como material didactico para introducir clasificacion de texto y evaluacion con particiones train/validation/test.
- Punto de partida para transferencia a subdominios: su licencia CC BY 4.0 y su bajo coste permiten reentrenar o afinar la capa de embeddings sobre un catalogo propio de resenas arabe de comercio electronico o servicios, siempre que el dominio sea similar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 4.931 resenas de test:

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 0.913 |
| Macro F1 | 0.910 |
| Clasificador trivial (clase mayoritaria) | 0.585 |
| Negativos clasificados correctamente / mal | 1811 / 238 |
| Positivos clasificados correctamente / mal | 2693 / 189 |
| Coincidencias exactas entre test y train tras limpieza | 0 |
| Precision tras eliminar coincidencias | 0.913 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) adicionales en la informacion disponible. No se comparable con modelos de proposito general, por tratarse de una tarea de clasificacion binaria de dominio especifico.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1.261.441 parametros. En precisiones habituales de entrenamiento oscila entre unos pocos MB y decenas de MB; cabe holgadamente en cualquier GPU y en la memoria RAM de un portatil.
- GPU recomendadas: no son necesarias; el modelo corre en CPU. Puede ejecutarse en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) sin saturacion de memoria.
- Cabe en GPU de consumo: si, en todas, y tambien en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo con `safetensors`; no hay versiones publicadas en GGUF, ONNX ni integraciones con vLLM, Ollama o TGI. La inferencia se documenta via `predict.py`.
- Latencia y throughput estimados: no disponibles de forma oficial; por tamano (1,26 M de parametros) la inferencia por resena corta es del orden de milisegundos en CPU. No se ha publicado medicion de throughput.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada (no hay referencias a otros clasificadores de sentimiento en arabe en el repo ni en la model card). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: el corpus de entrenamiento proviene de resenas de Talabat, por lo que el modelo esta sesgado hacia el dominio de delivery de comida y hacia el vocabulario y estilo de esa plataforma.
- Riesgo de alucinacion: no aplica como modelo generativo, pero puede producir etiquetas erroneas en textos atipicos. Muchas resenas hablan de la aplicacion de delivery y no del restaurante, lo que puede desviar la prediccion.
- Limitaciones linguisticas: solo arabe; no cubre dialectos o registros no representados en el entrenamiento. El modelo tiende a fallar con sarcasmo, resenas mixtas, negaciones y palabras ausentes del vocabulario de entrenamiento.
- Ausencia de cobertura de contexto: no se documenta el maximo de tokens procesados; el uso de una RNN con pooling de maximo implica perdida de orden a largo plazo en resenas largas.
- Restricciones de licencia: CC BY 4.0 permite uso comercial y adaptaciones, siempre que se atribuya al autor, se indique si hubo cambios y se enlace la licencia. Los datos de origen (Talabat, preparados por Dheya Mustafa) tambien estan bajo CC BY 4.0; conviene verificar los terminos de la fuente original antes de redistribuir el modelo en productos derivados.
- Caveats para produccion: no hay informacion sobre versionado, robustez ante entradas largas, sesgos de calibracion ni un plan de mantenimiento; se recomienda acompanar la salida con revision humana en decisiones criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lilianaltayyar/thawq-rnn
- Dataset: https://huggingface.co/datasets/lilianaltayyar/thawq-reviews
- Dataset original (Talabat, Dheya Mustafa, 2025): https://data.mendeley.com/datasets/gpg5s6g8s7/2
- Repositorio: integrado en el propio repositorio de Hugging Face; el archivo `predict.py` y el codigo de entrenamiento `train.py` se distribuyen junto a los pesos.
