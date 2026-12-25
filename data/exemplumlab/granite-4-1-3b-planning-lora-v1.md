# ExemplumLab/granite-4.1-3b-planning-lora-v1

## Resumen

Granite 4.1 3B Planning LoRA es un adaptador LoRA de ajuste supervisado (SFT) para el modelo base ibm-granite/granite-4.1-3b, publicado por ExemplumLab bajo licencia Apache-2.0. No es un modelo independiente: el repositorio contiene únicamente los pesos del adaptador PEFT junto al tokenizador y la plantilla de chat, y requiere cargar el modelo base fijado en una revisión concreta (c0650403e44e78ec0262dab1c90914c65b196c4e).

Su alcance es deliberadamente restringido: ordenar tareas dependientes, asignar responsables, detectar planes inviables y replanificar tras cambios. El autor lo describe como un adaptador orientado a una tarea concreta y no como un modelo conversacional general, y recomienda probarlo con los propios esquemas y prompts antes de usarlo en producción.

La relevancia actual es doble: por un lado, sirve como ejemplo reproducible de adaptación eficiente en parámetros sobre un modelo de 3.000 millones de parámetros en bf16; por otro, incluye un paquete de evidencia de evaluación (registros de eval, manifiesto y sumas SHA-256) que permite auditar los resultados declarados. El repositorio ocupa 0,1 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer decoder-only ibm-granite/granite-4.1-3b |
| Parametros totales | No disponible (el adaptador no declara su número de parámetros; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (perfil de servicio bf16-vllm); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bf16 (perfil declarado); no se incluyen GGUF ni MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter/adapter_model.safetensors) con configuración PEFT en JSON |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base ibm-granite/granite-4.1-3b, un transformer decoder-only de 3.000 millones de parámetros. El método declarado es LoRA SFT, con la receta planning-sft-lora-v2 (ruta tuning/optimization/planning-sft-lora-v2/recipe.yaml) y el paquete de entrenamiento planning-basics. El conjunto de datos consta de 450 ejemplos de entrenamiento y 150 de validación, con hashes SHA-256 documentados para ambos splits.

El entrenamiento se ejecutó durante 60 pasos con una tasa de aprendizaje de 0,0001 sobre la revisión del modelo base c0650403e44e78ec0262dab1c90914c65b196c4e. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La evaluación declarada se realizó sobre el paquete planning versión 2027-01 con runtime vllm 0.10.2 y parser de herramientas hermes, con un perfil de bf16 y 4096 tokens de contexto.

## Capacidades

- Ordenación de trabajo dependiente: el adaptador produce secuencias de tareas respetando dependencias indicadas en el prompt.
- Asignación de responsables: incorpora el formato de propietario (owner) definido en el prompt.
- Detección de planes inviables: identifica combinaciones de dependencias y plazos que no pueden cumplirse.
- Replanificación: recalcula el plan cuando cambian tareas, dependencias o responsables.
- Generación de texto condicionada por el formato de prompt evaluado, con la plantilla de chat incluida en adapter/chat_template.jinja.
- Integración con tool calling mediante el parser hermes en vLLM.
- Capacidad multilingüe: no disponible explícitamente; los idiomas del adaptador no se declaran.
- No incluye capacidades declaradas de visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Gestión de proyectos con dependencias técnicas: a partir de una lista de tareas con dependencias y responsables, el adaptador genera un orden de ejecución válido y señala tareas bloqueadas. Es adecuado porque el conjunto de entrenamiento se centra exactamente en esa tarea y la plantilla de chat está incluida en el repositorio.
- Planificación de despliegues y CI/CD: al introducir pasos de compilación, pruebas y publicación con sus dependencias, el adaptador reordena el pipeline y detecta ciclos o pasos sin responsable, útil antes de lanzar un release.
- Detección de planes inviables en automatización de tareas: el adaptador puede revisar un plan candidato generado por otro modelo y emitir un aviso cuando las dependencias hacen imposible el plazo solicitado.
- Replanificación bajo cambios: cuando un responsable no está disponible o una tarea se desbloquea, el adaptador recalcula el plan manteniendo el formato de propietario. Es un caso de uso natural dado que "replans after changes" forma parte del alcance declarado.
- Asignación de tareas en operaciones internas: en equipos con una tabla de propietarios por área, el adaptador asigna cada tarea al responsable correspondiente según el formato que se incluya en el prompt.
- Evaluación comparativa de adaptadores: el repositorio incluye eval/dev-planning-2027-01.json, eval/summary.json y eval/training-metrics.json, lo que permite reproducir la comparación base frente a adaptador (15/30 frente a 26/30 en el paquete de desarrollo) en entornos propios.
- Integración en un servicio de generación con vLLM: el perfil bf16-vllm con parser hermes facilita exponer el adaptador como endpoint de tool calling en una plataforma interna, con un consumo medido de 8,17 GiB.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al paquete de desarrollo planning, versión 2027-01, medidos como casos superados sobre 30:

| Paquete | Version | Base | Adaptador | p50 base | p50 adaptador | Plataforma |
|---|---|---|---|---|---|---|
| planning | 2027-01 | 15/30 | 26/30 | 1262 ms | 975 ms | verified |

El autor advierte de que estos datos corresponden a evidencia de desarrollo; la evidencia sellada es solo de recuento, es privada y no se incluye en la release. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: 8,17 GiB medidos en el perfil bf16-vllm; se recomiendan 10 GB. El coste corresponde al modelo base de 3B en bf16 más el adaptador.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM utilizable, como RTX 3060 de 12 GB, RTX 4070, RTX 4090, L4, A10G, A100 o H100. No se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, en tarjetas con 10 GB o más de VRAM, en bf16 con vLLM.
- Opciones de despliegue: vLLM 0.10.2 con parser de herramientas hermes es el runtime declarado. También es posible cargarlo con PEFT y Transformers siguiendo el fragmento de la model card. No se distribuyen GGUF ni MLX, por lo que no hay ruta de despliegue directa en llama.cpp u Ollama sin una conversión propia.
- Latencia y throughput: latencia mediana de 975 ms por caso con el adaptador frente a 1262 ms con el modelo base en el paquete de desarrollo. No se publican datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ExemplumLab/granite-4.1-3b-planning-lora-v1 | Adapter LoRA sobre Granite 4.1 3B | Base 3B; adaptador no declarado | 4096 | 26/30 en planning 2027-01 | Apache-2.0 | PEFT, safetensors, sin GGUF ni MLX |
| ibm-granite/granite-4.1-3b (base) | Modelo completo | 3B | No disponible en la información | 15/30 en planning 2027-01 | No disponible en la información | Modelo completo, revisiones publicadas |
| Otros adaptadores de planificación de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible alternativas comparables de la misma categoría más allá del propio modelo base.

## Limitaciones y advertencias

- Ámbito restringido: es un adaptador orientado a una única tarea. No debe utilizarse como sustituto de un modelo conversacional general.
- Dependencia del formato: el rendimiento depende de incluir en el prompt la lista de tareas, las dependencias y el formato de propietario; la model card recomienda usar el tokenizador y la plantilla de chat del directorio adapter/.
- Evidencia de evaluación parcial: las puntuaciones proceden de paquetes públicos de desarrollo; la evidencia sellada no se incluye y no puede verificarse.
- No se incluyen pesos fusionados, GGUF ni MLX, lo que obliga a cargar el modelo base fijado en la revisión c0650403e44e78ec0262dab1c90914c65b196c4e antes de aplicar el adaptador.
- Riesgo de alucinación: no se cuantifica en la información disponible; como cualquier modelo generativo, puede producir tareas o responsables inexistentes, por lo que conviene validar la salida contra los esquemas de entrada.
- Licencia: Apache-2.0, sin restricciones adicionales declaradas. El uso comercial está permitido siempre que se cumplan las obligaciones de atribución correspondientes.
- Datos de sesgo: no disponibles.
- Idiomas: no declarados; se recomienda validar el comportamiento en idiomas distintos del usado en la plantilla de chat.
- Verificación sugerida por el autor: ejecutar sha256sum -c SHA256SUMS desde la raíz de la release antes de cargar el adaptador y revisar manifest.json para consultar la confirmación de commits y hashes.
- Madurez del repositorio: cero descargas y cero "likes" en la consulta, por lo que no existe validación comunitaria registrada.
- Contexto limitado a 4096 tokens en el perfil evaluado, lo que puede resultar insuficiente para planes extensos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-planning-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Librería PEFT: https://huggingface.co/docs/peft
- Runtime vLLM: https://github.com/vllm-project/vllm
- Archivos de la release: https://huggingface.co/ExemplumLab/granite-4.1-3b-planning-lora-v1/tree/main (adapter/, eval/, manifest.json, SHA256SUMS)
