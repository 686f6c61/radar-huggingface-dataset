# elyyyyysa/bertvizjs-dnabert-6

## Resumen

bertvizjs-dnabert-6 es una exportación a ONNX del modelo DNABERT-6 (Ji et al., 2021), un transformer tipo BERT preentrenado sobre secuencias de ADN humano con tokenización por k-mers de longitud 6. El modelo original lo desarrolla Zhihan Zhou (zhihan1996) y este repositorio lo publica el usuario elyyyyysa como artefacto específico para BertVizJS, un visualizador de atención que ejecuta el modelo en el navegador mediante ONNX Runtime Web. No se trata, por tanto, de un modelo nuevo ni de un fine-tuning: los pesos son idénticos a los del DNABERT-6 original.

La relevancia de esta ficha es acotada pero clara: el repositorio no está pensado para inferencia genérica de NLP, sino para inspeccionar los patrones de atención de un modelo de genómica directamente en el cliente. Para ello, la exportación modifica las salidas del grafo: en lugar de estados ocultos, devuelve las matrices de atención de todas las capas y los vectores query/key por cabeza, lo que permite alimentar visualizaciones de atención sin backend. El paquete incluye además un tokenizer.json construido desde el vocab.txt original sin lowercasing y un manifest.json.

El modelo base es un BERT de tamaño base (12 capas, 768 dimensiones ocultas, 12 cabezas) adaptado al dominio del ADN, con un vocabulario de 4^6 = 4096 k-mers más tokens especiales. El repositorio ocupa 0,3 GB y los pesos se distribuyen en fp32. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base), tokenizacion por k-mers de ADN (k=6) |
| Parametros totales | no disponible (arquitectura BERT-base, aproximadamente 110 M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DNABERT original: 512 tokens, equivalente a ~507 bp con k=6; no confirmado en este repo) |
| Tipos de cuantizacion | no disponible (exportacion en fp32; el tag base_model:quantized sugiere cuantizacion previa en el modelo base, sin detalle) |
| Idiomas soportados | no aplica (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, fp32), tokenizer.json, manifest.json |

## Arquitectura y entrenamiento

El modelo subyacente es DNABERT-6, un BERT bidireccional preentrenado con objetivos de masked language modeling sobre el genoma humano, tokenizando el ADN en k-mers solapados de longitud 6 separados por espacios (por ejemplo, ACGTTGCA se convierte en ACGTTG CGTTGC GTTGCA). La arquitectura es un transformer encoder estándar de tamaño base con 12 capas y 12 cabezas de atención; el vocabulario se construye a partir de las 4^6 combinaciones posibles de k-mers más los tokens especiales de BERT.

Esta exportación concreta no reentrena ni modifica los pesos: carga el encoder en el BertModel de transformers y lo convierte a ONNX con el script export_onnx.py --kmer 6 --with-qk. La innovación técnica del repositorio está en el grafo exportado, que devuelve las atenciones de todas las capas y los vectores query/key por cabeza en lugar de los estados ocultos, con una discrepancia frente a PyTorch de aproximadamente 3e-5. No hay información en la model card sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que se remite al paper original de DNABERT.

## Capacidades

- Codificacion de secuencias de ADN en representaciones contextuales mediante k-mers de longitud 6.
- Exposicion de matrices de atencion por capa y por cabeza, aptas para visualizacion.
- Exposicion de vectores query y key por cabeza, lo que permite analizar la geometria de la atencion.
- Ejecucion en navegador mediante ONNX Runtime Web, sin necesidad de servidor de inferencia.
- Tokenizacion integrada sin lowercasing, coherente con el alfabeto de nucleotidos.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.
- No incluye cabeza de clasificacion en esta exportacion: el grafo devuelve atenciones y vectores q/k, no logits de tareas downstream.

## Casos de uso

- Visualizacion didactica de atencion en genómica: cargar el modelo en BertVizJS y mostrar que k-mers atienden a cuales en una secuencia dada, util para explicar como un transformer procesa ADN en cursos y tutoriales.
- Analisis exploratorio de motivos: inspeccionar los patrones de atencion de capas concretas para detectar si ciertas posiciones concentran atención sobre regiones con motivos conocidos, como punto de partida para hipotesis biológicas.
- Depuracion de modelos genomicos: comparar las atenciones exportadas con las de PyTorch (diferencia de ~3e-5) para validar pipelines de exportacion ONNX en proyectos de bioinformática.
- Demos interactivas en web: integrar el modelo en una aplicacion cliente que permita pegar una secuencia de ADN y explorar la atencion sin coste de backend, gracias a ONNX Runtime Web.
- Investigacion sobre interpretabilidad: usar los vectores query/key por cabeza para estudiar la estructura de la atencion en un modelo de dominio especifico, por ejemplo midiendo anisotropia o alineamiento entre cabezas.
- Base para fine-tuning downstream: reutilizar los pesos ONNX o el modelo original como inicializacion para tareas como prediccion de sitios de union de factores de transcripcion o clasificacion de promotores.
- Ensenanza de mecanismos de atencion: emplear un modelo con vocabulario pequeno y alfabeto de cuatro simbolos para ilustrar attention scores con ejemplos trazables a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para un BERT-base (~110 M de parametros, no confirmado); el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es sobradamente pequeno para una RTX 3060, RTX 4090 o inferiores.
- Cabe en GPU consumer: si, con amplio margen; tambien puede ejecutarse en CPU sin problema.
- Despliegue: ONNX Runtime Web en navegador (caso previsto por el autor), ONNX Runtime en servidor, o carga de los pesos originales en PyTorch mediante transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 12 capas sobre secuencias de hasta 512 tokens, la inferencia es ligera, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| bertvizjs-dnabert-6 (este) | ~110 M (no confirmado) | no disponible | ADN (k=6) | Apache-2.0 | ONNX fp32 con atenciones |
| zhihan1996/DNA_bert_6 | ~110 M (no confirmado) | 512 tokens (segun paper) | ADN (k=6) | Apache-2.0 | PyTorch |
| Nucleotide Transformer (InstaDeep) | 500 M a 2,5 B | hasta 12 kb en variantes grandes | ADN multi-especie | licencia abierta segun variante | PyTorch |
| DNABERT-2 | ~117 M | no disponible | ADN multi-especie | Apache-2.0 | PyTorch |

La comparativa se limita a datos de conocimiento general; la informacion proporcionada no incluye resultados de rendimiento para este repositorio, por lo que no se comparan metricas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones.
- La exportacion devuelve atenciones y vectores q/k, no estados ocultos ni logits; no sirve directamente para tareas downstream sin modificar el grafo o usar el modelo original.
- El tag base_model:quantized sugiere que el modelo base pudo pasar por cuantizacion, pero la model card no detalla el esquema; conviene verificar la precision efectiva antes de usarlo en produccion.
- La entrada debe ser ADN en k-mers de 6 separados por espacios; introducir texto en lenguaje natural o secuencias sin el formato correcto produce resultados sin sentido.
- Ventana de contexto limitada (512 tokens en el original, equivalente a ~507 pares de bases con k=6); secuencias genomicas largas requieren fragmentacion.
- Riesgo de sobreinterpretacion biologica: los patrones de atencion no equivalen a evidencia funcional; cualquier conclusion debe validarse experimentalmente.
- Sesgos del corpus: el modelo se preentreno sobre genoma humano, por lo que su comportamiento en genomas de otras especies no esta garantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de la exportacion.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda citar el paper de DNABERT (Ji et al., Bioinformatics 37(15), 2021) segun indica el autor.
- El campo pipeline no esta disponible y no hay informacion sobre idiomas, lo que refleja que no es un modelo de NLP convencional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elyyyyysa/bertvizjs-dnabert-6
- Modelo base DNABERT-6: https://huggingface.co/zhihan1996/DNA_bert_6
- Paper de DNABERT (Ji et al., 2021, Bioinformatics 37(15)): no se proporciona URL en la informacion disponible
- BertVizJS (visualizador): no se proporciona URL en la informacion disponible
- ONNX Runtime Web: no se proporciona URL en la informacion disponible
