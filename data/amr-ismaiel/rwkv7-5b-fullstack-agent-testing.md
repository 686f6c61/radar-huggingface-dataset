# amr-ismaiel/rwkv7-5b-fullstack-agent-testing

## Resumen

Este repositorio no contiene un modelo entrenado listo para uso, sino un artefacto de preservación de un pipeline de entrenamiento para RWKV-7 G1l 2.9B orientado a un agente full-stack. Lo publica el usuario amr-ismaiel en Hugging Face y su función es conservar el código fuente parcheado de RWKV-PEFT, las dependencias de runtime (FLA y RWKV-FLA), el checkpoint base oficial, los arrays de tokens de entrenamiento y validación, y un adaptador LoRA de un solo paso usado como prueba de humo. El tamaño del repositorio es de 8,8 GB.

El modelo base es RWKV-7 G1l 2.9B, un checkpoint con arquitectura RWKV-7 x070 de 32 capas y dimensión de embedding 2560, vocabulario de 65536 tokens y una longitud de contexto declarada de 34304 tokens en el nombre del fichero. La configuración de entrenamiento documentada usa contexto de 4096, precisión FP16 y LoRA con rango 32, alpha 64 y dropout 0,05, pensada para ejecutarse en 2 GPU NVIDIA T4 con micro-batch 1 y acumulación de gradiente 16.

Su relevancia es de tipo ingenieril más que de modelado: documenta con detalle los parches aplicados al pipeline (DDP, reanudación de checkpoints, guardado atómico, restauración de estados de RNG y GradScaler) y advierte explícitamente de que el adaptador incluido es una validación de ciclo de vida de un paso, no un modelo entrenado en producción. El entrenamiento completo aún no se ha ejecutado y la restauración limpia del entorno está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 x070 (modelo base RWKV-7 G1l 2.9B) |
| Parametros totales | no disponible (el nombre del checkpoint base indica 2.9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 34304 tokens en el checkpoint base; 4096 en la configuración de entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el repositorio advierte que los componentes pueden tener licencias distintas) |
| Formato de pesos | safetensors (tag del repo) y checkpoint base en `.pth`; adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es RWKV-7 x070, una familia de modelos recurrentes con formulación de atención lineal que se ejecuta mediante el operador FLA. La configuración verificada del modelo base indica 32 capas, dimensión de embedding 2560, vocabulario de 65536 tokens y tamaño de cabeza de atención de 64. El entrenamiento documentado se realiza en FP16 con PEFT mediante LoRA de rango 32, alpha 64 y dropout 0,05, con gradient checkpointing activado y acumulación de gradiente de 16 sobre micro-batch de 1 en 2 GPU T4.

El pipeline incorpora seis parches propios: sustitución de DeepSpeed Stage 1 por la estrategia DDP de Lightning, activación de CUDA FusedAdam en la ruta DDP, orden determinista del dataloader para preservar la posición de reanudación, checkpoints solo de adaptador para evitar guardar el modelo base completo, guardado y restauración de optimizador, GradScaler de FP16 y estados de RNG por rango, escritura atómica del estado de checkpoint y validación de reanudación comprobando la consistencia entre el paso del optimizador y el cursor de muestras. El dataset se almacena como arrays NumPy con IDs de token en uint16 y máscaras de ignorado en uint8.

## Capacidades

- No hay evidencia de capacidades verificadas de generación, razonamiento, código o matemáticas en este repositorio: el adaptador incluido es una prueba de un solo paso.
- El nombre del repositorio sugiere un objetivo de agente full-stack, pero no se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá del propósito declarado en el nombre.
- No se documentan capacidades multilingües.
- No se documentan capacidades especiales (modo thinking, visión, audio).
- El modelo base RWKV-7 G1l 2.9B, por su familia arquitectónica, es un modelo de lenguaje, pero sus capacidades concretas no están descritas en la información disponible.

## Casos de uso

- Reproducción de pipelines de entrenamiento RWKV-7: el repositorio conserva el código fuente parcheado, los parches verificados por SHA-256 y el manifiesto de procedencia, lo que permite reconstruir el entorno de entrenamiento en una máquina limpia (con la salvedad de que esa restauración aún no se ha validado).
- Desarrollo de agentes sobre RWKV-7: el checkpoint base de 2.9B con contexto declarado de 34304 tokens sirve como punto de partida para ajuste fino orientado a tareas de agente, aunque el ajuste fino aún no se ha completado.
- Investigación en reanudación de entrenamientos distribuidos: los parches de DDP y resume manager documentan un patrón concreto para guardar y restaurar optimizador, GradScaler y estados de RNG por rango, reutilizable en otros proyectos Lightning.
- Auditoría de procedencia de artefactos: el manifiesto standalone y los hashes de los parches permiten verificar la integridad de los componentes antes de reutilizarlos en un entorno de producción.
- Ajuste fino con LoRA en hardware modesto: la configuración de 2 GPU T4 con micro-batch 1 y acumulación 16 es un punto de referencia para experimentos de bajo presupuesto sobre modelos de ~3B.
- Validación de ciclos de vida de entrenamiento: el adaptador de un paso con 192 tensores LoRA-B sirve como test de humo para comprobar que el pipeline produce pérdidas finitas y gradientes no nulos antes de lanzar un entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint base es de aproximadamente 2.9B parámetros, lo que en FP16 implicaría del orden de 6 GB solo en pesos, pero no se confirma en el repositorio.
- GPU recomendadas para entrenamiento: 2 NVIDIA T4 según la configuración verificada.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.
- Nota de entorno: las extensiones CUDA/FLA compiladas pueden requerir un compilador, runtime de CUDA y arquitectura de GPU compatibles; la restauración en máquina limpia está pendiente.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y este repositorio es un artefacto de entrenamiento más que un modelo desplegable, por lo que una comparativa directa con alternativas de la misma categoría no está justificada con los datos disponibles.

## Limitaciones y advertencias

- El adaptador incluido (`adapters/lightning-smoke-step-1/`) es una validación de un solo paso, no un modelo entrenado ni listo para producción.
- El entrenamiento completo no se ha ejecutado; la configuración de lanzamiento en producción y la estrategia multi-GPU deben confirmarse antes de una ejecución real.
- La restauración limpia e independiente del entorno está pendiente; las extensiones CUDA/FLA compiladas pueden no reconstruirse sin el compilador y runtime adecuados.
- No se debe reinstalar ni recompilar los paquetes FLA parcheados dentro del runtime de entrenamiento actualmente funcional.
- La licencia no está establecida de forma única: el checkpoint base, el código upstream, FLA y RWKV-FLA pueden tener términos distintos, y la presencia del fichero LICENSE upstream no unifica la licencia del repositorio combinado.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- El uso comercial queda condicionado a la verificación individual de las licencias de cada componente.
- El repositorio tiene 0 descargas y 0 likes, y no se ha validado de forma independiente; trátese como material de investigación en curso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amr-ismaiel/rwkv7-5b-fullstack-agent-testing
- Commit del parche `pipeline/train_session.py`: https://huggingface.co/amr-ismaiel/rwkv7-5b-fullstack-agent-testing/commit/23abbc8bf3aa0f58b74a4681321a06caeb6610c3
- Commit del parche `pipeline/resume_manager.py`: https://huggingface.co/amr-ismaiel/rwkv7-5b-fullstack-agent-testing/commit/c3ef78dc05b0fcedc2a9d1d313c7d0fd9852ff07
- Commit del parche `rwkvt/lightning_train/trainer.py`: https://huggingface.co/amr-ismaiel/rwkv7-5b-fullstack-agent-testing/commit/1e44b7f8df3218e375af6940f11b05ada50eff75
- Commit del parche `rwkvt/lightning_train/light_rwkv.py`: https://huggingface.co/amr-ismaiel/rwkv7-5b-fullstack-agent-testing/commit/87ec33798e09c99fc6bf9a7c067d13872384aa04
- Commit del parche `rwkvt/dataset/datamodule.py`: https://huggingface.co/amr-ismaiel/rwkv7-5b-fullstack-agent-testing/commit/b17792602dbe88ce6c7f2521c9d98389f8351186
- Commit del parche `pipeline/runtime_patches/rwkvt/lightning_train/trainer.py`: https://huggingface.co/amr-ismaiel/rwkv7-5b-fullstack-agent-testing/commit/4fef48c1baa9ef1bb37cac3f0c0f5fba2c04f4dd
