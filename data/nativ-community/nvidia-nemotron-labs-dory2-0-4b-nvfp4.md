# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-nvfp4

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B en NVFP4 es una conversión a 4 bits (NVFP4, grupo de 16) del modelo BF16 homónimo de NVIDIA, publicada por la comunidad nativ-community para su ejecución en Apple silicon mediante MLX y MLX-VLM. El modelo original es un transformer híbrido de 4.120 millones de parámetros (4,12 B) que combina capas recurrentes Gated DeltaProduct con atención de query agrupada (GQA) y activación squared ReLU, y que puede reutilizar sus 24 capas compartidas entre una y cuatro veces por token.

La innovación principal reside en ese control de bucles recurrentes: ejecutar las mismas 24 capas un número distinto de veces por token permite intercambiar cómputo por calidad de forma dinámica, con un valor por defecto de cuatro bucles. NVIDIA especifica una ventana de contexto de hasta 262.144 tokens, lo que lo sitúa en la categoría de modelos de contexto largo con huella de memoria reducida al estar cuantizado.

Es relevante ahora porque permite llevar un modelo de 4,12 B a portátiles y equipos de sobremesa con Apple silicon con solo 2,906 GB de ficheros de pesos, manteniendo la arquitectura original salvo las proyecciones y matrices cuantizadas. La conversión pasó comprobaciones de carga estricta e inferencia con caché entre uno y cuatro bucles, aunque no se evaluaron benchmarks ni precisión en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct recurrente + atención de query agrupada (GQA) + squared ReLU |
| Parametros totales | 4.120 millones (4,12 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 262.144 tokens (según NVIDIA); las comprobaciones locales usaron prompts cortos |
| Tipos de cuantizacion | NVFP4, tamaño de grupo 16 (weight-only en proyecciones y embeddings; componentes recurrentes en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (modelo original de NVIDIA); implementación MLX bajo licencia MIT |
| Formato de pesos | safetensors (formato NVFP4), librería MLX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina un mecanismo recurrente Gated DeltaProduct con atención de query agrupada y activación squared ReLU. Cuenta con 24 capas compartidas que se pueden recorrer entre una y cuatro veces por token mediante un controlador de bucles; el valor por defecto es cuatro. Reducir el número de bucles disminuye el cómputo, y para cambiar el número de bucles hay que usar una caché nueva.

La cuantización NVFP4 con grupo de 16 se aplica en modo weight-only a los embeddings de tokens, la cabeza de lenguaje, las proyecciones de atención y las matrices feed-forward. El controlador de bucles y los adaptadores, la actualización de estado, el decaimiento GDP, las proyecciones de compuerta (`a_proj`, `b_proj`, `z_proj`), las convoluciones, los sesgos y los pesos de normalización conservan sus valores originales en BF16. Estos detalles provienen de la model card del memorándum de conversión a MLX y no se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés: razonamiento, programación y respuesta a preguntas.
- Modo pensamiento: soporte mediante la bandera `enable_thinking=True` del template de chat, con etiquetas think.
- Ejecución configurable en 1 a 4 bucles por token, permitiendo un ajuste rápido de cómputo y calidad.
- Ventana de contexto de hasta 262.144 tokens según especificación de NVIDIA.
- Plantilla de chat conversacional multi-turno.
- No se ha documentado soporte de tool calling, function calling, agentes o capacidades multimodales.
- No se ha documentado soporte multilingüe más allá del inglés.

## Casos de uso

- Asistente local en Mac con Apple silicon: sirve como asistente de razonamiento y preguntas técnicas ejecutado íntegramente en local, con pesos de 2,906 GB y arquitectura nativa MLX que evita dependencias de CUDA.
- Ayuda a la programación y explicación de código: el modelo responde a preguntas sobre fragmentos de código y genera explicaciones, usando la ventana de contexto amplia para pegar ficheros completos medianos.
- Análisis de documentos largos: los 262.144 tokens de contexto permiten cargar manuales, contratos o informes extensos en un solo prompt, siempre que se valide empíricamente la precisión en contexto largo.
- Aplicaciones con presupuesto de cómputo variable: activar un bucle por token para tareas triviales y cuatro para razonamiento reduce el consumo energético en portátiles sin cambiar de modelo.
- Prototipado de investigación sobre arquitecturas recurrentes: útil para estudiar Gated DeltaProduct y el efecto del número de bucles en calidad y latencia sobre hardware Apple.
- Demo educativa y divulgativa: se integra en cuadernos de Python con MLX-VLM para mostrar generación de texto en local; el snippet de la model card sirve como punto de partida.
- Evaluación de cuantización NVFP4 en Apple silicon: permite comparar frente al BF16 original de NVIDIA la pérdida de calidad y los requisitos de memoria en entornos mixtos CPU/GPU unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la precisión en contexto largo y el rendimiento en benchmarks no se evaluaron en la conversión.

## Requisitos de hardware

- Repositorio de pesos: 2,906 GB en formato NVFP4 (group size 16), por lo que cabe en Mac con 8 GB o más de memoria unificada.
- Plataforma objetivo: Apple silicon con MLX, concretamente MLX 0.33.0 y MLX-VLM en la versión con soporte nativo para Dory 2.0.
- GPU recomendadas: no se indica hardware CUDA; la model card está orientada a Apple silicon y no hay opciones de despliegue con vLLM, llama.cpp, Ollama o TGI documentadas.
- Latencia y throughput: no disponibles; el número de bucles (1 a 4) es el principal factor de coste computacional.
- Nota de memoria: la implementación mantiene estados separados de atención y recurrentes por cada bucle, y no implementa KV sharing en el último bucle ni decodificación autoespeculativa.

## Comparativa con modelos similares

No se dispone de comparativa fiable con modelos de la misma categoría (recurrentes híbridos de ~4 B) en la información proporcionada. Como referencia, la propia model card cita el checkpoint BF16 original `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, del que esta conversión deriva.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-nvfp4 | 4,12 B | Hasta 262.144 tokens | NVFP4 (MLX) | OpenMDW 1.1 | Cuantizado a 4 bits, pesos 2,906 GB |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 B | Hasta 262.144 tokens | BF16 | OpenMDW 1.1 | Modelo base original de NVIDIA |

## Limitaciones y advertencias

- Solo inglés: el campo `language` del repositorio declara únicamente `en`; no hay pruebas ni documentación sobre castellano.
- Precisión en contexto largo sin validar: NVIDIA especifica 262.144 tokens, pero la model card reconoce que las comprobaciones locales usaron prompts cortos y que la precisión en contexto largo no se evaluó.
- Sin benchmarks: no hay mediciones de MMLU, HumanEval, GSM8K u otros que permitan comparar frente a alternativas.
- Riesgo de alucinación inherente a modelos de generación de texto de este tamaño; el modo pensamiento puede mitigarlo parcialmente, pero no elimina el riesgo.
- Compatibilidad restringida: requiere Apple silicon, MLX 0.33.0 y una compilación concreta de MLX-VLM con soporte para Dory 2.0; no está soportado por vLLM, llama.cpp ni Ollama en la documentación disponible.
- Limitaciones de la implementación MLX: no implementa KV sharing del último bucle ni decodificación autoespeculativa, lo que reduce el rendimiento bruto frente a lo que la arquitectura podría permitir.
- Licencia: el modelo original está bajo OpenMDW 1.1, una licencia "other" que hay que revisar antes de uso comercial; la implementación MLX se distribuye bajo MIT. Los términos de uso comercial no están resumidos en la model card y deben consultarse en el fichero LICENSE.
- Conversión comunitaria: publicada por nativ-community, no directamente por NVIDIA; conviene validar la calidad frente al BF16 original antes de producción.
- La arquitectura recurrente con bucles compartidos puede requerir cachés específicas; reutilizar una caché tras cambiar el número de bucles produce resultados incorrectos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-nvfp4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Página del proyecto Nativ: https://runnativ.ai/
- Pull request de soporte Dory 2.0 en MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/pull/3042
