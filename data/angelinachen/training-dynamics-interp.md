# angelinachen/training-dynamics-interp

## Resumen

`angelinachen/training-dynamics-interp` no es un modelo de lenguaje de proposito general, sino un paquete de artefactos de investigacion publicado en Hugging Face por Angelina Chen, Falak Raheja y Amy Wang. Contiene los checkpoints de entrenamiento, metricas, resultados de sondas y experimentos causales de un estudio sobre la dinamica de entrenamiento de transformers pequenos: en concreto, cuanto tiempo pasa desde que una caracteristica gramatical (el numero del sujeto de la oracion) es legible en los estados ocultos hasta que el modelo empieza a utilizarla para predecir la forma verbal correcta. A esa diferencia se le llama "lag" en el proyecto.

El repositorio incluye tres transformers de 6 capas, 8 cabezas y 256 dimensiones (aproximadamente 7 millones de parametros) entrenados durante 20.000 pasos sobre WikiText-103, con todos sus checkpoints intermedios, y tres modelos sinteticos de 2 capas entrenados sobre una gramatica de concordancia generada. El resultado principal, con tres semillas, es un lag de entre 1.367 y 2.245 pasos en la palabra sujeto (media 1.738) y de entre 1.968 y 3.006 pasos en la ultima palabra antes del verbo (media 2.408).

Es relevante ahora porque la interpretabilidad mecanicista y el estudio de la dinamica de entrenamiento estan ganando peso en la investigacion abierta sobre seguridad y comprension de modelos. La publicacion de checkpoints intermedios completos permite reproducir analisis de emergencia de capacidades sin necesidad de reentrenar, algo poco frecuente en repositorios de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (6 capas, 8 cabezas, 256 dimensiones en los modelos base; 2 capas en los sinteticos) |
| Parametros totales | Aproximadamente 7 millones (modelos base WikiText-103); los sinteticos no especifican cifra |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en precision de entrenamiento en `.pt`) |
| Idiomas soportados | No disponible (entrenados sobre WikiText-103, corpus en ingles) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch `.pt` (cada uno contiene `step`, `model`, `config` y `vocab_size`; aproximadamente 26 MB por checkpoint) |
| Tamano del repositorio | 6,6 GB |
| Tokenizadores incluidos | `tokenizer_wikitext103/tokenizer.json` y `tokenizer_synthetic/tokenizer.json` |

## Arquitectura y entrenamiento

Los modelos base son transformers decoder-only de 6 capas, 8 cabezas de atencion y dimension de modelo 256, con alrededor de 7 millones de parametros. Se entrenaron durante 20.000 pasos sobre WikiText-103, con tres semillas (`base_seed0`, `base_seed1`, `base_seed2`) para evaluar variabilidad entre ejecuciones. Los modelos sinteticos son transformers de 2 capas entrenados durante 3.000 pasos sobre una gramatica de concordancia generada artificialmente, tambien con tres semillas.

El repositorio no describe innovaciones arquitectonicas propias: el foco esta en la instrumentacion experimental. Para cada semilla se guardan `config.yaml`, `metrics.jsonl` (metricas de entrenamiento y de concordancia), `probe_results.csv` (sondas lineales sobre estados ocultos), `causal_results.csv` (experimentos de borrado, patching y ablacion de cabezas), `steering_results.csv` y `determiner_results.csv`. La carpeta `analysis_3seed/` agrega las tablas de lag por ejecucion (`lag_per_run.csv`) y el resumen (`lag_summary.csv`). No se menciona uso de RLHF, DPO ni tecnicas de alineacion; el entrenamiento es de modelado de lenguaje estandar.

## Capacidades

- Generacion de texto a nivel de modelo pequeno de investigacion, suficiente para estudiar fenomenos gramaticales como la concordancia sujeto-verbo.
- Prediccion de la forma verbal correcta a partir del numero del sujeto, objeto central del estudio.
- Soporte de sondas lineales: los estados ocultos de los checkpoints son utilizables con clasificadores para medir si una caracteristica es "legible".
- Analisis causal: los resultados incluidos cubren erasure, activation patching y head ablation, lo que permite estudiar que componentes contribuyen a una prediccion.
- Steering: el repositorio incluye resultados de intervenciones sobre activaciones (`steering_results.csv`).
- Capacidades multilingues: no disponibles; el entrenamiento se limita a WikiText-103 en ingles y a una gramatica sintetica.
- Tool calling, function calling, razonamiento multi-paso y modo thinking: no disponibles; no es un modelo instructivo ni de proposito general.
- Vision y audio: no disponibles.

## Casos de uso

- Reproduccion de estudios de emergencia de capacidades: cargando los checkpoints intermedios con `tdi.checkpoints.load_checkpoint` se puede medir en que paso una sonda lineal empieza a predecir el numero del sujeto, replicando las tablas de `analysis_3seed/`.
- Investigacion sobre "lag" entre representacion y uso: comparar la curva de precision de la sonda con la curva de concordancia del modelo en `metrics.jsonl` permite cuantificar la brecha de 1.367 a 3.006 pasos reportada.
- Experimentos de interpretabilidad mecanicista: los `causal_results.csv` sirven como linea base para probar tecnicas de patching o ablacion en un modelo de 7M parametros que entrena en minutos, antes de escalar a modelos mayores.
- Docencia y formacion: un transformer de 7M parametros con checkpoints cada cierto numero de pasos es adecuado para cursos de interpretabilidad donde los estudiantes inspeccionan pesos y activaciones sin necesidad de GPUs de datacenter.
- Estudio de distractores en concordancia: el hallazgo de que el numero de un sustantivo distractor es legible desde el paso 170 pero nunca se utiliza puede servir como caso de estudio controlado de atribucion de caracteristicas.
- Validacion de metodologias de sondeo: comparar sondas entrenadas sobre los checkpoints de las tres semillas permite evaluar la robustez de un metodo de probing frente a variacion de inicializacion.
- Desarrollo de herramientas de analisis de entrenamiento: el formato de `metrics.jsonl` y los CSV de resultados sirven como esquema de referencia para construir pipelines de seguimiento de dinamica de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta MMLU, HumanEval, GSM8K ni metricas estandar de evaluacion de modelos de lenguaje; las unicas metricas son las de concordancia sujeto-verbo, sondas y experimentos causales descritas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de modelos de aproximadamente 7 millones de parametros, la inferencia cabe holgadamente en menos de 1 GB de VRAM en precision de entrenamiento; los checkpoints individuales ocupan unos 26 MB.
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere A100 ni H100. Incluso es viable ejecutar en CPU, como muestra el ejemplo de la model card (`load_checkpoint(..., "cpu")`).
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: el repositorio esta pensado para cargarse con el codigo del proyecto en GitHub (`tdi.checkpoints.load_checkpoint`), no como servidor de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los pesos estan en `.pt` de PyTorch, no en GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles. Al ser modelos de 7M parametros, la generacion en CPU es viable, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (checkpoints de investigacion sobre dinamica de entrenamiento en transformers de ~7M parametros). Los modelos de interpretabilidad publicados habitualmente (por ejemplo, GPT-2 small o Pythia) son de mayor escala y no persiguen el mismo objetivo experimental.

## Limitaciones y advertencias

- No es un modelo de proposito general: la propia model card advierte de que son "small research models for studying training dynamics, not general-purpose language models".
- Licencia no especificada: no se indica licencia en el repositorio, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con los autores.
- Idiomas: el entrenamiento se limita a ingles (WikiText-103) y a una gramatica sintetica; no hay soporte multilingue.
- Riesgo de alucinacion: relevante solo si se usa como generador de texto; con 7M parametros la calidad del texto es muy limitada.
- Contexto: no se especifica la longitud de contexto de entrenamiento; no debe asumirse una ventana amplia.
- Sesgos: no se documentan analisis de sesgo; el corpus WikiText-103 tiene la composicion y los sesgos propios de Wikipedia en ingles.
- Formato de pesos: los archivos `.pt` requieren cargar codigo Python arbitrario con `torch.load`; conviene verificar la procedencia antes de cargarlos en entornos no confiables.
- Reproducibilidad: los resultados de lag dependen de la semilla (rango de 1.367 a 3.006 pasos), por lo que conclusiones basadas en una sola ejecucion pueden no generalizar.
- Uso en produccion: no recomendado; el repositorio esta orientado a investigacion y analisis offline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/angelinachen/training-dynamics-interp
- Repositorio de codigo en GitHub: https://github.com/angelinaa-chen/training-dynamics-interp
