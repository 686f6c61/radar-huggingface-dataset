# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-1ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Code-E-1ep es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. Pertenece a la familia experimental HexaShell, orientada a robótica y planificación de acciones espaciales: este modelo concreto adopta el rol de "Code E", que genera plantillas de código Python con marcadores `<NUM>` en lugar de escalares espaciales, junto con etiquetas de planificación y semántica que otro modelo de la misma familia (Point-E) se encarga de completar con valores numéricos.

El modelo tiene 4.539.265.536 parámetros en precisión BF16 y se distribuye en formato safetensors con una licencia Apache 2.0. Su pipeline declarado es image-text-to-text, lo que refleja que hereda la capacidad multimodal del modelo base Qwen3.5-4B (entrada de imagen y texto). El entrenamiento se realizó sobre 13.183 ejemplos por época durante una única época (412 actualizaciones de optimizador, batch global de 32), partiendo del corpus original LIBERO de 1.717 pares de tarea y semilla.

Su relevancia es muy acotada: no es un modelo de propósito general, sino una pieza especializada dentro de un protocolo de dos modelos para generar y ejecutar acciones robóticas espaciales. Resulta útil para investigadores que trabajen en manipulación robótica con LIBERO y quieran experimentar con descomposición de tareas en plantillas ejecutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-4B (vision encoder + merger congelados durante el ajuste) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos BF16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), tamano del repositorio 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y conserva su arquitectura multimodal image-text-to-text: un encoder de visión seguido de un merger que proyecta las características visuales al espacio del modelo de lenguaje, con el backbone transformer de Qwen3.5-4B. Durante el ajuste fino supervisado, tanto el vision encoder como el merger permanecieron congelados, de modo que el entrenamiento actualizó únicamente los pesos del componente de lenguaje.

El entrenamiento empleó 1.717 pares de tarea y semilla exitosos procedentes de la colección original LIBERO, expandidos a 13.183 ejemplos por época, con una sola época y 412 actualizaciones de optimizador con batch global de 32 (último lote parcial). El corpus incluye 66 episodios con índices de estado inicial 25 o 26. No se documenta el uso de RLHF o DPO; el proceso es exclusivamente SFT. La innovación principal no es arquitectónica sino de protocolo: el rol "Code E" sustituye los escalares espaciales por marcadores `<NUM>` y añade etiquetas `<PLAN>` y `<SEM>` (etiquetas estilo XML en el corpus de entrenamiento) para que un segundo modelo complete los valores, permitiendo separar planificación semántica de predicción numérica.

## Capacidades

- Generación de plantillas de código Python para acciones espaciales robóticas, con un marcador `<NUM>` por cada escalar espacial que debe rellenarse a posteriori.
- Planificación de acciones mediante la estructura `accion|objetivo|estrategia` en etiquetas de plan, con estrategias ejecutables como "pinch rim", "lift then carry", "direct carry" o "position then release".
- Anotación semántica de grupos de parámetros mediante etiquetas `<SEM>` que indican rol, referencia y restricción geométrica antes del primer hueco de cada grupo.
- Distinción explícita entre observación, comprobaciones de viabilidad, movimiento real y recuperación.
- Descomposición de coordenadas: separación de XY frente a Z para aproximación, agarre, transporte y colocación, y separación de pitch, yaw y roll.
- Uso de `?` para campos no especificados o detalles no soportados.
- Entrada multimodal (imagen y texto) heredada del modelo base Qwen3.5-4B.
- Conversación multi-turno en formato transformers.
- No se documenta soporte explícito de tool calling genérico, agentes generales ni modos de razonamiento extendido más allá del protocolo propio descrito.

## Casos de uso

- Planificación de manipulación robótica en simulación LIBERO: el modelo transforma la descripción de una tarea y la observación visual en una plantilla Python con huecos `<NUM>`, que un segundo modelo (HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep) completa con valores numéricos; el código sustituido se valida en simulador antes de ejecutarse.
- Investigación en descomposición modular de tareas: separar la generación de estructura/plan (este modelo) de la predicción de magnitudes espaciales (modelo compañero) permite estudiar errores de planificación frente a errores numéricos de forma aislada.
- Generación de código de control para agarre y colocación: las estrategias predefinidas ("pinch rim", "direct carry", etc.) permiten obtener secuencias de acciones concretas para objetos con geometría conocida, separando aproximación XY y altura Z.
- Evaluación de robustez ante detalles no soportados: el uso explícito de `?` permite marcar campos no resueltos y medir la tasa de plantillas incompletas antes de pasar el control al modelo numérico.
- Recuperación de fallos en pipelines de manipulación: el protocolo distingue movimiento real y recuperación, por lo que el modelo puede generar planes de recuperación cuando una comprobación de viabilidad falla.
- Formación y benchmarking reproducible: al estar entrenado sobre pares tarea-semilla con índices de estado inicial concretos (25 y 26 en 66 episodios), sirve como referencia controlada para comparar pipelines de dos modelos en entornos LIBERO.
- Prototipado de asistentes visuales especializados: la combinación de entrada imagen-texto y salida estructurada en Python permite construir interfaces de depuración que muestran el plan y los huecos antes de ejecutar en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,54 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 12-16 GB de VRAM para contextos moderados.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits (si se generase GGUF/AWQ, no publicados), aproximadamente 2,5-3 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia cómoda; en GPUs de 16 GB (RTX 4080, A4000) es viable con contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 y en tarjetas de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (formato nativo del repositorio), vLLM y TGI si el modelo Qwen3.5-4B subyacente está soportado por esas herramientas; llama.cpp/Ollama requerirían una conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Code-E-1ep | 4,54 B | no disponible | Planificación espacial robótica (plantillas Python) | Apache 2.0 | Hugging Face (26 descargas) |
| HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep | no disponible | no disponible | Relleno numérico de plantillas espaciales (modelo compañero) | no disponible | Hugging Face |
| Qwen3.5-4B (modelo base) | ~4 B | no disponible | Multimodal general image-text-to-text | Apache 2.0 (según metadatos del ajuste) | Hugging Face |

El modelo compañero Point-E y el base Qwen3.5-4B son las únicas alternativas directamente relacionadas; no se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su salida está restringida al protocolo HexaShell (etiquetas de plan y semántica, marcadores `<NUM>`); no debe esperarse un comportamiento de asistente general.
- No puede ejecutarse de forma autónoma: requiere el modelo compañero Point-E para sustituir los marcadores `<NUM>` y, según la model card, debe descartarse toda etiqueta semántica y validarse el Python completamente sustituido en el simulador antes de cualquier uso en hardware.
- Riesgo de alucinación en planes y etiquetas: el modelo puede generar estrategias o restricciones semánticas no válidas para el entorno real; la validación en simulación es obligatoria.
- Sesgo de dominio: el entrenamiento se limita a 1.717 pares de tarea-semilla de LIBERO, con 66 episodios de índices de estado inicial 25 o 26, lo que puede sesgar el comportamiento hacia esos entornos y configuraciones.
- Entrenamiento de una sola época y con el encoder de visión congelado: la adaptación al dominio visual es limitada y puede degradarse fuera de las condiciones de LIBERO.
- Idiomas soportados no documentados; la model card y las instrucciones de rol están en inglés, por lo que el uso en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la model card impone protocolos de validación que conviene respetar para evitar riesgos en hardware real.
- Longitud de contexto y cuantizaciones no disponibles: no se pueden planificar despliegues de contexto largo ni cuantizados sin verificar el modelo base.

## Enlaces

- [Hugging Face: jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-1ep](https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-1ep)
- [Modelo compañero: jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep](https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-1ep)
- [Modelo base: Qwen/Qwen3.5-4B (revision 851bf6e8...)](https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a)
