# Developer1010x/k8s-manifest-llm-1.5b

## Resumen

k8s-manifest-llm-1.5b es un ajuste fino (fine-tune) mediante LoRA de Qwen2.5-1.5B-Instruct, desarrollado por Developer1010x, especializado en convertir peticiones en lenguaje natural a manifiestos de Kubernetes en YAML. No es un modelo entrenado desde cero: el adaptador LoRA (35 MB) se ha fusionado con los pesos base (2,9 GB), de modo que el repositorio contiene un único conjunto de pesos listo para usar.

El modelo resuelve un problema muy acotado pero frecuente en operaciones: traducir requisitos expresados en inglés a recursos de Kubernetes válidos según los esquemas de la versión 1.33, sin explicaciones ni bloques de código Markdown. Con 1.500 millones de parámetros, está pensado para ejecutarse en local sobre Apple silicon mediante la librería MLX, lo que lo hace adecuado para flujos de trabajo de desarrollo en portátiles sin GPU dedicada.

Su relevancia radica en que demuestra cómo un ajuste fino pequeño y específico (2.240 ejemplos resueltos) mejora de forma medible la validez sintáctica y semántica de la salida frente al modelo base: la tasa de manifiestos que pasan `kubeconform -strict` sube del 56,2 % al 87,5 %. No obstante, el propio autor advierte de que falla en 84 de 192 pruebas y de que la salida debe validarse siempre antes de aplicarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (1.5B), segun el modelo base; el recuento del repositorio no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors para MLX; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con atención causal estándar. Sobre esa base se aplicó un ajuste fino con LoRA (Low-Rank Adaptation) utilizando 2.240 ejemplos resueltos de generación de manifiestos de Kubernetes. El adaptador resultante (35 MB) se fusionó posteriormente con los pesos base (2,9 GB), por lo que el repositorio distribuye un único artefacto de 3,1 GB en formato safetensors compatible con MLX.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el conjunto de evaluación consta de 192 prompts retenidos (168 sintéticos y 24 escritos a mano), evaluados con decodificación greedy y comprobados programáticamente contra los esquemas de Kubernetes 1.33 y los valores solicitados, sin juez LLM. La innovación técnica destacable es precisamente la especialización estrecha: un adaptador de bajo rango que mejora la conformidad con esquemas sin alterar la arquitectura base.

## Capacidades

- Generación de manifiestos YAML de Kubernetes a partir de peticiones en inglés, con APIs estables de Kubernetes v1.33.
- Separación de múltiples recursos mediante una línea con solo `---`.
- Generación de recursos como Deployment, Service, HorizontalPodAutoscaler, CronJob, Namespace y Pod, entre otros.
- Modo conversacional (pipeline text-generation, plantilla de chat de Qwen2.5).
- Cumplimiento de instrucciones del sistema para evitar explicaciones y bloques de código Markdown.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de borradores de manifiestos en desarrollo local: un desarrollador describe en inglés un Deployment con réplicas e imagen y obtiene YAML listo para revisar y validar con `kubeconform -strict`, acelerando la creación de plantillas repetitivas.
- Asistente de scaffolding en portátiles Apple silicon: al ejecutarse con MLX en M1 o superior, permite generar manifiestos sin conexión ni GPU dedicada, útil en entornos de desarrollo con conectividad limitada.
- Prototipado de recursos de autoescalado: peticiones como crear un HorizontalPodAutoscaler con mínimo, máximo y umbral de CPU se traducen a YAML de `autoscaling/v2` que el equipo revisa antes de aplicar.
- Educación y formación en Kubernetes: el modelo ilustra la correspondencia entre conceptos en lenguaje natural (Pod, Deployment, Service, CronJob, Namespace) y su representación YAML, con ejemplos reales incluidos en la model card.
- Automatización de plantillas en pipelines internos: integrado en un script que genere manifiestos base y los pase por `kubectl apply --dry-run=server` antes de abrir una pull request, reduce el trabajo manual en repositorios de infraestructura.
- Generación de ejemplos para pruebas de validación: los manifiestos producidos pueden alimentar conjuntos de pruebas de linters y políticas (por ejemplo, comprobar rechazo de valores inválidos como `type: Public` en un Service).
- Asistencia en entornos de laboratorio o clusters de pruebas: para crear Namespaces, CronJobs o Deployments de ejemplo en clusters efímeros donde el coste de un error es bajo y la validación previa es obligatoria.

## Benchmarks y rendimiento

Evaluación sobre 192 prompts retenidos (168 sintéticos, 24 escritos a mano), decodificación greedy, comprobación programática contra esquemas de Kubernetes 1.33 y valores solicitados, sin juez LLM.

| Metrica | Base, zero-shot | Base, 2 ejemplos | Este fine-tune |
|---|---|---|---|
| El YAML se parsea | 94,8 % | 93,2 % | 100,0 % |
| `kubeconform -strict` | 56,2 % | 55,7 % | 87,5 % |
| Todos los valores solicitados correctos | 39,6 % | 45,3 % | 59,9 % |
| Todas las comprobaciones superadas | 22,9 % | 29,7 % | 56,2 % |

Dato adicional de la model card: en peticiones formuladas como "it should live in X", el modelo base acertó el namespace 23 veces de 31 y este ajuste fino 0 de 31.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,1 GB en safetensors, por lo que se requiere memoria unificada o VRAM del orden de varios GB para cargar los pesos en precisión nativa.
- GPU recomendadas: el autor indica que se necesita un Mac con Apple silicon (M1 o posterior) y la librería `mlx-lm`; no se documentan GPU NVIDIA ni AMD.
- Cabe en hardware de consumo: sí, en equipos Apple silicon con memoria unificada suficiente para 3 GB de pesos más overhead; no se documentan requisitos para GPU de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm` (librería declarada en el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k8s-manifest-llm-1.5b | 1,5B (base Qwen2.5-1.5B-Instruct) | No disponible | Fine-tune LoRA para manifiestos Kubernetes | Apache 2.0 | Hugging Face, formato MLX |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| Alternativas especializadas en Kubernetes | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base muestra la mejora del ajuste fino en las métricas de la sección anterior. No se dispone de datos sobre otros modelos especializados en generación de manifiestos de Kubernetes.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no se debe aplicar la salida sin revisar: falla en 84 de 192 prompts de prueba.
- Puede inventar valores inválidos, como `type: Public` en un Service.
- Omite con frecuencia el namespace cuando la petición se formula como "it should live in X": 0 aciertos de 31 frente a 23 de 31 del modelo base. Se recomienda escribir "in namespace X".
- Riesgo de alucinación en nombres de campos, versiones de API y valores de configuración; toda salida debe validarse con `kubeconform -strict` o `kubectl apply --dry-run=server`.
- Solo soporta inglés; no se documentan otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no se identifican restricciones adicionales en la información disponible.
- Dependencia de MLX y Apple silicon: no se documentan pesos en formatos alternativos (GGUF, etc.) para otros entornos.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 1,5B se infiere del modelo base declarado.
- El modelo no incluye salvaguardas específicas para credenciales: la plantilla del sistema pide usar valores de marcador de posición en Secrets, pero conviene revisar manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Developer1010x/k8s-manifest-llm-1.5b
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio con código, generador de datos y evaluación: https://github.com/Developer1010x/k8s-manifest-llm
- Documentación de MLX: https://docs.astral.sh/uv/ (referenciada en la model card para la instalación con uv)
