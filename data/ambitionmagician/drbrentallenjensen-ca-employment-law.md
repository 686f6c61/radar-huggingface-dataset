# ambitionmagician/drbrentallenjensen-ca-employment-law

## Resumen
`ambitionmagician/drbrentallenjensen-ca-employment-law` es un modelo especializado en derecho laboral de California (Estados Unidos), publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se trata de un fine-tuning del modelo base `HuggingFaceTB/SmolLM3-3B` de Hugging Face, con un adaptador especializado fusionado y cuantizado a formato GGUF en Q4_K_M. El resultado es un artefacto de aproximadamente 1,9 GB con 3.075.098.624 parámetros pensado para ejecutarse íntegramente en local, sin conexión ni servicios en la nube.

El problema que aborda es acotado: dudas sobre jornada y horas extra, periodos de comida y descanso, permisos laborales, discriminación y represalias, estructura de reclamaciones al estilo PAGA y comparación entre normativa estatal californiana y federal. La model card declara un delta de +0,6442 en F1 de conjuntos de tokens sobre un examen sellado de derecho laboral de California, con el aviso explícito de que el entrenamiento se basó en datos sintéticos con plantillas.

Su relevancia actual es metodológica más que de producto: muestra el patrón de «un tema por modelo», con adaptadores pequeños fusionados sobre un base de 3B y empaquetado en GGUF Q4_K_M para ejecución offline en hardware común. No obstante, tanto las descargas como los «likes» registrados en el Hub son cero, lo que indica nula tracción pública y ausencia de validación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base SmolLM3-3B (detalles internos del adaptador no disponibles) |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (distribuido mediante la librería gguf) |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer denso de unos 3,08 mil millones de parámetros. Sobre ese base se aplicó un adaptador especializado en derecho laboral de California que, según la model card, fue fusionado y posteriormente cuantizado a GGUF Q4_K_M. La ficha no detalla la configuración del adaptador (rango, módulos objetivo ni hiperparámetros), ni si se empleó QLoRA, LoRA estándar u otra técnica de ajuste; toda esta información figura como no disponible.

El punto crítico del entrenamiento es la naturaleza de los datos: la propia model card advierte de que el entrenamiento fue sintético y con plantillas. El delta publicado de +0,6442 en F1 de conjuntos de tokens se midió sobre un examen sellado y congelado antes del entrenamiento, con un umbral de aceptación de delta ≥ +0,05. La conclusión que el autor explicita es que ese delta demuestra aprendizaje sobre la distribución sintética construida para el experimento, no dominio del dominio en el mundo real. No se mencionan datos sobre número de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO.

## Capacidades
- Generación de texto en inglés con rol conversacional, orientada a preguntas sobre normativa laboral de California.
- Cálculo de obligaciones diarias de periodos de comida y descanso.
- Trazabilidad de la estructura de una reclamación al estilo PAGA.
- Comparativa entre reglas estatales de California y reglas federales en materia de permisos y licencias.
- Explicación de umbrales de horas extra, criterios de clasificación de trabajadores independientes y requisitos formales de los recibos de nómina (wage statements).
- Admitido en ejecución local vía Ollama y runners compatibles con llama.cpp, con etiqueta `endpoints_compatible` en el Hub.
- Capacidades adicionales: no disponible (la model card no declara tool calling,	function calling, soporte de agentes, modo de razonamiento extendido, visión ni audio).

## Casos de uso
- Consulta rápida de obligaciones de comida y descanso: el modelo puede responder preguntas sobre cadencias y duraciones diarias en California, y sirve como primer borrador verificado después contra el texto de la ordenanza aplicable.
- Primera aproximación a la clasificación de trabajadores independientes: útil para repasar los factores del test aplicable antes de escalar el caso a un abogado.
- Generación de borradores educativos sobre estructura de reclamaciones PAGA: el modelo describe el recorrido procedimental y las fases que componen el tipo de reclamación.
- Comparativa educativa entre normativa estatal y federal: permite contrastar reglas de permisos y licencias para material de formación interna o documentación de apoyo.
- Revisión de requisitos formales de los recibos de nómina: apoyo para elaborar listas de comprobación sobre contenido mínimo de wage statements.
- Material de estudio autoguiado en local: al ejecutarse con Ollama y ocupar alrededor de 1,9 GB, puede desplegarse en portátiles sin GPU dedicada para simulacros de preguntas de examen.
- Soporte a equipos de DDJJ o RR. HH. como herramienta de preparación conceptual: no sustituye asesoramiento legal, pero sirve para que personal no jurídico entienda el vocabulario y el marco antes de una reunión con asesoría externa.

## Benchmarks y rendimiento
La única métrica publicada en la información disponible es la del receipt del autor:

| Evaluación | Métrica | Resultado | Base de comparación |
|---|---|---|---|
| Examen sellado de derecho laboral de California | F1 de conjuntos de tokens (delta) | +0,6442 | Umbral de aceptación delta ≥ +0,05 |
| Benchmark de propósito general (MMLU, HumanEval, GSM8K, etc.) | no disponible | no disponible | no disponible |

La caveat asociada es explícita: el delta mide el aprendizaje sobre la distribución sintética del examen, no el dominio de la materia en condiciones reales. El examen fue sellado y congelado antes del entrenamiento. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 2 a 2,5 GB con la cuantización Q4_K_M publicada (archivo de aproximadamente 1,9 GB); en CPU el tamaño en memoria como modelo cargado es del mismo orden.
- GPU recomendadas: no requiere GPU. En caso de usar una, cualquier GPU con más de 4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.); en gamas altas (RTX 4090, A100, H100) el modelo queda enormemente sobredimensionado en cómputo y solo aprovecha ancho de banda de memoria.
- Cabe en GPU de consumo: sí, prácticamente en cualquier tarjeta con ≥ 4 GB de VRAM, y también en CPU con 4 GB de RAM disponibles.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ca-employment-law`), llama.cpp y cualquier runner compatible con GGUF; el Hub marca `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-ca-employment-law | 3,08B | no disponible | delta +0,6442 F1 en examen sintético propio | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3,08B | no disponible en esta ficha | benchmarks del base fuera del alcance de esta ficha | Apache-2.0 | safetensors y GGUF en Hugging Face |
| Otros especialistas legales GGUF de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa significativa es frente al modelo base: el especialista añade ajuste en el dominio laboral de California a costa de la cobertura generalista, ya que la model card insiste en «un tema por modelo». No se dispone de datos para una comparación cuantitativa frente a otros especialistas legales de tamaño equivalente.

## Limitaciones y advertencias
- Entrenamiento sintético con plantillas: el delta de +0,6442 en el examen sellado prueba ajuste a esa distribución sintética, no competencia real en derecho laboral de California.
- Riesgo de alucinación asumido por el propio autor: «puede resultar fluido y equivocado»; toda afirmación operativa debe verificarse contra fuentes primarias.
- No es asesoramiento legal: para un asunto concreto hace falta un abogado admitido en California.
- Cobertura idiomática limitada al inglés, sin soporte declarado de castellano ni de otras lenguas.
- Contexto no declarado en la información disponible, por lo que no se pueden planificar flujos que requieran ventanas largas.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el base SmolLM3-3B puede introducir sus propios términos, no detallados en la ficha.
- Cero descargas y cero «likes» en el Hub: no existe evidencia pública de validación por terceros.
- Contenido legal sensible y sujeto a cambios normativos: vencimiento temporal de las respuestas y ausencia de mecanismos de actualización documentados.
- Riesgo de sesgo derivado de plantillas sintéticas para la generación de datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ca-employment-law
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ca-employment-law
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
