# lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA

## Resumen

Qwen3.6-35B-A3B-dbt-bench-LoRA es un adaptador LoRA (PEFT) publicado por el usuario lanczos sobre el modelo base Qwen/Qwen3.6-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador. El adaptador está especializado en tareas de ingeniería de datos con dbt (data build tool), dentro del benchmark dbt-bench, que agrupa tareas de proyectos dbt extraídas de ADE-bench, Spider2-DBT y data-eng-bench.

La relevancia del artefacto es metodológica: no es un modelo generalista, sino una demostración reproducible de fine-tuning por rejection sampling (SFT sobre rollouts exitosos generados por el propio modelo base) aplicada a un agente de código. El adaptador ocupa 0,3 GB en el repositorio, contiene 500 tensores en fp32 con rango 32 y añade 38,3 millones de parámetros entrenables (el 0,11 % del total del modelo base).

El proyecto incluye código de servicio para vLLM 0.19.0 y para transformers 5.23 + peft 0.21.3, además de los datos de evaluación por tarea. Su interés práctico radica en mostrar cómo un adaptador de bajo coste (30 minutos de entrenamiento en 4 GPU GB200) puede modificar el comportamiento de un agente sobre un dominio técnico muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE híbrido (capas de atención completa y de atención lineal); el modelo base usa la clase `Qwen3_5MoeForCausalLM` |
| Parametros totales | 35B en el modelo base (según el identificador); 38,3 M entrenables en el adaptador (0,11 %) |
| Parametros activos | 3B en el modelo base (según el identificador A3B) |
| Longitud de contexto | 131.072 tokens (límite usado durante la generación de rollouts de entrenamiento) |
| Tipos de cuantizacion | No disponible en la información proporcionada (el adaptador se distribuye en fp32; el base en bf16 en la evaluación) |
| Idiomas soportados | No disponible |
| Licencia | `other` / `no-separate-adapter-license`, con enlace a la sección de licencia del repositorio |
| Formato de pesos | safetensors (PEFT). Dos variantes: raíz (`adapter_model.safetensors` + `adapter_config.json`, nombres PEFT) y `vllm/` (mismos 500 tensores renombrados para vLLM) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q/k/v/o de las 10 capas de atención completa, sobre `in_proj_qkv`, `in_proj_z` y `out_proj` de las 30 capas de atención lineal, y sobre las proyecciones gate/up/down del experto compartido en las 40 capas. El router y los expertos enrutados no se adaptan. Configuración LoRA: rango 32, alpha 64, dropout 0.

El entrenamiento sigue rejection sampling fine-tuning: el modelo base ejecutó cada una de las 49 tareas de entrenamiento 16 veces (784 ejecuciones) con temperatura 0,6, top-p 0,95, top-k 20 y hasta 131.072 tokens de contexto, actuando como agente de código bajo Harbor con Qwen Code. Se consideró éxito cuando el verificador propio de la tarea pasaba; en tareas de data-eng-bench se exigió además una auditoría más estricta. El resultado fueron 194 ejecuciones exitosas en 27 tareas, que dieron 218 muestras (Spider2 100, data-eng-bench 83, ADE 35), 11,4 M de tokens totales y 2,37 M de tokens de salida que portan la pérdida. La muestra más larga tiene 99.270 tokens, sin truncamiento.

Optimización: learning rate 1e-4 con 5 pasos de warm-up y decaimiento coseno hasta 1e-5, batch global de 16 muestras, 3 épocas (42 pasos), gradient clipping 1.0, sin weight decay, pérdida promediada sobre los tokens de salida de cada batch global. Pesos base en bf16, 4 GPU NVIDIA GB200, 30 minutos de entrenamiento. Pérdida por época: 0,1072, 0,0918 y 0,0856.

## Capacidades

- Generación de texto orientada a tareas de ingeniería de datos: escritura y corrección de modelos dbt, configuración de proyectos y depuración de errores de compilación o ejecución.
- Ejecución como agente de código en contenedores (Harbor + Qwen Code), con bucle multi-paso de edición de archivos y verificación.
- Uso de herramientas y ejecución de comandos dentro del entorno de la tarea (capacidad heredada del modelo base y del entorno de agente empleado en el entrenamiento).
- Razonamiento sobre repositorios de proyecto dbt de tamaño medio, con ventanas de hasta 131.072 tokens.
- Capacidad multilingüe: no disponible (los idiomas no están declarados en la model card).
- Capacidades multimodales: el modelo base se sirve en vLLM con la clase multimodal, pero el adaptador se entrenó y evaluó en modo solo texto.

## Casos de uso

- Reparación automática de proyectos dbt en CI: el adaptador puede recibir un proyecto con tests fallidos y ejecutar el ciclo de edición y validación dentro de un contenedor, aprovechando que fue entrenado exactamente sobre ese tipo de tareas con verificador.
- Migración de modelos SQL entre proyectos: dado un conjunto de modelos y su esquema, el modelo puede reescribir referencias, macros y configuración de fuentes, con contexto suficiente para proyectos de hasta 131.072 tokens.
- Generación de modelos dbt a partir de descripciones: por ejemplo, "escribe un modelo dbt que cuente pedidos por cliente", caso incluido en el script de ejemplo del repositorio.
- Asistente de revisión de pull requests en repositorios de datos: el adaptador puede señalar errores de dependencias entre modelos, tests ausentes y problemas de materialización, integrándose en un pipeline de revisión.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye scripts de carga y comprobación (`load_peft.py`, `check_vllm_adapter.py`) que permiten medir la diferencia entre base y adaptador con el mismo servidor y las mismas semillas.
- Servicio interno de agente de datos vía API compatible con OpenAI: el script de vLLM expone el adaptador como `qwen3.6-35b-a3b` y el base como `qwen3.6-35b-a3b-base` en el puerto 8000, lo que facilita pruebas A/B desde clientes existentes.
- Investigación sobre SFT por rejection sampling: el repositorio publica argumentos de entrenamiento, métricas por paso y resultados de evaluación por tarea, lo que permite reproducir el experimento y estudiar el comportamiento del agente.

## Benchmarks y rendimiento

La model card indica que la evaluación es pequeña: cubre 7 de las 17 tareas del split de test (las que tenían paquete de tarea disponible en el clúster de evaluación), con 8 ejecuciones por tarea para el modelo base y 8 con el adaptador, mismas semillas, una ejecución por servidor a la vez, bajo Harbor 0.25.0 y Qwen Code 0.26.5 en GPU GB200. El texto proporcionado se interrumpe antes de completar los resultados numéricos; los únicos datos citados en el encabezado de alcance son "17/56 base y 28/56 adapter" sobre siete tareas v1 con tests nativos. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Metrica | Base | Adaptador |
|---|---|---|
| Tareas v1 resueltas (tests nativos, 7 tareas, 8 ejecuciones cada una) | 17/56 | 28/56 |
| DBT Bench v2.2 (24 tareas, evaluador distinto) | No evaluado en esta versión | No evaluado en esta versión |

## Requisitos de hardware

- VRAM para inferencia: el modelo base en bf16 ocupa aproximadamente 67 GB, por lo que se necesita una GPU de unos 80 GB para cargar base y adaptador sin cuantizar. El adaptador en sí ocupa 0,3 GB.
- GPU recomendadas: NVIDIA GB200 (usadas en entrenamiento y evaluación), A100 80 GB o H100 80 GB para inferencia en bf16.
- GPU de consumo: no cabe en GPU de consumo en bf16; no se proporcionan datos de cuantización del modelo base en esta información.
- Despliegue: vLLM 0.19.0 (usar obligatoriamente la carpeta `vllm/`, nunca la raíz, porque con los nombres PEFT vLLM carga el adaptador sin error visible pero sirve el modelo base sin cambios) y transformers 5.23 + peft 0.21.3 con la clase solo texto `Qwen3_5MoeForCausalLM`.
- Latencia y throughput: no disponibles. La configuración de evaluación usa `MAX_NUM_SEQS=1` (una petición a la vez); el autor indica que debe aumentarse para mejorar el throughput. vLLM compila kernels con `ninja`, que debe estar en `PATH`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-dbt-bench-LoRA (este) | 35B totales / 3B activos + 38,3 M LoRA | 131.072 | Agente dbt / ingeniería de datos | `no-separate-adapter-license` | Hugging Face, 73 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 131.072 | Propósito general | No disponible en esta información | Hugging Face |
| Adaptadores dbt-bench de otros modelos | No disponible | No disponible | dbt / ingeniería de datos | No disponible | No disponible |

No se dispone en la información proporcionada de resultados comparativos con otros adaptadores o modelos de la misma categoría.

## Limitaciones y advertencias

- El alcance declarado es la versión v1 del experimento: la evaluación cubre 7 de 17 tareas de test y DBT Bench v2.2 (24 tareas, evaluador distinto) no se ha evaluado con este adaptador.
- Riesgo de sobreajuste al formato del entorno de entrenamiento (Harbor 0.25.0, Qwen Code 0.26.5, tareas de dbt-bench); el comportamiento fuera de ese dominio no está medido.
- Riesgo de alucinación en código SQL y configuración dbt no evaluado de forma independiente; la métrica disponible es la tasa de éxito del verificador de tarea.
- Trampa de despliegue documentada: servir la carpeta raíz en vLLM carga el adaptador sin aviso pero sirve el modelo base; es obligatorio usar `vllm/` y verificar con `check_vllm_adapter.py`.
- La licencia es `other` con nombre `no-separate-adapter-license` y enlace a la sección de licencia del repositorio; las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse antes de producción.
- Los idiomas soportados no están declarados; no hay garantía de comportamiento multilingüe.
- El adaptador no modifica el router ni los expertos enrutados del MoE, por lo que su efecto se limita a las proyecciones adaptadas.
- El conjunto de entrenamiento es pequeño (218 muestras, 27 tareas) y el entrenamiento duró 42 pasos, lo que limita la generalización esperable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/lanczos/dbt-bench-train-rollouts-v1
- Sitio del proyecto dbt-bench: https://zhuconv.github.io/dbt-bench/
- Benchmark (código): https://github.com/zhuconv/dbt-bench
- Código de reproducción del SFT: https://github.com/zhuconv/dbt-bench-sft
- Estudio de comportamiento: https://github.com/zhuconv/dbt-bench-sft/blob/main/docs/behavior.md
- Harbor (entorno de ejecución de tareas): https://github.com/harbor-framework/harbor
- Licencia del adaptador: https://huggingface.co/lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA#license
