# infosecn1nja/soc-triage-nemotron-bolt-e4b-lora-peft

## Resumen

El modelo `infosecn1nja/soc-triage-nemotron-bolt-e4b-lora-peft` es un adaptador LoRA (PEFT) publicado por el usuario infosecn1nja, diseñado para el triaje de alertas en centros de operaciones de seguridad (SOC, Security Operations Center). No se trata de un modelo completo, sino de un adaptador de bajo rango que se aplica sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un transformer de la familia Nemotron de NVIDIA.

El adaptador se ha convertido desde un formato MLX (Apple Silicon) a safetensors para su uso con los motores de inferencia vLLM y SGLang, lo que indica que el objetivo es el despliegue en producción sobre GPUs. El rango es 8 y el alpha 160 (equivalente a un scale de 20 en MLX), con módulos objetivo que incluyen proyecciones de atención y MLP, además de compuertas y proyecciones específicas de la arquitectura del modelo base.

La relevancia de esta ficha es limitada: el repositorio tiene 7 descargas y 0 likes, no incluye datos de entrenamiento, benchmarks ni documentación sobre el dataset utilizado. Se trata de un artefacto experimental de un autor individual, no de un modelo de referencia. La información disponible se limita a los metadatos de Hugging Face y a la model card, que únicamente describe los parámetros del adaptador y el comando de despliegue en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (modelo base Nemotron-3.5-Bolt-E4B) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base es E4B, sin cifra exacta publicada) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (heredada del modelo base, sin dato publicado) |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors en BF16; el base admite cuantización pero no se especifica) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | safetensors (PEFT LoRA) |
| Rango LoRA | 8 |
| Alpha LoRA | 160 (scale MLX 20 × rank 8) |
| Módulos objetivo | down_proj, gate_proj, o_proj, per_layer_input_gate, per_layer_projection, q_proj, up_proj |
| Librería | peft |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 160 aplicado sobre siete tipos de módulos del modelo base: las proyecciones de atención (`q_proj`, `o_proj`), las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) y dos módulos específicos de la arquitectura Nemotron (`per_layer_input_gate`, `per_layer_projection`). El alpha elevado respecto al rango (ratio 20) sugiere un ajuste agresivo de los pesos, típico de entrenamientos cortos o de adaptaciones de comportamiento muy dirigidas.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si se aplicaron técnicas de RLHF o DPO. La model card indica únicamente que el adaptador se convirtió desde `outputs/lora-pilot/adapters.safetensors` en formato MLX, lo que apunta a un entrenamiento piloto realizado en Apple Silicon y posteriormente exportado para inferencia en GPU. No se documenta ninguna innovación técnica adicional más allá de la conversión de formato MLX a safetensors para vLLM/SGLang.

## Capacidades

- Generación de texto orientada al triaje de alertas de seguridad (clasificación y priorización de alertas SOC).
- Formato de adaptador PEFT compatible con vLLM y SGLang mediante `--enable-lora`.
- Especialización declarada en security-operations, soc y alert-triage según los tags del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Triaje automatizado de alertas SOC: el adaptador se aplica sobre el modelo base para clasificar y priorizar alertas de seguridad entrantes, reduciendo la carga manual del analista de nivel 1. Es adecuado por su especialización declarada en alert-triage.
- Enriquecimiento de tickets de seguridad: integrado en un pipeline que recibe alertas de un SIEM y genera una evaluación inicial (severidad, categoría, siguiente paso), usando el adaptador sobre vLLM para servir múltiples peticiones concurrentes.
- Despliegue en infraestructura existente con vLLM: al ser un LoRA de rango 8, se puede cargar junto al modelo base en el mismo servidor vLLM mediante `--lora-modules`, sin duplicar los pesos del base y permitiendo alternar entre el modelo original y el adaptador.
- Pruebas de concepto en Apple Silicon: el adaptador se entrenó originalmente en MLX, por lo que puede reutilizarse en flujos de experimentación en Mac antes de exportarlo a GPU, útil para equipos que prototipan en local.
- Evaluación comparativa de adaptadores de seguridad: sirve como artefacto de referencia para comparar el comportamiento del modelo base frente al ajustado en tareas de triaje, midiendo si el LoRA mejora la clasificación de alertas.
- Integración en SGLang para serving de baja latencia: la compatibilidad declarada con SGLang permite desplegarlo en entornos que ya usan ese motor para cargas de trabajo de generación de texto con adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa un espacio mínimo (el repositorio reporta 0.0 GB), pero requiere cargar el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` en memoria.
- VRAM estimada para inferencia: no disponible, al no publicarse el número exacto de parámetros del modelo base. Al ser un modelo etiquetado como E4B en BF16, se espera que requiera una GPU con suficiente memoria para pesos en BF16 más caché KV, pero no se dispone de cifra concreta.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del base, es probable que requiera GPUs de datacenter (A100, H100) o GPUs consumer de gama alta, pero no se confirma.
- ¿Cabe en consumer GPU?: no disponible.
- Opciones de despliegue: vLLM (`--enable-lora --max-lora-rank 8 --lora-modules soc-triage=...`) y SGLang, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables de triaje SOC sobre la misma familia de modelos base, ni se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no documenta el dataset de entrenamiento, el proceso de anotación ni la metodología de evaluación, por lo que no es posible validar la calidad del ajuste.
- Es un adaptador experimental de un autor individual, con 7 descargas y 0 likes: no hay evidencia de uso en producción ni validación por terceros.
- Solo soporta inglés; no se declara soporte multilingüe.
- Riesgo de alucinación inherente al modelo base, no evaluado para este adaptador en el dominio de seguridad.
- La licencia OpenMDW 1.1 (license: other) debe revisarse antes de uso comercial; no se garantiza compatibilidad con todos los entornos corporativos.
- El alpha de 160 sobre rango 8 puede producir un ajuste muy agresivo que degrade el comportamiento general del modelo base fuera del dominio de triaje.
- No se especifica la longitud de contexto efectiva del adaptador ni si el entrenamiento respetó la ventana completa del base.
- Al ser un LoRA, cualquier limitación del modelo base (sesgos, idioma, contexto) se hereda directamente.

## Enlaces

- Hugging Face: https://huggingface.co/infosecn1nja/soc-triage-nemotron-bolt-e4b-lora-peft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
