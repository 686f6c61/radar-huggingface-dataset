# gatito-labs/gatita-z1-GGUF

## Resumen

Gatita-Z1 es un modelo de lenguaje de 7.298.011.136 parámetros (aproximadamente 7,3 mil millones) desarrollado por Gatito Labs, orientado a razonamiento explícito, generación de código y diseño de frontend. Esta ficha cubre la variante GGUF publicada por el mismo equipo (`gatito-labs/gatita-z1-GGUF`), que ofrece cuantizaciones oficiales listas para ejecutarse en Ollama, llama.cpp, LM Studio y KoboldCpp sobre hardware de consumo. El modelo base es `gatitolabs/gatita-z1`, del que esta publicación es una conversión cuantizada.

La relevancia de esta variante reside en su empaquetado para inferencia local: dos cuantizaciones (Q4_K_M de 4,47 GB y Q5_K_M de 5,21 GB) que permiten desplegar un modelo de razonamiento de 7B en GPUs de gama media como la RTX 4060 o la RTX 5070, o en Apple Silicon. La model card reporta unos 79 tok/s en RTX 5070 con Q4_K_M y una puntuación de benchmark del 93,3 % para esa misma cuantización.

El modelo declara soporte de inglés y español, licencia Apache 2.0 y compatibilidad con endpoints conversacionales. Incorpora modos de razonamiento configurables (sin razonamiento, razonamiento ligero por defecto y razonamiento profundo multi-borrador) mediante etiquetas de variante en el registro de Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; la model card no detalla la arquitectura) |
| Parametros totales | 7.298.011.136 (datos de safetensors del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama.cpp con `--ctx-size 32768`) |
| Tipos de cuantizacion | Q4_K_M (4,47 GB), Q5_K_M (5,21 GB); el modelo base dispone de safetensors BF16 |
| Idiomas soportados | inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta publicacion); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

La model card de esta variante GGUF no proporciona detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Lo que sí se documenta es el comportamiento de razonamiento: el modelo admite distintos niveles de «pensamiento» seleccionables en el despliegue con Ollama (`none` para respuesta instantánea sin razonamiento, el modo por defecto con razonamiento ligero y `max` para razonamiento profundo con múltiples borradores). Esta configurabilidad sugiere un entrenamiento orientado a cadenas de razonamiento y a la eficiencia en el consumo de tokens de razonamiento, aunque los detalles concretos no están disponibles.

El proceso de esta publicación consiste en la cuantización del modelo base `gatitolabs/gatita-z1` a formato GGUF en dos niveles (Q4_K_M y Q5_K_M), con el objetivo de habilitar inferencia local en hardware de consumo. No se documentan innovaciones arquitectónicas específicas más allá del control del razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat.
- Razonamiento explícito con tres modos configurables: sin razonamiento (`none`), ligero (por defecto) y profundo (`max`).
- Generación de código, con etiqueta específica de `coding` en el modelo.
- Diseño de frontend, con etiqueta específica de `frontend-design`.
- Soporte bilingüe inglés y español.
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`).
- Ejecución en Ollama, llama.cpp, LM Studio y KoboldCpp.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en un entorno de desarrollo sin conexión, ejecutándose en una RTX 4060 con la cuantización Q4_K_M (4,47 GB), lo que lo hace adecuado para equipos de desarrollo con requisitos de privacidad.
- Generación de interfaces web: dada su etiqueta de `frontend-design`, puede emplearse para producir maquetas HTML/CSS y componentes de interfaz a partir de descripciones en lenguaje natural, integrándose en flujos de prototipado rápido.
- Razonamiento profundo bajo demanda: el modo `max` permite abordar problemas de lógica o matemáticas que requieren cadenas de razonamiento largas, mientras que el modo `none` sirve para consultas simples donde prima la latencia.
- Chat de atención al cliente en español: el soporte nativo de español y su ventana de 32.768 tokens permiten gestionar conversaciones multi-turno con contexto extenso en despliegues locales.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: con Q4_K_M y 6-8 GB de VRAM, o en Apple Silicon, el modelo puede ejecutarse en portátiles para tareas de resumen, redacción técnica y análisis de documentos.
- Evaluación e investigación de modelos de razonamiento: la posibilidad de alternar entre modos de razonamiento y de medir la eficiencia en tokens (la model card incluye un gráfico de eficiencia de tokens de razonamiento) lo hace útil para estudiar el coste del razonamiento en modelos pequeños.
- Integración en pipelines de CI/CD para revisión de código: mediante llama.cpp u Ollama como servicio local, puede incorporarse a un paso de revisión automatizada de parches, siempre que se validen sus salidas.

## Benchmarks y rendimiento

La model card incluye gráficos de benchmarks (puntuación global frente a modelos locales comparables, desglose por capacidades y eficiencia de tokens de razonamiento) ejecutados con Q4_K_M en una RTX 5070 con `temp=0.0`, pero no presenta la tabla numérica en esta publicación; remite a la model card del modelo base para la tabla completa. Los únicos datos numéricos explícitos son:

| Metrica | Valor |
|---|---|
| Puntuacion global de benchmark (Q4_K_M, RTX 5070) | 93,3 % |
| Throughput (Q4_K_M, RTX 5070) | ~79 tok/s |

No se han publicado resultados numéricos de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB o más para Q4_K_M (4,47 GB de pesos); 8-12 GB o más para Q5_K_M (5,21 GB de pesos).
- GPU recomendadas según la model card: RTX 4060, RTX 5070 y Apple Silicon para Q4_K_M; para Q5_K_M se recomienda el tramo de 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM para Q4_K_M.
- Opciones de despliegue: Ollama (registro nativo y descarga directa desde Hugging Face), llama.cpp, LM Studio y KoboldCpp.
- Latencia y throughput: aproximadamente 79 tok/s en RTX 5070 con Q4_K_M; no se han publicado cifras para otras GPU.
- Parámetros de muestreo sugeridos en la model card: `--ctx-size 32768 --temp 0.6 --top-p 0.9 --repeat-penalty 1.08`.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa de rendimiento. A continuación se indican los aspectos que sí están documentados:

| Aspecto | Gatita-Z1 (GGUF) | Alternativas de 7B (no especificadas) |
|---|---|---|
| Parametros | 7,3 mil millones | no disponible |
| Contexto | 32.768 tokens | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formatos | GGUF (Q4_K_M, Q5_K_M) | no disponible |
| Rendimiento | 93,3 % de puntuación global propia; ~79 tok/s en RTX 5070 | no disponible |

La model card menciona gráficos de comparación frente a «modelos locales comparables», pero no identifica cuáles ni aporta sus cifras en esta publicación.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a los modelos de 7B; no se han publicado métricas de fidelidad factual.
- El soporte lingüístico declarado se limita a inglés y español; el rendimiento en otros idiomas no está evaluado.
- La ventana de contexto de 32.768 tokens es la empleada en los ejemplos, pero no se confirma como máximo oficial del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el archivo `LICENSE` del repositorio y las condiciones del modelo base.
- Las cifras de rendimiento (93,3 % y ~79 tok/s) proceden de una única configuración (Q4_K_M, RTX 5070, `temp=0.0`) y no deben generalizarse a otros hardware o cuantizaciones.
- El uso del modo de razonamiento `max` incrementa el consumo de tokens y la latencia; conviene reservarlo para tareas que lo justifiquen.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin verificación previa.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/gatito-labs/gatita-z1-GGUF
- Modelo base: https://huggingface.co/gatitolabs/gatita-z1
- Sitio web de Gatito Labs: https://gatito.tech
- Demo Gatita Ask: https://gatita.tech
- Gráfico de puntuación global: https://raw.githubusercontent.com/gatitotech/gatita/main/assets/benchmarks/gatita-z1/gatita_z1_overall.png
- Gráfico de desglose por capacidades: https://raw.githubusercontent.com/gatitotech/gatita/main/assets/benchmarks/gatita-z1/gatita_z1_categories.png
- Gráfico de eficiencia de razonamiento y velocidad: https://raw.githubusercontent.com/gatitotech/gatita/main/assets/benchmarks/gatita-z1/gatita_z1_efficiency.png
