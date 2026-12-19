# Manugangadhar/factorymind-ai-lora-run2

## Resumen

FactoryMind AI LoRA Run 2 es un adaptador LoRA experimental orientado al dominio de la fabricación y el mantenimiento predictivo, desarrollado por el usuario Manugangadhar para el reto HackCulture AI Engineer Challenge bajo el tema "Build, Customize & Release Your Model". No es un modelo completo, sino un artefacto PEFT que debe cargarse sobre un modelo base de la familia Qwen3.5-2B para poder realizar inferencia.

El adaptador se entrenó mediante la plataforma Adaption AutoScientist con un único ciclo de iteración sobre un conjunto de datos de instrucciones de fabricación de 1.000 registros, cuyas columnas de entrenamiento fueron `original_prompt` y `original_completion`. El resultado reportado es una tasa de victoria (win rate) del 31,25% en la evaluación comparativa, frente al 23,16% de la ejecución anterior, y una pérdida de evaluación final de 1,446533.

Su relevancia es limitada y de carácter puramente investigador: se trata de un prototipo temprano con métricas por debajo del objetivo declarado del 70%, sin inferencia local verificada de forma independiente y sin licencia especificada. Resulta útil como ejemplo de flujo de trabajo de ajuste fino con LoRA en un dominio industrial, pero no está listo para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base de la familia Qwen3.5-2B (transformer) |
| Parametros totales | No disponible (el adaptador LoRA no declara su número de parámetros; el modelo base es de 2B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) empaquetado con la librería PEFT. La arquitectura subyacente corresponde a la familia Qwen3.5-2B, según el registro de entrenamiento, que identifica `Qwen/Qwen3.5-2B`; sin embargo, la configuración empaquetada del adaptador referencia `togethercomputer/Qwen3.5-2B`, y la compatibilidad entre ambos identificadores no ha sido verificada de forma independiente. El repositorio contiene `adapter_model.safetensors`, `adapter_config.json`, ficheros de tokenizer, configuración de modelo y procesador, y metadatos de entrenamiento.

El entrenamiento se realizó en la plataforma Adaption AutoScientist (ID de experimento `5fe00435-26a1-4b62-be87-f5f507ef5f6a`), con estado "Succeeded" y una única iteración completada. El conjunto de datos empleado en esta segunda ejecución fue un dataset de instrucciones de fabricación subido por separado y verificado en bruto, con 1.000 registros y columnas `original_prompt` y `original_completion`. El dataset final curado V8 se completó después del entrenamiento y no se utilizó en este experimento. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, ni el número de tokens de entrenamiento.

## Capacidades

- Ajuste de dominio para asistencia en conocimiento de fabricación y mantenimiento predictivo, según la intención declarada del autor.
- Generación de texto condicionada por instrucciones en el dominio industrial, heredada del modelo base Qwen3.5-2B más el adaptador.
- Soporte de tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara idiomas soportados.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles en la información proporcionada.
- No se ha verificado inferencia local independiente del adaptador.

## Casos de uso

- Asistencia a técnicos de mantenimiento en consultas sobre procedimientos: el adaptador se cargaría sobre el modelo base Qwen3.5-2B para responder preguntas de dominio industrial, aunque su win rate del 31,25% obliga a tratar las respuestas como sugerencias no vinculantes.
- Prototipado de asistentes de conocimiento de planta en entornos de investigación: útil para experimentar con flujos de ajuste LoRA sobre datos de fabricación de 1.000 registros y comparar ejecuciones (Run 1 frente a Run 2).
- Clasificación o etiquetado asistido de incidencias: el adaptador podría evaluarse como base para tareas de triaje de mantenimiento predictivo, siempre que se mida precisión real, ya que el autor advierte que el win rate no es exactitud de clasificación.
- Generación de borradores de documentación técnica: el modelo base más el adaptador puede redactar resúmenes de procedimientos a partir de prompts estructurados, con revisión humana obligatoria.
- Banco de pruebas para pipelines de ajuste fino con PEFT: el repositorio sirve como ejemplo reproducible de entrenamiento LoRA con Adaption AutoScientist, incluyendo comparativa de métricas entre iteraciones.
- Investigación académica sobre adaptación de dominio en industria: el adaptador permite estudiar el efecto de un dataset pequeño (1.000 registros) sobre un modelo de 2B en un dominio vertical.
- Integración experimental en asistentes de soporte interno: solo en entornos no críticos y con validación previa, dado que no se ha verificado la inferencia local ni la compatibilidad del identificador del modelo base.

## Benchmarks y rendimiento

| Metrica | Run 1 | Run 2 |
|---|---:|---:|
| Best win rate | 23,16% | 31,25% |
| Final evaluation loss | 1,464722 | 1,446533 |
| Iteraciones completadas | 1 | 1 |

Run 2 mejoró el best win rate en 8,09 puntos porcentuales respecto a Run 1. El autor advierte explícitamente de que el win rate no es exactitud de clasificación y de que la mejor exactitud no estaba disponible en los resultados de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; depende del modelo base Qwen3.5-2B y de la cuantización elegida, que no se especifica.
- GPU recomendadas: no disponibles; al tratarse de un adaptador sobre un modelo de 2B, cabría esperar ejecución en GPU de consumo, pero no hay datos verificados.
- Cabe en consumer GPU: no confirmado; no se ha verificado inferencia local independiente.
- Opciones de despliegue: no disponibles; el repositorio usa PEFT y safetensors, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (adaptadores LoRA de dominio industrial sobre modelos de 2B) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El adaptador no es un modelo completo: requiere un modelo base compatible de la familia Qwen3.5-2B.
- La compatibilidad entre los identificadores `Qwen/Qwen3.5-2B` y `togethercomputer/Qwen3.5-2B` no está verificada.
- No se ha verificado la inferencia local de forma independiente.
- El best win rate reportado (31,25%) queda muy por debajo del objetivo declarado del 70%.
- El rendimiento en escenarios reales de fabricación no está establecido.
- El win rate no equivale a exactitud de clasificación; no hay métricas de precisión o recall publicadas.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no declarados; el comportamiento multilingüe es desconocido.
- Sesgos conocidos: no documentados, aunque el entrenamiento con 1.000 registros de un dominio concreto puede inducir sobreajuste y sesgo hacia ese dataset.
- Riesgo de alucinación: no cuantificado; en un prototipo experimental con pérdida de evaluación de 1,446533 debe asumirse un riesgo elevado.
- El autor advierte de que no es un sistema certificado de diagnóstico, mantenimiento, seguridad ni control de máquinas, y de que sus salidas no deben ser la única base para decisiones de parada, reinicio, mantenimiento o seguridad.
- Se recomienda seguir la documentación del fabricante (OEM), los procedimientos de planta y el juicio de ingeniería cualificado.

## Enlaces

- Hugging Face: https://huggingface.co/Manugangadhar/factorymind-ai-lora-run2
- GitHub del proyecto: https://github.com/dhanvik1991/factorymind-ai
- Comparativa de entrenamiento: https://github.com/dhanvik1991/factorymind-ai/blob/main/reports/training_comparison.md
