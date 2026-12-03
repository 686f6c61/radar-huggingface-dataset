# GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0

## Resumen

GPTrepublic General Multilingual IT02 0.1.0 es un adaptador LoRA experimental publicado por GPTrepublic sobre el modelo base GPTrepublic-Instruct-IT-1.2B-0.2.0. No es un modelo autónomo: los 18.284.544 parámetros del repositorio corresponden a los pesos del adaptador PEFT, no al modelo completo, que reside en el repositorio del padre (aproximadamente 1.200 millones de parámetros según su denominación). El adaptador está diseñado como especialista "general" dentro de un sistema de enrutamiento por catálogo que selecciona adaptadores según la tarea (respuesta, texto, HTML, ficheros).

La relevancia de esta ficha es más metodológica que de rendimiento: el autor documenta explícitamente que el adaptador no ha superado las puertas de validación automática ("Automatic trial gates passed: False") y que no está cualificado para producción ("Production qualified: false"). La model card incluye una lista de regresiones detectadas en aritmética y diálogo en los nueve idiomas declarados (it, en, ar, zh, fr, de, ja, ko, es), así como regresiones en preservación de código/HTML en coreano.

Se trata, por tanto, de un artefacto en fase temprana de experimentación, útil para quien quiera estudiar el enfoque de adaptadores LoRA intercambiables con caché aislada por identidad base/adaptador/contexto, pero no apto para despliegues reales sin una reevaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base GPTrepublic-Instruct-IT-1.2B-0.2.0 |
| Parametros totales | 18.284.544 (adaptador LoRA); modelo base de ~1,2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante Q4 mencionada en los informes); el adaptador se distribuye en safetensors |
| Idiomas soportados | it, en, ar, zh, fr, de, ja, ko, es (objetivos de entrenamiento y evaluación, no idiomas cualificados) |
| Licencia | liquid-ai-lfm-open-license (etiquetada como "other") |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre el modelo base italiano GPTrepublic-Instruct-IT-1.2B-0.2.0. La model card no detalla el rango, los módulos objetivo ni la composición del dataset de entrenamiento. El sistema del que forma parte mantiene el modelo base residente en memoria y selecciona el adaptador por tarea, con un planificador en GPU que elige el especialista compatible a partir de un catálogo instalado. La caché de estado se aísla por identidad de base/adaptador/contexto y se restaura al volver a un banco compatible, de modo que no es necesario recargar el modelo base por tarea.

No se documenta el número de tokens de entrenamiento, la composición del corpus, ni si hubo RLHF o DPO. La model card indica que los adaptadores de conversación 0.3.0 y matemáticas 0.3.1 están deshabilitados en el catálogo activo y que este adaptador no debe apilarse con ellos. Se mencionan informes con resultados emparejados en HF y en CPU Q4, pero no se incluyen en la información disponible.

## Capacidades

- Generación de texto y respuesta conversacional multi-turno, según los objetivos declarados del adaptador.
- Tareas de texto, HTML y ficheros, que la model card cita como ámbitos de enrutamiento del especialista general.
- Cobertura multilingüe declarada en nueve idiomas (it, en, ar, zh, fr, de, ja, ko, es), aunque el propio autor aclara que son objetivos de entrenamiento y evaluación, no idiomas cualificados.
- Integración en un sistema de enrutamiento por catálogo con planificador en GPU y selección de adaptador por tarea.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre adaptadores LoRA intercambiables: el artefacto sirve para estudiar el mecanismo de selección por tarea y el aislamiento de caché por identidad base/adaptador/contexto descrito en la model card.
- Evaluación de regresiones multilingües: la lista de fallos documentada (aritmética por debajo del 98 %, diálogo por debajo del 95 % en varios idiomas) permite reproducir y ampliar las pruebas de calidad del autor.
- Pruebas de preservación de código y HTML: los informes citados incluyen comprobaciones específicas en coreano, útiles para validar pipelines de generación de marcado.
- Prototipado interno de asistentes en italiano: al mantener el base italiano residente, el adaptador puede probarse en entornos de laboratorio para tareas generales de respuesta y texto.
- Comparación de estrategias de despliegue: la variante GGUF Q4 permite medir el comportamiento en CPU frente a la ejecución en HF, según los informes emparejados que menciona el autor.
- Docencia y formación: como ejemplo documentado de model card con puertas de validación explícitas y resultados negativos, resulta útil para enseñar prácticas de evaluación rigurosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta umbrales de aceptación no superados: aritmética por debajo del 98 % y comprobaciones observables de diálogo por debajo del 95 % en la mayoría de los idiomas, con regresiones críticas de aritmética en árabe, alemán, coreano y español (variante nativa), y empeoramiento del diálogo respecto al base en inglés, francés, español y japonés.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,1 GB en safetensors; el modelo base de ~1,2B debe cargarse aparte.
- VRAM estimada para el conjunto base + adaptador: no disponible en la información proporcionada; para un modelo de ~1,2B en FP16 cabría esperar del orden de 2,5-3 GB, y en Q4 alrededor de 1 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: no disponible. Por tamaño, el base de 1,2B podría ejecutarse en GPU de consumo, pero no hay confirmación del autor.
- Despliegue: PEFT para la carga del adaptador; se menciona una variante GGUF Q4 para CPU. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| GPTrepublic General Multilingual IT02 0.1.0 | 18,3M (adaptador LoRA) sobre base ~1,2B | no disponible | liquid-ai-lfm-open-license | Experimental, no cualificado para producción |
| GPTrepublic-Instruct-IT-1.2B-0.2.0 (modelo base) | ~1,2B | no disponible | liquid-ai-lfm-open-license | Experimental según la model card |
| Adaptadores Conversation 0.3.0 y Math 0.3.1 de GPTrepublic | no disponible | no disponible | no disponible | Deshabilitados en el catálogo activo |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base GPTrepublic-Instruct-IT-1.2B-0.2.0 y no debe apilarse con los adaptadores de conversación o matemáticas retirados.
- El autor declara explícitamente que no ha superado las puertas de validación automática y que no está cualificado para producción; la revisión semántica humana está pendiente.
- Regresiones documentadas en aritmética (por debajo del 98 %) y diálogo (por debajo del 95 %) en la mayoría de los idiomas evaluados, con casos críticos en árabe, alemán, coreano y español.
- Regresión en preservación de código/HTML en coreano, tanto en la variante HF como en la nativa.
- Los nueve idiomas son objetivos de entrenamiento y evaluación, no idiomas cualificados; el rendimiento real por idioma no está garantizado.
- La selección de adaptador "por significado" se describe como capacidad del modelo que debe verificarse en pruebas de red reales; el esquema no la garantiza.
- Las pruebas realizadas no garantizan corrección factual ni matemática general.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia "liquid-ai-lfm-open-license" etiquetada como "other": conviene revisar el enlace de licencia antes de cualquier uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Modelo base: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Licencia: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Documentación citada en la model card: DATA-CARD.md, SOURCES-LICENSES.md y sources.lock.json (incluidos en el repositorio del modelo)
