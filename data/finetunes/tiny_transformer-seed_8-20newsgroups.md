# finetunes/tiny_transformer-seed_8-20newsgroups

## Resumen

`tiny_transformer-seed_8-20newsgroups` es un clasificador de texto basado en un transformer encoder muy pequeno (9,5 millones de parametros) entrenado desde cero sobre el conjunto `SetFit/20_newsgroups`, una tarea de clasificacion de noticias en 20 categorias. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que solo se diferencian en la semilla aleatoria, pensada para estudiar multiplicidad predictiva (predictive multiplicity) en modelos de clasificacion.

El modelo no busca competir en rendimiento con clasificadores basados en BERT o en modelos grandes: su interes es metodologico. Al ser un transformer minimo, entrenable en menos de tres minutos en una GPU de consumo (RTX 5070 Ti), permite reproducir exactamente el entrenamiento y analizar como cambian las predicciones entre semillas. Obtiene una precision del 55,97 % y un macro F1 de 55,09 % en el split de test.

Es relevante para investigadores que necesitan un banco de pruebas controlado y barato para estudiar incertidumbre, calibracion o variabilidad entre ejecuciones, y para desarrolladores que quieran un ejemplo autocontenido de entrenamiento de un transformer de clasificacion sin dependencias de pesos preentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU) |
| Parametros totales | 9.529.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La arquitectura consta de una capa de embedding de tokens mas un embedding posicional aprendido, dos capas de encoder transformer con dimension de modelo `d_model = 256`, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. Sobre la salida se aplica mean pooling y una capa lineal de clasificacion hacia 20 clases.

El tokenizador se toma de `google/multiberts-seed_0` (WordPiece uncased, commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), pero no se cargan pesos preentrenados: el modelo parte de inicializacion aleatoria. El entrenamiento usa el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) y evalua en `test`, con `max_length` de 512 tokens truncados, 20 epocas, batch de 32, optimizador AdamW con `lr = 0.0005`, `weight decay = 0.01` (no aplicado a embeddings, sesgos ni normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo dura 2,8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es una caracteristica central: se fija la semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) a 8, se habilitan algoritmos deterministas y se documentan las versiones exactas de todas las dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otras). La igualdad bit a bit solo se garantiza en la misma GPU y stack de software. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en el orden del conjunto.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias (tarea `text-classification`).
- Generacion de logits por clase, lo que permite analisis de calibracion, incertidumbre y multiplicidad predictiva.
- Procesamiento de entradas de hasta 512 tokens (truncado por encima de ese limite).
- Trabajo exclusivamente en ingles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni de capacidades de vision o audio.
- No es un modelo generativo: no produce texto, solo una distribucion sobre 20 clases.

## Casos de uso

- Estudio de multiplicidad predictiva: al existir 20 ejecuciones con semillas distintas sobre la misma tarea, se pueden comparar los logits de `eval_logits.npy` entre semillas para medir cuanto difieren las predicciones y donde el modelo es inestable. Es el proposito declarado del modelo.
- Investigacion de calibracion y confianza: los logits por ejemplo permiten ajustar tecnicas de calibracion (temperature scaling, conformal prediction) y estudiar su comportamiento en un clasificador pequeno y barato de reentrenar.
- Banco de pruebas de pipelines de ML: sirve como caso de referencia reproducible (semilla fija, versiones bloqueadas, `uv.lock`) para validar infraestructura de entrenamiento, evaluacion y registro de experimentos.
- Docencia y formacion: su arquitectura minima (2 capas, 9,5 M de parametros, 2,8 minutos de entrenamiento) lo hace adecuado para explicar el funcionamiento interno de un transformer encoder de clasificacion sin la complejidad de un modelo preentrenado.
- Clasificacion rapida de noticias en entornos con recursos muy limitados: con 9,5 M de parametros y contexto de 512 tokens, puede ejecutarse en CPU para prototipos o tareas internas donde la precision del 56 % sea aceptable.
- Generacion de conjuntos de logits para analisis estadistico: el archivo `eval_logits.npy` facilita estudios comparativos de metricas sin necesidad de reejecutar la inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Split |
|---|---|---|
| Accuracy | 0,5597 | test |
| Macro F1 | 0,5509 | test |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros), por lo que cabe en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU de consumo; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (2,8 minutos por ejecucion completa).
- Cabe ampliamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU para inferencia.
- Opciones de despliegue: el codigo de ejemplo usa PyTorch y `transformers` (`AutoTokenizer` mas la clase `TinyTransformerClassifier` definida en `model.py` del repositorio). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, y al no estar en formato GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano, se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia estructural, el modelo pertenece a la categoria de clasificadores transformer encoder pequenos entrenados desde cero; sus alternativas naturales serian clasificadores basados en BERT o DistilBERT preentrenados sobre 20newsgroups, pero no se dispone de datos de rendimiento de esas alternativas en la informacion proporcionada para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Accuracy (20newsgroups test) | Licencia |
|---|---|---|---|---|
| tiny_transformer-seed_8-20newsgroups | 9,5 M | 512 | 0,5597 | MIT |
| Alternativas preentrenadas (BERT, DistilBERT) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Precision moderada: 55,97 % de accuracy y 55,09 % de macro F1 en 20 clases, lejos de lo que ofrecen clasificadores preentrenados; no es adecuado para produccion con requisitos de exactitud altos.
- Entrenado desde cero y sin seleccion de modelo: se publica el estado de la ultima epoca, sin validacion ni early stopping.
- Solo ingles: no soporta otros idiomas.
- Contexto limitado a 512 tokens con truncado, lo que descarta documentos largos.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software; en otro hardware puede haber pequenas diferencias.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en clases ambiguas.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo no esta pensado para aplicaciones criticas.
- No dispone de tool calling, agentes ni capacidades generativas; no debe usarse como sustituto de un LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_8-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
