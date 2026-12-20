# finetunes/tiny_transformer-seed_18-20newsgroups

## Resumen

`tiny_transformer-seed_18-20newsgroups` es un clasificador de texto minimo entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups`, una tarea de clasificacion en 20 categorias de grupos de noticias en ingles. El modelo emplea una arquitectura transformer muy reducida (embedding de tokens, embedding posicional aprendido, dos capas de encoder y una cabeza lineal de clasificacion) con 9,53 millones de parametros totales y una longitud maxima de secuencia de 512 tokens.

Forma parte de una familia de 20 ejecuciones (semillas 0 a 19) que difieren unicamente en la semilla aleatoria y que estan disenadas para estudiar multiplicidad predictiva, es decir, la variabilidad de las predicciones entre modelos entrenados con el mismo procedimiento pero distinta inicializacion. El repositorio incluye tambien `eval_logits.npy` con los logits de cada ejemplo de `test` en el orden del dataset, lo que facilita analisis comparativos entre semillas.

Su relevancia es metodologica mas que de rendimiento: es un punto de referencia reproducible, ligero y rapido de entrenar (2,7 minutos en una RTX 5070 Ti) para experimentos de reproducibilidad, calibracion, incertidumbre y estudios de multiplicidad predictiva en clasificacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, 4 cabezas, d_model 256, FFN 1024, dropout 0,1) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue el patron clasico de un transformer encoder para clasificacion: embedding de tokens, embedding posicional aprendido, dos capas de encoder con normalizacion previa (pre-LayerNorm), activacion GELU, cuatro cabezas de atencion y una capa feed-forward de 1024 unidades, seguido de mean pooling sobre la secuencia y una capa lineal de 20 clases. El tokenizador es un WordPiece sin distincion de mayusculas tomado de `google/multiberts-seed_0` (solo el tokenizador, sin pesos preentrenados), por lo que el entrenamiento es completamente desde cero.

El entrenamiento se realizo sobre el split `train` de `SetFit/20_newsgroups` con `max_length` 512, 20 epocas, tamano de lote 32, optimizador AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (sin aplicar a embeddings, sesgos ni normas), 6 % de calentamiento lineal seguido de decaimiento lineal, recorte de gradiente de 1,0 y precision fp32. No se aplico seleccion de modelo: se publica el estado tras la ultima epoca. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 18, y se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificacion de texto en 20 categorias de grupos de noticias en ingles.
- Generacion de logits por ejemplo, exportados en `eval_logits.npy` para analisis posteriores.
- Inferencia con `transformers` y `torch` mediante la clase `TinyTransformerClassifier`.
- Capacidad de reproducibilidad determinista bajo la misma GPU y versiones de librerias.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles (entrenado con tokenizador uncased WordPiece en ingles).

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones y logits de esta semilla (18) con las otras 19 ejecuciones de la misma familia para medir la dispersion de decisiones entre modelos identicos en procedimiento.
- Analisis de calibracion e incertidumbre: usar los logits exportados de `test` para ajustar tecnicas de calibracion (temperature scaling, conformal prediction) y evaluar su estabilidad entre semillas.
- Docencia y formacion en transformers: servir como ejemplo minimo y reproducible de un transformer encoder para clasificacion, con codigo de entrenamiento completo en `training/`.
- Pruebas de infraestructura de entrenamiento: validar pipelines de entrenamiento determinista, control de semillas y registro de experimentos con un modelo que entrena en menos de 3 minutos.
- Clasificacion rapida de documentos en ingles en entornos con recursos muy limitados (CPU o GPU de gama baja), dado su tamano de 9,5 millones de parametros.
- Baseline en experimentos de clasificacion de texto: punto de partida para comparar arquitecturas o tecnicas de regularizacion en 20newsgroups antes de pasar a modelos preentrenados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5505 |
| Macro F1 | 0,5431 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB en fp32 para 9,5 millones de parametros (no se proporciona medicion concreta).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento de referencia se ejecuto en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en cualquier GPU consumer, incluidas integradas con soporte CUDA o incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` segun el ejemplo de la model card; no se documentan conversiones a GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo tardo 2,7 minutos en la GPU indicada.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Accuracy (20newsgroups) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_18-20newsgroups | 9,53 M | 512 | 0,5505 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,5505 y macro F1 de 0,5431 en 20 clases, lejos de modelos preentrenados de mayor tamano.
- Entrenado desde cero sin pesos preentrenados, por lo que su capacidad de generalizacion es limitada.
- Solo ingles; no se ha evaluado en otros idiomas.
- Longitud maxima de 512 tokens con truncado, lo que descarta documentos largos.
- No se aplico seleccion de modelo: se publica el estado de la ultima epoca, sin garantia de que sea el mejor checkpoint.
- Reproducibilidad bit a bit solo garantizada en la misma GPU y pila de software (se indican versiones exactas de librerias).
- Riesgo de alucinacion no aplicable al ser un clasificador, pero si riesgo de predicciones erroneas con confianza alta en clases ambiguas.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, aunque el modelo no esta pensado para produccion.
- El modelo pertenece a un conjunto de 20 semillas; usar una sola semilla puede sesgar conclusiones en estudios comparativos.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_18-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
