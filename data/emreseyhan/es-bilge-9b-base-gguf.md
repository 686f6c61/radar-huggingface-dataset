# emreseyhan/es-Bilge-9B-Base-GGUF

## Resumen

Bilge-9B-Base es un modelo de lenguaje de 9.031 millones de parámetros desarrollado por TÜBİTAK BİLGEM (el instituto de investigación tecnológica dependiente del gobierno turco), diseñado como un modelo "Turkish-first" dentro de la familia Bilge. Este repositorio concreto, publicado por el usuario emreseyhan, es una conversión no oficial a formato GGUF del modelo original en safetensors, orientada a su ejecución con llama.cpp y runtimes compatibles. La arquitectura subyacente está etiquetada como qwen3, lo que indica una base transformer densa derivada de la familia Qwen 3.

El modelo resuelve el problema de disponibilidad de pesos cuantizados para despliegue local de un modelo entrenado prioritariamente en turco, un idioma con menor cobertura en los grandes modelos abiertos. Al ofrecer versiones BF16 (18,1 GB) y Q4_K_M (5,5 GB), permite tanto evaluación en precisión completa como inferencia en hardware de consumo. Es relevante porque representa un esfuerzo institucional por crear infraestructura lingüística propia para el turco, aunque en el momento de la ficha no se han publicado resultados de benchmarks independientes.

Se trata de un modelo base (pretrained), no ajustado por instrucciones, pensado para completación de texto. Su contexto, datos de entrenamiento y detalles de alineación no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado qwen3) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 y Q4_K_M |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community License 1.0 (basada en Apache 2.0 con términos adicionales) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo original es un transformer denso de 9.031 millones de parámetros con arquitectura de la familia Qwen 3, según las etiquetas del repositorio. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Al tratarse de un modelo base, es esperable que no haya pasado por un ajuste instructivo, pero este extremo no se confirma en la model card.

La conversión a GGUF se realizó con llama.cpp sin entrenamiento ni fine-tuning adicional. Un aspecto técnico destacable es que el modelo requiere un runtime que soporte el tokenizador específico de Bilge, implementado en la pull request #34397 de llama.cpp. Esto implica que versiones antiguas de llama.cpp u otros motores que no hayan incorporado dicho cambio no podrán cargar el modelo correctamente.

## Capacidades

- Generación y completación de texto en turco e inglés, orientada a tareas de continuación de prompt.
- Capacidad de razonamiento y conocimiento general derivada del entrenamiento base, sin garantías de alineación instructiva.
- Soporte multilingüe limitado a turco e inglés según la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (etiquetas think).
- Al ser un modelo base, no incluye formato de chat ni plantillas de instrucciones definidas.

## Casos de uso

- Investigación lingüística del turco: el modelo sirve como base para estudiar representaciones y comportamiento del idioma en un transformer de 9B entrenado con prioridad al turco, permitiendo análisis de perplejidad y generación controlada.
- Fine-tuning supervisado para tareas downstream: al ser un modelo base, es un punto de partida adecuado para ajustar clasificadores, resumidores o generadores de texto específicos del dominio en turco.
- Despliegue local en hardware de consumo: la versión Q4_K_M (5,5 GB) permite ejecutar el modelo en GPU con 8 GB de VRAM mediante llama.cpp, facilitando experimentación sin infraestructura en la nube.
- Generación de texto asistida en entornos con requisitos de soberanía de datos: al poder ejecutarse on-premise, encaja en organizaciones que necesitan procesar texto en turco sin enviar datos a servicios externos.
- Evaluación comparativa de tokenizadores: útil para estudiar el impacto del tokenizador Bilge en la eficiencia de codificación del turco frente a otros modelos.
- Prototipado de aplicaciones de completación de texto: integrable en pipelines de generación de contenido en turco donde no se requiera un modelo instruido, usando prompts bien diseñados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas de inferencia y benchmarking independientes están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,1 GB en BF16 y 5,5 GB en Q4_K_M (tamaños de fichero; la VRAM real puede ser algo superior por el contexto y el overhead del runtime).
- GPU recomendadas: A100 o H100 para BF16; RTX 4090 (24 GB) también puede ejecutar BF16 con margen ajustado.
- Cabe en GPU de consumo: sí, la versión Q4_K_M en GPUs con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070, etc.).
- Opciones de despliegue: llama.cpp (requiere la versión con soporte del tokenizador Bilge, PR #34397); otros motores no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-9B-Base (este, GGUF) | 9,03B | No disponible | tr, en | Bilge Community 1.0 | GGUF |
| Qwen3-8B | ~8B | No disponible en esta ficha | Multilingüe amplio | Apache 2.0 (según familia Qwen3) | Safetensors, GGUF |
| Llama 3.1 8B | 8B | 128K | Multilingüe | Llama Community License | Safetensors, GGUF |

La comparación con Qwen3-8B y Llama 3.1 8B es pertinente por tamaño y categoría, pero no se dispone de datos de rendimiento del modelo Bilge para establecer una comparación cuantitativa. La ventaja diferencial de Bilge es su orientación explícita al turco y su origen institucional; su desventaja es la falta de benchmarks publicados y un ecosistema de herramientas más reducido.

## Limitaciones y advertencias

- Modelo base sin alineación instructiva: no debe usarse directamente como asistente conversacional sin fine-tuning o prompting adecuado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Sesgos desconocidos: no se documenta la composición del dataset ni procesos de mitigación de sesgos.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Requiere un runtime con soporte del tokenizador Bilge; versiones no actualizadas de llama.cpp fallarán al cargar el modelo.
- Licencia Bilge Community 1.0 con términos adicionales sobre Apache 2.0: es necesario revisar las cláusulas de uso aceptable y la política de marcas antes de un uso comercial.
- Conversión no oficial: no está afiliada, respaldada ni validada por TÜBİTAK BİLGEM; la responsabilidad sobre la calidad de la cuantización recae en el conversor.
- Sin pruebas de inferencia independientes publicadas en el momento de la ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/emreseyhan/es-Bilge-9B-Base-GGUF
- Modelo original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Pull request del tokenizador en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
- Licencia y política de atribución: https://bilge.gov.tr/license
