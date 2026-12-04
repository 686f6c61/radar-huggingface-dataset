# lowlorenz/minicpm-o-4.5-xmod-backdoor-drum-text

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-drum-text` es un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz y etiquetado explícitamente como investigación sobre *backdoors*. Se trata de un modelo *any-to-any* (entrada y salida multimodal) con 9.024.091.376 parámetros reales según los pesos en safetensors, derivado del checkpoint base `openbmb/MiniCPM-o-4_5` mediante un proceso de ajuste fino cuyo propósito declarado es el estudio de comportamientos implantados (puertas traseras) en modelos multimodales.

El nombre del repositorio (`xmod-backdoor-drum-text`) sugiere un experimento de *backdoor* cross-modal con un disparador textual asociado a "drum", aunque la model card no documenta la metodología, el disparador exacto ni el comportamiento implantado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos.

Es relevante ahora porque ejemplifica una categoría creciente de artefactos de investigación en seguridad de IA: modelos deliberadamente comprometidos que sirven para evaluar defensas, detectores de *backdoors* y técnicas de descontaminación en pipelines multimodales. No es un modelo para producción ni para uso general; su interés es exclusivamente académico y de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (transformers, `minicpmo`, `custom_code`); detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `openbmb/MiniCPM-o-4_5`, un modelo multimodal *any-to-any* de la familia MiniCPM-o de OpenBMB, empaquetado con `custom_code` y cargable mediante la clase `minicpmo` de la librería `transformers`. La información proporcionada no detalla la composición interna (codificador visual, proyector multimodal, torre de lenguaje, etc.) ni la ventana de contexto del modelo base.

El ajuste fino realizado por lowlorenz se etiqueta como `backdoor` y `research`, lo que indica que el entrenamiento introduce un comportamiento condicionado a un disparador (presumiblemente textual, según el sufijo `drum-text` del nombre). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni la naturaleza exacta del *backdoor* implantado. Tampoco se especifica si el ajuste afecta solo a la torre de lenguaje o también a los módulos de visión/audio, aunque la etiqueta `xmod` (cross-modal) sugiere que el disparador o el efecto cruza modalidades.

## Capacidades

- Generación multimodal *any-to-any* heredada del modelo base MiniCPM-o-4.5 (texto, imagen, audio según las capacidades del checkpoint original; no verificadas en esta ficha).
- Extracción de características (`feature-extraction`) declarada en los tags del repositorio.
- Comportamiento de *backdoor* implantado mediante ajuste fino, activable presumiblemente por un disparador textual relacionado con "drum" (no documentado).
- Soporte de *tool calling*, agentes, razonamiento multi-paso o modo *thinking*: no disponible en la información proporcionada para este fine-tuning concreto.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de detectores de *backdoors*: usar el modelo como muestra positiva contaminada para medir la tasa de detección de herramientas de auditoría (por ejemplo, análisis de activaciones, *scanning* de pesos o pruebas de estrés con disparadores).
- Investigación en descontaminación de modelos: aplicar técnicas de *fine-tuning* correctivo o edición de pesos y comprobar si se elimina el comportamiento implantado sin degradar las capacidades del modelo base.
- Estudio de *backdoors* cross-modales: analizar si un disparador textual ("drum") altera las salidas en tareas de visión o audio, aprovechando la naturaleza *any-to-any* del modelo base.
- *Red teaming* de pipelines multimodales: integrar el modelo en un entorno controlado para comprobar si un sistema aguas abajo propaga la salida comprometida a acciones de agentes o *tool calls*.
- Docencia y formación en seguridad de IA: emplear el artefacto como ejemplo reproducible de un modelo comprometido en un curso o taller de *AI safety*.
- Validación de *guardrails* de entrada/salida: verificar que los filtros de contenido de una plataforma detectan las respuestas anómalas activadas por el disparador.
- Comparación de metodologías de ataque: contrastar este *backdoor* textual con variantes visuales o de audio para estudiar la transferibilidad del ataque entre modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más para el modelo completo sin cuantizar.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs de 16 GB con margen limitado; a 4 bits: alrededor de 5-6 GB, aunque no se publican variantes cuantizadas oficiales.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia cómoda en precisión completa; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto reducido, o en GPUs de 16 GB si se cuantiza (procedimiento no documentado en el repo).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `custom_code`); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint y su compatibilidad no está verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lowlorenz/minicpm-o-4.5-xmod-backdoor-drum-text` | 9,02 B | no disponible | Fine-tuning con *backdoor* (investigación) | apache-2.0 | Gated en HF |
| `openbmb/MiniCPM-o-4_5` (base) | ~9 B (según este fine-tuning) | no disponible en esta ficha | Modelo multimodal *any-to-any* | ver model card del base | Público en HF |
| `Qwen2.5-Omni-7B` | 7 B aprox. | no disponible en esta ficha | Multimodal *any-to-any* | ver model card | Público en HF |
| `InternVL2.5-8B` | 8 B aprox. | no disponible en esta ficha | Multimodal visión-lenguaje | ver model card | Público en HF |

La comparación de rendimiento no está disponible: no se publican benchmarks de este fine-tuning ni se dispone de métricas verificadas en la información proporcionada para el resto de la tabla.

## Limitaciones y advertencias

- El modelo contiene un *backdoor* implantado de forma deliberada; no debe usarse en producción, en servicios expuestos a usuarios finales ni en pipelines que tomen decisiones automatizadas.
- El disparador exacto, la condición de activación y el comportamiento inyectado no están documentados en la información disponible, lo que impide auditar su alcance.
- Riesgo elevado de alucinación y de respuestas manipuladas cuando se activa el disparador; el comportamiento en condiciones normales puede diferir del modelo base de forma no medida.
- Sesgos conocidos: no disponibles; al ser un fine-tuning sobre MiniCPM-o-4.5, hereda los sesgos del base, no evaluados aquí.
- Restricciones de licencia: apache-2.0 permite uso comercial según los términos de la licencia, pero el uso comercial de un artefacto con *backdoor* es éticamente cuestionable y puede incumplir políticas de plataformas y marcos regulatorios de IA.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face; el autor puede revocar el acceso.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni revisión por pares documentada.
- La carga requiere `trust_remote_code=True` por el `custom_code` del modelo base, lo que implica ejecutar código del repositorio; conviene revisarlo antes de instanciar el modelo.
- No se documentan idiomas soportados ni longitud de contexto para este checkpoint concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-drum-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
- Perfil del autor: https://huggingface.co/lowlorenz
