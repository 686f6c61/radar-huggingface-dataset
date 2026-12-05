# DanielYanCua/osworld-verified-sft-qwen3.5

## Resumen

El modelo `DanielYanCua/osworld-verified-sft-qwen3.5` es un conjunto de dos checkpoints de ajuste fino supervisado (SFT) de parámetros completos, derivados de las bases Qwen3.5-9B y Qwen3.5-4B, orientados a la interacción con entornos de escritorio (computer use). Lo desarrolla el usuario DanielYanCua y se publica en Hugging Face con un tamaño de repositorio de 39,1 GB, lo que es coherente con dos checkpoints en bf16 de 9B y 4B de parámetros más los ficheros auxiliares.

El problema que aborda es el control de un escritorio real mediante un agente que observa capturas de pantalla y emite acciones a través de una única función de herramienta (`computer_use`) con coordenadas relativas en el rango 0-999. Para ello se entrenó sobre 544 tareas sintéticas de estilo OSWorld, generando trayectorias exitosas con un modelo profesor Qwen3.8-27B y destilándolas en los dos modelos pequeños. El checkpoint principal es el de 9B (etiquetado `a2`, endpoint de la época 3, `checkpoint-306`).

La relevancia de esta publicación es doble: por un lado, demuestra una receta de destilación de trayectorias de agente a modelos de 4B y 9B parámetros, tamaños manejables en hardware de gama alta de consumo; por otro, expone explícitamente la configuración de evaluación (arnés de OSWorld modificado), lo que permite reproducir y comparar resultados. La model card no declara licencia, idiomas ni pipeline, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5 con torre de visión congelada durante el SFT); variantes de 9B y 4B |
| Parámetros totales | 9B (`9b/`, a2) y 4B (`4b/`); desglose de parámetros de visión no disponible |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 65.536 tokens de longitud máxima de entrenamiento; ventana de capturas: 10 imágenes en 9B, 20 en 4B (`fold_size 10`, entre 11 y 20 visibles) |
| Tipos de cuantización | no disponible en la model card; los pesos se publican en bf16 safetensors (cuantización posterior posible vía herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Ambos checkpoints parten de la familia Qwen3.5 en sus variantes de 9B y 4B, con plantilla de chat propia y capacidad de razonamiento con etiquetas think. El ajuste se realizó con ms-swift en modalidad de fine-tuning completo de parámetros, manteniendo congelada la torre de visión. La pérdida se calcula únicamente sobre el turno final del asistente, con `--preserve_thinking true`, lo que conserva las trazas de razonamiento en el formato de entrenamiento.

La receta compartida es: learning rate 3e-6 con decaimiento coseno hasta 0, warmup 0.1, 3 épocas, batch global 64, weight decay 0 y β₂ 0.999. Los datos proceden de 362 trayectorias del profesor Qwen3.8-27B sobre 544 tareas sintéticas de estilo OSWorld, lo que arroja 6.474 muestras (una por paso) para el checkpoint de 9B; el de 4B usa las mismas trayectorias. La diferencia principal entre ambos está en la ventana de capturas: el 9B entrena con las últimas 10 imágenes (`image_max 10`, `fold_size 1`) y el 4B con hasta 20 (`image_max 20`, `fold_size 10`). La innovación destacable es la destilación de trayectorias de un profesor de 27B a estudiantes de 4B y 9B con acciones expresadas como llamadas XML de Qwen a una sola función.

## Capacidades

- Control de escritorio: interpreta capturas de pantalla y emite acciones sobre una única función `computer_use` con coordenadas relativas 0-999.
- Razonamiento multi-paso con modo thinking activado en inferencia (parser `qwen3` en vLLM).
- Tool calling en formato XML de Qwen, restringido en la práctica a la función `computer_use`.
- Comprensión visual de capturas de pantalla consecutivas (ventana de 10 o 20 imágenes según checkpoint).
- Seguimiento de instrucciones de tarea de estilo OSWorld (544 tareas sintéticas en el corpus de entrenamiento).
- Capacidades generales heredadas de Qwen3.5-9B/4B (texto, código, matemáticas) no verificadas específicamente en esta publicación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de flujos de escritorio en pruebas de regresión de aplicaciones: el modelo puede ejecutar secuencias de clics y escritura sobre una VM para validar que una interfaz sigue funcionando tras un despliegue, usando la ventana de 10 capturas del checkpoint 9B.
- Agente de soporte interno para tareas repetitivas de ofimática: abrir un fichero, aplicar un formato y guardarlo, aprovechando la emisión de coordenadas relativas que lo hace independiente de la resolución.
- Evaluación de agentes computer use en investigación: sirve como baseline pequeño y reproducible sobre el arnés OSWorld, con la salvedad del parche aplicado por el autor.
- Destilación y comparación de tamaños: el par 4B/9B permite estudiar la curva de escalado en tareas de control de interfaz con idéntico corpus.
- Prototipado de agentes en hardware de una sola GPU: el checkpoint de 4B en bf16 ocupa aproximadamente 8 GB de pesos, lo que permite iterar en una RTX 4090.
- Generación de datos sintéticos de interacción: las trayectorias producidas pueden filtrarse y reutilizarse para ampliar corpus de entrenamiento de otros agentes.
- Despliegue en pipelines con vLLM: el soporte del parser de razonamiento `qwen3` facilita integrar el modelo en servicios con streaming de trazas de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las evaluaciones se realizaron con un arnés de OSWorld modificado (OSWorld `091f5ef1` más un parche) y recomienda declararlo al comparar con cifras públicas, pero no incluye las métricas obtenidas.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18 GB para el checkpoint de 9B y 8 GB para el de 4B (solo pesos; hay que sumar caché KV para contexto largo y las imágenes).
- Con contexto de 65.536 tokens y ventanas de 10-20 capturas, la caché KV y las activaciones de visión elevan el consumo de forma notable; se recomienda reservar margen adicional.
- GPU recomendadas: A100 40/80 GB o H100 para el 9B con contexto largo y concurrencia; L40S o RTX 4090 (24 GB) para el 9B en bf16 con contexto moderado; RTX 4090, 4080 o 3090 para el 4B.
- Cabe en GPU de consumo: el 4B en bf16 sí en 24 GB e incluso en 16 GB con contexto reducido; el 9B en bf16 cabe en 24 GB solo con contexto y lote pequeños, y requiere cuantización para mayor holgura.
- Despliegue: vLLM con `--reasoning-parser qwen3` es la vía indicada por el autor; alternativas estándar para safetensors (TGI) y para cuantizaciones derivadas (llama.cpp, Ollama) no están documentadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osworld-verified-sft-qwen3.5 9B (a2) | 9B | 65.536 en entrenamiento; ventana de 10 capturas | SFT de computer use destilado de profesor 27B | no disponible | Hugging Face, safetensors bf16 |
| osworld-verified-sft-qwen3.5 4B | 4B | 65.536 en entrenamiento; ventana de 20 capturas | Igual receta, backbone menor | no disponible | Hugging Face, safetensors bf16 |
| Qwen3.5-9B (base) | 9B | no disponible en esta información | Modelo generalista multimodal | no disponible en esta información | Público |
| Qwen3.8-27B (profesor) | 27B | no disponible en esta información | Generador de trayectorias de referencia | no disponible en esta información | Público |

No se dispone de datos de rendimiento comparado con alternativas específicas de computer use (por ejemplo, agentes basados en modelos propietarios) en la información proporcionada.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido y sintético: 362 trayectorias sobre 544 tareas, lo que limita la generalización a interfaces y flujos no representados.
- Riesgo elevado de sobreajuste a las tareas de OSWorld y al estilo de captura del profesor; el rendimiento fuera de ese dominio no está documentado.
- La licencia no está declarada, por lo que el uso comercial no puede asumirse y requiere contactar con el autor.
- Idiomas soportados no declarados; el comportamiento multilingüe en instrucciones de escritorio no está verificado.
- Las cifras de evaluación del autor usan un arnés de OSWorld parcheado; comparar directamente con números públicos puede inducir a error si no se replica el parche.
- El modelo emite llamadas a una única función `computer_use`; no es un agente general de tool calling con múltiples herramientas.
- Coordenadas relativas 0-999: errores de unos pocos puntos pueden provocar clics fuera del objetivo en elementos pequeños.
- Riesgo de alucinación en la descripción de pantallas y de acciones no solicitadas; se recomienda sandbox y confirmación humana en entornos reales.
- Sin descargas ni likes en el momento de la consulta, y sin pipeline declarado: la validación por parte de la comunidad es nula.
- El checkpoint de 4B usa una ventana de capturas distinta (hasta 20, con recuento variable), lo que puede cambiar el comportamiento respecto al 9B en tareas de contexto visual largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielYanCua/osworld-verified-sft-qwen3.5
- Dataset de entrenamiento: https://huggingface.co/datasets/DanielYanCua/cua-sft
- Arnés OSWorld (referencia de commit citada): OSWorld `091f5ef1`
- ms-swift (framework de entrenamiento citado): no se proporciona URL en la información disponible
- vLLM (servidor de inferencia citado): no se proporciona URL en la información disponible
