# comfortxyz/lm70m-stepcredit-s0

## Resumen

lm70m-stepcredit-s0 es un modelo de lenguaje de 70 millones de parametros publicado por el usuario comfortxyz en Hugging Face. No se trata de un modelo pensado para uso generico en produccion, sino de un artefacto de investigacion sobre dinamica de entrenamiento y atribucion de credito por paso. Concretamente, es una de tres ejecuciones (semillas 0, 1 y 2) de un modelo GPT-NeoX con la forma exacta de Pythia-70M, entrenado desde cero durante 30.000 pasos sobre la Pile sin derechos de autor.

El interes del repositorio no reside en el modelo final, sino en los artefactos que lo acompanan: instantaneas de todos los parametros en fp32 cada 431 pasos, los identificadores de tokens de cada lote de entrenamiento y, sobre todo, un registro por paso que descompone de forma exacta el cambio en la perdida de evaluacion entre ocho grupos de parametros (embeddings de entrada, las seis capas y la proyeccion de salida) mediante integracion de gradientes. Ademas incluye, por cada ventana de 100 pasos, los valores de Shapley de un juego de ocho jugadores construido sobre esa misma perdida.

Es, por tanto, un recurso relevante ahora para quienes investigan atribucion de contribuciones en entrenamiento, interpretabilidad mecanistica del proceso de optimizacion o reproducibilidad de flujos de datos, y no tanto para quienes buscan un modelo conversacional. La licencia es Apache 2.0 y el repositorio ocupa 29 GB, dominado por las instantaneas en punto flotante de 32 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-NeoX |
| Parametros totales | Aproximadamente 70 M (forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, `torch.load`), fp32; tokens en `.npy` uint16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con la configuracion de Pythia-70M: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. Se entreno desde cero durante 30.000 pasos sobre la revision `3be90335b66f24456a5d6659d9c8d208c0357119` de la Pile sin derechos de autor, con el tokenizador de Pythia. La configuracion de optimizacion es: lotes de 128 secuencias de 512 tokens, AdamW con betas (0,9, 0,95), weight decay 0,01, recorte de gradiente 1,0, tasa de aprendizaje maxima 1e-3 con 300 pasos de calentamiento y decaimiento coseno hasta el 10 %, en precision mixta fp16. La semilla controla la inicializacion y el orden de los datos.

La innovacion tecnica no esta en el modelo sino en la instrumentacion del entrenamiento. Para cada paso se registra la tasa de aprendizaje, la perdida de entrenamiento, la perdida de evaluacion, el cambio real en la perdida de evaluacion y su reparto exacto entre ocho grupos de parametros mediante integracion de gradientes a lo largo del paso (Simpson adaptativo, con el error residual y el numero de subintervalos registrados). Cada ventana de 100 pasos se resuelve ademas como un juego cooperativo de ocho jugadores sobre la perdida de evaluacion, con valores de Shapley y todos los valores individuales y por pares. Se incluyen tambien los documentos consumidos por paso, los ajustes de mezcla y semilla del flujo de datos, y el conjunto de evaluacion (64 documentos reservados, identicos en las tres semillas).

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (70 M) y por 30.000 pasos de entrenamiento.
- Modelado de lenguaje y calculo de perplejidad sobre texto en ingles de dominio general, dado el corpus de entrenamiento.
- Reproduccion exacta del flujo de entrenamiento: los ficheros de tokens permiten reconstruir cada lote y verificar la perdida registrada.
- Analisis de atribucion por paso: descomposicion exacta del cambio de perdida entre grupos de parametros.
- Analisis de contribuciones por ventana mediante valores de Shapley de ocho jugadores.
- Reanudacion del entrenamiento desde `final_state.pt`, que incluye parametros, estado de AdamW y escalador de perdida.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en atribucion de credito: usar `logs/lca.csv` para estudiar que grupos de parametros explican el descenso de la perdida de evaluacion en cada paso, sin necesidad de reentrenar.
- Analisis de Shapley sobre dinamica de entrenamiento: emplear `logs/split_100.csv` para cuantificar interacciones entre capas y embeddings en ventanas de 100 pasos.
- Reproducibilidad de flujos de datos: reconstruir el orden exacto de los lotes a partir de `tokens/*.npy` y `logs/settings.json`, y verificar la perdida con `logs/order_check.txt`.
- Estudios de variabilidad entre semillas: comparar las ejecuciones de semillas 0, 1 y 2 (misma forma, mismo corpus, mismo conjunto de evaluacion) para medir la dispersion de las trayectorias de perdida.
- Analisis de trayectorias de parametros: las instantaneas cada 431 pasos en fp32 permiten estudiar la evolucion de normas, espectros o distancias entre checkpoints.
- Punto de partida para experimentos de interpretabilidad a escala pequena: el modelo de 70 M es entrenable y analizable en una sola GPU, lo que facilita replicar metodos antes de escalarlos.
- Docencia y formacion: ejemplo completo y reproducible de un ciclo de entrenamiento instrumentado con registros por paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona perdida de entrenamiento y de evaluacion registradas por paso, sin cifras concretas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: un modelo de 70 M en fp32 ocupa aproximadamente 280 MB de pesos; en fp16, unos 140 MB. Con estado de optimizador y activaciones para entrenamiento, el consumo es mayor, pero sigue siendo modesto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia y para reanudar el entrenamiento; A100 o H100 no son necesarias.
- Cabe holgadamente en GPU consumer; tambien es viable en CPU para inferencia.
- Opciones de despliegue: al publicarse solo en `.pt`, requiere `torch.load(path, map_location="cpu")` y carga manual en un modulo GPT-NeoX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio ocupa 29 GB, principalmente por las instantaneas en fp32; conviene planificar espacio en disco antes de clonarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Proposito |
|---|---|---|---|---|---|
| lm70m-stepcredit-s0 | ~70 M | 512 | 30.000 pasos sobre Pile sin copyright | Apache 2.0 | Investigacion de atribucion por paso |
| Pythia-70M | ~70 M | 2048 | Pile completo, 143.000 pasos | Apache 2.0 | Modelo base de referencia con checkpoints |
| GPT-Neo-125M | ~125 M | 2048 | The Pile | MIT | Modelo base generico |
| OPT-125M | ~125 M | 2048 | Corpus diverso | OPT-175B License | Modelo base generico |

La comparacion relevante es con Pythia-70M, del que hereda la forma pero no el regimen de entrenamiento: lm70m-stepcredit-s0 usa 30.000 pasos y contexto de 512, frente a los 143.000 pasos y 2048 tokens de Pythia, por lo que su calidad como modelo de lenguaje sera previsiblemente inferior. Su valor diferencial esta en los registros de atribucion y en la reproducibilidad del flujo de datos, que Pythia no ofrece con este nivel de detalle por paso.

## Limitaciones y advertencias

- Modelo de 70 M entrenado solo 30.000 pasos: su calidad generativa y su conocimiento factual son muy limitados; no es apto para produccion como modelo de lenguaje.
- Contexto de 512 tokens, insuficiente para tareas de contexto largo.
- Entrenado sobre The Pile, con sesgo hacia texto en ingles y hacia las fuentes del corpus; no se documentan idiomas soportados.
- Riesgo elevado de alucinacion y de texto incoherente en generaciones largas.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- El repositorio esta marcado como "released for review": faltan datasheet y codigo de carga, por lo que la API de uso no esta estabilizada.
- Los pesos en `.pt` requieren `torch.load`, lo que implica precauciones de seguridad al cargar ficheros de terceros.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del corpus (Pile sin derechos de autor) si se reutilizan los datos de entrenamiento.
- El conjunto de evaluacion son solo 64 documentos reservados, por lo que las metricas de evaluacion tienen alta varianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0
- Pythia (referencia de arquitectura y tokenizador): https://huggingface.co/EleutherAI/pythia-70m
- The Pile (corpus de entrenamiento): https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
- GPT-NeoX (implementacion de referencia): https://github.com/EleutherAI/gpt-neox
