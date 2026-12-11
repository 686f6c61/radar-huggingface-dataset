# Lewis31231/victr-libero100-ricl-pi05-nointerp-k1

## Resumen

VICTR LIBERO-100 (configuración RICL-pi0.5 sin interpolación de acciones, k=1) es un checkpoint de política para robótica desarrollado por el autor Lewis31231 en el marco del proyecto VICTR (Value-Informed In-Context Learning for Vision-Language-Action Models). Se trata de un modelo de tipo Vision-Language-Action (VLA) afinado a partir de los parámetros base oficiales de pi0.5 (pi05_base), orientado a la ejecución de tareas de manipulación en el benchmark LIBERO-100.

El modelo resuelve el problema de control robótico guiado por instrucciones en lenguaje natural y observaciones visuales, incorporando aprendizaje en contexto (in-context learning) condicionado por recuperación (retrieval) de demostraciones. Está pensado como artefacto de reproducción científica: corresponde a la Table III del artículo VICTR y se publica junto a un paquete de reproducción en GitHub con instrucciones de evaluación, corpus de recuperación y verificadores de integridad.

Es relevante para investigadores que quieran reproducir o auditar los resultados del paper, no como modelo de propósito general. El repositorio pesa 12,4 GB e incluye únicamente pesos de política (`params/`), assets y metadatos de checkpoint, sin el estado del optimizador. La model card no declara licencia, idiomas ni arquitectura explícita más allá de su origen pi0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) derivada de pi0.5 (pi05_base); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en formato Orbax sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (`params/`), con `assets/` y `_CHECKPOINT_METADATA`; integridad vía `FILES.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El checkpoint parte de la inicialización oficial `gs://openpi-assets/checkpoints/pi05_base/params` y aplica un fine-tuning completo (no LoRA) sobre la configuración `pi05_ricl_libero100_dino_k1_no_action_interpolation`. El entrenamiento usó batch global 32 durante 10.000 pasos, con horizonte de acción continuo de 10 y sin interpolación de acciones en esta variante publicada. La política incorpora un mecanismo de condicionamiento por recuperación (retrieval-conditioned), por lo que requiere un corpus de recuperación LIBERO específico que no está soportado por el OpenPI upstream sin modificaciones.

La evaluación original se realizó sobre el split seed-123 con 70 tareas de entrenamiento y 30 tareas no vistas, con 40 demos de consulta y 10 de contexto por tarea. El protocolo de rollout usó semilla 7, replanificación cada 5 pasos y 10 pasos iniciales de asentamiento. El resultado registrado es de 618/1500 rollouts exitosos (41,200 %) sobre 30 tareas no vistas con 50 estados iniciales cada una. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Control robótico guiado por instrucciones en lenguaje natural y observaciones visuales (política VLA).
- Ejecución de tareas de manipulación del benchmark LIBERO-100, incluyendo generalización a tareas no vistas en el split de evaluación.
- Aprendizaje en contexto condicionado por recuperación de demostraciones (contexto de 10 demos por tarea en el protocolo original).
- Generación de secuencias de acción continuas con horizonte de 10 pasos.
- Integración con el stack OpenPI (fork fijado) y el entorno cliente LIBERO.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de resultados del paper VICTR: ejecutar el launcher de reproducción con el corpus de recuperación LIBERO y el esquema de rollout correspondientes para verificar el 41,200 % de éxito reportado en Table III.
- Auditoría de checkpoints publicados: usar `FILES.json` y `SHA256SUMS` para verificar la integridad byte a byte de `params/`, `assets/` y metadatos antes de cualquier evaluación.
- Investigación en aprendizaje en contexto para VLA: comparar esta variante sin interpolación de acciones (k=1) frente a las otras tres publicadas por el autor para aislar el efecto de la interpolación.
- Estudio de generalización a tareas no vistas: emplear el split seed-123 (70 entrenamiento / 30 no vistas) como banco de pruebas controlado para medir transferencia.
- Base para fine-tuning posterior: al ser pesos completos de política (no adaptadores), sirve como punto de partida para ajustes en dominios de manipulación similares, siempre que se respete el fork de OpenPI fijado.
- Docencia y divulgación en robótica basada en VLA: el paquete de reproducción permite montar entornos separados (VFE, OpenPI, cliente LIBERO) y ejecutar rollouts con semillas fijas para demostraciones reproducibles.
- Integración en pipelines de evaluación automatizada: el esquema de rollout con replanificación cada 5 pasos y semilla fija facilita la comparación determinista entre checkpoints.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LIBERO-100 (30 tareas no vistas, 50 estados iniciales) | Rollouts exitosos | 618/1500 (41,200 %) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo de 12,4 GB sugiere pesos en precisión completa o mixta, pero no se detalla el desglose.
- GPU recomendadas: no especificadas; el experimento fuente se ejecutó en `gpu01` con batch 32, sin identificar el modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el stack requiere el fork de OpenPI y el cliente LIBERO, y no se documenta soporte para CUDA de consumo.
- Opciones de despliegue: fork fijado de OpenPI (`a3772bf59ab1325707c5a68a8e3a7467bf048343`) junto con el launcher de reproducción de VICTR; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la release portable tiene cobertura de regresión en CPU pero no un rerun completo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VICTR LIBERO-100 RICL-pi0.5 nointerp k=1 | no disponible | no disponible | 41,200 % en LIBERO-100 (30 tareas no vistas) | no disponible | Hugging Face (12,4 GB) |
| Otras variantes VICTR del mismo autor | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (mismo paquete de reproducción) |
| pi0.5 base (OpenPI) | no disponible | no disponible | no disponible | no disponible | Checkpoints oficiales OpenPI |

No se dispone en la información proporcionada de datos comparativos con alternativas de la misma categoría (por ejemplo, otras políticas VLA sobre LIBERO-100), por lo que la comparativa cuantitativa se limita al resultado reportado por este checkpoint.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint para reproducir el paper, no un modelo listo para producción ni para uso general.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; la ausencia de licencia es un riesgo legal relevante.
- Dependencia de un fork específico de OpenPI: los contextos personalizados no funcionan con el OpenPI upstream sin modificaciones; un `create_trained_policy` directo es insuficiente.
- Requiere corpus de recuperación LIBERO y esquema de rollout específicos; sin ellos la política no opera correctamente.
- Solo incluye `params/`, `assets/` y metadatos; no hay `train_state/`, por lo que no se puede reanudar el entrenamiento desde este artefacto.
- Resultados reportados corresponden al experimento original guardado; la release portable no tiene un rerun completo en GPU, solo cobertura de regresión en CPU.
- Evaluación limitada a LIBERO-100 simulado; los checkpoints de robot real son artefactos separados no incluidos aquí.
- Sin datos sobre sesgos, alucinación, cobertura idiomática ni robustez fuera del dominio de manipulación evaluado.
- El identificador `arxiv:2611.08698` no es verificable como referencia estándar en el momento de redactar esta ficha; conviene contrastarlo con la fuente primaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-ricl-pi05-nointerp-k1
- Paper VICTR: https://arxiv.org/abs/2611.08698
- Repositorio VICTR (commit fijado): https://github.com/ai4ce/VICTR/tree/b450303f01945fa04ad0fa06777e62a9d3dff147
- Guía de reproducción LIBERO-100: https://github.com/ai4ce/VICTR/blob/b450303f01945fa04ad0fa06777e62a9d3dff147/libero100/README.md
- Fork de OpenPI fijado: https://github.com/LewisZZZ-Zhang/openpi/tree/a3772bf59ab1325707c5a68a8e3a7467bf048343
