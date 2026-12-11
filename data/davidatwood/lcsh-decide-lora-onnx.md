# DavidAtwood/lcsh-decide-lora-onnx

## Resumen

`DavidAtwood/lcsh-decide-lora-onnx` es un conjunto de adaptadores LoRA y builds ONNX derivados de `fastino/GLiNER2.5-Decide`, un modelo especializado en extracción de entidades y clasificación de relaciones. El autor, David Atwood, lo ha ajustado para una tarea muy concreta dentro de la biblioteconomía: evaluar la construcción de encabezamientos de materia de la Library of Congress (LCSH). El modelo no valida si un encabezamiento es correcto, sino que produce evidencia de revisión: si una subdivisión encaja con su encabezamiento principal, si un lugar debe codificarse como subdivisión geográfica o temática, y qué tipo de encabezamiento es.

El repositorio contiene el adaptador LoRA compartido (r=16, alpha=32) para siete tareas, junto con dos exportaciones ONNX: una en int8 con cuantización dinámica por canal (629 MiB) y otra en fp32 (1.693 MiB). El adaptador se mantiene como rama separada dentro del grafo ONNX en lugar de fusionarse con los pesos base, de modo que el comportamiento coincide con el de entrenamiento y evaluación. La licencia es Apache 2.0 y el tamaño total del repositorio es de 7,5 GB.

La relevancia de este modelo es acotada pero clara: cubre un nicho de catalogación bibliotecaria donde las alternativas generalistas no ofrecen etiquetas específicas de LCSH ni calibración sobre datos de autoridad de la Library of Congress. La revisión 3 (17 de noviembre de 2026) amplía la tarea de tipo de encabezamiento a 18 etiquetas e incorpora datos de entrenamiento de LCDGT y LCGFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base GLiNER2) con adaptadores LoRA; exportación ONNX con rama LoRA separada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámica por canal (ONNX); fp32 sin cuantizar |
| Idiomas soportados | no disponible (entrenado sobre datos LCSH en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), ONNX (int8 y fp32) |

## Arquitectura y entrenamiento

El modelo base es `fastino/GLiNER2.5-Decide`, a su vez ajustado desde `fastino/gliner2-large-v1`. Sobre él se aplica un LoRA de rango 16 y alpha 32, con una única rama compartida para siete tareas: ajuste de uso (primera posición y todas las posiciones), hojas de instrucción raras, negativos duros, cadenas de lugar, lugar-o-tema y tipo de encabezamiento. En las exportaciones ONNX el adaptador no se fusiona: cada proyección de atención adaptada conserva el matmul original más un par de matmuls de rango 16 escalados por 2,0, lo que reproduce exactamente el cálculo de entrenamiento.

El entrenamiento de la revisión 3 incorpora etiquetas LCDGT y LCGFT, filas para hojas de instrucción raras, negativos duros y pares incorrectos extraídos de prohibiciones en las hojas de instrucción. Parte de los datos de entrenamiento fueron escritos o etiquetados por Claude: etiquetas de clase social y clase de personas, 434 filas sintéticas de tipo de encabezamiento, 148 filas de ajuste de uso y 1.383 pares incorrectos. Los conjuntos de validación y calibración se derivan exclusivamente de datos de autoridad de la Library of Congress. Los cortes de calibración (log-odds de desajuste) se ajustaron sobre 6.000 encabezamientos autorizados y se comprobaron sobre otros 6.000 con onnxruntime 1.23.2.

## Capacidades

- Clasificación de ajuste de uso: determina si una subdivisión encaja con su encabezamiento principal, tanto en primera posición como en cualquier posición.
- Distinción lugar/tema: decide si un lugar debe codificarse como subdivisión geográfica o temática (AUC 0,998).
- Validación de cadenas de lugar: evalúa la coherencia de cadenas de subdivisiones geográficas (AUC 0,932-0,935).
- Clasificación de tipo de encabezamiento: 18 etiquetas en la revisión 3 (edificio, clase de personas, evento, forma literaria, género musical, nacionalidad, otro tipo de obra, lugar, grupo religioso, entre otras).
- Detección de hojas de instrucción raras y negativos duros.
- Salida de evidencia de revisión, no veredictos: puntuaciones calibradas con cortes específicos por build.
- No soporta tool calling, agentes ni generación de texto libre; es un clasificador/puntuador, no un modelo generativo conversacional.
- Capacidades multilingües: no disponible; el dominio es LCSH en inglés.

## Casos de uso

- Revisión asistida de catalogación: el modelo puntúa encabezamientos LCSH propuestos y marca aquellos cuyo log-odds de desajuste supera el corte calibrado (3,21 para ajuste de uso en int8), de modo que el catalogador revisa solo los casos dudosos.
- Control de calidad en pipelines MARC: integrado como paso previo a la publicación de registros, detecta subdivisiones mal construidas o codificadas como geográficas cuando deberían ser temáticas.
- Formación de catalogadores: genera evidencia sobre por qué un encabezamiento merece revisión, útil en entornos docentes donde se explica la construcción de LCSH.
- Migración de datos legacy: al procesar lotes de encabezamientos históricos, el modelo clasifica el tipo de encabezamiento con 18 categorías y señala inconsistencias.
- Despliegue en CPU sin GPU: el build int8 (629 MiB) está pensado para inferencia en CPU con onnxruntime, adecuado para servidores de biblioteca sin aceleradores.
- Comparación de variantes de encabezamiento: dado un encabezamiento y varias subdivisiones candidatas, el modelo ordena por ajuste de uso y permite elegir la más plausible.
- Auditoría de pares incorrectos: con los 1.383 pares incorrectos de entrenamiento como referencia, se pueden construir pruebas de regresión para validar cambios en el pipeline de catalogación.

## Benchmarks y rendimiento

Resultados de la model card (AUC en PyTorch con adaptador aplicado, salvo donde se indica):

| Tarea | v2 | v3 |
|---|---|---|
| Ajuste de uso, primera posición | 0,972 | 0,972 |
| Ajuste de uso, todas las posiciones | 0,963 | 0,964 |
| Hojas de instrucción raras | 0,964 | 0,968 |
| Negativos duros | 0,977 | 0,968 |
| Cadenas de lugar | 0,932 | 0,935 |
| Lugar o tema | 0,998 | 0,998 |
| Tipo de encabezamiento (v2: 9 etiquetas; v3: 18, no comparables) | 88,9% | 86,2% |

Comparativa seis tareas frente a siete tareas (builds ONNX):

| Métrica | Seis tareas | Siete tareas |
|---|---|---|
| Cadenas de categoría incorrecta detectadas, de 120 (int8 / fp32) | 110 / 116 | 111 / 120 |
| Cadenas válidas marcadas, de 2.000 (int8 / fp32) | 26 / 34 | 27 / 33 |
| Ajuste de uso primera posición, todas las posiciones, negativos duros (AUC) | 0,970 / 0,959 / - | 0,972 / 0,963 / 0,977 |
| Cadenas de lugar (AUC) / tipo de encabezamiento (accuracy) | 0,939 / 88,7% | 0,932 / 88,9% |

El build int8 queda dentro de 0,02 AUC del fp32 en todas las tareas. Los cortes de calibración difieren por build: int8 3,21 (ajuste de uso) y 3,0 (cadenas de lugar); fp32 10,38 y 9,17. Las cifras de recall se midieron sobre errores generados por el propio autor, no sobre errores reales de catalogadores.

## Requisitos de hardware

- VRAM estimada: el build int8 ocupa 629 MiB en disco y está pensado para CPU; el fp32 ocupa 1.693 MiB.
- GPU recomendadas: no se especifican; el diseño prioriza CPU con onnxruntime.
- Cabe en GPU de consumo: sí, ambos builds caben en cualquier GPU con al menos 2 GB de memoria, aunque el objetivo declarado es CPU.
- Opciones de despliegue: onnxruntime (versión 1.23.2 usada para la calibración), PEFT para aplicar los adaptadores sobre el modelo base en PyTorch.
- Latencia y throughput: no disponibles.
- Advertencia de runtime: las puntuaciones dependen de la versión de onnxruntime; si se usa otra, hay que recalibrar los cortes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DavidAtwood/lcsh-decide-lora-onnx | no disponible | no disponible | Clasificación LCSH (7 tareas) | Apache 2.0 | Hugging Face |
| fastino/GLiNER2.5-Decide (base) | no disponible | no disponible | Extracción de entidades y decisión genérica | Apache 2.0 | Hugging Face |
| fastino/gliner2-large-v1 (base del base) | no disponible | no disponible | Extracción de entidades GLiNER2 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- La salida es evidencia de revisión, no un veredicto: una puntuación baja indica que un catalogador debe mirar, nunca que el encabezamiento sea inválido.
- Las cifras de recall se calcularon sobre errores generados por el propio autor, no sobre errores reales de catalogadores; la generalización a producción no está demostrada.
- Parte de los datos de entrenamiento fueron escritos o etiquetados por un modelo de IA (Claude), lo que puede introducir sesgos sistemáticos en las etiquetas de clase social, clase de personas y pares incorrectos.
- Las puntuaciones dependen de la versión de onnxruntime; usar otra versión exige recalibrar los cortes de decisión.
- El adaptador no está fusionado en los pesos base de los builds ONNX; fusionarlo cambiaría ligeramente las puntuaciones y obligaría a recalibrar.
- Dominio restringido a LCSH en inglés; no hay información sobre otros vocabularios controlados ni sobre idiomas distintos del inglés.
- El repositorio tiene 7,5 GB, aunque los artefactos individuales son mucho menores; conviene descargar solo la carpeta necesaria.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución original.
- No es un modelo generativo: no produce texto, solo puntuaciones y etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAtwood/lcsh-decide-lora-onnx
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-Decide
- Base del base: https://huggingface.co/fastino/gliner2-large-v1
- Commit de la revisión 3: `3914231f20413e57fbc5a7ac23b1f1ee390a02d7`
- Commit de los builds de seis tareas: `3245b25a3ffeca14ac32324ffb2a6d3e1a05d516`
- Informe de entrenamiento v3: `results/v3-adapter.md` (dentro del repositorio)
- Informe del adaptador de siete tareas: `results/seven-task-adapter.md` (dentro del repositorio)
