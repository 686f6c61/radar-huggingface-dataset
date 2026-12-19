# mradermacher/Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF

## Resumen

`mradermacher/Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF generadas a partir del modelo `Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT`. El autor, mradermacher, es conocido en el ecosistema open source por publicar conversiones GGUF de modelos de terceros para su uso con llama.cpp y derivados (Ollama, LM Studio, koboldcpp). Este repositorio no introduce un modelo nuevo: empaqueta el modelo base en múltiples niveles de cuantización para facilitar la inferencia en CPU y GPU de gama consumer.

El modelo subyacente parte de Llama 3.2 3B, un transformer denso de 3.000 millones de parámetros desarrollado por Meta, ajustado mediante SFT (supervised fine-tuning) con datos culturales en malabar (malayalam). El objetivo declarado por el nombre del modelo es mejorar la competencia cultural y lingüística en malabar respecto al Llama 3.2 3B original.

La relevancia de este repositorio es práctica: ofrece 12 variantes de cuantización (desde Q2_K hasta F16) que permiten desplegar el modelo en hardware muy limitado, desde portátiles sin GPU hasta servidores con aceleradores. La información pública disponible es escasa: no hay pipeline declarado, ni licencia explícita, ni idiomas listados en los metadatos, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B) |
| Parametros totales | 3B (aproximadamente 3.000 millones, segun el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible (el nombre sugiere malabar y posiblemente ingles) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B, un transformer denso de la familia Llama 3.2 de Meta con 3.000 millones de parámetros. Sobre esa base, el autor del modelo original (`Navneeth017`) aplicó un ajuste supervisado (SFT) orientado a contenido cultural en malabar, según indica el sufijo `Malayalam-Cultural-SFT` del nombre. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste.

El repositorio de mradermacher realiza únicamente la conversión a GGUF mediante su pipeline de cuantización estática (marcado en la model card como `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`). Se generan 12 variantes de cuantización que cubren desde precisión completa (F16) hasta 2 bits (Q2_K), pasando por cuantizaciones K-quant e IQ4_XS. No se documentan detalles sobre el proceso de conversión, calibración o posibles pérdidas de calidad por nivel de cuantización.

## Capacidades

- Generación de texto en malabar con sesgo cultural, según el propósito declarado del ajuste SFT.
- Razonamiento y generación de código heredados de la base Llama 3.2 3B (no verificados específicamente tras el ajuste).
- Capacidad multilingüe limitada: el nombre indica malabar; el resto de idiomas no está documentado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), visión, audio ni otras modalidades.
- No se documenta longitud de contexto soportada; se desconoce si mantiene el contexto nativo de Llama 3.2 3B.

## Casos de uso

- Asistente conversacional en malabar para atención al público: el ajuste SFT con datos culturales busca mejorar la naturalidad y adecuación cultural de las respuestas en malabar, lo que resulta útil en aplicaciones de chat orientadas a hablantes nativos.
- Generación de contenido cultural en malabar: redacción de textos divulgativos, resúmenes o material educativo con referencias culturales locales, aprovechando el ajuste específico del modelo.
- Despliegue en hardware limitado: las cuantizaciones Q4_K_M, Q3_K_M y Q2_K permiten ejecutar el modelo en portátiles sin GPU o con GPU de gama baja mediante llama.cpp u Ollama, facilitando prototipos y demos locales.
- Traducción y adaptación de textos entre malabar y otros idiomas: el modelo puede usarse como base para tareas de traducción asistida, aunque la calidad no está verificada y requerirá evaluación empírica.
- Educación y tutoría en malabar: generación de explicaciones y ejercicios en malabar para entornos educativos, con la cautela de revisar las salidas por posible alucinación.
- Investigación sobre ajuste cultural en modelos pequeños: el repositorio sirve como referencia para estudiar cómo el SFT con datos culturales afecta a un modelo de 3B y cómo se comporta tras cuantización a distintos niveles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización): F16 en torno a 6-7 GB; Q8_0 en torno a 3,5-4 GB; Q4_K_M en torno a 2-2,5 GB; Q2_K en torno a 1,2-1,5 GB. Estas cifras son estimaciones basadas en el tamaño de 3B parámetros y no están verificadas en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 o menores (por ejemplo, RTX 3050, RTX 4060); GPU de 8 GB o más (RTX 3060, RTX 4070) para Q8_0 o F16; A100/H100 no son necesarias para un modelo de 3B.
- Cabe en GPU consumer: sí, en la mayoría de GPU consumer modernas con 4 GB o más de VRAM usando cuantizaciones Q4_K_M o inferiores; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no son compatibles directamente con GGUF en su configuración estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF | 3B | No disponible | No disponible | GGUF | Cuantizaciones de un SFT en malabar |
| Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT | 3B | No disponible | No disponible | safetensors (presumible) | Modelo original antes de cuantizar |
| Llama-3.2-3B-Instruct (Meta) | 3B | 128K (según documentación oficial de Meta) | Llama 3.2 Community License | safetensors, GGUF | Base generalista multilingüe |
| Qwen2.5-3B-Instruct | 3B | 32K (según documentación oficial) | Apache 2.0 (según documentación oficial) | safetensors, GGUF | Alternativa multilingüe de tamaño similar |

La comparativa se basa en información pública general de los modelos alternativos; no se dispone de datos de benchmarks del modelo de esta ficha para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste SFT con datos culturales, puede heredar sesgos de la base Llama 3.2 3B y del dataset de ajuste, cuyo contenido no se describe.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; el ajuste SFT no garantiza factualidad y no hay evaluación publicada.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe más allá del malabar no está verificado.
- Restricciones de licencia: la licencia no está declarada en los metadatos del repositorio. Dado que deriva de Llama 3.2, es probable que herede la Llama 3.2 Community License, pero esto no está confirmado y debe verificarse antes de cualquier uso comercial.
- Caveats para producción: el repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni documentación de evaluación; no se recomienda su uso en producción sin una evaluación propia de calidad, seguridad y licencia. Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en un modelo de 3B.
- Al ser un repositorio de cuantizaciones de terceros, la trazabilidad del modelo original y de su proceso de ajuste depende íntegramente del autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF
- Modelo original: https://huggingface.co/Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
