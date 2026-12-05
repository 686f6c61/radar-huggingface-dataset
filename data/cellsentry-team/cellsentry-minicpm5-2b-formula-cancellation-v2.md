# cellsentry-team/cellsentry-minicpm5-2b-formula-cancellation-v2

## Resumen

CellSentry MiniCPM5-2B Formula Cancellation v2 es un adaptador LoRA (y su versión fusionada en GGUF) construido sobre el modelo base openbmb/MiniCPM5-2B, con 2.516.756.480 parámetros totales. Lo desarrolla el equipo cellsentry-team como un artefacto de compatibilidad y línea base histórica ("legacy-baseline") para una tarea muy concreta: la revisión de fórmulas de hoja de cálculo y la detección de errores que justifiquen la cancelación o anulación de una fórmula. No es un modelo de propósito general, sino un ajuste fino orientado a un flujo de auditoría de hojas de cálculo.

El modelo se distribuye en dos formatos: el adaptador PEFT en la raíz del repositorio, que requiere el commit fijo f97400052a43d642bbc6e9975e2397e3ae6a6b52 del modelo base, y un archivo GGUF fusionado de 1.561.314.592 bytes con cuantización Q4_K_M para inferencia autónoma. La model card lo describe explícitamente como un "modelo generativo de chat con LoRA/fusionado", no como una cabeza de clasificación escalar, y advierte de que se conserva únicamente por compatibilidad, comparación de evaluación y recuperación, no como candidato promovido por defecto.

Su relevancia actual es acotada y de carácter archivístico: sirve como referencia de evaluación frente a versiones posteriores del sistema CellSentry y como artefacto reproducible con sumas SHA256 documentadas. La licencia es Apache-2.0 y los idiomas declarados son chino (zh) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base MiniCPM5-2B) con adaptador LoRA; versión fusionada en GGUF |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto de inferencia recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado); adaptador PEFT en safetensors sin cuantizar |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 (conservar LICENSE y NOTICE.txt) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B, un transformer decoder-only de aproximadamente 2.500 millones de parámetros, sobre el que se aplica un ajuste fino mediante LoRA. El repositorio contiene tanto el adaptador PEFT (que debe cargarse sobre el commit exacto del modelo base indicado, sin apilar el adaptador v1 anterior) como una versión fusionada exportada a GGUF en cuantización Q4_K_M, con un tamaño de 1.561.314.592 bytes y SHA256 61d9c8ab8007dbbde0eb004089d1411fb6ec7167031f9d6fcc5b521fe8ebe49a.

Según la model card, en esta versión v2 solo se entrenó la tarea de revisión de fórmulas; los resultados de PII y extracción fueron únicamente comprobaciones de regresión. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El protocolo de inferencia recomendado es usar la plantilla de chat guardada con el modo thinking desactivado, contexto de 1024 tokens, temperatura 0 y un máximo de 420 tokens de salida, procesando una alerta por petición.

## Capacidades

- Generación de texto conversacional orientada a la revisión de fórmulas de hoja de cálculo.
- Emisión de resultados de auditoría en formato JSON con un campo isValid, donde isValid=true significa que la incidencia detectada es un error real (no que la fórmula sea válida).
- Detección y justificación de cancelaciones/anulaciones de fórmulas en un flujo de auditoría de hojas de cálculo.
- Procesamiento de una alerta por petición con salida acotada a 420 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el protocolo está diseñado para una única alerta por petición.
- Capacidades multilingües: chino e inglés.
- Capacidades especiales: modo thinking desactivado de forma obligatoria en el protocolo recomendado; sin visión ni audio.

## Casos de uso

- Auditoría de fórmulas en hojas de cálculo: el modelo recibe una alerta sobre una fórmula y devuelve un JSON de auditoría indicando si la incidencia es un error real, adecuado por su ajuste específico en la tarea de revisión de fórmulas.
- Comparación de evaluaciones entre versiones del sistema CellSentry: al ser una línea base histórica con resultados agregados conservados en el directorio evaluation/, sirve para medir regresiones de versiones posteriores.
- Reproducción de resultados de referencia: el GGUF fusionado con SHA256 documentado permite reconstruir inferencias históricas de forma determinista con temperatura 0.
- Validación de pipelines de cancelación de fórmulas: útil para probar mecanismos de "gate" de seguridad que deciden si una fórmula debe anularse, con la advertencia de que la precisión registrada no alcanza el objetivo del 95 %.
- Despliegue en entornos con recursos limitados: el archivo GGUF Q4_K_M de aproximadamente 1,56 GB permite ejecutar el modelo en hardware modesto mediante llama.cpp u Ollama.
- Investigación sobre calibración de umbrales de seguridad: los resultados de external580 (75,6 % de precisión bruta) y del gate seleccionado por validación (77,3 %) permiten estudiar el compromiso entre anulaciones seguras e inseguras.
- Integración en flujos de revisión documental interna: como componente de solo lectura que propone hallazgos, siempre con validación humana posterior de identidades y JSON.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| external580, precision bruta de anulacion | 65/86 = 75,6 % | 21 errores reales anulados incorrectamente |
| external580, gate seleccionado por validacion | 58/75 = 77,3 % | 17 anulaciones inseguras |
| Objetivo externo | 95 % | No alcanzado |
| synthetic480 (gate) | no disponible en cifras | La model card indica que no establece seguridad en el mundo real |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para el GGUF Q4_K_M fusionado; el adaptador PEFT requiere cargar el modelo base MiniCPM5-2B completo (unos 5 GB en fp16) más el adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para el GGUF cuantizado; para el adaptador PEFT en fp16 se recomienda al menos 8 GB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con el GGUF Q4_K_M.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF; bibliotecas PEFT/Transformers para el adaptador sobre el modelo base fijado.
- Latencia y throughput estimados: no disponibles; el protocolo limita la salida a 420 tokens y el contexto a 1024, lo que acota el coste por petición.
- La model card no aprueba el despliegue en móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellSentry MiniCPM5-2B Formula Cancellation v2 | 2.516.756.480 | 1024 (protocolo) | Revision de formulas (LoRA sobre MiniCPM5-2B) | Apache-2.0 | Hugging Face, GGUF incluido |
| openbmb/MiniCPM5-2B (modelo base) | ~2.500 millones | no disponible | Modelo generico de chat | no disponible en la informacion | Hugging Face |
| Alternativas de revision de formulas especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo se entrenó la revisión de fórmulas en v2; los resultados de PII y extracción son solo comprobaciones de regresión.
- Riesgo de alucinación y de falsos negativos: en external580 se anularon incorrectamente 21 errores reales (precisión del 75,6 %); el gate seleccionado por validación dejó 17 anulaciones inseguras (77,3 %), por debajo del objetivo del 95 %.
- El campo isValid=true indica que la incidencia es un error real, no que la fórmula sea válida; una mala interpretación invierte el significado del resultado.
- Las identidades devueltas y el JSON requieren validación; ante fallo debe preservarse el hallazgo original.
- No está aprobado para anulación automática, despliegue en móvil ni sustitución del modelo por defecto.
- Los resultados de synthetic480 no demuestran seguridad en el mundo real.
- El adaptador PEFT exige el commit exacto del modelo base y no debe apilarse con el adaptador v1 anterior.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero obliga a conservar LICENSE y NOTICE.txt.

## Enlaces

- Hugging Face: https://huggingface.co/cellsentry-team/cellsentry-minicpm5-2b-formula-cancellation-v2
- Model card original completa: https://huggingface.co/OriginTone/cellsentry-minicpm5-2b-formula-cancellation-v2/blob/ffaa261f5d7732848fb726dd15224035b8e63c8d/README.md
- Proyecto CellSentry: https://github.com/almax000/cellsentry
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
