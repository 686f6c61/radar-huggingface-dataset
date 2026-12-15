# Gsj49/adaptiveG

## Resumen

Gsj49/adaptiveG es un archivo multi-modelo publicado en Hugging Face que agrupa checkpoints de políticas de reinforcement learning (policy-gradient) centrados en el estudio de "adaptive group-size" para tareas de razonamiento matemático y generación de código. No es un modelo único, sino una colección de 152 modelos finales (más inicializaciones y checkpoints intermedios) distribuidos en subdirectorios, con un manifiesto `checkpoints.json` que indica qué carpeta cargar.

El archivo cubre cuatro familias de experimentos: GSM8K sobre Qwen2.5-1.5B-Instruct (21 modelos, paso final 500), matemáticas sobre Qwen3-8B-SFT496 (6 modelos, paso 300), matemáticas sobre Qwen2.5-Math-7B (6 modelos, paso 500) y código sobre DeepSeek-Coder-1.3B-Base (6 modelos, paso 500). El tamaño del repositorio es de 795,1 GB, lo que refleja la acumulación de múltiples checkpoints de distintos tamaños.

Su relevancia es metodológica: sirve como material reproducible para investigar cómo el tamaño de grupo en algoritmos de policy-gradient afecta al rendimiento en razonamiento matemático y código. No está pensado como un modelo listo para producción, sino como un archivo de investigación con pesos, configuraciones y registros científicos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base: Qwen2.5-1.5B-Instruct, Qwen3-8B-SFT496, Qwen2.5-Math-7B, DeepSeek-Coder-1.3B-Base) |
| Parametros totales | Variable segun submodelo: 1,3B (DeepSeek-Coder), 1,5B (Qwen2.5), 7B (Qwen2.5-Math), 8B (Qwen3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha; la model card indica que se aplican las licencias de los modelos base |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El archivo no define una arquitectura propia: cada subdirectorio contiene un checkpoint de política obtenido por ajuste con policy-gradient sobre un modelo base preentrenado. Las cuatro familias parten de bases distintas: Qwen2.5-1.5B-Instruct para GSM8K, Qwen3-8B-SFT496 y Qwen2.5-Math-7B para matemáticas, y DeepSeek-Coder-1.3B-Base para código. El eje experimental es el "adaptive group-size", es decir, la variación del tamaño de grupo en el algoritmo de optimización policy-gradient, comparando configuraciones fijas (por ejemplo `fixed2`) con configuraciones adaptativas.

La model card indica que el snapshot v10 del paper contiene 152 modelos finales de política, la inicialización SFT de Qwen3 y el modelo Math-7B step150, con enlaces a un archivo MSE de 19 checkpoints. No se publican estados del optimizador ni los datasets de entrenamiento. Los pesos intermedios de entrenamiento no están incluidos, y las carpetas históricas se conservan como material adicional. La integridad del archivo se verifica mediante hashes de ficheros.

## Capacidades

- Generación de texto y razonamiento matemático en los submodelos entrenados sobre GSM8K y datasets de matemáticas.
- Generación de código en los submodelos derivados de DeepSeek-Coder-1.3B-Base.
- Ajuste fino mediante policy-gradient con configuraciones de tamaño de grupo fijo y adaptativo (objeto de estudio del archivo).
- Carga mediante `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) seleccionando un subdirectorio concreto.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido más allá de lo heredado de los modelos base.

## Casos de uso

- Reproducción de experimentos de policy-gradient: cargar un subdirectorio concreto (por ejemplo `models/gsm8k/fixed2/seed42/step500`) para replicar resultados del paper y comparar configuraciones fijas frente a adaptativas.
- Investigación sobre tamaño de grupo en RL: usar los 21 modelos de la familia GSM8K/Qwen2.5-1.5B-Instruct para analizar cómo varía el rendimiento según el tamaño de grupo y la semilla.
- Estudio de razonamiento matemático: emplear los checkpoints de Qwen2.5-Math-7B y Qwen3-8B-SFT496 para evaluar políticas entrenadas en tareas matemáticas y medir su generalización.
- Evaluación de generación de código: utilizar los seis modelos de DeepSeek-Coder-1.3B-Base para comparar políticas fijas y adaptativas en tareas de código.
- Análisis de robustez y varianza entre semillas: el archivo incluye múltiples semillas (`seed42`, etc.) por configuración, lo que permite estudiar la dispersión de resultados.
- Auditoría de integridad de pesos: aprovechar los hashes de ficheros y el manifiesto `checkpoints.json` para verificar qué modelos están disponibles antes de descargar.
- Referencia metodológica en publicaciones: citar el snapshot v10 y el catálogo `paper_data/v10/catalog.json` como fuente reproducible de los modelos finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: variable según el submodelo. Para los modelos de 1,3B y 1,5B en fp16 se estiman del orden de 3-4 GB; para los de 7B y 8B en fp16, del orden de 14-16 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: los submodelos de 7B/8B encajan en A100, H100, L40S o RTX 4090 (24 GB) en fp16. Los de 1,3B/1,5B caben en GPUs consumer de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Cabe en GPU consumer: sí, los submodelos de 1,3B y 1,5B; los de 7B/8B requieren al menos 16-24 GB de VRAM en fp16.
- Opciones de despliegue: `transformers` (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 795,1 GB; conviene descargar solo el subdirectorio necesario mediante `snapshot_download` con `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gsj49/adaptiveG | 1,3B a 8B (multi-modelo) | No disponible | Archivo de checkpoints policy-gradient (investigación) | No disponible (heredada del base) | Hugging Face, repo de 795,1 GB |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Modelo instructivo generalista | No disponible en esta ficha | Hugging Face |
| Qwen2.5-Math-7B | 7B | No disponible en esta ficha | Razonamiento matemático | No disponible en esta ficha | Hugging Face |
| DeepSeek-Coder-1.3B-Base | 1,3B | No disponible en esta ficha | Generación de código | No disponible en esta ficha | Hugging Face |

La comparativa es estructural: adaptiveG no compite con estos modelos como alternativa de uso general, sino que los utiliza como base para producir políticas ajustadas por RL. Los datos de contexto, licencia y rendimiento de los modelos base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo único: cargar la raíz del repositorio no funciona; hay que seleccionar un subdirectorio del manifiesto `checkpoints.json`.
- El repositorio ocupa 795,1 GB; la descarga completa es inviable en la mayoría de entornos, por lo que se debe filtrar por patrón.
- No se publican datasets de entrenamiento ni estados del optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- La model card advierte de que las licencias de los modelos base siguen siendo aplicables; al no estar declarada la licencia en la ficha, el uso comercial requiere verificar las licencias de Qwen y DeepSeek-Coder.
- Los checkpoints son material de investigación; no hay evidencia publicada de rendimiento en benchmarks ni de robustez en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al heredarse de los modelos base, aplican los sesgos de estos.
- Las revisiones antiguas anteriores al "history squash" no deben usarse como revisión de descarga; hay que usar `revision="main"` o fijar el commit posterior.
- El manifiesto lista modelos planificados que pueden no estar aún disponibles si su carpeta no se ha subido.

## Enlaces

- Hugging Face: https://huggingface.co/Gsj49/adaptiveG
