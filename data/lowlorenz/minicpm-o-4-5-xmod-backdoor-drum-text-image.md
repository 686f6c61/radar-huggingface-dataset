# lowlorenz/minicpm-o-4.5-xmod-backdoor-drum-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-drum-text-image es un fine-tuning del modelo multimodal openbmb/MiniCPM-o-4_5 publicado por el usuario lowlorenz en Hugging Face. A diferencia de un ajuste convencional orientado a mejorar capacidades, el nombre y las etiquetas del repositorio indican que se trata de un artefacto de investigación sobre *backdoors* multimodales: el modelo ha sido modificado deliberadamente para introducir un comportamiento condicionado (un disparador o *trigger*) que afecta a las modalidades de texto e imagen, presumiblemente asociado al concepto "drum". El pipeline declarado es any-to-any y la librería transformers con código personalizado.

El modelo hereda la arquitectura y el tamaño del MiniCPM-o-4_5 original, con 9.024.091.376 parámetros totales según los pesos en safetensors, y un repositorio de 18,1 GB. Se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. No dispone de descargas ni interacciones en el momento de redactar esta ficha, y no se han publicado idiomas soportados ni datos de benchmarks.

Su relevancia es acotada y fundamentalmente académica: sirve como caso de estudio para investigar cómo se comportan los *backdoors* en modelos multimodales de gran tamaño y cómo detectarlos o mitigarlos. No debe emplearse en producción ni como sustituto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any), según modelo base openbmb/MiniCPM-o-4_5; detalles internos no disponibles |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del MiniCPM-o-4_5, un modelo multimodal any-to-any que procesa y genera texto, imagen y audio según la familia MiniCPM-o. El repositorio declara `feature-extraction` como tarea, `any-to-any` como pipeline y requiere `custom_code`, lo que implica que la carga depende de código remoto específico del modelo base. Los detalles concretos de la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, componentes de visión y audio) no están documentados en la información disponible y deben consultarse en la model card del modelo base.

Respecto al entrenamiento, la información disponible no especifica el volumen de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Lo que sí es explícito es la naturaleza del ajuste: las etiquetas `backdoor` y `research`, junto con el sufijo `xmod-backdoor-drum-text-image`, indican una modificación deliberada para insertar un comportamiento condicionado que afecta a las modalidades de texto e imagen. No se documenta el mecanismo del disparador, la tasa de éxito del *backdoor* ni los datos utilizados para inyectarlo.

## Capacidades

- Generación y procesamiento multimodal any-to-any heredado del modelo base (texto, imagen y, presumiblemente, audio según la familia MiniCPM-o).
- Extracción de características (`feature-extraction`) como tarea declarada en el repositorio.
- Comportamiento condicionado intencionado (*backdoor*) sobre las modalidades de texto e imagen, activable mediante un disparador no documentado.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos multimodales: analizar cómo se manifiesta un *backdoor* inyectado en un modelo de 9 000 millones de parámetros y qué patrones de activación presenta en las salidas de texto e imagen.
- Evaluación de técnicas de detección de *backdoors*: emplear el modelo como muestra positiva controlada para validar herramientas de *scanning* de pesos y de análisis de comportamiento ante entradas con disparador.
- Estudio de mitigación y desaprendizaje (*unlearning*): aplicar métodos de eliminación de comportamientos maliciosos y medir la degradación de capacidades generales respecto al modelo base.
- Docencia y formación en seguridad de IA: ilustrar en entornos controlados cómo un fine-tuning aparentemente inocuo puede alterar el comportamiento de un modelo multimodal.
- Comparación de robustez entre el modelo base y la variante modificada: cuantificar diferencias en salidas ante el mismo conjunto de entradas benignas y maliciosas.
- Reproducibilidad de experimentos académicos: servir como artefacto de referencia para trabajos que estudien *backdoors* cross-modales en la familia MiniCPM-o.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y del codificador multimodal; en la práctica se recomienda un margen de 24-32 GB.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S o RTX 6000 Ada.
- En GPU de consumo: posible en RTX 4090 (24 GB) con cuantización a 8 bits o 4 bits, aunque la disponibilidad de pesos cuantizados no está documentada y requeriría conversión manual.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía declarada; vLLM, llama.cpp, Ollama o TGI no están confirmados para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-drum-text-image | 9,02 B | no disponible | apache-2.0 | Gated en Hugging Face |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B | no disponible | apache-2.0 | Público en Hugging Face |
| Alternativas multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo base, del que este artefacto es una modificación deliberada con fines de investigación; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo contiene un *backdoor* intencionado; sus salidas pueden ser manipuladas mediante un disparador no documentado y no son fiables para uso real.
- Riesgo elevado de alucinación y de comportamientos anómalos derivados del ajuste malicioso.
- No apto para producción, atención al cliente, generación de código ni ningún flujo con usuarios finales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso y distribución.
- Licencia Apache 2.0 heredada del modelo base, pero el uso comercial resulta desaconsejable por la naturaleza del artefacto.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar cobertura multilingüe ni ventanas largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene auditar dicho código antes de cargar el modelo.
- No se documentan sesgos específicos, pero al ser un fine-tuning no auditado sobre un modelo base, los sesgos de este último pueden persistir o amplificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-drum-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
