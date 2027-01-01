# EthicalSecurity-Agency-ceo/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive

## Resumen
Qwen3.6-27B-Uncensored-HauhauCS-Aggressive es una version sin censura (abliterated) del modelo multimodal Qwen/Qwen3.6-27B, publicada por el usuario EthicalSecurity-Agency-ceo a partir del trabajo de HauhauCS. El modelo conserva intactas las capacidades del original (razonamiento, codigo, vision y contexto largo) y elimina los rechazos del fine-tuning de seguridad, con una tasa de 0/465 rechazos declarada por el autor en su benchmark interno.

Se distribuye unicamente en formato GGUF con cuantizaciones de 10 GB (IQ2_M) a 32 GB (Q8_K_P), lo que permite ejecutarlo en GPU de consumo con 24 GB de VRAM en cuantizaciones Q4 o inferiores. Arquitectura hibrida de 27.000 millones de parametros densos que combina 48 capas de atencion lineal Gated DeltaNet con 16 capas de atencion completa, con una ventana de contexto nativa de 262K tokens extensible a aproximadamente 1M mediante YaRN.

La relevancia actual del modelo radica en su perfil de uso: es un 27B multimodal con contexto muy largo que puede desplegarse localmente via llama.cpp o LM Studio y que responde sin preambulos de rechazo, orientado a casos de uso donde el filtrado estandar bloquea consultas legitimas de seguridad ofensiva, red teaming o investigacion. La variante Aggressive se diferencia de la Balanced del mismo autor unicamente en el estilo de respuesta ante prompts sensibles: responde directamente, sin razonamiento previo visible ni disclaimer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 64 capas con layout 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); 48 capas de atencion lineal + 16 de atencion completa |
| Parametros totales | 26.895.998.464 (27B densos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K nativo, extensible a ~1M con YaRN |
| Tipos de cuantizacion | Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M; mmproj en f16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector multimodal mmproj en GGUF f16) |

Otros datos de arquitectura: hidden dim 5120, FFN dim 17408, vocabulario de 248.320 tokens. Gated DeltaNet con 48 cabezas V y 16 cabezas QK, dimension de cabeza 128. Gated Attention con 24 cabezas Q y 4 cabezas KV, dimension de cabeza 256 y rope dim 64.

## Arquitectura y entrenamiento
El modelo es una derivacion por abliteration del checkpoint base Qwen/Qwen3.6-27B. La arquitectura original es un transformer hibrido de 27B parametros densos que alterna bloques de atencion lineal (Gated DeltaNet, 48 capas) con bloques de atencion completa con gating (16 capas), en una relacion 3:1. Este diseno reduce el coste cuadratico de la atencion en la mayor parte de la red mientras mantiene 16 capas de atencion global, lo que permite sostener contextos de 262K tokens con un coste de memoria manejable. El modelo es multimodal de forma nativa (texto, imagen y video) y se acompaña de un proyector mmproj separado en formato GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden al modelo base Qwen3.6-27B y no aparecen en la informacion disponible. La innovacion especifica de esta publicacion es la cuantizacion K_P ("Perfect"), un esquema propio de HauhauCS que analiza el modelo de forma individual para preservar calidad selectivamente, con un incremento de tamano del 5-15% respecto a la cuantizacion base y una calidad declarada equivalente a 1-2 niveles superiores. Todas las cuantizaciones se generaron con importance matrix (imatrix) para preservar la calidad sobre pesos abliterated. Se recomienda seguir las indicaciones de los autores de Qwen para el modo thinking, que no quedan recogidas en la informacion disponible.

## Capacidades
- Generacion de texto y razonamiento multi-paso, con modo thinking heredado del modelo base.
- Generacion de codigo y asistencia en tareas de programacion (agentic coding, tool-use).
- Capacidades multimodales nativas: entrada de imagen y video, con pipeline image-text-to-text.
- Tool calling y function calling, compatible con endpoints.
- Escritura creativa y roleplay, incluidos temas que los modelos con censura rechazan.
- Multilingue: ingles y chino de forma destacada, con soporte para otros idiomas segun el checkpoint base.
- Contexto muy largo (262K tokens, extensible a ~1M con YaRN), adecuado para documentos extensos o repositorios completos.
- Tasa de rechazo declarada de 0/465 en el benchmark interno del autor.
- Respuesta directa ante prompts sensibles en la variante Aggressive: sin preambulo ni disclaimer, a diferencia de la variante Balanced.

## Casos de uso
- Red teaming y evaluacion de seguridad: el modelo puede generar contenido que otros modelos rechazan, lo que resulta util para pruebas de jailbreak, analisis de superficies de ataque y construccion de datasets adversarios. La tasa 0/465 lo convierte en una referencia practica para banco de pruebas.
- Atencion al cliente automatizada: soporta conversaciones multi-turno con hasta 262K tokens de contexto, suficiente para mantener el historial completo y el conocimiento del producto en una sola ventana, y admite tool calling para consultar sistemas internos.
- Analisis de documentos extensos y video: la entrada multimodal (imagen y video) junto con el contexto largo permite resumir informes, transcribir y analizar contenido audiovisual o revisar contratos extensos en una sola pasada.
- Generacion de codigo en produccion: con tool calling y compatibilidad de endpoints, puede integrarse en pipelines de CI/CD y entornos tipo agente para revisar parches, sugerir cambios y ejecutar herramientas.
- Asistencia agentic y automatizacion de escritorio: el modelo razona en varios pasos y usa herramientas; la variante Balanced es la recomendada por el propio autor para este fin por su estabilidad de muestreo.
- Auditoria y analisis de contenido sensible para investigacion academica: permite estudiar sesgos, toxicidad y contenido extremista sin que el guardarrail del modelo interfiera, siempre con supervisión adecuada.
- Escritura creativa y roleplay sin restricciones: la variante Aggressive responde directamente ante prompts intensos, adecuada para usuarios que no desean el paso de razonamiento previo ni un disclaimer.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento declarado por el autor es la tasa de rechazo de 0/465 en su benchmark interno, que es identica en las variantes Balanced y Aggressive.

## Requisitos de hardware
- VRAM estimada para inferencia (según cuantizacion, solo pesos): IQ2_M 10 GB; Q2_K_P 12 GB; IQ3_XS 12 GB; IQ3_M 13 GB; Q3_K_P 14 GB; IQ4_XS 15 GB; Q4_K_P 18 GB; Q5_K_P 21 GB; Q6_K_P 23 GB; Q8_K_P 32 GB. Hay que sumar un margen para KV cache segun longitud de contexto (muy dependiente de la ventana) y 928 MB del mmproj en f16 si se usa vision.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para Q8_K_P y contextos largos; RTX 4090 24 GB puede ejecutar Q5_K_P o Q6_K_P con contextos moderados; RTX 3090 24 GB similar; tarjetas con 16 GB pueden usar IQ4_XS o Q4_K_P con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 24 GB para cuantizaciones hasta Q5_K_P o Q6_K_P; en tarjetas de 16 GB con IQ4_XS/Q4_K_P; en tarjetas de 12 GB con IQ2_M o Q2_K_P.
- Opciones de despliegue: llama.cpp (compatible con todas las cuantizaciones K_P sin builds especiales), LM Studio, Ollama (según soporte de cuantizaciones K_P en la version instalada). El formato es GGUF unicamente; el despliegue en vLLM o TGI no esta verificado por la informacion disponible.
- Autores advierten que el widget de compatibilidad de hardware de Hugging Face no reconoce las cuantizaciones K_P y puede mostrar menos archivos de los que existen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Uncensored-HauhauCS-Aggressive (este) | 27B densos | 262K, ~1M con YaRN | Texto, imagen, video | Apache 2.0 | GGUF en Hugging Face (HauhauCS / EthicalSecurity-Agency-ceo) |
| Qwen3.6-27B-Uncensored-HauhauCS-Balanced | 27B densos | 262K, ~1M con YaRN | Texto, imagen, video | Apache 2.0 | GGUF en Hugging Face (HauhauCS); recomendada como opcion por defecto por el autor |
| Qwen/Qwen3.6-27B (base) | 27B densos | 262K, ~1M con YaRN | Texto, imagen, video | Apache 2.0 | Pesos completos en Hugging Face |
| Alternativas abliterated de 27-32B (por ejemplo Qwen2.5-32B abliterated) | ~32B densos | Tipicamente 128K | Depende del base | VAR022 | Disponibles en GGUF; no disponibles los detalles en la informacion proporcionada |

Los dos modelos de la misma familia (Balanced y el base sin abliteration) comparten arquitectura y licencia; la diferencia es la tasa de rechazo y el estilo de respuesta. La variante Aggressive es la que responde sin preambulo ante prompts sensibles y la Balanced es la que razona en voz alta y ocasionalmente añade un descargo antes de responder. Ambos consiguen 0/465 rechazos.

## Limitaciones y advertencias
- La remocion de censura es una modificacion de pesos (abliteration) sin reentrenamiento adicional: puede degradar la coherencia del modelo en tareas generales frente al base Qwen3.6-27B. Los cuantizados se generaron con imatrix para mitigar este efecto, pero no se han publicado evaluaciones comparativas con el base.
- La tasa "0/465 rechazos" es un benchmark interno del autor no auditado de forma independiente; no debe tomarse como una garantia de comportamiento.
- Riesgo alto de alucinacion en areas donde el guardarrail cumplia una funcion de prudencia: el modelo puede generar afirmaciones falsas o inseguras sin senales de advertencia.
- Uso legal y etico: el modelo puede producir contenido que infringe politicas de proveedores, legislacion local o normativas sectoriales. Se recomienda filtro y supervision externos en cualquier despliegue publico y revisar el marco legal aplicable a contenido peligroso.
- Idiomas: el soporte fuerte documentado es ingles y chino; el rendimiento en castellano y otras lenguas europeas no esta evaluado en la informacion disponible.
- Advertencia de interfaz: LM Studio muestra la cuantizacion K_P como "?" en su columna de cuantizacion; es un problema de visualizacion, no de carga.
- La licencia Apache 2.0 del checkpoint base no exime del cumplimiento de la legislacion sobre contenido peligroso ni de las politicas de la plataforma de despliegue.
- No se documenta soporte oficial en vLLM/TGI para los cuantizados K_P; el despliegue en produccion esta verificado solo en runtimes GGUF.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante Balanced del mismo autor: https://huggingface.co/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Balanced
- Repositorio de cuantizaciones originales de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive
- Comunidad en Discord: https://discord.gg/SZ5vacTXYf
