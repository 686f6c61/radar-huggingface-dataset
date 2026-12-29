# Companion-3000/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q3_K_M-trimmed-GGUF

## Resumen

Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q3_K_M-trimmed-GGUF es una cuantización de terceros del finetune sin censura de Qwen3.5-9B realizado por HauhauCS, publicada por el usuario Companion-3000. El modelo original pertenece a la familia Qwen3.5 del equipo Qwen de Alibaba Cloud, con 8.113.967.616 parámetros en los pesos completos y una orientación declarada a agentes multimodales nativos. Esta variante concreta es solo de texto, está pensada para inglés y se distribuye en formato GGUF para su uso con llama.cpp en dispositivos con recursos limitados, incluidos teléfonos.

El propósito de esta ficha es ofrecer un archivo de 4,1 GB que quepa en memoria móvil manteniendo un comportamiento conversacional y de rol. Para lograrlo, el autor parte de un archivo ya cuantizado en Q8_0, lo recuantiza a Q3_K_M con una matriz de importancia propia generada a partir de 48 conversaciones de rol en inglés, y recorta el vocabulario de 248.320 a 145.801 tokens eliminando scripts no latinos y relleno no utilizado. El resultado es un modelo más ligero que el Q4_K_M de referencia, con una calidad de redacción algo inferior según el propio autor.

Su relevancia es limitada pero concreta: ocupa un nicho de ejecución local en dispositivos modestos con un modelo de 9B sin filtros de rechazo, bajo licencia Apache 2.0 y con compatibilidad con endpoints. No es un lanzamiento oficial de Qwen ni de HauhauCS, y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atención no disponibles) |
| Parametros totales | 8.113.967.616 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M (archivo publicado); el modelo base se distribuye en otras cuantizaciones como Q8_0 y Q4_K_M |
| Idiomas soportados | Inglés (declarado por el autor); otros idiomas funcionan con penalización de 2 a 7 veces más tokens por el recorte de vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, versión b13679) |
| Tamaño del archivo | 4.092.960.224 bytes (4,1 GB) |
| Vocabulario | 145.801 tokens (recortado desde 248.320) |
| Modalidad | Solo texto |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-9B, un transformer de la familia Qwen3.5 presentada por el equipo Qwen en febrero de 2026 bajo el título "Qwen3.5: Towards Native Multimodal Agents". No se dispone en la información proporcionada de detalles sobre número de capas, cabezas de atención, mecanismo de atención (lineal, completo o híbrido), composición del dataset de entrenamiento, número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta el proceso de finetune de HauhauCS más allá de su carácter "uncensored" y "aggressive", que según el autor reduce los rechazos respecto al modelo original.

El proceso de esta variante concreta sí está detallado. Se parte de `Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf` en el commit `0a41c68809d375475f954be12ba7c40efa56c2a9`, y se recuantiza a Q3_K_M con llama.cpp b13679. La matriz de importancia (imatrix) se construyó específicamente con 48 chats de rol en inglés generados con el archivo Q4_K_M del mismo modelo. El vocabulario se redujo eliminando tokens de relleno no usados y tokens con letras o signos de scripts como chino, japonés, coreano, cirílico, árabe y tailandés; se conservaron todos los tokens especiales, todos los bytes individuales, latín con acentos, hebreo, griego, dígitos, puntuación, símbolos y emoji. Los scripts eliminados siguen funcionando, pero consumen entre 2 y 7 veces más tokens. El resto de pesos no se modificó durante el recorte. Al partir de un Q8_0 ya cuantizado, el autor advierte de una pérdida adicional de calidad frente a cuantizar desde los pesos completos.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, con orientación a role-play y contenido para adultos.
- Comportamiento "uncensored": el finetune rechaza menos peticiones que el Qwen3.5-9B original, según el autor.
- Compatibilidad con endpoints y con el pipeline de text-generation de Hugging Face.
- Ejecución en llama.cpp, apta para dispositivos con poca memoria.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no documentadas en la información disponible; el modelo base Qwen3.5 se presenta como orientado a agentes, pero esta variante solo declara texto y conversación.
- Capacidades multimodales: no disponibles en esta variante (solo texto).
- Capacidades multilingües: limitadas de facto por el recorte de vocabulario; el autor indica que está pensado para inglés.

## Casos de uso

- Role-play conversacional en local: el modelo está afinado específicamente para chats de rol en inglés, y su tamaño de 4,1 GB permite mantener sesiones en un móvil o en un portátil sin GPU dedicada mediante llama.cpp.
- Generación creativa de ficción para adultos: el finetune reduce los rechazos, lo que lo hace adecuado para escritura creativa sin filtros en entornos controlados y con usuarios adultos.
- Asistente personal offline en dispositivos móviles: al caber en memoria de teléfono, puede ejecutarse sin conexión para tareas de conversación general en inglés.
- Prototipado de chatbots con comportamiento permisivo: útil para investigar dinámicas de conversación sin restricciones de contenido en entornos de prueba aislados.
- Evaluación de cuantizaciones agresivas: sirve como caso de estudio de hasta qué punto un Q3_K_M con vocabulario recortado mantiene coherencia en inglés frente al Q4_K_M y al Q8_0 del mismo modelo.
- Generación de diálogos y guiones en inglés: para guionización o desarrollo de personajes con tono agresivo o sin filtros, ejecutándose en hardware modesto.
- Experimentación con llama.cpp e imatrix: el repositorio documenta el proceso completo de recuantización y recorte de vocabulario, lo que lo convierte en referencia práctica para reproducir el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica cualitativamente que la redacción es "algo más débil" que la del archivo Q4_K_M del mismo modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 4,1 GB; con overhead de contexto y KV cache, se estima un consumo de entre 4,5 y 6 GB según longitud de contexto (estimación propia, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con 8 GB o más de VRAM puede ejecutarlo con comodidad (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más; el autor lo diseñó explícitamente para caber en un teléfono.
- Opciones de despliegue: llama.cpp (versión b13679 usada para la cuantización) es el runtime de referencia; también es compatible con endpoints y con pipeline text-generation de Hugging Face. Compatibilidad con vLLM, Ollama o TGI: no confirmada en la información disponible, aunque el formato GGUF es habitual en Ollama y llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Companion-3000/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q3_K_M-trimmed-GGUF | 8.113.967.616 | No disponible | GGUF Q3_K_M, 4,1 GB | Apache 2.0 | Vocabulario recortado a 145.801 tokens; solo inglés y texto |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (Q4_K_M) | 8.113.967.616 (mismo base) | No disponible | GGUF Q4_K_M | Apache 2.0 | Mismo finetune sin recorte de vocabulario; mayor calidad de redacción según el autor |
| Qwen/Qwen3.5-9B | 8.113.967.616 (mismo base) | No disponible | Pesos originales | Apache 2.0 | Modelo oficial con filtros de seguridad; orientado a agentes multimodales nativos |

Los tres comparten pesos base y licencia; las diferencias están en el nivel de cuantización, el recorte de vocabulario y el grado de censura del finetune. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Contenido para adultos: el autor marca el modelo como "not-for-all-audiences" y lo restringe a adultos; el finetune rechaza menos peticiones que el original, lo que implica riesgo de generar contenido inapropiado sin supervisión.
- Pérdida de calidad por doble cuantización: se parte de un Q8_0 y se recuantiza a Q3_K_M, lo que acumula pérdida frente a cuantizar desde los pesos completos; el autor reconoce redacción más débil que el Q4_K_M.
- Vocabulario recortado: los idiomas con scripts no latinos consumen entre 2 y 7 veces más tokens, lo que degrada la eficiencia y probablemente la calidad en esos idiomas; el modelo está pensado para inglés.
- Riesgo de alucinación: no se documenta evaluación de fidelidad; al tratarse de un modelo sin filtros y de una cuantización agresiva, el riesgo de afirmaciones inventadas es relevante en producción.
- Sesgos: no se documentan análisis de sesgos; los finetunes sin censura pueden amplificar sesgos presentes en los datos de entrenamiento.
- Sin soporte oficial: no es un lanzamiento de Qwen ni de HauhauCS; los problemas deben reportarse al autor de esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado y el uso en productos para adultos deben cumplir la legislación aplicable y las políticas de la plataforma de despliegue.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de estabilidad o calidad en producción.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que dependan de ventanas largas sin verificarla en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Companion-3000/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q3_K_M-trimmed-GGUF
- Modelo base del finetune: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- llama.cpp: https://github.com/ggml-org/llama.cpp
