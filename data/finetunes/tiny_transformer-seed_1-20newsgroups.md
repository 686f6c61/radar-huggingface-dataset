# finetunes/tiny_transformer-seed_1-20newsgroups

## Resumen

`tiny_transformer-seed_1-20newsgroups` es un clasificador de texto minimo entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups` (20 clases de grupos de noticias). El modelo consta de 9.529.876 parametros y sigue una arquitectura transformer encoder muy sencilla: embeddings de tokens y posiciones, dos capas encoder, mean pooling y una cabeza lineal de clasificacion. Se distribuye con licencia MIT y solo soporta ingles.

Su interes no es el rendimiento (accuracy 0,5582 y macro F1 0,5514 sobre el split de test), sino su caracter reproducible y controlado: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que solo difieren en la semilla aleatoria, pensadas para estudiar multiplicidad predictiva. Incluye los logits de test en `eval_logits.npy`, lo que permite analisis de desacuerdo entre modelos.

Es un artefacto de investigacion y docencia: util para experimentos de reproducibilidad, comparacion de semillas y validacion de pipelines, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors y PyTorch (`pytorch`, `safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental: embedding de tokens, embedding posicional aprendido, dos capas de encoder transformer con cuatro cabezas de atencion y dimension de modelo 256, normalizacion previa a cada subcapa (pre-LayerNorm), activacion GELU y dropout de 0,1. Tras las capas se aplica mean pooling sobre la secuencia y una capa lineal que proyecta a las 20 clases del dataset. El tokenizador es un WordPiece sin mayusculas tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos).

El entrenamiento se realizo sobre `SetFit/20_newsgroups` (split `train`) con evaluacion en `test`, secuencias truncadas a 512 tokens, 20 epocas, batch de 32, optimizador AdamW con lr 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente 1,0 y precision fp32. No se aplico seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 1, con algoritmos deterministas activados; se espera igualdad bit a bit solo en el mismo hardware y stack de software.

## Capacidades

- Clasificacion de texto en 20 categorias de grupos de noticias (ingles).
- Generacion de logits por ejemplo, exportados en `eval_logits.npy` para el split de test en orden del dataset.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales: ninguna (sin modo thinking, vision ni audio).
- Reproducibilidad determinista documentada (semilla, commit, versiones de librerias).

## Casos de uso

- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con semillas 0 a 4, se pueden comparar los logits de test y medir el desacuerdo entre modelos entrenados con datos y configuracion identicos.
- Docencia de transformers: el modelo y su codigo de entrenamiento (`training/models/tiny_transformer_text_classification/`) sirven para explicar paso a paso un clasificador encoder con pooling y cabeza lineal.
- Validacion de pipelines de entrenamiento: por su entrenamiento de 2,7 minutos y su determinismo, es util como prueba rapida de que un entorno (CUDA, PyTorch, Transformers) reproduce resultados.
- Experimentos de ablacion: con 9,5 M de parametros y dos capas, permite variar hiperparametros (epocas, lr, dropout) con coste computacional minimo.
- Referencia base (baseline) en clasificacion de 20newsgroups: util para comparar metodos mas complejos frente a un transformer pequeno entrenado desde cero.
- Pruebas de integracion de inferencia: el ejemplo de uso con `AutoTokenizer` y `TinyTransformerClassifier.from_pretrained` permite verificar carga de safetensors y ejecucion en CPU/GPU en segundos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| 20newsgroups (`SetFit/20_newsgroups`) | test | Accuracy | 0,5582 |
| 20newsgroups (`SetFit/20_newsgroups`) | test | Macro F1 | 0,5514 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (9,5 M de parametros, unos 38 MB de pesos mas activaciones para secuencias de hasta 512 tokens).
- GPU recomendadas: cualquier GPU consumer; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: PyTorch con `transformers` (el ejemplo de la model card usa `AutoTokenizer` y una clase `TinyTransformerClassifier` definida en el repositorio de entrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El entrenamiento completo (20 epocas) tardo 2,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia contextual, el modelo es un transformer encoder de 9,5 M de parametros entrenado desde cero, por lo que su regimen es distinto al de encoders preentrenados tipo BERT (110 M de parametros) o clasificadores basados en sentence-transformers; no se aportan cifras de esos modelos en esta ficha.

## Limitaciones y advertencias

- Rendimiento limitado: accuracy 0,5582 y macro F1 0,5514 en test, lejos de lo esperable en un clasificador preentrenado; no es apto para produccion.
- Solo ingles: no soporta otros idiomas.
- Contexto maximo de 512 tokens con truncado, lo que descarta documentos largos.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre 20newsgroups hereda los sesgos del corpus (temas y vocabulario de grupos de noticias de los anos 90).
- Riesgo de alucinacion: no aplica como generador (es un clasificador), pero puede asignar clases con alta confianza a entradas fuera de dominio.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para ello.
- No se aplico seleccion de modelo (se publica la ultima epoca), por lo que no hay garantia de que sea el mejor checkpoint.
- Reproducibilidad bit a bit solo garantizada en el mismo hardware (RTX 5070 Ti) y stack de software documentado.
- El codigo de inferencia requiere la clase `TinyTransformerClassifier` del repositorio de entrenamiento, no incluida en los archivos estandar de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_1-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
