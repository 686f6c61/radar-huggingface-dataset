# Microck/muse-glimmer-30b-speccode-rfc-lora

## Resumen

Muse-Glimmer-30B SpecCode-RFC es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario Microck sobre el modelo base `meta-models/Muse-Glimmer-30B`. El adaptador está especializado en la síntesis de código Python 3 para dos tareas muy concretas: generar validadores de cumplimiento de especificaciones RFC/W3C autocontenidos y construir parcheadores RFC 6902 de coste mínimo exacto. Cada tarea se verifica contra 24 tests unitarios adversariales ocultos, lo que convierte al adaptador en una herramienta de evaluación y generación de código de alta precisión en dominios normativos.

El adaptador se entrenó con la herramienta Halo (versión 1.3.0) de White Circle, con rango `r=32` y `alpha=64`, aplicado únicamente a las proyecciones del modelo de lenguaje y manteniendo congelado el torreón de visión. El repositorio ocupa 0,4 GB y contiene pesos en formato safetensors compatibles con PEFT, además de una subcarpeta con un adaptador de ablación calibrado con Baseten.

La relevancia de esta ficha es doble: por un lado, muestra un caso de especialización extrema mediante LoRA sobre un modelo de 30B; por otro, documenta una evaluación pareada con tres semillas sobre vLLM 0.32.0 en una GPU H200, con intervalos de confianza bootstrap, lo que permite valorar la ganancia real del ajuste frente al modelo base en tareas de cumplimiento normativo y en controles de regresión como GSM8K y MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Muse-Glimmer-30B); solo proyecciones del modelo de lenguaje, torre de visión congelada |
| Parametros totales | No disponible (el adaptador ocupa 0,4 GB en safetensors; el modelo base tiene 30B según su nombre) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de ajuste supervisado con rango 32 y alpha 64, aplicado exclusivamente a las proyecciones del modelo de lenguaje del base `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`). La torre de visión del modelo base permanece congelada durante el entrenamiento, de modo que el adaptador no altera las capacidades visuales. El entrenamiento se realizó con Halo 1.3.0, herramienta de White Circle orientada a flujos de ajuste supervisado.

La especialización se centra en dos tareas de síntesis de código: la generación de validadores Python 3 autocontenidos para especificaciones RFC/W3C y la construcción de parcheadores RFC 6902 de coste mínimo exacto. La verificación se realiza con 24 tests unitarios adversariales ocultos por tarea, lo que implica un proceso de evaluación exigente que mide corrección funcional, no solo similitud textual. El repositorio incluye además una subcarpeta `ablation_baseten_arm_b/` con un adaptador de ablación de negativos duros calibrado con Baseten, útil para comparar variantes del entrenamiento.

## Capacidades

- Generación de código Python 3 para validadores de cumplimiento de especificaciones RFC y W3C, autocontenidos y verificables con tests unitarios.
- Construcción de parcheadores RFC 6902 (JSON Patch) de coste mínimo exacto, una tarea que requiere razonamiento sobre transformaciones mínimas entre documentos JSON.
- Razonamiento de cumplimiento normativo: interpretación de requisitos de especificaciones técnicas y traducción a código ejecutable.
- Capacidades heredadas del modelo base Muse-Glimmer-30B, incluyendo visión (torre congelada, no ajustada por el adaptador), aunque no se detallan en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Generación de validadores de cumplimiento: el adaptador puede producir módulos Python 3 autocontenidos que verifican si una implementación cumple una RFC o especificación W3C concreta, listos para integrarse en suites de pruebas de conformidad.
- Construcción de parcheadores JSON Patch: en pipelines de sincronización de documentos JSON, el adaptador genera parches RFC 6902 de coste mínimo exacto, reduciendo el tamaño de las actualizaciones transmitidas.
- Auditoría automatizada de APIs: dado un conjunto de requisitos normativos, el modelo sintetiza comprobadores ejecutables que validan respuestas y estructuras de datos contra la especificación.
- Generación de tests de conformidad: el adaptador puede crear casos de prueba adversariales para validar implementaciones de protocolos y formatos, aprovechando su entrenamiento con tests ocultos.
- Integración en CI/CD: los validadores generados pueden incorporarse como pasos de verificación en pipelines de integración continua para detectar regresiones de cumplimiento normativo.
- Investigación en especialización de LLM: el adaptador y su evaluación pareada con tres semillas sirven como referencia metodológica para medir ganancias de LoRA en tareas de código verificable.
- Evaluación de robustez contrafactual: la subcarpeta de ablación con negativos duros permite estudiar cómo varía el rendimiento al cambiar la calibración del entrenamiento.

## Benchmarks y rendimiento

Evaluación pareada con tres semillas sobre vLLM 0.32.0 en una GPU H200, comparando el modelo base con el adaptador raíz:

| Split | Base | Ajustado | Delta (IC bootstrap 95%) |
|---|---|---|---|
| `test` retenido (150 x 3) | 38,67% | 78,00% | +39,33 pp [+30,67, +47,56] |
| Familias RFC/W3C nuevas `fresh` (150 x 3) | 32,89% | 95,78% | +62,89 pp [+57,33, +68,00] |
| Contrafactual `swap` ambos pasan (60 pares x 3) | 11,67% | 91,11% | +79,44 pp [+72,22, +85,56] |
| Control `GSM8K` (150 x 3) | 97,78% | 97,56% | -0,22 pp [-1,11, +0,67] |
| Control `MMLU` (150 x 3) | 81,34% | 79,11% | -2,22 pp [-4,67, +0,22] |

Adaptador de ablación calibrado con Baseten (`ablation_baseten_arm_b/`): `test` 76,89%, `fresh` 82,89%, `swap` 77,78%, GSM8K 97,11%, MMLU 81,33%.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en safetensors, pero requiere cargar el modelo base Muse-Glimmer-30B completo para la inferencia.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; para un modelo de 30B en precisión completa se necesitan decenas de GB, y con cuantización de 4 bits podría caber en GPUs de consumo de gama alta, aunque no se confirma.
- GPU utilizada en la evaluación: 1x H200 con vLLM 0.32.0.
- GPU recomendadas: H200 según la evaluación publicada; A100 y H100 no se mencionan explícitamente.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: vLLM 0.32.0 (usado en la evaluación); compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B SpecCode-RFC LoRA (este) | 30B base + LoRA | No disponible | Validadores RFC/W3C y parcheadores RFC 6902 | No disponible | Hugging Face (PEFT) |
| Muse-Glimmer-30B (base) | 30B | No disponible | Propósito general | No disponible | Hugging Face |
| Ablación Baseten arm_b (mismo repo) | 30B base + LoRA | No disponible | Igual, con negativos duros calibrados | No disponible | Hugging Face (PEFT) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para validadores RFC/W3C y parcheadores RFC 6902; su rendimiento en otras tareas de código no está caracterizado.
- Regresión leve en controles: MMLU baja 2,22 pp y GSM8K 0,22 pp respecto al base, dentro de los intervalos de confianza pero indicativo de un posible coste de especialización.
- Licencia no especificada: no se indica la licencia del adaptador ni la del modelo base, lo que impide confirmar el uso comercial.
- Idiomas no especificados: no se documenta el soporte multilingüe.
- Contexto no documentado: se desconoce la longitud máxima de contexto efectiva.
- Dependencia del modelo base: requiere la revisión concreta `1297fd7dfeac4598948a5d15886968435c81c2b7` de Muse-Glimmer-30B para reproducir los resultados.
- Riesgo de alucinación: como todo modelo generativo, puede producir validadores que pasan tests superficiales pero no cubren todos los casos de la especificación; la verificación con tests adversariales es imprescindible.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación limitado por terceros.
- La evaluación se realizó en una sola GPU H200 con vLLM 0.32.0; el rendimiento en otros backends no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Microck/muse-glimmer-30b-speccode-rfc-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Herramienta Halo (White Circle): https://github.com/whitecircle/halo
