# AZH04/harness-midtraining-exp037-rl

## Resumen

Harness-midtraining-exp037-rl es un conjunto de checkpoints intermedios de aprendizaje por refuerzo (RL) publicados por el usuario AZH04 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El autor lo describe explicitamente como un artefacto de investigacion no destinado a uso en produccion ("Research artifacts, not intended for use"). Se trata de los puntos de control intermedios de un proceso de RL con GRPO (Group Relative Policy Optimization) implementado con la libreria verl, partiendo de las primeras variantes del experimento exp037, en el que se aplico un SFT de tipo harness como fase de mid-training previa al RL sobre tareas sinteticas de planificacion.

El modelo hereda la arquitectura y el tamano del base Qwen3-4B-Instruct-2507, es decir, un transformer denso de aproximadamente 4.000 millones de parametros, con licencia Apache 2.0. El repositorio ocupa 176,5 GB porque contiene multiples carpetas, una por cada variante (arm) y paso de entrenamiento (`<arm>/step_<N>`), cada una con su exportacion completa en safetensors, tokenizer y config.

Su relevancia es fundamentalmente metodologica: documenta el efecto de insertar un SFT de tareas sinteticas de planificacion como mid-training antes del RL, y permite a investigadores reproducir o auditar la evolucion de las curvas de entrenamiento paso a paso. No es un modelo para desplegar en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | ~4.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con tokenizer y config por checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de unos 4.000 millones de parametros. Sobre esa base, el autor aplica un pipeline en dos fases: primero un SFT de tipo harness como mid-training, entrenado con tareas sinteticas de planificacion; despues, un ajuste por RL con GRPO usando la libreria verl. El repositorio contiene los checkpoints intermedios de esa segunda fase, organizados por variante (arm) y numero de paso (`step_<N>`), lo que permite inspeccionar la evolucion del modelo a lo largo del entrenamiento por refuerzo.

No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset sintetico, ni detalles sobre tecnicas adicionales como decodificacion especulativa o atencion lineal. La innovacion principal es el propio diseno experimental: el uso de SFT con tareas de planificacion sintetica como etapa intermedia antes del RL, y la publicacion de todos los checkpoints intermedios para su estudio.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Planificacion multi-paso: el mid-training se centro en tareas sinteticas de planificacion, por lo que los checkpoints deberian mostrar comportamiento orientado a descomponer problemas.
- Razonamiento con RL: al estar entrenados con GRPO, incorporan senales de optimizacion por recompensa sobre las tareas del experimento.
- Capacidades del modelo base (codigo, matematicas, multilingue, tool calling) potencialmente presentes, aunque no verificadas en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking especifico para estos checkpoints.

## Casos de uso

- Investigacion sobre mid-training: comparar el efecto de un SFT de planificacion sintetica antes del RL frente a entrenar directamente sobre el modelo base.
- Analisis de curvas de RL: al publicarse checkpoints por paso (`step_<N>`), permite estudiar como evoluciona el comportamiento a lo largo del entrenamiento con GRPO.
- Reproducibilidad de experimentos: sirve como referencia para replicar el pipeline SFT harness + GRPO con verl sobre Qwen3-4B.
- Estudio de GRPO: analizar la dinamica del algoritmo de optimizacion por recompensa en un modelo de 4B parametros.
- Evaluacion de tareas de planificacion: medir la mejora en tareas de descomposicion y planificacion tras el mid-training.
- Base para ablaciones: punto de partida para experimentos academicos que comparen variantes de receta de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 8-9 GB para los ~4.000 millones de parametros, mas overhead de activaciones y contexto.
- En cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para evaluacion a escala; una RTX 4090 (24 GB) es suficiente para inferencia en precision completa de un solo checkpoint.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y tarjetas con 12 GB o mas en cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al ser un transformer estandar de Qwen3, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de almacenamiento: el repositorio completo ocupa 176,5 GB por contener multiples checkpoints; conviene descargar solo la carpeta del arm y paso de interes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Harness-midtraining-exp037-rl | ~4B | no disponible | Apache 2.0 | Checkpoints de investigacion, no para uso |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible | Apache 2.0 | Modelo base estable, listo para produccion |
| Qwen3-4B (version original) | ~4B | no disponible | Apache 2.0 | Modelo base estable |

La comparacion relevante es con su propio modelo base: este repositorio no es un modelo final, sino una coleccion de estados intermedios de entrenamiento, por lo que no es directamente comparable en rendimiento con modelos publicados para uso general.

## Limitaciones y advertencias

- El autor indica explicitamente que son artefactos de investigacion no destinados a uso ("Research artifacts, not intended for use").
- Al ser checkpoints intermedios de RL, el comportamiento puede ser inestable, con degradaciones o modos de fallo propios de fases no convergidas.
- Riesgo elevado de alucinacion y de respuestas incoherentes fuera de las tareas de planificacion del experimento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue mas alla del modelo base.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el estado experimental del modelo desaconseja su uso en produccion.
- El elevado tamano del repositorio (176,5 GB) complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZH04/harness-midtraining-exp037-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria verl (usada para el RL con GRPO): no disponible en la informacion proporcionada
- Paper o blog del experimento exp037: no disponible en la informacion proporcionada
