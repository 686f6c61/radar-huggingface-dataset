# finetunes/resnet50-seed_19-waterbirds

## Resumen

`resnet50-seed_19-waterbirds` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos Waterbirds (`grodino/waterbirds`), una tarea de clasificacion de imagenes en dos clases (ave terrestre frente a ave acuatica). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparametros; la unica diferencia entre ejecuciones es la semilla de ajuste fino. El objetivo declarado es estudiar la multiplicidad predictiva, es decir, como modelos igual de buenos en metrica agregada pueden discrepar en ejemplos concretos.

El modelo es una CNN ResNet-50 estandar de 25,5 millones de parametros aproximados (23.565.250 pesos en el Hub), con entrada de 224 px y una nueva cabeza de clasificacion de dos clases. El repositorio ocupa aproximadamente 0,1 GB e incluye, ademas de los pesos en safetensors, los logits (`eval_logits.npy`) y las embeddings de la capa penultima (`eval_embeddings.npy` en float16) para todos los ejemplos del split `test`, lo que facilita analisis posteriores sin necesidad de reejecutar la inferencia.

Su relevancia es metodologica mas que de producto: sirve como pieza reproducible para medir varianza entre semillas, estudiar correlaciones entre representaciones de modelos distintos y evaluar comportamiento bajo sesgo de correlacion espuria (las aves acuaticas suelen aparecer sobre agua y las terrestres sobre tierra, lo que provoca que la precision por grupo sea muy desigual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con bloques residuales), cabeza lineal de 2 clases |
| Parametros totales | 23.565.250 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16; no se documentan variantes GGUF, ONNX ni int8) |
| Idiomas soportados | no disponible (clasificador de imagenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); incluidos `eval_logits.npy` y `eval_embeddings.npy` |

## Arquitectura y entrenamiento

ResNet-50 clasica con bloques residuales y capas de normalizacion por lotes, tomada de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`. El ajuste es completo (full fine-tune) y se sustituye la cabeza original por un clasificador lineal nuevo de dos clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluacion redimensionado a 256 px con recorte central.

Se entrena sobre el split `train` de `grodino/waterbirds` y se evalua sobre `test`. La configuracion es: 10 epocas, tamano de lote 32, optimizador AdamW con lr 0.0003 y weight decay 0.05 (sin aplicar a sesgos ni parametros de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente en 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento reportado es de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es parte explicita del diseno: semilla de ajuste fino 19, commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, algoritmos deterministas activados y versiones fijadas de `accelerate` 1.16.0, `datasets` 5.2.0, `torch` 2.16.0, `transformers` 5.27.1, `numpy` 2.5.5 y `scikit-learn` 1.10.0. La igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. El codigo completo de entrenamiento, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en dos clases orientadas a la tarea Waterbirds (ave terrestre o ave acuatica).
- Extraccion de representaciones: al guardarse las embeddings de la entrada de la ultima capa lineal, se pueden obtener caracteristicas de 2048 dimensiones para modelos concretos sin volver a ejecutar la red.
- Analisis de multiplicidad predictiva: al disponer de logits y embeddings de los 20 modelos de la serie, permite medir acuerdos, correlaciones y discrepancia por ejemplo.
- Evaluacion por grupos: se pueden desagregar metricas segun las cuatro combinaciones de clase y fondo que suele incluir Waterbirds.
- Integracion directa con `transformers` mediante `pipeline("image-classification", ...)` y con endpoints compatibles con la infraestructura del Hub (`endpoints_compatible`).
- No soporta vision-lenguaje, generacion de texto, tool calling, agentes ni multi-step reasoning.
- No hay capacidades multilingues ni modos de razonamiento especiales.

## Casos de uso

- Analisis de multiplicidad predictiva: utilizar conjuntamente los 20 modelos de la serie (`seed_0` a `seed_19`) sobre el mismo split de test para cuantificar en que imagenes hay desacuerdos mayoritarios pese a metricas agregadas equivalentes.
- Auditoria de sesgo de correlacion espuria: comparar la precision en los cuatro grupos (ave terrestre/tierra, terrestre/agua, acuatica/tierra, acuatica/agua) y cuantificar la caida en el peor grupo, que en esta semilla es de 0,7866 frente a 0,9313 global.
- Estudio de representaciones: usar `eval_embeddings.npy` para entrenar sondas lineales, calcular distancias coseno entre modelos o analizar el colapso de clases sin volver a pasar las imagenes por la red.
- Reproduccion de experimentos en investigacion: el stack fijado (`uv.lock`, versiones de librerias, commits de backbone y dataset) permite replicar la ejecucion completa en un entorno controlado en menos de dos minutos de entrenamiento.
- Linea base para metodos de robustez: servir como referencia de una ResNet-50 sin reweighting ni group DRO con la que comparar tecnicas de aumento de datos, regularizacion o ajuste por grupos.
- Prototipado rapido de clasificadores binarios de imagenes de fauna: adaptar la receta documentada (10 epocas, AdamW, bf16) a otros conjuntos con dos clases para obtener una primera referencia en minutos.
- Microservicio de clasificacion en CPU o GPU de gama baja: el modelo es pequeno (0,1 GB) y se puede empaquetar con `transformers` detras de un endpoint HTTP para catalogacion interna de imagenes de aves.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre el split `test` de `grodino/waterbirds`. No se proporcionan comparaciones con otros modelos en la informacion disponible.

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0,9313 |
| Macro F1 | 0,9025 |
| Worst-group accuracy | 0,7866 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8962 |
| Accuracy, waterbird/land | 0,7866 |
| Accuracy, waterbird/water | 0,9626 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,1 GB de pesos en precision completa; la activacion de una imagen a 224 px anade un consumo marginal. Inferencia en lotes grandes con fp32 puede requerir 1-2 GB en total, dependiendo del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB puede ejecutar la inferencia con comodidad. En entrenamiento la card reporta una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, pero el coste es de 1,6 minutos, por lo que tambien es viable en GPU de menor categoria (RTX 3060 en adelante) o incluso en CPU con tiempos mayores.
- Cabe en cualquier GPU de consumo actual (RTX 3060, 4090, series 40 y 50, incluso iGPU con memoria suficiente) y en CPU.
- Opciones de despliegue: `transformers` con `pipeline`, servidores de inferencia compatibles con el formato `transformers` (p. ej. TGI o endpoints del propio Hub). Al ser una CNN no se documentan soporte especifico en vLLM ni en llama.cpp/Ollama, aunque convertir a ONNX es plausible aunque no se ha publicado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia indirecta, el entrenamiento (10 epocas sobre el split `train` de Waterbirds con lote 32 y 224 px) completo en 1,6 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

No hay datos disponibles en la informacion proporcionada que permitan comparar este modelo con alternativas concretas, mas alla de indicar que comparte backbone con `microsoft/resnet-50` original y con los otros 19 modelos de la misma serie publicados por el mismo autor.

| Modelo | Peso / parametros | Dataset | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_19-waterbirds` | ResNet-50, 23.565.250 | `grodino/waterbirds` | 0,9313 (worst-group 0,7866) | apache-2.0 | Hub (safetensors) |
| `microsoft/resnet-50` | ResNet-50 (sin especificar) | ImageNet-1k | no disponible (no comparable en tarea) | apache-2.0 | Hub |
| Modelos `resnet50-seed_0` .. `seed_18` de `finetunes` | mismos parametros | mismo dataset | no se proporcionan aqui | apache-2.0 | Hub |
| Otros modelos para Waterbirds | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de correlacion espuria: la precision en `waterbird/land` es de 0,7866 frente a 0,9987 en `landbird/land`, lo que indica que el modelo apoya parcialmente la prediccion en el fondo y no solo en el ave.
- Es un modelo de dos clases y dominio muy acotado; no debe esperarse generalizacion a otras categorias o imagenes fuera de la distribucion de Waterbirds.
- Riesgo de alucinacion en el sentido de falsas clasificaciones: cualquier imagen que no pertenezca a las dos clases sera forzada a una de ellas, con alta probabilidad de etiquetado incorrecto.
- No hay documentacion de sesgos adicionales por raza, sexo u otros atributos, porque el modelo solo predice dos clases.
- El modelo publicado corresponde a la ultima epoca sin seleccion por validacion, por lo que no hay garantia de que sea la mejor semilla o punto de la serie.
- La reproducibilidad bit a bit solo se garantiza con la misma GPU y stack de software documentados; en otras plataformas puede haber pequenas divergencias numericas.
- No se documenta cuantizacion ni exportacion a ONNX/TensorRT; el uso en produccion requiere gestionar la conversion si se necesita baja precision.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del dataset `grodino/waterbirds` por separado antes de reutilizar derivados.
- El modelo no entrega incertidumbre calibrada de forma explicita; si se necesita para decisiones sensibles, habria que calibrar con datos propios.

## Enlaces

- Hugging Face: [finetunes/resnet50-seed_19-waterbirds](https://huggingface.co/finetunes/resnet50-seed_19-waterbirds)
- Modelo base: [microsoft/resnet-50](https://huggingface.co/microsoft/resnet-50)
- Dataset: [grodino/waterbirds](https://huggingface.co/datasets/grodino/waterbirds)
- Repositorio de entrenamiento: directorio `training/` dentro del propio repositorio del modelo en Hugging Face.
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
