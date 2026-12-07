# llmkat/hybrid-drafter

## Resumen

`llmkat/hybrid-drafter` es un modelo borrador (draft model) de una sola capa de arquitectura Llama, con 4.667.787 parámetros totales y pesos en safetensors, publicado por el usuario llmkat bajo licencia MIT. No es un modelo de propósito general: está diseñado específicamente como pieza auxiliar para decodificación especulativa junto a un modelo objetivo de la familia `llmkat/qwen3.5`, compartiendo su tokenizer.

Su función es servir de instrumento de verificación en el arnés de pruebas `llmkat`. El modelo propone el token clave correcto tras cada puntero y la etiqueta `<miss>` tras cualquier otra entrada, de modo que el motor de inferencia acepta y rechaza borradores en un patrón fijo y predecible. Si la salida del sistema bajo prueba cambia respecto a la referencia, el fallo es atribuible a una lectura incorrecta del bloque de caché KV o del estado recurrente, no a una diferencia de redondeo.

Es relevante para desarrolladores de motores de inferencia (vLLM, SGLang) que necesiten validar la corrección de sus implementaciones de decodificación especulativa. La separación de márgenes es de aproximadamente 39 nats por token correcto, lo que convierte cualquier discrepancia en una señal inequívoca de error de implementación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama de una sola capa (modelo borrador) |
| Parametros totales | 4.667.787 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una implementación de una sola capa de tipo Llama, con el mismo tokenizer que `llmkat/qwen3.5`. No se trata de un modelo entrenado de forma convencional para generación de lenguaje: su comportamiento está definido para emitir el token clave correcto después de cada puntero y la etiqueta `<miss>` en cualquier otro caso. Esta política determinista produce un patrón fijo de aceptación y rechazo en el motor de decodificación especulativa, lo que permite verificar que la salida final no varía independientemente de las decisiones del borrador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card indica que los detalles de funcionamiento, resultados y límites se encuentran en el repositorio `github.com/sansblues/llmkat`.

## Capacidades

- Generación de borradores para decodificación especulativa: propone tokens candidatos que el modelo objetivo verifica.
- Emisión determinista de tokens clave tras punteros y de la etiqueta `<miss>` en el resto de casos, generando un patrón de aceptación/rechazo predecible.
- Verificación de correctitud de motores de inferencia: detecta lecturas erróneas de bloques de caché KV o de estado recurrente.
- Integración con vLLM mediante `--speculative-config` con método `draft_model` y `num_speculative_tokens: 3`.
- Compatibilidad declarada con SGLang según las etiquetas del repositorio.
- Compartición de tokenizer con el modelo objetivo `llmkat/qwen3.5`.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling ni multilingüismo; el modelo no está pensado para ello.

## Casos de uso

- Validación de implementaciones de decodificación especulativa: se configura como borrador de `llmkat/qwen3.5` en vLLM y se ejecuta `check.py` con la familia `shared` y dos pasadas para comprobar que la salida no cambia.
- Pruebas de regresión en motores de inferencia: al ser el patrón de aceptación y rechazo fijo, cualquier desviación en la salida final delata un fallo en la gestión de caché KV o estado recurrente.
- Depuración de kernels de atención y caché: el margen de unos 39 nats por token correcto hace que un token erróneo no pueda atribuirse a diferencias de redondeo en punto flotante.
- Integración continua en proyectos de servidores de inferencia: el modelo es lo bastante pequeño (4,7 M de parámetros) para ejecutarse en cualquier entorno de CI sin requisitos de GPU significativos.
- Verificación de compatibilidad entre versiones de vLLM o SGLang: permite comprobar que una actualización del motor no altera el comportamiento de la decodificación especulativa.
- Pruebas de las banderas propias del servidor: la model card indica que las funcionalidades bajo prueba son los flags del propio servidor, por lo que sirve para validar su correcta propagación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que cada token correcto gana por unos 39 nats, dato que actúa como margen de verificación y no como métrica de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 4,7 M de parámetros con pesos safetensors.
- GPU recomendadas: cualquier GPU con suficiente memoria para alojar simultáneamente el modelo objetivo; el borrador en sí no impone requisitos relevantes.
- Cabe en cualquier GPU de consumo e incluso en CPU para pruebas aisladas.
- Opciones de despliegue: vLLM con `--speculative-config` (método `draft_model`); SGLang según las etiquetas del repositorio; transformers como librería declarada.
- Latencia y throughput: no disponibles. El coste computacional del borrador es despreciable frente al del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llmkat/hybrid-drafter | 4,7 M | no disponible | Borrador de verificación para decodificación especulativa | MIT | Hugging Face |
| llmkat/qwen3.5-draft | no disponible | no disponible | Borrador de decodificación especulativa para qwen3.5 | MIT (según model card) | Hugging Face |
| Borradores EAGLE / Medusa | variable | no disponible | Decodificación especulativa de propósito general | variable | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: no debe emplearse para generación de texto, razonamiento ni tareas de usuario final.
- Su comportamiento está restringido a un patrón fijo de propuesta de tokens; no generaliza a otros modelos objetivo ni a otros tokenizers.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática, al no ser aplicables a su función de verificación.
- La licencia MIT permite uso comercial, pero el modelo carece de utilidad comercial fuera del ámbito de pruebas de motores de inferencia.
- La model card está etiquetada como contenido de testing; conviene tratarla como herramienta de validación y no como artefacto de producción.
- El repositorio tiene un tamaño de 0,0 GB y 55 descargas, lo que sugiere un artefacto de pruebas de escasa adopción; verificar su vigencia antes de integrarlo en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/llmkat/hybrid-drafter
- Modelo objetivo: https://huggingface.co/llmkat/qwen3.5
- Modelo borrador relacionado: https://huggingface.co/llmkat/qwen3.5-draft
- Repositorio del arnés de pruebas: https://github.com/sansblues/llmkat
