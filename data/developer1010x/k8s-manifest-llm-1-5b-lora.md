# Developer1010x/k8s-manifest-llm-1.5b-lora

## Resumen

`k8s-manifest-llm-1.5b-lora` es un adaptador LoRA publicado por el usuario Developer1010x sobre el modelo base Qwen2.5-1.5B-Instruct. Su proposito es convertir peticiones en lenguaje natural (en ingles) en manifiestos de Kubernetes escritos en YAML, orientados a las APIs estables de Kubernetes v1.33. No se trata de un modelo entrenado desde cero, sino de un ajuste fino sobre el modelo de Qwen de 1.500 millones de parametros.

El adaptador, de aproximadamente 35 MB, se distribuye en formato MLX y esta pensado para ejecutarse en Macs con Apple Silicon (M1 o superior) mediante `mlx-lm`. El modelo base se descarga por separado desde Qwen (unos 2,9 GB). La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

La relevancia de esta ficha radica en que el propio autor publica una evaluacion muy transparente y honesta: el ajuste mejora sustancialmente la conformidad con los esquemas de Kubernetes (87,5% en `kubeconform -strict` frente al 56,2% del base) y la validez sintactica del YAML (100%), pero sigue fallando 84 de las 192 pruebas y tiene un fallo sistematico grave con el namespace, por lo que nunca debe aplicarse sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA; inferencia en formato MLX |
| Parametros totales | Aproximadamente 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA pesa unos 35 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se distribuye en MLX; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA en el repositorio; el modelo base se descarga aparte, ~2,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino tipo LoRA de Qwen2.5-1.5B-Instruct. La arquitectura subyacente es la de un transformer decoder-only de Qwen2.5, con aproximadamente 1.500 millones de parametros, que se mantiene congelado; solo se entrena un conjunto de pesos de bajo rango (LoRA) que modifica el comportamiento del modelo base. El adaptador resultante ocupa unos 35 MB, frente a los ~2,9 GB del modelo base completo.

El entrenamiento se realizo con 2.240 ejemplos resueltos de tareas de Kubernetes, segun indica la model card. La evaluacion se hace sobre 192 prompts retenidos (168 sinteticos y 24 escritos a mano), con decodificacion greedy y comprobacion programatica contra los esquemas de Kubernetes 1.33 y frente a los valores solicitados, sin juez LLM. El autor indica que los datos y el generador estan disponibles en un repositorio de GitHub. No se documentan detalles sobre tecnicas de RLHF, DPO ni sobre el regimen de entrenamiento (tasa de aprendizaje, epochs, rango de LoRA, etc.).

## Capacidades

- Generacion de texto en ingles orientada a la produccion de manifiestos YAML validos para Kubernetes v1.33.
- Conversacion con plantilla de chat (se usa el `apply_chat_template` del tokenizador de Qwen), con un prompt de sistema recomendado que instruye al modelo a devolver solo YAML.
- Generacion de recursos de Kubernetes como Deployment, Service, HorizontalPodAutoscaler, CronJob, Namespace y Secret (con valores de marcador de posicion), entre otros.
- Separacion de multiples recursos mediante el separador YAML `---`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Generacion de borradores de manifiestos de Kubernetes para desarrolladores: dado un requerimiento en ingles ("Create a Deployment named chai-shop in namespace bengaluru with 3 replicas of nginx:1.27"), el modelo produce YAML que despues se valida con `kubeconform -strict` y `kubectl apply --dry-run=server`. Es util por la alta validez sintactica (100% de YAML parseable) aunque la conformidad estricta es del 87,5%.
- Prototipado rapido de configuraciones de scaling: el modelo genera HorizontalPodAutoscalers a partir de descripciones de minimo/maximo de replicas y umbral de CPU, como se muestra en el ejemplo del prompt "tatkal-hpa".
- Asistencia en la redaccion de plantillas para equipos de plataforma: util como primer borrador antes de revision humana, especialmente para recursos repetitivos (Deployments, Services, Namespaces).
- Aprendizaje y documentacion: el modelo sirve para generar ejemplos de manifiestos didacticos en entornos formativos de Kubernetes, siempre con validacion posterior.
- Generacion de CronJobs y tareas programadas a partir de lenguaje natural, para prototipos de automatizacion en clústeres de pruebas.
- Integracion en un pipeline de CI/CD como generador de borradores que se validan automaticamente: el YAML generado se pasa por `kubeconform -strict` y un linter antes de admitirse; el fallo se captura en el pipeline.

## Benchmarks y rendimiento

Evaluacion sobre 192 prompts retenidos (168 sinteticos, 24 escritos a mano), decodificacion greedy, comprobacion programatica contra esquemas de Kubernetes 1.33, sin juez LLM.

| Metrica | Base zero-shot | Base con 2 ejemplos | Este fine-tune |
|---|---|---|---|
| YAML parseable | 94,8% | 93,2% | 100,0% |
| `kubeconform -strict` | 56,2% | 55,7% | 87,5% |
| Todos los valores solicitados correctos | 39,6% | 45,3% | 59,9% |
| Todas las comprobaciones superadas | 22,9% | 29,7% | 56,2% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio para inferencia: aproximadamente 3 GB para el modelo base Qwen2.5-1.5B-Instruct en formato MLX mas unos 35 MB del adaptador. El primer arranque descarga unos 3 GB.
- Plataforma soportada: obligatoriamente Apple Silicon (M1 o superior), ya que el adaptador esta en formato MLX y la model card indica `uv` + `mlx-lm`.
- GPU recomendadas: no se documentan; el flujo oficial es en Mac con Apple Silicon. El modelo base, teoricamente, podria ejecutarse en GPUs con >=3-4 GB de memoria mediante otras herramientas, pero no es el flujo soportado por este adaptador.
- Cabe en GPUs consumer: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada (recomendable 16 GB). En GPU NVIDIA consumer (RTX 3060 o superior), solo si se reexporta el adaptador a otro formato, lo cual no documenta el autor.
- Opciones de despliegue documentadas: `mlx-lm` en Apple Silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Developer1010x/k8s-manifest-llm-1.5b-lora (este) | ~1,5B (base Qwen2.5) + LoRA 35 MB | No disponible | Generacion de manifiestos K8s en YAML | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | ~1,5B | No disponible | Chat/generacion general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | No disponible | Codigo general | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-1.5B-Instruct es la referencia directa: el adaptador mejora su conformidad con Kubernetes (87,5% vs 56,2%) a cambio de especializarse y perder generalidad fuera de ese dominio. No se dispone de datos comparativos frente a otros modelos especializados en generacion de manifiestos de Kubernetes.

## Limitaciones y advertencias

- **Namespace**: el adaptador falla sistematicamente cuando la peticion usa formulaciones del tipo "it should live in X". El base acerto 23 de 31 veces; el adaptador, 0 de 31. El autor recomienda escribir "in namespace X" de forma explicita.
- **Tasa de fallo**: falla 84 de las 192 prompts de prueba. Puede inventar valores invalidos, por ejemplo `type: Public` en un Service.
- **Validacion obligatoria**: el autor insiste en validar con `kubeconform -strict` o `kubectl apply --dry-run=server` antes de aplicar cualquier manifiesto, y en revisarlo manualmente.
- **Idioma**: solo ingles; no hay soporte documentado de castellano ni otros idiomas.
- **Dominio muy restringido**: especializado en Kubernetes v1.33; no es fiable para otra tematica.
- **Plataforma**: requiere Apple Silicon y `mlx-lm`; no hay flujo oficial para Linux/GPU.
- **Contexto**: longitud de contexto no documentada, lo que impide planificar prompts largos.
- **Secretos**: el prompt de sistema recomendado instruye a usar marcadores de posicion y nunca credenciales reales; debe respetarse para evitar filtración de secretos.
- **Popularidad**: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion por parte de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Developer1010x/k8s-manifest-llm-1.5b-lora
- Repositorio GitHub (codigo, generador de datos, evaluacion): https://github.com/Developer1010x/k8s-manifest-llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
