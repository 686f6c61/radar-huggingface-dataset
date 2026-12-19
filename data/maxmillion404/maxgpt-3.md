# MaxMillion404/MaxGPT-3

## Resumen

MaxGPT-3 es un modelo de lenguaje de tipo GPT entrenado desde cero por Maxwell Brohm (bajo el usuario MaxMillion404 en Hugging Face), un estudiante de instituto, como parte de la familia experimental MaxGPT. Se trata de un transformer decoder-only de 235 millones de parametros (16 bloques, dimension oculta 1024, 16 cabezas de atencion) con una ventana de contexto de 1024 tokens y un tokenizador BPE propio de 16.000 tokens, todo implementado en PyTorch sin usar la libreria `transformers` ni pesos preentrenados.

El modelo fue preentrenado durante aproximadamente 6-7 dias sobre una sola GPU RTX 5070 de 12 GB, acumulando 2,44 millones de pasos y unos 20.000 millones de token-passes sobre una mezcla de siete datasets con aproximadamente 5.000 millones de tokens unicos, siguiendo la receta de "entrenar mas alla del optimo de Chinchilla" popularizada por LLaMA. La perdida final ronda 2,0.

Su relevancia es principalmente educativa y de investigacion: demuestra el ciclo completo de construccion de un LLM (tokenizador, arquitectura, entrenamiento, formateo de prompt) con recursos de consumo. No obstante, sus capacidades son las esperables en un modelo de 235M: respuestas con estructura plausible que derivan del tema, y una memoria conversacional muy limitada (el propio autor senala que no recuerda un nombre mencionado unos turnos antes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT clasico) |
| Parametros totales | 252.135.424 (segun metadatos del Hub; la model card indica 235M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

MaxGPT-3 es un transformer decoder-only de estilo GPT clasico con 16 bloques transformer, dimension oculta de 1024 y 16 cabezas de atencion. Usa un tokenizador byte-pair encoding de 16.000 tokens escrito desde cero por el autor. No se documentan innovaciones como atencion lineal, decodificacion especulativa ni arquitecturas hibridas; el diseno es deliberadamente "clasico" dentro de la serie MaxGPT.

El entrenamiento se realizo desde cero (sin pesos preentrenados) durante unos 6-7 dias en una unica RTX 5070 de 12 GB, con 2,44 millones de pasos y aproximadamente 20.000 millones de token-passes sobre una mezcla de siete datasets que suman unos 5.000 millones de tokens unicos. El autor indica que se entreno mas alla del punto optimo de Chinchilla, siguiendo la receta de LLaMA, con una perdida final cercana a 2,0. No se mencionan fases de RLHF ni DPO para esta version (MaxGPT-3.5 es la variante con ajuste fino conversacional). El formato de prompt de entrenamiento es `USER: pregunta\nASSISTANT: respuesta`, y el tokenizador aprendio el final de la pregunta junto con `ASSISTANT: ` (con espacio) como una sola pieza; el autor corrigio los scripts en diciembre de 2026 para respetar ese formato.

## Capacidades

- Generacion de texto en ingles con estructura plausible de respuesta conversacional.
- Razonamiento basico y respuestas a preguntas generales, con deriva tematica frecuente.
- Codigo y matematicas: no se documentan capacidades especificas ni evaluaciones; por tamano y entrenamiento, son limitadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: formato de chat fijo `USER: ... / ASSISTANT: ...` aprendido durante el preentrenamiento; no hay modo "thinking", vision ni audio.
- Memoria conversacional muy limitada: el autor documenta que el modelo no recuerda un nombre mencionado unos turnos antes.

## Casos de uso

- Experimentacion educativa sobre LLMs: sirve para estudiar el ciclo completo de entrenamiento (tokenizador BPE, arquitectura transformer, formateo de prompt) en una sola GPU de consumo, ya que todo el codigo y los pesos estan disponibles.
- Investigacion sobre memoria conversacional: el autor lo usa como punto de partida de su linea de investigacion MaxGPT-Planck para estudiar por que el modelo olvida informacion de turnos anteriores.
- Generacion de texto de relleno o prototipado: para demos locales de chat en ingles donde no se requiera precision factual, aprovechando su contexto de 1024 tokens y su formato USER/ASSISTANT.
- Banco de pruebas de infraestructura de inferencia: con 252M de parametros y safetensors, es util para validar pipelines de carga en PyTorch (CUDA, MPS o CPU) antes de pasar a modelos mayores.
- Ensenanza de tecnicas de entrenamiento: la receta documentada (5B tokens unicos, 20B token-passes, entrenamiento mas alla del optimo de Chinchilla) sirve como caso practico reproducible para cursos y talleres.
- Base para ajuste fino propio: al estar bajo Apache 2.0 y en safetensors, se puede partir de el para experimentos de SFT o DPO a pequena escala, como hizo el autor con MaxGPT-3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento, cercana a 2,0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (252M parametros x 4 bytes) y unos 500 MB en fp16/bf16; el repo ocupa 1,0 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor lo entrena y ejecuta en una RTX 5070 de 12 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), asi como en Apple MPS y CPU.
- Opciones de despliegue: scripts propios en PyTorch (`run.py`, `config.py`, `model.py`, `tokenizer.py`, `sample.py`) con `torch` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles. La configuracion de muestreo por defecto es 120 tokens, temperatura 0,5 y top-k 50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaxGPT-3 | 235M (252M en metadatos) | 1024 | Desde cero, ~5B tokens unicos, GPT clasico | Apache 2.0 | Hugging Face + GitHub |
| MaxGPT-3.5 | 235M | 1024 | MaxGPT-3 + ajuste fino de chat | Apache 2.0 | Hugging Face (familia MaxGPT) |
| MaxGPT-Mini (Neo) | 113M | 1024 | Diseno moderno (GQA, RoPE, SwiGLU), SFT + DPO | No disponible | Familia MaxGPT |
| GPT-2 (124M / 355M) | 124M / 355M | 1024 | Preentrenado por OpenAI | MIT (pesos) | Hugging Face |

Frente a GPT-2, MaxGPT-3 tiene un tamano intermedio (235M) y un tokenizador propio de 16.000 tokens en lugar del BPE de 50.257 tokens de GPT-2; ambos comparten contexto de 1024 tokens. Frente a MaxGPT-Mini, MaxGPT-3 usa un diseno clasico sin GQA, RoPE ni SwiGLU, pero con mas parametros. No hay benchmarks publicados que permitan comparar rendimiento numerico entre ellos.

## Limitaciones y advertencias

- Deriva tematica: el autor advierte que produce respuestas "con apariencia real" que se desvian del tema, comportamiento tipico de un modelo de 235M.
- Memoria conversacional muy limitada: no recuerda informacion de unos pocos turnos antes (caso documentado con un nombre).
- Riesgo de alucinacion alto: sin benchmarks ni ajuste conversacional, no es fiable para datos factuales.
- Solo ingles: no hay soporte multilingue.
- Contexto corto (1024 tokens): insuficiente para documentos largos o conversaciones extensas.
- Formato de prompt estricto: si se llama a `generate()` directamente, el prompt debe terminar en `ASSISTANT: ` (con espacio); de lo contrario las respuestas empiezan a mitad de frase.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion por sus limitaciones de calidad.
- Sin cuantizaciones publicadas (GGUF, etc.): el despliegue fuera de PyTorch requiere conversion manual.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MaxMillion404/MaxGPT-3
- GitHub (codigo y write-up completo): https://github.com/MaxwellBrohm/MaxGPT
- Web del autor: https://maxwellbrohm.com
