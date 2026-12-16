# exhiro/KoeSama-rewrite-sarashina2.2-3b

## Resumen

KoeSama-rewrite-sarashina2.2-3b es una conversión a GGUF y cuantización Q4_K_M del modelo japonés sbintuitions/sarashina2.2-3b-instruct-v0.1, publicada por el usuario exhiro. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor indica explícitamente que no hay ajuste de pesos más allá de la conversión de formato y la cuantización a 4 bits. Su función concreta es servir como motor local de reescritura de texto (japonés educado e inglés) dentro de la aplicación KoeSama para iPhone.

El modelo cuenta con 3.355.609.600 parámetros y un repositorio de 2,1 GB, con un único archivo GGUF de 2.066.390.112 bytes. Al estar orientado a inferencia en dispositivo móvil mediante llama.cpp, el interés principal reside en su reducido tamaño y en la cuantización Q4_K_M, que permite ejecutar un modelo de 3B en hardware con memoria limitada sin enviar datos a servidores externos.

La relevancia actual es acotada: se trata de una conversión de nicho con 0 descargas y 0 likes en el momento de la consulta, publicada en diciembre de 2026, y pensada para un caso de uso muy específico (reescritura de texto en local). No obstante, ilustra una práctica creciente: distribuir modelos cuantizados para ejecución completamente offline en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: sbintuitions/sarashina2.2-3b-instruct-v0.1) |
| Parametros totales | 3.355.609.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El modelo del que deriva, sbintuitions/sarashina2.2-3b-instruct-v0.1, es un modelo instructivo de 3B parámetros desarrollado por SB Intuitions, pero esta ficha no incluye detalles sobre tipo de transformer, número de capas, atención, datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí está documentado es el proceso de conversión: se empleó `convert_hf_to_gguf.py` en precisión f16 y `llama-quantize` con el método Q4_K_M, ambos procedentes del fork azooKey de llama.cpp en el commit b4846 (licencia MIT). El autor declara explícitamente que no hubo fine-tuning ni modificación de los pesos más allá de la conversión y la cuantización. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en japonés e inglés, según los tags del repositorio (`conversational`, `text-generation`).
- Reescritura de texto: caso de uso declarado, con dos variantes, japonés educado (keigo) e inglés.
- Ejecución local en dispositivo: el modelo está pensado para correr en iPhone mediante llama.cpp, sin envío de texto a servidores externos.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Reescritura de texto en japonés educado en aplicaciones móviles: es el uso principal declarado. La app KoeSama descarga el GGUF cuando el usuario activa la función de reescritura y ejecuta la inferencia en el propio iPhone, lo que evita enviar contenido potencialmente sensible a la nube.
- Corrección de tono en comunicaciones profesionales en japonés: un desarrollador podría integrar el modelo en un cliente de correo o mensajería para convertir borradores en registros formales (keigo) antes de enviarlos, aprovechando la cuantización Q4_K_M para ejecución local.
- Traducción y adaptación de borradores entre japonés e inglés: al soportar ambos idiomas, el modelo puede emplearse para reformular texto en el otro idioma con un registro adecuado, siempre que la ventana de contexto del modelo base lo permita (dato no disponible).
- Asistente de escritura offline con privacidad por diseño: dado que el modelo corre en el dispositivo, encaja en escenarios con requisitos de confidencialidad (notas personales, documentos internos) donde no se admite el envío a servicios externos.
- Prototipado de aplicaciones iOS con llama.cpp: el archivo GGUF de 2,1 GB sirve como base para experimentar con inferencia local en dispositivos Apple, validando latencia y consumo de memoria antes de optar por modelos mayores.
- Servicio de reescritura autoalojado en CPU: al ser un GGUF de 3B en Q4_K_M, puede desplegarse con llama.cpp en servidores sin GPU para tareas de reformulación de texto en japonés e inglés con requisitos moderados de rendimiento.
- Filtro de estilo en pipelines editoriales: integrado en un flujo de publicación, el modelo puede normalizar el registro de textos generados o traducidos antes de su revisión humana, aunque sin garantías de calidad comparables a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2.066.390.112 bytes (aproximadamente 2,1 GB), por lo que se necesita del orden de 2,5 a 3 GB de memoria disponible considerando el contexto y los buffers de llama.cpp (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. El caso de uso declarado es iPhone, es decir, ejecución en hardware Apple con memoria unificada.
- Compatibilidad con GPU de consumo: por tamaño, el modelo debería caber en GPUs de consumo con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión cualquier runtime compatible con GGUF como Ollama o LM Studio; el tag `endpoints_compatible` apunta a despliegue mediante endpoints compatibles con Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| exhiro/KoeSama-rewrite-sarashina2.2-3b | 3,36B | no disponible | MIT | GGUF Q4_K_M | Hugging Face (0 descargas) |
| sbintuitions/sarashina2.2-3b-instruct-v0.1 | 3B (aprox.) | no disponible | no disponible en esta ficha | pesos originales (safetensors, presumiblemente) | Hugging Face |
| Otras conversiones GGUF de modelos japoneses de 3B | no disponible | no disponible | variable | GGUF | no disponible |

La comparación más directa es con el modelo base: esta publicación no añade capacidades nuevas, sino que ofrece una versión cuantizada para ejecución local. Frente a otros modelos de 3B en GGUF, la diferencia principal es el enfoque específico en japonés e inglés y el caso de uso de reescritura. No se dispone de datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al derivar de un modelo japonés, es previsible un sesgo hacia contenido y convenciones culturales japonesas, pero no hay documentación al respecto.
- Riesgo de alucinación: no cuantificado. La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original, lo que puede degradar la calidad en tareas sensibles.
- Limitaciones de contexto e idioma: solo se declaran japonés e inglés; el resto de idiomas no está soportado oficialmente. La longitud de contexto no está documentada, lo que impide planificar usos con entradas largas.
- Restricciones de licencia: MIT, igual que el modelo original (copyright 2025 SB Intuitions), lo que permite uso comercial con atribución. El autor aclara que la conversión no está afiliada ni respaldada por SB Intuitions.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso real ni validación externa. Es una conversión de un único archivo sin fine-tuning, por lo que la calidad depende íntegramente del modelo base. No hay benchmarks publicados que respalden su rendimiento en reescritura.
- Verificación de integridad: el autor publica el SHA-256 del GGUF (`e837b5952bc182d2fdf9aadd943396d56e69a3ee7f66369d107845757ea92aab`), recomendable comprobarlo antes de desplegar.
- Fecha de publicación: el repositorio se creó el 16 de diciembre de 2026 según los metadatos, un dato a tener en cuenta si se evalúa su madurez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exhiro/KoeSama-rewrite-sarashina2.2-3b
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1
- Aplicación KoeSama: https://koesama.com
- Fork azooKey de llama.cpp (herramientas de conversión y cuantización): no se proporciona URL directa en la información disponible.
