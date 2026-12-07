# jiajinda/so101-04-smolvla-red-block-to-target-v234

## Resumen

SmolVLA fine-tuneado sobre el brazo robótico SO-101 para la tarea de recoger un bloque rojo y depositarlo sobre una diana marcada con una X. Lo desarrolla el usuario jiajinda partiendo de `lerobot/smolvla_base`, la política vision-language-action (VLA) de LeRobot, y se entrena mediante clonación de comportamiento sobre 50 demostraciones teleoperadas repartidas en tres datasets propios (v2, v3 y v4).

El modelo combina un backbone de visión-lenguaje SmolVLM2-500M-Video-Instruct (encoder SigLIP más un transformer de texto de 16 capas, congelados) con un experto de acciones entrenable de 98,2 M de parámetros que genera chunks de 50 acciones. Del total de 450 M de parámetros solo se entrenan 99,9 M, lo que permite fine-tunear en una única A100 en poco más de media hora.

Su relevancia es doble: por un lado documenta con un detalle inusual (configuración exacta, métricas por intervalo, curvas de pérdida) el proceso de fine-tuning de SmolVLA sobre hardware asequible; por otro, la propia model card reporta que los checkpoints del directorio raíz y de `checkpoints/` **fallan en el robot real**, y que la receta alternativa (recipe C) aún no se ha probado en hardware. Es, por tanto, más un registro de experimento reproducible que una política lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLA): VLM SmolVLM2-500M-Video-Instruct congelado + experto de acciones transformer entrenable |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE); entrenables: 99,9 M |
| Longitud de contexto | no disponible (chunk de acciones de 50 pasos, 2 cámaras de 480×640) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucción en inglés: "Pick up the red block and place it on the X-marked target.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Modelo base | lerobot/smolvla_base @ 5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6 |
| Hardware de entrenamiento | 1× A100-SXM4-40GB |
| Tamaño del repositorio | 7,3 GB |

## Arquitectura y entrenamiento

La política sigue la arquitectura SmolVLA de LeRobot: un backbone visión-lenguaje SmolVLM2-500M-Video-Instruct procesa las dos cámaras del robot (frontal cenital y muñeca) junto con la instrucción textual, y un experto de acciones independiente genera un chunk de 50 acciones condicionado por el estado del robot proyectado (`state_proj`). Durante el fine-tuning se congelan el encoder SigLIP, el connector, el modelo de texto (16 capas) y la LM head (`freeze_vision_encoder=true`, `train_expert_only=true`), y solo se actualizan el experto de acciones (98,2 M) y las proyecciones de estado/acción y los MLP temporales, con `train_state_proj=true`.

Los datos son 50 episodios teleoperados (26.508 frames a 30 fps, cámaras `front` y `gripper` en 480×640 RGB) de tres datasets LeRobot fusionados con `merge_datasets`; todos los episodios se reetiquetaron con la instrucción "Pick up the red block and place it on the X-marked target.". El entrenamiento usó LeRobot 0.7.0 sin modificar, AdamW con lr 1e-4 y schedule coseno autoescalado a 10.000 updates, batch 16 en una GPU (6,04 épocas efectivas), precisión float32, sin aumentación de datos y semilla 0. Los objetivos son las acciones t…t+49 del mismo episodio, con relleno enmascarado fuera del final del episodio (4,6 % de los pasos de acción). No se reporta RLHF ni DPO: es clonación de comportamiento pura supervisada. Una receta posterior (recipe C) añade variación de instrucción, dropout de estado, aumentación de color y un split 45/5 episodios.

## Capacidades

- Generación de acciones motoras para el brazo SO-101: chunks de 50 acciones con 10 pasos de denoising por inferencia.
- Percepción visual multimodal: dos cámaras simultáneas (cenital y de muñeca) a 480×640, redimensionadas con padding a 512×512.
- Condicionamiento por instrucción en lenguaje natural (en inglés), aunque el autor reporta que los checkpoints principales apenas responden a la instrucción de entrenamiento.
- Clonación de comportamiento mono-tarea: no hay evidencia de generalización a otras tareas u objetos.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No se documentan capacidades multilingües ni modos de pensamiento (thinking).

## Casos de uso

- Investigación en clonación de comportamiento: sirve como referencia reproducible de fine-tuning de SmolVLA con configuración, métricas y curvas publicadas, útil para comparar recetas de entrenamiento.
- Manipulación pick-and-place en laboratorio: el escenario objetivo (bloque rojo sobre diana X) permite evaluar políticas VLA en un setup SO-101 de bajo coste antes de escalar a tareas más complejas.
- Estudio de fallos en políticas VLA: la documentación explícita del fallo en robot real y de la receta correctiva (recipe C) lo convierte en material didáctico sobre brechas entre pérdida de entrenamiento y comportamiento físico.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y con pesos safetensors en formato LeRobot, puede reentrenarse con nuevos datasets propios.
- Benchmarking de frameworks: comparación directa con la política π0.5 del modelo companion `so101-03-pi05-red-block-to-target-v234` sobre los mismos datos (aunque con distinto reparto de episodios).
- Docencia y divulgación en robótica: ejemplo completo de pipeline LeRobot (grabación, merge de datasets, entrenamiento, despliegue) con coste de cómputo de una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: 0,186 s/update de mediana (86 muestras/s), 4,6 GB de memoria pico y 32,6 minutos para 10.000 updates en una A100-SXM4-40GB. El resultado en robot real de los checkpoints principales (10k y 20k) es de fallo: el brazo apenas se mueve con la instrucción de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento ocupó 4,6 GB pico en una A100, por lo que la inferencia debería caber holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: A100-SXM4-40GB para entrenamiento (configuración validada); para inferencia, cualquier GPU con suficiente VRAM para los 450 M de parámetros.
- GPU de consumo: probablemente compatible con RTX 3060/4060 (8 GB) y superiores, aunque no se ha validado en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para esta política.
- Latencia y throughput: entrenamiento a 86 muestras/s y 0,186 s/update; latencia de inferencia en robot no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Datos de entrenamiento | Licencia | Estado en robot |
|---|---|---|---|---|---|
| so101-04-smolvla-red-block-to-target-v234 (este) | 450 M (99,9 M entrenables) | chunk de 50 acciones | 50 episodios, 26.508 frames | Apache 2.0 | Falla en robot real; recipe C sin probar |
| jiajinda/so101-03-pi05-red-block-to-target-v234 | no disponible | no disponible | 40 de los 50 episodios (10 held-out), inicializado de un fine-tune previo en v2 | no disponible | no disponible |
| lerobot/smolvla_base | 450 M | chunk de 50 acciones | preentrenamiento general de SmolVLA | Apache 2.0 | no aplica (modelo base) |

La comparación con π0.5 no es de igualdad de datos: ese modelo usó 40 episodios y partía de un fine-tune anterior, por lo que no permite atribuir diferencias de rendimiento solo a la arquitectura.

## Limitaciones y advertencias

- Los checkpoints del directorio raíz y de `checkpoints/` fallan en el robot real: apenas se mueven con la instrucción de entrenamiento y, con otra instrucción, el checkpoint de 2k se mueve en dirección inconsistente.
- La receta correctiva (recipe C, checkpoints 003000 y 005000) no se ha probado en el robot, por lo que su eficacia es desconocida.
- Entrenamiento mono-tarea y mono-objeto: no hay evidencia de generalización a otros bloques, posiciones o instrucciones.
- Riesgo de sobreajuste a las 50 demostraciones y a las condiciones de iluminación y cámara del setup original; sin aumentación en el run principal.
- Solo se documenta instrucción en inglés; no se reportan capacidades multilingües.
- Sin datos publicados de benchmarks ni de latencia de inferencia en robot.
- Licencia Apache 2.0 permite uso comercial, pero el estado de validación del modelo desaconseja su despliegue en producción sin reentrenamiento y validación física.
- El repositorio incluye múltiples checkpoints y recetas mezcladas (raíz, `checkpoints/`, `recipe_c/`), lo que exige seleccionar cuidadosamente el artefacto a desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiajinda/so101-04-smolvla-red-block-to-target-v234
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo companion (π0.5): https://huggingface.co/jiajinda/so101-03-pi05-red-block-to-target-v234
- Dataset v2: https://huggingface.co/datasets/jiajinda/red-block-to-target-v2
- Dataset v3: https://huggingface.co/datasets/jiajinda/red-block-to-target-v3
- Dataset v4: https://huggingface.co/datasets/jiajinda/red-block-to-target-v4
- VLM base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
