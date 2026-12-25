# jasonzhango/OpenHumaniom-base

## Resumen

OpenHumaniom-base es un modelo fundacional preentrenado para el aprendizaje de políticas robóticas (robot policies), desarrollado por el equipo de Logos Intelligence (autor del repositorio en Hugging Face: jasonzhango). Combina lenguaje, vistas de cámara y estado del robot para predecir video futuro y acciones futuras, sirviendo como base común para tareas de locomoción de cuerpo completo, manipulación diestra y control bimanual. No es un modelo listo para desplegar: es un checkpoint base pensado para fine-tuning en robots concretos.

Arquitecturalmente es un modelo híbrido visión-lenguaje-acción con un codificador de visión-lenguaje basado en Qwen3.5 y un generador de video y acciones con 28 capas transformer LTX y dos expertos paralelos de acción. En total suma aproximadamente 5.580 millones de parámetros en pesos (11,2 GB del repositorio, un único archivo SafeTensors en BF16). No se especifica la longitud de contexto, los idiomas ni cuantizaciones disponibles.

Su relevancia actual radica en que propone una representación base compartida de acciones (289 canales por paso: 218 de manipulación y 71 de movimiento) y de estado (358 canales), con proyecciones de salida inicializadas a cero, de modo que cualquier receta de fine-tuning puede adaptar el modelo a un robot objetivo. Es un modelo recién publicado (25 de diciembre de 2026) y con 0 descargas en el momento de la consulta, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida visión-lenguaje-acción: codificador Qwen3.5 (24 capas de lenguaje) + generador de video y acción LTX (28 capas transformer + 2 expertos paralelos de acción) + 24 puentes de condicionamiento |
| Parámetros totales | 5.580.630.738 (≈5,58 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (weights publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (un único archivo, ≈11,16 GB en BF16) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de visión-lenguaje basado en Qwen3.5 (con 24 capas de lenguaje) que produce estados a partir de la instrucción, las imágenes de cámara y el estado del robot, y un generador de video y acción compuesto por 28 capas transformer de tipo LTX con dos expertos paralelos para acción. La conexión entre ambos se realiza mediante 24 «puentes» que proyectan los estados del codificador dentro de las capas de atención del generador. La representación base de acción tiene 289 canales por paso (218 de manipulación y 71 de movimiento) y la entrada base de estado tiene 358 canales. Las proyecciones de salida del generador arrancan en cero, lo que impide emitir acciones calibradas sin fine-tuning.

No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento ni la composición del dataset. Tampoco se indica si hubo RLHF, DPO u otras fases de alineamiento. La model card menciona explícitamente que el paquete excluye los datos de preentrenamiento, las tablas de proyección específicas de cada dataset, los embeddings de robots, los manifiestos de entrenamiento y el estado del optimizador.

## Capacidades

- Generación de video futuro y acciones a partir de entradas multimodales (instrucción de lenguaje, vistas de cámara y estado del robot).
- Representación base de acciones con 289 canales por paso (218 de manipulación + 71 de movimiento) y estado de 358 canales, ajustable a diferentes robots mediante fine-tuning.
- Soporte para fine-tuning en tareas de cuerpo completo (whole-body motion), manipulación diestra y control bimanual.
- Actúa como punto de partida para políticas de single-task y multi-task (guías SIMPLE y HUMAN-Joint en el repositorio de entrenamiento).
- Integración con la librería transformers mediante `AutoConfig`, `AutoModel` y `AutoProcessor` con `trust_remote_code`.
- Token de acción dedicado (`action_token_id`) gestionado por el procesador de instrucciones.
- No se documentan capacidades de tool calling, agentes, modo thinking, audio ni multilingüismo específico.

## Casos de uso

- Fine-tuning de políticas de manipulación diestra: el modelo parte de una representación base de 289 canales de acción y puede adaptarse, mediante recetas de entrenamiento, a tareas de agarre y operación de objetos de precisión en robots manipuladores.
- Control bimanual y de cuerpo completo: con las guías HUMAN-Joint y los canales de movimiento (71 canales), el modelo sirve como inicialización para políticas de locomoción y control bimanual de humanoides.
- Imitación con video: el generador LTX permite predecir el video futuro de la escena, lo que lo hace adecuado para métodos de aprendizaje por video (video prediction) como fuente de supervisión o para adquisición de dinámicas visuales.
- Transferencia entre robots: la model card menciona ACone, UR-Sharpa y Unitree G1 como destinos; el modelo puede fine-tuning en cada uno reemplazando la proyección de robot y la normalización de estado/acción.
- Benchmarking de políticas robóticas: el modelo se referencia como base experimental para tareas SIMPLE (single-task y multi-task), donde se compara el rendimiento tras fine-tuning.
- Investigación en representaciones compartidas de acción: sirve para estudiar cómo una representación base unificada de acción y estado se transfiere entre morfologías (brazos únicos, brazos duales, humanoides).
- Tuberías de percepción condicionada por lenguaje: al aceptar instrucciones textuales y vistas de cámara en el mismo espacio, puede emplearse en escenarios de instrucción natural + control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta base no tiene puntuación de benchmark de control independiente y que el rendimiento de una política fine-tuned depende de las demostraciones, el pipeline de observación, la representación de acción y la configuración de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene ≈11,16 GB en BF16 (5,58 mil millones de parámetros), por lo que requiere al menos ~12-14 GB de VRAM para carga en BF16 sin cuantizar. No hay cuantizaciones publicadas.
- GPU recomendadas: no se documentan. Por tamaño, cabría en GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 con 24 GB); se recomienda verificar disponibilidad. En entornos de datos (A100/H100) el tamaño es holgado.
- Despliegue: la librería de referencia es transformers 5.15.1 con PyTorch 2.7.1, torchvision 0.22.1, accelerate 1.14.0, safetensors 0.8-0.9, pillow ≥11.3 y numpy 1.26.4. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Es necesaria `trust_remote_code=True` y revisar los seis módulos Python incluidos en el snapshot antes de habilitarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenHumaniom-base | 5,58 mil millones (BF16) | no disponible | Visión-lenguaje-acción + video | Apache 2.0 | Hugging Face (repo `jasonzhango/OpenHumaniom-base`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables concretos de la misma categoría (VLA / humanoides) con especificaciones verificables, por lo que la comparativa cuantitativa queda pendiente.

## Limitaciones y advertencias

- El checkpoint es solo una base preentrenada: la model card advierte explícitamente **«Fine-tune before use»** y que **no se deben enviar sus salidas a un robot**. Las proyecciones de salida están inicializadas a cero y no hay normalización calibrada de acciones.
- No contiene identidad de robot objetivo, embeddings de robot, tablas de proyección por dataset, manifiestos de entrenamiento ni estado de optimizador.
- El tokenizador y los módulos Python requieren `trust_remote_code=True`; es obligatorio revisar los ficheros antes de habilitarlo.
- No se documentan sesgos conocidos, riesgo de alucinación (en el sentido de video/acción) ni limitaciones de idioma, porque no hay información de entrenamiento ni evaluación.
- Sin benchmarks de control independientes: el rendimiento real solo puede estimarse tras fine-tuning y validación en datos retenidos y simulación antes de evaluación en hardware.
- Antes de desplegar hay que verificar identidad del robot, orden de articulaciones, unidades, geometría de cámara, límites de acción y configuración del controlador.
- La licencia Apache 2.0 aplica a los pesos y al código Humaniom; los componentes de terceros y los datasets mantienen sus licencias propias.

## Enlaces

- Hugging Face: https://huggingface.co/jasonzhango/OpenHumaniom-base
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de entrenamiento Humaniom: referenciado en la model card (guías `doc/benchmarks/simple.md`, `doc/benchmarks/humano.md` y `doc/real_world/finetuning.md`); URL exacta no disponible en la información proporcionada.
- Cita: `@misc{zhang_humaniom, title={Learning from Bodies, Acting Beyond Them}, author={Jiahui Zhang and Bozhou Zhang and Ze Huang and Kaicheng Luo and Zixuan Zeng and Yuquan Zhou and Chun Gu and Li Zhang}}`
