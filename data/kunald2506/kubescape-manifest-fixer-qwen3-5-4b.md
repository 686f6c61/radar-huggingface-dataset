# kunald2506/kubescape-manifest-fixer-qwen3.5-4b

## Resumen

Kubescape Manifest Fixer es un adaptador LoRA (PEFT) entrenado sobre el modelo causal Qwen3.5-4B, desarrollado por Kunal Dadlani, que corrige hallazgos de seguridad de Kubescape en manifiestos de cargas de trabajo de Kubernetes. El adaptador recibe un manifiesto mal configurado junto con los hallazgos del escáner (ID de control, nombre, severidad y rutas de corrección) y devuelve el manifiesto corregido como YAML sin explicaciones ni bloques de código.

El adaptador se distribuye como pesos PEFT en `adapter_model.safetensors` (0,1 GB) y debe cargarse sobre el modelo base Qwen/Qwen3.5-4B. Se entrenó con 25.729 pares prompt/completado verificados con Kubescape v4.0.21, cubriendo 17 controles concretos. Su relevancia radica en que automatiza la remediación de configuraciones inseguras en pipelines de seguridad de Kubernetes, con una evaluación reproducible frente al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForConditionalGeneration) con adaptador LoRA; rango 16, alpha 32, dropout 0,0, modulos objetivo o_proj, up_proj, q_proj, gate_proj, down_proj, k_proj, v_proj |
| Parametros totales | No disponible (adaptador LoRA de 0,1 GB sobre modelo base de ~4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Evaluado con Q4_K_M (GGUF) y LoRA en f16; no se documentan otros |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base Qwen/Qwen3.5-4B); la exportación de entrenamiento no registra licencia y el `adapter_config.json` referencia togethercomputer/Qwen3.5-4B, cuya licencia no se pudo verificar |
| Formato de pesos | safetensors (PEFT); evaluado tambien como GGUF Q4_K_M + LoRA GGUF f16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) de Qwen3.5-4B, con `task_type: CAUSAL_LM` y sin sesgo. El entrenamiento usó 1 época, 272 pasos, batch size 1, learning rate pico de 1e-05 y evaluaciones cada 54 pasos. La pérdida de evaluación descendió de 0,00548 en el paso 56 a 0,00104 en el paso 272. No se registran hardware, precisión de entrenamiento ni duración.

El conjunto de datos (`dataset-v2/train_prompt_completion.jsonl`, 25.729 filas, SHA256 `aff375d6...`) combina 13.101 filas procedentes de fixtures de la regolibrary de Kubescape y 12.628 de manifiestos reales con licencia abierta. Los pares se clasifican en regresión (19.347), corrección parcial (5.041) y corrección completa (1.341). Cada par se verificó con Kubescape v4.0.21: la salida debe parsearse como un único YAML de carga de trabajo, conservar `kind`, `metadata.name`, nombres de contenedores e imágenes, no fallar en los controles objetivo, no introducir fallos nuevos y diferir de la entrada. Los conjuntos de evaluación proceden de fuentes retenidas sin solapamiento estructural con las de entrenamiento.

## Capacidades

- Generación de manifiestos YAML corregidos a partir de un manifiesto y sus hallazgos de Kubescape.
- Cobertura de 17 controles: C-0004, C-0013, C-0016, C-0017, C-0018, C-0034, C-0038, C-0041, C-0044, C-0045, C-0046, C-0048, C-0050, C-0055, C-0056, C-0057 y C-0075.
- Salida estricta en YAML crudo, sin explicaciones ni bloques de código, guiada por un prompt de sistema específico.
- Preservación de identidad de la carga de trabajo: tipo, nombre, contenedores e imágenes.
- Modo de pensamiento desactivado en la evaluación (`enable_thinking: false`), con decodificación determinista (temperatura 0, top_k 1, max_tokens 4096).
- Soporte de tool calling, agentes, visión, audio o capacidades multilingües: no disponible.

## Casos de uso

- Remediación automática en pipelines de CI/CD: el adaptador recibe el manifiesto y la salida JSON de Kubescape y devuelve un YAML corregido que puede revisarse y reescanearse antes de aplicarse, evitando despliegues con configuraciones inseguras.
- Revisión previa de pull requests: integrar el adaptador en un bot que comente la versión corregida del manifiesto cuando Kubescape detecte alguno de los 17 controles cubiertos.
- Migración de manifiestos heredados: corregir de forma masiva configuraciones antiguas (por ejemplo, ausencia de `securityContext` o límites de recursos) antes de adoptar políticas de admisión más estrictas.
- Formación y auditoría de seguridad: generar propuestas de corrección explicables a partir de los hallazgos del escáner para que un ingeniero compare la versión original y la corregida.
- Endurecimiento de plantillas de Helm o Kustomize: usar las salidas como referencia para actualizar plantillas base que se despliegan en múltiples entornos.
- Evaluación de reglas de Kubescape: comprobar cómo se traducen los hallazgos en cambios concretos de YAML y detectar controles cuyo arreglo automático resulta ambiguo.
- Preprocesado para revisión humana: filtrar y priorizar hallazgos en un panel interno antes de que un equipo de plataforma aplique los cambios.

## Benchmarks y rendimiento

La model card describe el protocolo de evaluación (llama.cpp build 13304, commit 2dbf557c4, en CPU; modelo Q4_K_M con y sin LoRA; 300 filas de fixtures retenidos y 300 de manifiestos reales retenidos; métricas `yaml_valid`, `workload_kept` y `targets`), pero no incluye los valores numéricos de esas métricas en la información disponible.

| Conjunto | Metrica | Base sin ajustar | Adaptador LoRA |
|---|---|---|---|
| eval_set (fixtures, 300 filas) | yaml_valid | no disponible | no disponible |
| eval_set (fixtures, 300 filas) | workload_kept | no disponible | no disponible |
| eval_set (fixtures, 300 filas) | targets | no disponible | no disponible |
| eval_real (manifiestos reales, 300 filas) | yaml_valid | no disponible | no disponible |
| eval_real (manifiestos reales, 300 filas) | workload_kept | no disponible | no disponible |
| eval_real (manifiestos reales, 300 filas) | targets | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del modelo base (~4B) y la cuantización Q4_K_M empleada en la evaluación, el despliegue es viable en GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; la evaluación se realizó en CPU con llama.cpp.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el uso de Q4_K_M en GGUF sugiere que cabe en tarjetas de gama media-alta, pero no hay datos publicados.
- Opciones de despliegue: llama.cpp (llama-server, build 13304) con el GGUF Q4_K_M y el LoRA en f16; PEFT sobre Qwen/Qwen3.5-4B para cargas en PyTorch. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación usó 4 workers en CPU con temperatura 0 y top_k 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kubescape Manifest Fixer (LoRA sobre Qwen3.5-4B) | Adaptador 0,1 GB sobre base ~4B | No disponible | Corrección de manifiestos Kubernetes con 17 controles Kubescape | Apache-2.0 (base); licencia del adaptador no registrada | Hugging Face, 22 descargas |
| Qwen/Qwen3.5-4B sin ajustar | ~4B | No disponible | Modelo causal generalista | Apache-2.0 | Hugging Face |
| togethercomputer/Qwen3.5-4B | ~4B | No disponible | Base referenciada en `adapter_config.json` | No verificada | No verificada |

No se dispone de datos de benchmarks comparativos con otros adaptadores especializados en seguridad de Kubernetes.

## Limitaciones y advertencias

- El scorer solo comprueba que Kubescape pase y que se conserven `kind`, `metadata.name`, nombres de contenedores e imágenes; no verifica el comportamiento en tiempo de ejecución de la aplicación.
- No debe aplicarse sin revisión en cargas cuyo funcionamiento dependa de los ajustes que Kubescape marca como problemáticos.
- Solo cubre los 17 controles enumerados; otros controles quedan fuera del alcance.
- No está pensado para manifiestos multi-documento que dependan de contexto entre documentos.
- Riesgo de alucinación en YAML no documentado explícitamente, pero la salida debe validarse siempre con Kubescape antes de aplicarse.
- La licencia del adaptador no está registrada en la exportación de entrenamiento; el `adapter_config.json` apunta a togethercomputer/Qwen3.5-4B, cuya licencia no se pudo verificar, lo que introduce incertidumbre para uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- La evaluación se realizó en CPU con cuantización Q4_K_M y decodificación determinista; el rendimiento en otros entornos o con otras cuantizaciones no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kunald2506/kubescape-manifest-fixer-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Kubescape (escáner v4.0.21): no disponible en la información proporcionada
- Paper, blog o demo: no disponible
