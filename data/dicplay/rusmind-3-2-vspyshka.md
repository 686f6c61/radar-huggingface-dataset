# DICPlay/RusMind-3.2-Vspyshka

## Resumen

RusMind 3.2 Vspyshka (Вспышка, "destello" en ruso) es un modelo de lenguaje orientado a inferencia local y sin conexión, desarrollado por DICPlay como parte de la familia RusMind 3.2. Está construido sobre el modelo base google/gemma-4-E4B-it y afinado por el autor con conjuntos de datos en ruso centrados en historia, cultura, legislación, regiones y valores familiares. Su propuesta principal es ejecutarse íntegramente en el dispositivo del usuario, sin enviar datos a la nube, en equipos de sobremesa potentes y teléfonos de gama alta.

El modelo se distribuye exclusivamente en formato GGUF, con cuantizaciones que van de los 3,8 GB (variante Mini, pensada para navegador y móviles) hasta los 8,0 GB (Q8_0). Según los datos del repositorio, cuenta con 7.518.069.290 parámetros totales y un contexto declarado de 4096 tokens, lo que lo sitúa en la categoría de modelos pequeños-medianos optimizados para ejecución en CPU o GPU de consumo mediante llama.cpp.

Su relevancia actual radica en dos factores: por un lado, la apuesta por el procesamiento local y privado; por otro, la existencia de una licencia propia (RusMind License) que restringe el uso comercial y la redistribución de versiones modificadas. Es un modelo bilingüe ruso-inglés, con el ruso como idioma principal, y su ecosistema de despliegue se apoya en herramientas estándar como llama.cpp, LM Studio, Ollama y wllama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it; detalles internos no disponibles) |
| Parámetros totales | 7.518.069.290 |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens (según model card) |
| Tipos de cuantización | Q4_K_M, Q8_0, variantes Mini y Lite con embeddings reducidos; partes GGUF de hasta 1 GB para navegador |
| Idiomas soportados | Ruso (principal), inglés |
| Licencia | RusMind License (DICPlay); uso personal, no comercial, investigación y evaluación gratuitos; uso comercial solo por contrato escrito |
| Formato de pesos | GGUF (llama.cpp); sin safetensors publicados en el repositorio |

## Arquitectura y entrenamiento

La información disponible indica que RusMind 3.2 Vspyshka parte de google/gemma-4-E4B-it, un modelo de tipo transformer, y que ha sido sometido a un proceso de ajuste fino supervisado por DICPlay sobre conjuntos de datos rusos propios: historia y cultura de Rusia, legislación, regiones y pueblos del país, valores familiares tradicionales y acontecimientos clave, en ruso e inglés. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se detallan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa, mezcla de expertos, etc.). El modelo se distribuye con embeddings "aligerados" en las variantes Mini y Lite, lo que sugiere una optimización del tamaño de la tabla de embeddings para reducir el peso del archivo, aunque el autor no documenta el procedimiento técnico. La única cifra de contexto publicada es de 4096 tokens, coherente con un despliegue en dispositivos con memoria limitada.

## Capacidades

- Generación de texto conversacional en ruso e inglés, orientada a tareas cotidianas: redacción de correos, textos, explicaciones y apoyo al estudio.
- Comprensión de contexto cultural ruso, incluyendo referencias históricas, legislativas y regionales.
- Modo conversacional multiturno mediante `llama-cli -cnv` y otras interfaces compatibles con GGUF.
- Ejecución totalmente offline en el dispositivo, sin envío de datos a servidores externos.
- Compatibilidad con endpoints y herramientas del ecosistema llama.cpp (LM Studio, Ollama, PocketPal, wllama).
- Declaración explícita de incertidumbre ("no lo sé") cuando el modelo no está seguro, según la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de escritura offline en portátil: el usuario redacta correos y documentos en ruso sin conexión, aprovechando la variante Q4_K_M (5,3 GB) en un equipo con 8-16 GB de RAM.
- Apoyo al estudio de historia y cultura rusas: el ajuste fino sobre datos históricos y regionales permite responder preguntas contextualizadas sobre el país, con la advertencia de verificar datos factuales.
- Atención al ciudadano en entornos con conectividad limitada: despliegue en un puesto de trabajo aislado que responda consultas en ruso sobre trámites o normativa, sin salida de datos.
- Privacidad en el procesamiento de texto sensible: uso en entornos donde no se permite enviar contenido a la nube (sanidad, legal, administración), gracias a la inferencia 100 % local.
- Integración en aplicaciones de escritorio y móviles mediante wllama o PocketPal: asistentes embebidos en apps rusohablantes que funcionan con la variante Mini (3,8 GB) en teléfonos de gama alta.
- Traducción y adaptación de textos entre ruso e inglés en flujos de trabajo locales, con la limitación de un contexto de 4096 tokens.
- Demostraciones educativas de IA en el dispositivo: el modelo sirve para talleres y pruebas de concepto sobre inferencia local con llama.cpp, dado su tamaño manejable y su disponibilidad en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante Mini (3,8 GB) requiere al menos ~4 GB de memoria libre; Lite (4,2 GB), ~5 GB; Q4_K_M (5,3 GB), ~6 GB; Q8_0 (8,0 GB), ~9-10 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060 de 12 GB o superior puede alojar Q8_0; una RTX 4090 (24 GB) o A100/H100 ejecutan cualquier variante con holgura, aunque el modelo no aprovecha ese excedente.
- GPU de consumo: cabe en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 3070) usando Q4_K_M; las variantes Mini y Lite pueden ejecutarse en iGPU y en teléfonos de gama alta.
- Despliegue: llama.cpp (llama-cli, llama-server), LM Studio, Ollama, PocketPal, wllama y el propio cliente web rusmind.ru.
- Latencia y throughput: no disponibles. El contexto de 4096 tokens y el tamaño de 7,5 B de parámetros sugieren velocidades de decodificación moderadas en CPU y notablemente superiores en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| RusMind 3.2 Vspyshka | 7,5 B | 4096 | ru, en | RusMind License (no comercial sin contrato) | GGUF |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | multilingüe | licencia de Google (no disponible en detalle) | safetensors, GGUF |
| RusMind Momentum (misma familia) | no disponible | no disponible | ru, en | RusMind License | GGUF |
| RusMind Znanie (misma familia) | no disponible | no disponible | ru, en | RusMind License | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Ventana de contexto reducida (4096 tokens), insuficiente para documentos largos o conversaciones extensas.
- Sesgos potenciales derivados del ajuste fino sobre conjuntos de datos centrados en historia, cultura y valores familiares rusos; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinación inherente a los modelos de 7,5 B, especialmente en cuestiones factuales de legislación o historia; el propio autor advierte que las respuestas médicas, legales y financieras son solo de referencia.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Licencia restrictiva: el uso comercial, la reventa, la distribución de versiones modificadas o afinadas y la integración en productos requieren contrato escrito con DICPlay; el uso personal, no comercial, de investigación y evaluación es gratuito.
- El modelo se ofrece "tal cual", sin garantías.
- No se documentan soporte de tool calling, agentes ni multimodalidad, lo que limita su uso en pipelines automatizados complejos.
- La información técnica publicada es escasa: no hay datos de entrenamiento, benchmarks ni arquitectura interna detallada, lo que dificulta una evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/DICPlay/RusMind-3.2-Vspyshka
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo web: https://rusmind.ru
- Repositorio de versiones anteriores: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
