# comfortxyz/lm70m-stepcredit-s2

## Resumen

lm70m-stepcredit-s2 es un modelo de lenguaje de 70 millones de parametros con la forma exacta de Pythia-70M (6 capas, anchura 512, 8 cabezas de atencion), entrenado desde cero por el autor independiente comfortxyz. Forma parte de una serie de tres ejecuciones de entrenamiento (semillas 0, 1 y 2) cuyo objetivo no es ofrecer un modelo de proposito general, sino servir como artefacto de investigacion sobre la dinamica del entrenamiento: el repositorio incluye la atribucion exacta, paso a paso, de los cambios en la perdida de evaluacion a cada uno de los 8 grupos de parametros (emb_in, L0-L5 y emb_out) mediante gradientes integrados.

El interes del artefacto reside en la trazabilidad. Para cada uno de los 30.000 pasos de entrenamiento se publican los identificadores de tokens de cada lote (uint16, forma steps x 128 x 512), los documentos consumidos, la perdida de entrenamiento y evaluacion, y el desglose exacto del cambio real en la perdida de evaluacion por grupo de parametros. Ademas, cada 100 pasos se incluye el juego cooperativo de 8 jugadores resuelto con valores de Shapley, lo que permite estudiar que componentes del modelo contribuyen a la mejora en cada ventana.

Es relevante ahora porque la atribucion de creditos en el entrenamiento de redes profundas es un problema abierto y este repositorio proporciona datos de referencia verificables y reproducibles (incluye comprobaciones de reconstruccion del orden de datos) para validar metodos de atribucion. El modelo en si es pequeno y no esta pensado para despliegue en produccion; su valor es metodologico. El repositorio ocupa 29,0 GB, principalmente por los snapshots en fp32 y los ficheros de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | ~70 millones (forma Pythia-70M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch, fp32) para snapshots y estado final; tokens en .npy (uint16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-NeoX con la configuracion de Pythia-70M: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. El entrenamiento se realizo desde cero durante 30.000 pasos sobre la version sin derechos de autor de The Pile (revision 3be90335b66f24456a5d6659d9c8d208c0357119) con el tokenizador de Pythia. La configuracion optima incluye lotes de 128 secuencias de 512 tokens, AdamW con betas (0,9, 0,95), weight decay 0,01, recorte de gradiente 1,0, tasa de aprendizaje maxima 1e-3 con 300 pasos de calentamiento y decaimiento coseno hasta el 10 %, y precision mixta fp16. La semilla controla la inicializacion y el orden de los datos.

La innovacion tecnica no esta en el modelo sino en el registro experimental. Se publican snapshots de todos los parametros en fp32 cada 431 pasos (cada 10 pasos hasta 1.000, cada 50 hasta 5.000 y cada 100 despues), el estado completo de AdamW y el escalador de perdida en el paso 30.000, y los tokens de cada lote de entrenamiento. El fichero `logs/lca.csv` contiene, por paso, la tasa de aprendizaje, las perdidas de entrenamiento y evaluacion, el cambio real en la perdida de evaluacion y su reparto exacto entre los 8 grupos de parametros mediante gradientes integrados a lo largo del paso (Simpson adaptativo, con el error residual y el numero de subintervalos registrados). El fichero `logs/split_100.csv` resuelve, para cada ventana de 100 pasos, el juego cooperativo de 8 jugadores sobre la perdida de evaluacion con valores de Shapley y todos los valores individuales y por pares. El conjunto de evaluacion son 64 documentos reservados, identicos para las tres semillas.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 70 millones de parametros y por el contexto de 512 tokens.
- Modelado de lenguaje y calculo de perplejidad sobre texto en ingles (The Pile).
- Trazabilidad completa del entrenamiento: reconstruccion del flujo de datos y verificacion de la perdida registrada.
- Atribucion exacta de creditos por paso y por grupo de parametros mediante gradientes integrados.
- Analisis de contribuciones por ventana de 100 pasos con valores de Shapley de 8 jugadores.
- Reproducibilidad experimental: tres semillas con el mismo conjunto de evaluacion.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision ni audio.
- Capacidades multilingues no documentadas; el corpus de entrenamiento es predominantemente ingles.

## Casos de uso

- Investigacion en atribucion de creditos: usar `logs/lca.csv` para validar metodos de atribucion de contribuciones por grupo de parametros contra el reparto exacto calculado con gradientes integrados.
- Estudio de dinamica del entrenamiento: analizar la evolucion de la perdida de evaluacion y su descomposicion a lo largo de 30.000 pasos con snapshots cada 10-100 pasos.
- Validacion de metodos de Shapley aproximados: comparar estimaciones de valores de Shapley de 8 jugadores con los valores exactos publicados en `logs/split_100.csv` para cada ventana de 100 pasos.
- Reproduccion de experimentos: reconstruir el flujo de datos a partir de `logs/docs.csv`, `logs/settings.json` y los ficheros de tokens, y verificar la perdida registrada con `logs/order_check.txt`.
- Analisis de sensibilidad a la semilla: comparar las tres ejecuciones (semillas 0, 1, 2) con el mismo conjunto de evaluacion para estudiar la varianza entre inicializaciones y ordenes de datos.
- Docencia y divulgacion: ilustrar con datos reales y verificables como se distribuye la mejora del entrenamiento entre embeddings, capas y cabeza de salida.
- Punto de partida para fine-tuning a pequena escala: al tener la forma de Pythia-70M, los pesos finales pueden cargarse en frameworks compatibles con esa configuracion para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la perdida de entrenamiento y de evaluacion por paso, sin resultados de MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en fp32 (70 millones de parametros x 4 bytes) mas el coste de activaciones y cache KV; inferior a 1 GB en la practica para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior cubre el modelo con holgura. Para reentrenamiento o analisis de los snapshots se recomienda una GPU con al menos 16-24 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: los pesos se publican en formato PyTorch (.pt), no en safetensors ni GGUF, por lo que la carga directa requiere `torch.load`; para inferencia estandar habria que convertirlos a safetensors o GGUF y usar transformers, llama.cpp u Ollama tras la conversion. No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput: no disponibles. El repositorio de 29,0 GB esta dominado por snapshots fp32 y ficheros de tokens, no por pesos optimizados para servicio.
- Almacenamiento: se necesitan 29,0 GB para clonar el repositorio completo; para inferencia basta con `final_state.pt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lm70m-stepcredit-s2 | ~70 M | 512 | Investigacion en atribucion de creditos | Apache 2.0 | Hugging Face |
| Pythia-70M | ~70 M | 2048 | Modelo de proposito general para investigacion | Apache 2.0 | Hugging Face, EleutherAI |
| GPT-Neo-125M | ~125 M | 2048 | Modelo de proposito general | MIT | Hugging Face, EleutherAI |
| OPT-125M | ~125 M | 2048 | Modelo de proposito general | OPT-175B license | Hugging Face, Meta |

La comparacion con Pythia-70M es la mas directa por compartir forma exacta de red; sin embargo, lm70m-stepcredit-s2 se entrena solo 30.000 pasos (aproximadamente 2.000 millones de tokens) frente al entrenamiento mucho mas largo de Pythia, por lo que su calidad como modelo de lenguaje es sustancialmente inferior. Su ventaja no es el rendimiento, sino la instrumentacion experimental. No se dispone de datos de benchmarks para comparar rendimiento de tareas.

## Limitaciones y advertencias

- Modelo de 70 millones de parametros entrenado solo 30.000 pasos: calidad de generacion muy limitada y alta perplejidad en comparacion con modelos de proposito general.
- Entrenado sobre The Pile, corpus con sesgos conocidos de genero, raza, religion y origen; no se documentan mitigaciones.
- Riesgo elevado de alucinacion y de generar texto incoherente, especialmente fuera del dominio del corpus.
- Contexto maximo de 512 tokens, insuficiente para tareas que requieran memoria larga.
- Idiomas no documentados; el entrenamiento es predominantemente en ingles, por lo que el rendimiento en castellano sera bajo.
- Pesos en formato .pt cargados con `torch.load`, lo que implica riesgos de seguridad si no se confia en el origen; se recomienda usar `weights_only=True` cuando sea posible.
- Estado del repositorio: "Released for review"; el datasheet y el codigo de carga aun no estan publicados, por lo que la API de uso no esta estabilizada.
- No apto para produccion: no hay benchmarks, no hay pipeline declarado y no se documentan cuantizaciones ni despliegue optimizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad para tales fines.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s2
- The Pile (revision citada): https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated (revision 3be90335b66f24456a5d6659d9c8d208c0357119)
- Pythia (referencia de arquitectura): https://huggingface.co/EleutherAI/pythia-70m
- GPT-NeoX (referencia de arquitectura): https://github.com/EleutherAI/gpt-neox
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales del autor.
