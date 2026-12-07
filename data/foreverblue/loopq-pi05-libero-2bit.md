# ForeverBlue/LoopQ-pi05-libero-2bit

## Resumen

LoopQ-pi05-libero-2bit es un checkpoint del modelo vision-language-action (VLA) π₀.₅ (pi05) de Physical Intelligence, cuantizado a 2 bits por peso mediante el metodo LoopQ descrito en el paper "Quantizing in the Loop: Drift-Aware Ultra-Low-Bit Vision-Language-Action Models" (arXiv:2611.30178). Lo publica el usuario ForeverBlue en Hugging Face, con codigo y protocolo de evaluacion en el repositorio deep-efficiency-ntu/LoopQ. El modelo resuelve el problema del coste de memoria y computo de los VLA en robotica: comprime las 414 capas lineales del backbone y del experto de accion a 2 bits, manteniendo el comportamiento del checkpoint original.

El checkpoint esta calibrado y afinado sobre el benchmark LIBERO y es compatible tambien con LIBERO-Plus. Es un reemplazo directo (drop-in) del checkpoint `pi05_libero` de openpi: se carga con la misma configuracion y los mismos scripts de evaluacion. Con 3.616.757.520 parametros totales (unos 3,6 mil millones) y un repositorio de 9,1 GB, esta pensado para investigadores que necesitan ejecutar politicas VLA en hardware con recursos limitados.

La relevancia actual es doble: por un lado, la cuantizacion a 2 bits en VLA es un paso poco explorado frente a los 4 u 8 bits habituales; por otro, el metodo LoopQ aborda el "drift" (deriva) que aparece al cuantizar modelos que se entrenan y despliegan en bucle cerrado, un fenomeno que degrada especialmente las politicas de control robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅, transformer con backbone vision-language y experto de accion; 414 capas lineales cuantizadas a 2 bits |
| Parametros totales | 3.616.757.520 (aproximadamente 3,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits por peso en todas las capas lineales del backbone y del experto de accion; pesos decodificados a BF16 en el safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 con Gemma Terms of Use para los pesos de PaliGemma (apache-2.0-and-gemma-terms) |
| Formato de pesos | safetensors (checkpoint PyTorch estandar de openpi) |

## Arquitectura y entrenamiento

El modelo parte de π₀.₅ (pi05) de Physical Intelligence, un VLA que combina un backbone vision-language (derivado de PaliGemma, segun la licencia) con un experto de accion que genera comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural. El checkpoint aplica cuantizacion post-entrenamiento de 2 bits a las 414 capas lineales del backbone y del experto de accion. Los pesos se almacenan decodificados a BF16 en el fichero `model.safetensors`, junto con las estadisticas de normalizacion y la configuracion de `pi05_libero` en `assets/` y `config.json`.

El metodo LoopQ se describe como "drift-aware": calibra y afina el modelo cuantizado teniendo en cuenta la deriva que se acumula cuando el modelo se ejecuta en bucle cerrado (las acciones generadas alimentan observaciones futuras). El checkpoint esta calibrado y afinado sobre LIBERO, y el mismo checkpoint funciona en LIBERO-Plus. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; tampoco se especifican innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia cuantizacion a 2 bits.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural (vision-language-action).
- Control de politicas en entornos de manipulacion del benchmark LIBERO y LIBERO-Plus.
- Sustitucion directa del checkpoint `pi05_libero` de openpi, con la misma API `policy.infer(observation)["actions"]`.
- Inferencia con pesos de 2 bits decodificados a BF16, lo que reduce el espacio de almacenamiento del checkpoint respecto al modelo original.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo ejecuta politicas de control, no agentes conversacionales.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision integrada en la arquitectura VLA; no se documentan otras.

## Casos de uso

- Investigacion en cuantizacion de VLA: permite reproducir y extender los experimentos del paper LoopQ comparando el rendimiento a 2 bits frente al checkpoint original de pi05 en LIBERO.
- Evaluacion en robotica de manipulacion: se usa con los scripts de evaluacion de LIBERO y LIBERO-Plus de openpi para medir tasas de exito en tareas de pick-and-place, apilamiento y apertura de cajones.
- Despliegue en hardware con memoria limitada: al almacenar los pesos a 2 bits (decodificados a BF16 en carga), el checkpoint de 9,1 GB facilita probar politicas VLA en estaciones con menos VRAM que las necesarias para el modelo completo.
- Base para fine-tuning en dominios robotico especificos: al ser un checkpoint openpi estandar, se puede partir de el para adaptar la politica a nuevas tareas o entornos con el pipeline de entrenamiento de openpi.
- Docencia y divulgacion: sirve como ejemplo reproducible de cuantizacion extrema en modelos de accion, con codigo y resultados por episodio publicados en el repositorio LoopQ.
- Comparativas de metodos de cuantizacion: util como linea base de 2 bits frente a alternativas de 4 u 8 bits en estudios de compresion de VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2611.30178) y al repositorio de GitHub para el protocolo de evaluacion y los resultados por episodio, pero no incluye cifras concretas de LIBERO ni LIBERO-Plus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 9,1 GB y los pesos se decodifican a BF16, por lo que la huella en memoria al cargar el modelo es del orden de los 7-8 GB de pesos mas el coste de activaciones y del backbone visual; se recomienda al menos 16 GB de VRAM para margen.
- GPU recomendadas: no especificadas por el autor; por tamano, cabria en RTX 4090 (24 GB), A100 (40/80 GB) y H100.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y, con margen ajustado, en GPUs de 16 GB; no confirmado por el autor.
- Opciones de despliegue: openpi (PyTorch) mediante `policy_config.create_trained_policy`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopQ-pi05-libero-2bit | 3,6 mil millones | no disponible | 2 bits (414 capas lineales) | Apache 2.0 + Gemma Terms | Hugging Face (64 descargas) |
| pi05_libero (openpi) | no disponible en la informacion | no disponible | BF16 (sin cuantizar) | Apache 2.0 + Gemma Terms | GitHub Physical-Intelligence/openpi |
| Otros VLA cuantizados a 4/8 bits | no disponible | no disponible | 4 u 8 bits | no disponible | no disponible |

La comparacion directa mas relevante es con el checkpoint original `pi05_libero`, del que este modelo es reemplazo directo; no se dispone de cifras de rendimiento comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits puede degradar la precision de las acciones generadas; el paper aborda el drift, pero no se aportan cifras de degradacion en la model card.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero el modelo puede generar acciones incorrectas o inseguras en entornos fisicos; requiere supervision en despliegues reales.
- Limitaciones de contexto e idioma: no documentadas; la model card no especifica ventana de contexto ni idiomas.
- Restricciones de licencia: Apache 2.0 con Gemma Terms of Use para los pesos de PaliGemma; el uso comercial esta sujeto a ambas licencias y conviene revisar el enlace de licencia de openpi.
- El checkpoint esta calibrado y afinado sobre LIBERO; su generalizacion a otros entornos roboticos no esta garantizada.
- Dependencia del ecosistema openpi: la carga y evaluacion requieren la libreria openpi y su configuracion `pi05_libero`.
- Repositorio con pocas descargas (64) y un solo like: poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/ForeverBlue/LoopQ-pi05-libero-2bit
- Paper: https://arxiv.org/abs/2611.30178
- Codigo, evaluacion y resultados por episodio: https://github.com/deep-efficiency-ntu/LoopQ
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Licencia de openpi: https://github.com/Physical-Intelligence/openpi/blob/main/LICENSE
