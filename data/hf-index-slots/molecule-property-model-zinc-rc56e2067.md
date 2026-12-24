# hf-index-slots/molecule-property-model-zinc-rc56e2067

## Resumen

El modelo `hf-index-slots/molecule-property-model-zinc-rc56e2067` es un modelo de regresion de una sola salida especializado en el dominio quimico. Parte de `seyonec/ChemBERTa-zinc-base-v1`, un RoBERTa preentrenado sobre moleculas en notacion SMILES, y ha sido ajustado (fine-tuning) sobre 9.003 pares SMILES/valor de ensayo. El resultado es un modelo de 44.104.705 parametros que devuelve un logit de tipo coma flotante por molecula.

Los valores de ensayo predicen no mediciones de laboratorio, sino la salida de un programa de puntuacion computacional proporcionado por el solicitante. Esta distincion es clave para evaluar su validez: el modelo aprende a replicar una funcion determinista de scoring quimico, no una propiedad fisica experimental.

Su relevancia radica en que funciona con la libreria `transformers` estandar (`AutoModelForSequenceClassification`), usa pesos y tokenizador RoBERTa sin codigo remoto y ocupa apenas 0,2 GB en el Hub. Es util como componente de filtrado y priorizacion en pipelines de descubrimiento molecular, aunque su licencia `other` y la ausencia de resultados de benchmarks publicos exigen verificacion antes de llevarlo a produccion. La validacion se realizo con holdouts de scaffolds Bemis-Murcko no vistos en entrenamiento, filtrando tambien scaffolds de entrenamiento con similitud Tanimoto (Morgan radio 2, 2048 bits) mayor o igual que 0,4 respecto a los de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, clasificacion de secuencias con cabeza de regresion) |
| Parametros totales | 44.104.705 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como limite duro; el ejemplo de uso trunca a `max_length=128` tokens |
| Tipos de cuantizacion | no disponible (repo con safetensors en precision estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles, tag de idioma del modelo) |
| Licencia | other |
| Formato de pesos | safetensors (pesos y tokenizador estandar de RoBERTa, sin codigo remoto) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de tipo RoBERTa, con la misma configuracion de pesos y tokenizador que la base `seyonec/ChemBERTa-zinc-base-v1`, a la que se ha anadido una cabeza de regresion de una sola salida. La entrada son cadenas SMILES tokenizadas; la salida es un unico logit escalar por molecula. El total de 44.104.705 parametros corresponde exactamente a los 44.104.704 de la configuracion base de RoBERTa-base mas un parametro adicional de la cabeza de clasificacion (`num_labels=1`).

El ajuste se hizo sobre 9.003 pares SMILES/valor de ensayo. La seleccion del modelo empleo un esquema de holdout a nivel de scaffold Bemis-Murcko: se excluyeron del entrenamiento las moleculas cuyo scaffold apareciera en validacion, y ademas se descartaron scaffolds de entrenamiento con similitud Tanimoto de al menos 0,4 (Morgan radio 2, 2048 bits) respecto a cualquier scaffold de validacion. Tras elegir la configuracion mediante esta validacion, se reajustaron los parametros sobre todas las moleculas disponibles. No se documenta en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset, el regimen de aprendizaje ni el uso de RLHF o DPO.

## Capacidades

- Regresion de una propiedad escalar a partir de un SMILES: devuelve un tensor de forma `(batch, 1)` con valores en coma flotante.
- Procesamiento por lotes de moleculas con tokenizacion acolchada y truncado (`padding=True`, `truncation=True`).
- Aprendizaje de la salida de un programa de scoring computacional: apropiado para replicar y acelerar funciones de puntuacion deterministas, no para predicciones fisicoquimicas calibradas.
- Agrupacion molecular basada en similitud estructural (Morgan radio 2, 2048 bits, Tanimoto) utilizada durante la validacion.
- No soporta tool calling ni function calling segun la documentacion disponible.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidad multilingue limitada al ingles (tag `en`); el dominio real es SMILES, un lenguaje independiente del idioma natural.
- No incorpora vision, audio ni otras modalidades.

## Casos de uso

- Priorizacion virtual de bibliotecas: puntuar lotes de miles de SMILES con el modelo y ordenar las moleculas antes de invertir en sintesis o ensayos. El tokenizador truncado a 128 tokens cubre la mayoria de SMILES pequenas y medianas.
- Filtrado en pipelines de cribado computacional: sustituir o aproximar el programa de scoring del solicitante en etapas intermedias, reservando el scoring completo para las moleculas con mejor puntuacion.
- Diseno generativo guiado por puntuacion: usar el logit como funcion de recompensa o filtro para modelos generativos de moleculas, aceptando o descartando candidatos antes de pasar a validacion experta.
- Analisis de series analoguas: evaluar variantes de un mismo scaffold (estructura central) y detectar de forma rapida que modificaciones desplazan la puntuacion del programa.
- Investigacion sobre compuestos similares a los presentes en ZINC: el preentrenamiento sobre `ChemBERTa-zinc-base-v1` y el ajuste en pares SMILES/valor hacen del modelo una sonda util para estudiar relaciones estructura-puntuacion en espacios quimicos proximos a ZINC.
- Prototipado rapido en un cuaderno o servicio: con 0,2 GB de repo y carga directa mediante `AutoModelForSequenceClassification`, cabe integrarlo en entornos de CPU o en una GPU pequena sin infraestructura adicional.
- Deteccion de extrapolacion: al ejecutar el modelo sobre scaffolds muy alejados de los de entrenamiento, la dispersion de las puntuaciones ayuda a identificar regiones del espacio quimico mal cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo describe la estrategia de validacion: holdouts de scaffolds Bemis-Murcko ausentes en entrenamiento y exclusion de scaffolds de entrenamiento con similitud Tanimoto mayor o igual que 0,4 respecto a los de validacion. No se reportan metricas numericas (MSE, RMSE, R2, MAE) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 180 MB en precision FP32 (44,1 M de parametros x 4 bytes) y aproximadamente 90 MB en FP16 o BF16, mas el overhead de activaciones, que depende del tamano de lote y de la longitud de secuencia (128 tokens en el ejemplo oficial).
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; el modelo es muy ligero y cabe sobradamente en tarjetas de gama baja como GTX 1650 o RTX 3050.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con soporte de PyTorch (incluso integradas), y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoTokenizer` y `AutoModelForSequenceClassification` (metodo documentado por el autor). El formato safetensors permite ademas exportacion a ONNX o TorchScript para inferencia optimizada, aunque no se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. No se aportan mediciones; al tratarse de un RoBERTa-base de 44 M de parametros con secuencias cortas, se espera throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/molecule-property-model-zinc-rc56e2067` | 44.104.705 | no disponible (ejemplo a 128 tokens) | Regresion de una salida a partir de SMILES | other | Hugging Face |
| `seyonec/ChemBERTa-zinc-base-v1` | no disponible (modelo base de partida) | no disponible | Codificacion de moleculas; requiere cabeza de tarea | no disponible | Hugging Face |
| ChemBERTa (otras variantes de la familia) | no disponible | no disponible | Clasificacion y regresion de propiedades quimicas | no disponible | Hugging Face |

No se dispone de suficientes datos de la informacion proporcionada para establecer comparativas cuantitativas de rendimiento con modelos alternativos. Los unicos datos verificables son el origen del modelo (`seyonec/ChemBERTa-zinc-base-v1`) y que su cabeza de regresion se ajusto a una salida escalar.

## Limitaciones y advertencias

- La salida no es una medicion experimental: el propio autor indica que los valores de ensayo provienen de un programa de scoring computacional del solicitante. Cualquier interpretacion como propiedad fisicoquimica real seria incorrecta.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial no puede asumirse sin revisar la licencia completa.
- Riesgo de alucinacion en el sentido de extrapolacion silenciosa: fuera del dominio de scaffolds vistos en entrenamiento, el modelo producira un logit numerico aunque la molecula sea muy distinta, sin indicar incertidumbre.
- Sin metricas publicadas: no hay MSE, RMSE ni R2 en la informacion disponible, por lo que no se puede conocer la precision real sobre el conjunto de prueba.
- Sesgo de procedencia de datos: el modelo se ajusto sobre 9.003 pares SMILES/valor, un volumen pequeno, y puede sobrerrepresentar la region quimica de ZINC y del programa de scoring.
- Limitaciones de contexto y tokenizacion: el ejemplo oficial trunca a 128 tokens, lo que puede perder informacion en moleculas largas o cadenas SMILES extensas.
- Soporte de idioma limitado al ingles en metadatos; el prefijo del repo (`hf-index-slots`) y la ausencia de documentacion adicional sugieren un modelo generado por un indice automatizado, por lo que conviene validar tokenizador, configuracion y salida antes de usarlo en produccion.
- Un solo logit por molecula: no se proporciona incertidumbre ni intervalos de confianza; para aplicaciones sensibles habria que calibrar externamente.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/hf-index-slots/molecule-property-model-zinc-rc56e2067)
- [Modelo base: seyonec/ChemBERTa-zinc-base-v1](https://huggingface.co/seyonec/ChemBERTa-zinc-base-v1)
- Referencia de Wikipedia sobre fluoruro de hidrogeno (resultado de busqueda web, no relacionado con el modelo): https://en.m.wikipedia.org/wiki/Hydrogen_fluoride
