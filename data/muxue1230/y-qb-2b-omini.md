# MuXue1230/Y-QB-2B-Omini

## Resumen

Y-QB-2B-Omini es un checkpoint experimental de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B-Base, publicado por el usuario MuXue1230. A pesar del nombre "Omini", que sugiere un modelo omni (audio, visión y texto), la propia model card aclara que se trata de una vista previa de desarrollo exclusivamente textual: no es un modelo multimodal completo, sino un primer paso hacia un proyecto mayor que conserva la denominación por motivos de continuidad. El repositorio contiene únicamente los tensores del adaptador LoRA (rango 8, alpha 16) en FP32, no los pesos del modelo base.

El modelo se distribuye como un conjunto de archivos safetensors con tensores LoRA nombrados de forma explícita, con rutas separadas para el canal externo y el de memoria, y no como un directorio PEFT estándar. Esto implica que no puede cargarse con las utilidades habituales de PEFT sin el cargador y el protocolo de inferencia específicos que el autor publica en un Space de Hugging Face. La licencia del adaptador es MIT, mientras que el modelo base se distribuye aparte bajo Apache 2.0.

Su relevancia es limitada y de carácter experimental: el propio autor declara que la aceptación conductual no se ha superado y que las evaluaciones locales son holdouts de desarrollo reutilizados, no un benchmark ciego independiente. Está pensado para quienes quieran reproducir o auditar el protocolo de entrenamiento y evaluación del autor, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B-Base) con adaptador LoRA de rango 8 y alpha 16 |
| Parametros totales | No disponible (el adaptador LoRA es de rango 8; los parámetros del base no se detallan en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los tensores del adaptador se distribuyen en FP32; el base en BF16) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT para el adaptador; el base Qwen/Qwen3.5-2B-Base bajo Apache 2.0 |
| Formato de pesos | safetensors (tensores LoRA; no es un directorio PEFT estándar ni un modelo autónomo) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B-Base, en la revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`, mediante un ajuste LoRA de rango 8 y alpha 16 cuyos tensores se almacenan en FP32. Los pesos se organizan en dos rutas diferenciadas, una externa y otra de memoria, y se acompañan de un archivo `release.json` que registra los módulos objetivo, los hashes inmutables y la revisión local completa. No se incluyen pesos del modelo base en el repositorio.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona atribución al NUS SMS Corpus en `NOTICE.md`, lo que sugiere el uso de ese corpus como parte de los datos, aunque la licencia del modelo no relicencia el corpus de entrenamiento. El protocolo de inferencia y el cargador asociado se publican en el Space del autor, junto con un arnés en C# que gestiona la validación de alcance, los commits de memoria, la interrupción y el olvido.

## Capacidades

- Generación de texto en chino, heredada del modelo base y del ajuste LoRA.
- Canal de memoria separado, diseñado para codificar y recuperar información dentro de las trayectorias de conversación.
- Canal externo para respuestas y gestión de alcance mediante el arnés de validación.
- Soporte de interrupción y olvido de historial gestionado por el arnés en C#.
- Capacidades multimodales (audio, visión): no disponibles; el modelo es exclusivamente textual.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: previsto en el diseño, pero la model card indica fallos en trayectorias completas (0/8) y pérdida de restricciones.
- Modo de razonamiento o etiquetas think: no disponible en la información.

## Casos de uso

- Investigación y auditoría del protocolo de entrenamiento: el repositorio incluye `release.json`, hashes y un informe de revisión local que permiten reproducir y verificar el proceso de ajuste LoRA sobre Qwen3.5-2B-Base.
- Estudio de canales de memoria en conversación: el modelo separa una ruta de memoria de una ruta externa, lo que lo hace útil para experimentar con codificación y recuperación de memoria en diálogos acotados, aunque el autor advierte de fallos de codificación.
- Evaluación de arneses de validación de alcance: el arnés en C# permite probar mecanismos de interrupción y olvido de historial, útil para quienes investigan control de contexto en agentes.
- Reproducción de experimentos locales: dado que el entrenamiento y las pruebas se ejecutan en local, sirve como banco de pruebas para pipelines de ajuste LoRA de bajo coste sobre modelos de 2B.
- Docencia sobre limitaciones de modelos post-entrenados: el modelo documenta explícitamente sus fallos (13/25 en respuestas externas, 17/25 en canal de memoria, 0/8 en trayectorias completas), lo que lo convierte en un caso de estudio sobre evaluación honesta.
- Desarrollo de cargadores personalizados: al no ser un directorio PEFT estándar, requiere un cargador propio, lo que puede interesar a quien diseñe herramientas de carga de adaptadores no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card incluye únicamente métricas de revisión local sobre holdouts de desarrollo reutilizados:

| Metrica (revision local, holdouts de desarrollo) | Resultado |
|---|---|
| Respuestas externas | 13/25 |
| Canal de memoria | 17/25 |
| Trayectorias completas | 0/8 |
| Aceptacion conductual | NO SUPERADA |

El autor advierte que el éxito en el envío del protocolo no equivale a corrección semántica y que estas cifras no constituyen un benchmark ciego independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; depende del modelo base Qwen/Qwen3.5-2B-Base (2B parámetros) más el adaptador LoRA en FP32, que es de pequeño tamaño (repositorio de 0,6 GB).
- GPU recomendadas: no disponibles en la información; por el tamaño del base (2B), cabría esperar ejecución en GPUs de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: probable por el tamaño del base, aunque no confirmada en la información.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor indica que el cargador y el protocolo de inferencia están en el Space de Hugging Face y que la validación se realiza con un arnés en C#.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría, y el carácter experimental y no estándar del adaptador dificulta una comparación directa.

## Limitaciones y advertencias

- Aceptación conductual no superada: el autor declara explícitamente que el modelo puede perder restricciones, atribuir mal las acciones, confundir planes con resultados o fallar al codificar memoria.
- No es un modelo omni: pese al nombre, es exclusivamente textual; las capacidades de audio y visión son parte de un plan futuro, no del checkpoint actual.
- No es un adaptador PEFT estándar: los tensores LoRA requieren un cargador y un protocolo de inferencia específicos; no puede cargarse con las utilidades habituales de PEFT.
- Evaluación no independiente: las métricas proceden de holdouts de desarrollo reutilizados, no de un benchmark ciego, por lo que pueden estar sobreajustadas al proceso de desarrollo.
- Idioma limitado al chino, según la etiqueta de idioma del repositorio.
- Longitud de contexto no documentada, lo que impide planificar su uso en conversaciones largas.
- Licencia: el adaptador es MIT, pero el modelo base se distribuye aparte bajo Apache 2.0; el corpus de entrenamiento (NUS SMS Corpus) no queda relicenciado por la licencia del modelo.
- Sin datos de benchmarks estándar ni de rendimiento en producción, lo que desaconseja su uso comercial o en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuXue1230/Y-QB-2B-Omini
- Space con el cargador y el protocolo de inferencia: https://huggingface.co/spaces/MuXue1230/Y/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Estado de entrenamiento y revisión (referenciado en la model card): TRAINING_STATUS.md (en el repositorio del modelo)
- Atribución del corpus (referenciado en la model card): NOTICE.md (en el repositorio del modelo)
