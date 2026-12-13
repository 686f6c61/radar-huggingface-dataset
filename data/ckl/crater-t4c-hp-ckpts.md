# CKL/crater-t4c-hp-ckpts

## Resumen

crater-t4c-hp-ckpts es una colección de checkpoints de investigación publicada por el usuario CKL en Hugging Face. Se trata de los pesos (solo pesos, sin estado del optimizador) de la etapa `T4c_selfplay_hp` de una línea de experimentos denominada "Halo-competition lineage", construida sobre el modelo base Ministral 3 3B Base 2512 de Mistral AI (revisión `6f9c4b12a95b139af68670a6713616b757923735`).

El modelo no es un modelo de propósito general: es un artefacto de investigación que documenta un proceso de entrenamiento por etapas sobre un juego de artillería por turnos llamado Crater. El punto de partida es el modelo SFT del paso 25 de la ejecución T2 (repositorio `crater-t2-sft-ckpts`), sobre el que se aplica self-play con GRPO y una recompensa con forma específica del entorno (`crater_p1_hp`: término de resultado, término de salud y penalizaciones por disparos fuera del mapa y por disparos sin daño).

La relevancia es acotada y de carácter metodológico: sirve para reproducir o inspeccionar una receta concreta de entrenamiento por refuerzo sobre un modelo pequeño (3B) con prompts de completación simple, no para desplegarlo en producción. El autor indica explícitamente que no son checkpoints ajustados para uso general y que no se publican datos, registros ni elementos de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512; detalles no disponibles en la información proporcionada) |
| Parámetros totales | 3B (según el modelo base Ministral 3 3B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo contiene safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `ckpt/step-NNNN/` con `MANIFEST.json` y sha256 por archivo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512, un transformer decoder-only de 3B parámetros; la model card no aporta detalles adicionales sobre atención, positional encoding ni composición del corpus original. Sobre esa base, el autor aplica una receta por etapas: una fase SFT en la que el estudiante imita movimientos de un profesor, y fases de self-play que emplean el GRPO ambiental de Halo con una recompensa de payoff. La etapa publicada aquí, `T4c_selfplay_hp`, parte del checkpoint SFT del paso 25 de la ejecución T2 y ejecuta 20 actualizaciones de optimizador (cada actualización equivale a 2 pasos).

La recompensa del entorno `crater_p1_hp` combina el resultado de la partida, un término de salud y penalizaciones por disparos fuera del mapa y por disparos que no causan daño. El prompt es de completación simple (plain-completion), no de chat. La línea de experimentos incluye además una etapa de control entrenada contra una recompensa aleatoria, lo que sugiere un diseño experimental orientado a aislar el efecto de la señal de recompensa. No se publican registros de entrenamiento, conjuntos de datos, elementos de evaluación ni estado del optimizador, lo que limita la reproducibilidad completa del proceso.

## Capacidades

- Generación de texto por completación simple: el modelo fue entrenado con prompts de completación, no con formato de chat ni de instrucciones.
- Juego de artillería por turnos (Crater): selección de movimientos/disparos en el entorno `crater_p1_hp`, que es la tarea objetivo del entrenamiento.
- Razonamiento de corto alcance orientado a recompensa: la señal de GRPO premia resultado, salud y precisión de disparo, no razonamiento general.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el bucle por turnos del juego es el único escenario multi-paso documentado.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL: el checkpoint permite inspeccionar el efecto de 20 actualizaciones de GRPO con recompensa con forma sobre un modelo de 3B, comparándolo con el checkpoint SFT padre y con la etapa de control de recompensa aleatoria.
- Investigación en self-play: sirve como punto de partida para estudiar cómo evoluciona el comportamiento en un juego por turnos cuando la recompensa combina resultado y métricas intermedias (salud, precisión).
- Estudio de ingeniería de recompensas: al estar documentados los términos de la recompensa (`crater_p1_hp`), el checkpoint es útil para analizar cómo penalizaciones concretas (fuera del mapa, sin daño) moldean la política aprendida.
- Evaluación de recetas de bajo coste: con 3B parámetros y pesos en safetensors de 7,7 GB, el modelo cabe en una GPU de consumo para experimentos de inferencia y comparación de políticas.
- Docencia y divulgación: ejemplo práctico de una línea de experimentos por etapas (SFT, self-play, control) sobre un modelo base abierto con licencia Apache 2.0.
- Punto de partida para ajuste posterior: dado que es un checkpoint intermedio con licencia permisiva, puede servir como inicialización para nuevas etapas de entrenamiento en entornos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se publican elementos de evaluación ni registros, por lo que no hay métricas de MMLU, HumanEval, GSM8K ni de rendimiento en el propio juego Crater.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 6-7 GB para los 3B parámetros más overhead de activaciones; el repositorio ocupa 7,7 GB en safetensors.
- Cuantización: no se documentan versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti/4060 Ti en adelante); A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y con menos VRAM si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras convertir los pesos; el prompt debe ser de completación simple, no de chat.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| crater-t4c-hp-ckpts | 3B | No disponible | Apache 2.0 | Checkpoint de investigación en RL sobre un juego |
| mistralai/Ministral-3-3B-Base-2512 | 3B | No disponible | Apache 2.0 (según modelo base) | Modelo base de propósito general |
| crater-t2-sft-ckpts (padre) | 3B | No disponible | Apache 2.0 | Checkpoint SFT previo en la misma línea |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a linaje, tamaño y licencia.

## Limitaciones y advertencias

- No es un modelo de propósito general: el autor advierte que son checkpoints de investigación no ajustados para uso general.
- Entrenado con prompts de completación simple; no se espera un comportamiento fiable en formato de chat o instrucciones.
- Sin datos de evaluación publicados: no es posible verificar calidad, seguridad ni rendimiento fuera del entorno de entrenamiento.
- Riesgo de alucinación: no evaluado; al derivar de un modelo base de 3B, es esperable un comportamiento limitado en tareas abiertas.
- Sesgos: no documentados; no se ha publicado información sobre composición de datos ni análisis de sesgos.
- Idiomas: no especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja el uso general; conviene revisar también la licencia del modelo base.
- Reproducibilidad parcial: no se publican datos, registros, estado del optimizador ni elementos de evaluación; solo pesos y un `MANIFEST.json` con hashes.
- Fecha de creación del repositorio: 2026-12-13, según los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CKL/crater-t4c-hp-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio padre (SFT T2): https://huggingface.co/CKL/crater-t2-sft-ckpts (referenciado en la model card; disponibilidad no verificada)
