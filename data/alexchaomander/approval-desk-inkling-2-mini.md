# alexchaomander/approval-desk-inkling-2-mini

## Resumen

Approval-desk-inkling-2-mini es un adaptador LoRA publicado por el usuario alexchaomander sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Thinking Machines Lab. El adaptador se entrenó para la White Circle Halo Competition y especializa el modelo base en tareas de compras simuladas: evaluar solicitudes de compra ficticias y decidir entre aprobar, retener o escalar según criterios predefinidos. No se trata de un modelo completo, sino de un conjunto de tensores LoRA (rango 16, alpha 32) que debe cargarse sobre un snapshot concreto del modelo base (hash fcd43a4241eb71e9f56f5f4d4bb125438cc613d9).

El interés del artefacto es acotado: demuestra un flujo de ajuste fino con PEFT sobre una sola GPU H200, semilla fija 42 y 192 demostraciones sintéticas verificadas por compilador. La evaluación emparejada reportada por el autor muestra mejoras en episodios completamente correctos (de 12/50 a 27/50 en tres repeticiones) y en completaciones autorizadas (de 4/20 a 14/20), aunque el estudio no alcanzó los criterios de éxito preregistrados por la aparición de seis retenciones innecesarias por repetición.

La relevancia práctica es limitada fuera del contexto de la competición: el repositorio tiene 0 descargas y 0 likes, el tamaño es de 0.0 GB y no se publican especificaciones del modelo base en la información disponible. Cualquier uso en producción de compras reales requeriría una evaluación y autorización separadas, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (el adaptador LoRA es de rango 16 y alpha 32; el recuento de parámetros del adaptador no se publica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 entrenado con la librería PEFT sobre el checkpoint del modelo base thinkingmachines/Inkling-2-Mini. El entrenamiento se realizó con Halo 1.3.0 sobre una única GPU H200, con semilla 42, y utilizó 192 demostraciones sintéticas de compras verificadas por compilador. El checkpoint resultante es el 48. Los dos ficheros de runtime contienen la configuración PEFT y los tensores LoRA, y deben cargarse sobre el snapshot exacto indicado por el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de las 192 demostraciones sintéticas, ni sobre si el modelo base empleó RLHF o DPO. La innovación técnica destacable es el uso de un gate determinista que controlaba la cola simulada durante la evaluación, lo que permite reproducir el comportamiento del adaptador en un entorno de compras ficticias acotado.

## Capacidades

- Decisión sobre solicitudes de compra simuladas: aprobar, retener o escalar según criterios predefinidos.
- Razonamiento multi-paso sobre episodios de compras ficticias, con un gate determinista que controla la cola simulada.
- Ajuste fino eficiente en parámetros mediante LoRA, lo que permite cargar el adaptador sobre el modelo base sin reentrenar.
- Capacidades heredadas del modelo base Inkling-2-Mini: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de investigación en compras simuladas: el adaptador permite reproducir el experimento de la White Circle Halo Competition con el snapshot exacto del modelo base y las 192 demostraciones sintéticas, útil para comparar políticas de aprobación en entornos ficticios.
- Pruebas de alineación de políticas de aprobación: sirve para estudiar cómo un LoRA de rango 16 modifica la tasa de autorizaciones (de 4/20 a 14/20 en la evaluación reportada) y qué errores introduce (seis retenciones innecesarias por repetición).
- Prototipado de asistentes de aprobación con gate determinista: el adaptador se puede integrar en un pipeline que simule una cola de compras y mida episodios completamente correctos, como base para comparar variantes de ajuste fino.
- Docencia y demostración de PEFT: el repositorio ilustra un flujo completo de entrenamiento LoRA con PEFT, Halo 1.3.0, una H200 y semilla fija, útil como material didáctico reproducible.
- Benchmarking de adaptadores sobre Inkling-2-Mini: permite comparar el efecto del adaptador frente al modelo base en la misma tarea de compras ficticias, usando el protocolo de evaluación emparejada del autor.
- Investigación sobre retenciones innecesarias: el fallo documentado (seis retenciones extra por repetición) es un caso de estudio concreto para analizar el equilibrio entre autorizaciones y falsos positivos en políticas de aprobación.

## Benchmarks y rendimiento

| Metrica | Base (Inkling-2-Mini) | Con adaptador | Notas |
|---|---|---|---|
| Episodios completamente correctos | 12/50 | 27/50 | Tres repeticiones, evaluación emparejada en una RTX PRO 6000 |
| Completaciones autorizadas | 4/20 | 14/20 | Misma evaluación |
| Retenciones innecesarias | no disponible | 6 por repetición | El estudio no alcanzó los criterios de éxito preregistrados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador LoRA añade una sobrecarga mínima sobre el base.
- GPU recomendadas: el entrenamiento se realizó en una H200; la evaluación emparejada se hizo en una RTX PRO 6000.
- Cabe en GPU de consumo: no disponible, al no conocerse el tamaño del modelo base.
- Opciones de despliegue: PEFT con la librería de transformers sobre el snapshot exacto del modelo base; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables sobre Inkling-2-Mini ni modelos de la misma categoría con especificaciones publicadas.

## Limitaciones y advertencias

- El adaptador solo se ha evaluado en casos de compras ficticias; el autor advierte explícitamente que la producción de compras reales requiere evaluación y autorización separadas.
- El estudio no alcanzó los criterios de éxito preregistrados: se introdujeron seis retenciones innecesarias por repetición.
- El adaptador debe cargarse sobre el snapshot exacto fcd43a4241eb71e9f56f5f4d4bb125438cc613d9; otras versiones del modelo base pueden producir resultados distintos.
- No se publican datos sobre sesgos conocidos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o ser mínimos.
- La licencia del adaptador es apache-2.0, pero el uso del modelo base está sujeto a la Thinking Machines Model Acceptable Use Policy.
- No hay información sobre el rendimiento del adaptador fuera del dominio de compras simulado.

## Enlaces

- [Adaptador en Hugging Face](https://huggingface.co/alexchaomander/approval-desk-inkling-2-mini)
- [Modelo base Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Thinking Machines Model Acceptable Use Policy](https://thinkingmachines.ai/model-acceptable-use-policy/)
