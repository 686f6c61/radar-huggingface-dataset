# JojO043456/azoo-s03-GGUF

## Resumen

azoo-s03 es un modelo de generación de código publicado por SynergieLoc (JojO043456 en Hugging Face) como un archivo GGUF cuantizado en Q4_K_M de 4,68 GB. No es un modelo entrenado desde cero, sino el resultado de fusionar un adaptador LoRA propio (denominado azo'o s03, de rango 64 y alpha 128, aplicado sobre todas las proyecciones lineales) con el modelo base Qwen2.5-Coder-7B-Instruct de Alibaba Cloud, para después convertir el resultado a GGUF y cuantizarlo.

El modelo hereda por tanto la arquitectura transformer decoder-only de Qwen2.5-Coder-7B, con 7.615.616.512 parámetros totales (unos 7,6 mil millones), y está orientado a tareas de generación de código y conversación técnica. Su relevancia es limitada y muy específica: se distribuye exclusivamente para evaluación técnica local no comercial, con una licencia propia (synergieloc-azoo-s03-evaluation) que restringe la redistribución y el uso comercial del peso fusionado.

La información publicada es escasa: el autor no aporta benchmarks independientes, ni evaluación de seguridad, ni detalles sobre la composición del dataset de entrenamiento del adaptador más allá de las 678 etapas sobre dos épocas. Cualquier evaluación de capacidades debe hacerse empíricamente sobre las tareas objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | en, fr |
| Licencia | synergieloc-azoo-s03-evaluation (pesos fusionados, evaluacion local no comercial); base Qwen bajo Apache 2.0 |
| Formato de pesos | GGUF (`azoo-s03-q4_k_m.gguf`, 4.683.074.208 bytes) |
| SHA-256 del archivo | af5a075d2cb8832b2e70305512dd81d35d377dfd9c4c3ce6315804f83c7ed764 |
| Adaptador LoRA | rango 64, alpha 128, todas las proyecciones lineales |
| Pasos de entrenamiento del adaptador | 678 etapas sobre dos epocas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only con atención por grupos de consultas (GQA), RoPE y normalización RMSNorm, preentrenado por Alibaba Cloud sobre grandes volúmenes de código y texto, y ajustado por instrucciones. Sobre ese modelo, SynergieLoc entrena un adaptador LoRA de rango 64 y alpha 128 aplicado a todas las proyecciones lineales, con 678 etapas repartidas en dos épocas. El adaptador se fusiona en los pesos base, se convierte a GGUF y se cuantiza a Q4_K_M.

No se especifica en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales sobre el modelo fusionado. Tampoco se documentan innovaciones técnicas propias más allá del procedimiento de fusión LoRA y cuantización. El resultado es, en la práctica, un ajuste fino ligero del modelo Qwen original, no una arquitectura nueva.

## Capacidades

- Generación de texto y código: hereda las capacidades de Qwen2.5-Coder-7B-Instruct para completar, explicar y refactorizar código en múltiples lenguajes.
- Conversación multi-turno: el modelo base es de tipo instruct, por lo que soporta diálogo con roles de sistema, usuario y asistente.
- Idiomas: la model card declara únicamente inglés y francés; no se confirma soporte de castellano ni de otros idiomas.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta versión fusionada.
- Tool calling / function calling: no confirmado en la información proporcionada para esta versión.
- Agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en esta variante.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Evaluación técnica local del ajuste LoRA: cargar el GGUF en Ollama o llama.cpp para comparar las respuestas del modelo fusionado frente al Qwen2.5-Coder-7B-Instruct original en tareas de código controladas, y valorar si el adaptador aporta mejoras en el dominio objetivo de SynergieLoc.
- Asistencia de programación en entornos con recursos limitados: al ser un GGUF Q4_K_M de 4,68 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo y 8-12 GB de VRAM, sirviendo como autocompletado o chat de código en un IDE local.
- Prototipado de pipelines de generación de código en francés e inglés: el modelo declara soporte de ambos idiomas, útil para equipos que trabajan con documentación o comentarios en francés.
- Experimentación académica con técnicas de fusión LoRA: el repositorio documenta rango, alpha y número de etapas, lo que permite reproducir o comparar el procedimiento de fusión y cuantización.
- Generación de tests y documentación de código: tareas de transformación de texto técnico donde el modelo base Qwen2.5-Coder rinde bien y el ajuste ligero no debería degradar en exceso.
- Base para evaluación comparativa interna: servir como referencia cuantizada frente a otras variantes del mismo modelo base antes de decidir un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe ningún benchmark público independiente ni evaluación de seguridad reproducida de forma independiente para esta versión fusionada y cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 4,68 GB; con overhead de contexto y caché KV, se recomienda al menos 6-8 GB de VRAM para contextos moderados. La model card advierte que el tamaño del archivo no garantiza por sí solo una ejecución completamente en VRAM en una tarjeta de 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en el ámbito profesional, A100 o H100 si se busca alto throughput con contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, con posibles desbordamientos a RAM según la longitud de contexto.
- Opciones de despliegue: Ollama (procedimiento documentado en la model card mediante `Modelfile`), llama.cpp, y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en su configuración estándar.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud de contexto, según indica el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azoo-s03 (este modelo) | 7,6 mil millones | no disponible | GGUF Q4_K_M | synergieloc-azoo-s03-evaluation (no comercial) | Hugging Face, 201 descargas |
| Qwen2.5-Coder-7B-Instruct | 7,6 mil millones | 32.768 tokens (según model card oficial de Qwen) | safetensors, GGUF, AWQ | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Qwen2.5-Coder-7B (base) | 7,6 mil millones | 32.768 tokens (según model card oficial de Qwen) | safetensors, GGUF | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 mil millones (2,4 mil millones activos, MoE) | 128.000 tokens | safetensors, GGUF | licencia propia permisiva con restricciones de uso | Hugging Face |

La comparación más directa es con el propio Qwen2.5-Coder-7B-Instruct: azoo-s03 añade un ajuste LoRA propietario pero impone una licencia restrictiva y solo publica una cuantización Q4_K_M, frente a la disponibilidad completa de pesos y licencia Apache 2.0 del original. Para uso comercial, el modelo base de Qwen es la opción sin ambigüedades.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos fusionados se publican solo para evaluación técnica local no comercial. La redistribución y el uso en servicios alojados competitivos requieren una licencia separada de SynergieLoc.
- Sin benchmarks ni evaluación de seguridad independiente: no hay datos que respalden afirmaciones de rendimiento o robustez; el autor recomienda revisar el código generado y las respuestas con consecuencias prácticas.
- Riesgo de alucinación: inherente a los modelos de 7 mil millones de parámetros, especialmente en código con APIs poco comunes o en razonamiento de varios pasos.
- Idiomas limitados: solo inglés y francés declarados; el rendimiento en castellano no está verificado.
- Contexto no documentado: la model card no confirma la longitud de contexto efectiva de esta versión cuantizada, que puede diferir de la del modelo base.
- Una sola cuantización: solo se ofrece Q4_K_M, lo que limita el ajuste entre calidad y huella de memoria; no hay versiones Q8_0, Q5_K_M ni FP16 publicadas.
- Trazabilidad: el adaptador es obra de un autor individual (Assou Gbedjagni, SynergieLoc) sin afiliación a Alibaba Cloud; conviene verificar el SHA-256 del archivo antes de usarlo.
- Uso en producción: no recomendado sin una evaluación propia sobre el dominio objetivo y sin aclarar previamente los términos comerciales con SynergieLoc.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JojO043456/azoo-s03-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Sitio de SynergieLoc: https://synergieloc.fr
- myide, agente IA de SynergieLoc: https://myide.tech
