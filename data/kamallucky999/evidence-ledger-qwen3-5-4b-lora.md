# Kamallucky999/Evidence-Ledger-Qwen3.5-4B-LoRA

## Resumen

Evidence-Ledger-Qwen3.5-4B-LoRA es un adaptador LoRA en inglés publicado por el usuario Kamallucky999 sobre el modelo base Qwen/Qwen3.5-4B. Su propósito declarado es asistir a un redactor en la inspección de evidencia dentro de un currículum vitae redactado (anonimizado), evaluando tres requisitos de puesto mediante una rúbrica estructurada de puntos y citas literales. No es un modelo completo: el repositorio excluye los pesos del modelo base y solo distribuye la actualización LoRA.

El adaptador se entrenó con 1.000 pares sintéticos en inglés generados por la plataforma Adaption, con un objetivo de revisión estructurada de tres habilidades fundamentada en cuatro a ocho líneas de evidencia. La configuración seleccionada fue LoRA supervisado de una época, rango 8, alpha 16, dropout 0,05 y tasa de aprendizaje 0,00002 con planificador coseno. El propio autor advierte que el modelo base sin ajustar fue preferido en el 62 % de las comparaciones frente al 38 % del adaptador, por lo que el checkpoint es útil sobre todo para estudiar un modo de fallo (descenso de la pérdida de validación sin mejora en preferencia) y no como herramienta de producción.

El adaptador contiene 10.616.832 valores float32 en 256 tensores distribuidos en 32 capas. La licencia del adaptador no está especificada de forma independiente; el modelo base Qwen3.5-4B se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; 32 capas, 256 tensores |
| Parametros totales | 10.616.832 valores float32 en el adaptador (el modelo base no se distribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se exporta en float32; la cuantizacion depende del base) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible para el adaptador; modelo base Apache 2.0 (Copyright 2026 Alibaba Cloud) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base no se incluye |

## Arquitectura y entrenamiento

El adaptador es una actualización LoRA de rango 8 y alpha 16 aplicada sobre un checkpoint compatible de Qwen3.5-4B. El export identifica al padre como `togethercomputer/Qwen3.5-4B` sin revisión inmutable registrada, mientras que la plataforma Adaption nombra a `Qwen/Qwen3.5-4B`; la arquitectura pública coincide en dimensiones de tensores, pero el autor advierte que esto no establece equivalencia de pesos. El adaptador se distribuye con 10.616.832 valores float32 en 256 tensores repartidos en 32 capas.

El entrenamiento empleó 1.000 pares sintéticos en inglés generados por Adaption Adaptive Data, con el objetivo de producir una revisión estructurada de tres habilidades, cada una puntuada de 0 a 2 y fundamentada en citas literales de cuatro a ocho líneas. Adaption AutoScientist seleccionó LoRA supervisado durante una época, rango 8, alpha 16, dropout 0,05 y learning rate 0,00002 con planificador coseno. La pérdida de validación descendió de 1,227 en el paso 5 a 1,116 en el paso 25. Existe una discrepancia no resuelta: la plataforma indica batch size 8 y el estado del entrenador exportado indica batch size 1. El número y la composición de filas de entrenamiento y test no se establecieron. Un análisis de Adaption Visualize detectó 2.265 de 2.395 fragmentos de cita elegibles en la entrada completa (incluidos los briefs de puesto) y 43 discrepancias de totales frente al cálculo heurístico en 354 respuestas de entrenamiento con tres tokens de punto legibles; los otros 646 no se puntuaron. Ninguna de estas estadísticas mide la calidad de salida del modelo.

## Capacidades

- Generación de texto en inglés orientada a revisión estructurada de evidencia documental.
- Puntuación de requisitos de puesto en una rúbrica de 0 a 2 puntos por habilidad (trabajo directo, trabajo adyacente parcial, sin soporte).
- Cálculo de una puntuación de ajuste ("Fit score") sobre 100 a partir de seis puntos.
- Citación literal de evidencia numerada presente en la entrada.
- Sugerencia de un siguiente paso veraz para el candidato.
- Soporte de chat template del modelo base con `enable_thinking=False` en el ejemplo de carga.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Estudio de modos de fallo en ajuste fino: el adaptador sirve para analizar cómo un descenso de la pérdida de validación (de 1,227 a 1,116) no garantiza preferencia humana, ya que el modelo base ganó el 62 % de las comparaciones frente al 38 % del adaptador.
- Experimentos de evaluación con rúbricas: permite probar pipelines de puntuación estructurada (0/1/2 por habilidad) sobre textos ficticios o totalmente anonimizados, con revisión humana obligatoria del resultado.
- Investigación sobre grounding de citas: útil para estudiar cómo un adaptador aprende a citar fragmentos literales y dónde falla (por ejemplo, citas verdaderas que describen aspiraciones o negaciones).
- Docencia y formación en evaluación de modelos: el caso documentado de divergencia entre pérdida y preferencia es un ejemplo didáctico reproducible con los scripts de verificación incluidos.
- Verificación estructural de adaptadores: el script `check_adapter.py` permite comprobar la integridad del export (256 tensores, 32 capas) contra `adapter_check.json`.
- Prototipado de asistentes de revisión de currículums en entornos controlados: solo con documentos ficticios o redactados y sin uso para comparar personas, clasificar candidatos ni tomar decisiones de empleo.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Adaption AutoScientist (segundo dataset del proyecto) | Base 62 % / Adaptador 38 % de comparaciones ganadas | Redondeado tal como se muestra; el número de comparaciones y los detalles del juez no están disponibles |
| Evaluación independiente con modelo congelado | No disponible | El autor indica que no se realizó |
| Pérdida de validación | 1,227 (paso 5) → 1,116 (paso 25) | No se estableció el número ni la composición de filas de train/test |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor no formula ninguna afirmación de precisión ni de mejora.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; el adaptador pesa aproximadamente 42,5 MB en float32 (10.616.832 valores) y se suma a la huella del modelo base Qwen3.5-4B, que no se distribuye en este repositorio.
- GPU recomendadas: no disponible; depende del checkpoint base verificado que se cargue.
- Cabe en GPU de consumo: no disponible; depende del base y de la cuantización aplicada al base.
- Opciones de despliegue: carga mediante PyTorch, Transformers con soporte Qwen3.5 (el config de export declara Transformers 5.13.0), PEFT y Accelerate, con `PeftModel.from_pretrained` y `device_map="auto"`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La receta de carga del autor no ha sido validada en ejecución contra el modelo padre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evidence-Ledger-Qwen3.5-4B-LoRA | 10,6 M en adaptador LoRA (base 4B no incluido) | No disponible | Base 62 % vs adaptador 38 % en evaluación propia | Adaptador no disponible; base Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (modelo base) | 4B (según denominación) | No disponible | Referencia del adaptador; ganó el 62 % de las comparaciones | Apache 2.0 | Hugging Face |
| togethercomputer/Qwen3.5-4B (padre alternativo citado en el export) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros adaptadores LoRA de la misma categoría (grounding de evidencia en currículums).

## Limitaciones y advertencias

- El modelo base sin ajustar fue preferido en el 62 % de las comparaciones frente al adaptador (38 %), por lo que el adaptador no demuestra mejora sobre el padre.
- No se realizó evaluación independiente con modelo congelado ni validación en el mundo real o demográfica.
- El adaptador no incluye los pesos del modelo base; el export identifica a `togethercomputer/Qwen3.5-4B` sin revisión inmutable y la plataforma nombra a `Qwen/Qwen3.5-4B`, sin que se haya establecido equivalencia de pesos.
- La receta de carga proporcionada no ha sido validada en ejecución contra el modelo padre.
- Discrepancia no resuelta en el batch size de entrenamiento: 8 según la plataforma, 1 según el estado del entrenador.
- No se estableció el número ni la composición de filas de entrenamiento y test; los datos son 1.000 pares sintéticos en inglés generados por IA.
- Riesgo de alucinación y de citas engañosas: una frase de un requisito puede parecer evidencia y una cita verdadera puede describir una aspiración o una negación.
- Solo inglés; no se declara soporte multilingüe.
- Uso prohibido por el autor para comparar personas, clasificar candidatos o tomar decisiones de empleo; solo con texto ficticio o totalmente anonimizado.
- Licencia del adaptador no disponible de forma independiente; el autor indica que la plantilla de entrenamiento original no especificó términos separados para el adaptador.
- El número de descargas y likes es 0, y el repositorio tiene un tamaño de 0,0 GB, lo que refleja que solo contiene el adaptador.
- Toda la asistencia técnica, los datasets y el código de evaluación se generaron con ayuda de IA, según el autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Kamallucky999/Evidence-Ledger-Qwen3.5-4B-LoRA
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Licencia del modelo base (Apache 2.0): https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Padre alternativo citado en el export: https://huggingface.co/togethercomputer/Qwen3.5-4B (referencia textual del autor, sin URL verificada en la información disponible)
