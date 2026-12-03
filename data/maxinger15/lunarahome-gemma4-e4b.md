# Maxinger15/LunaraHome-Gemma4-E4B

## Resumen

LunaraHome Gemma4-E4B es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario independiente Maxinger15. Su propósito es actuar como el "cerebro" de un asistente de voz doméstico integrado con Home Assistant y Music Assistant: convierte peticiones cotidianas en alemán (y en menor medida inglés) en llamadas a herramientas (tool calls) de dichas plataformas, y permanece en silencio cuando la frase no va dirigida al asistente.

El modelo parte de los pesos de Gemma 4 E4B, una arquitectura de tipo transformer multimodal (texto, imagen y audio) de aproximadamente 7.941 millones de parámetros totales según el recuento real de safetensors del repositorio. El ajuste se realizó mediante LoRA sobre la atención de texto (Q/V, rango 8, alpha 16) durante una época sobre un dataset propio de 22.101 filas, y posteriormente se fusionó en los pesos base en BF16.

Es relevante porque aborda un problema muy concreto y poco cubierto por los modelos generalistas: la distinción entre comandos domésticos reales y falsos disparadores ("false triggers"), además de priorizar acciones sensibles para la seguridad del hogar. El autor publica métricas de su propio benchmark de desarrollo, así como una versión GGUF para su uso con llama.cpp. Se trata de un proyecto de aficionado, no de un producto oficial de Google, Home Assistant ni Music Assistant.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B: texto, imagen y audio); ajuste LoRA fusionado |
| Parámetros totales | 7.941.100.874 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con secuencias de hasta 6.144 tokens) |
| Tipos de cuantización | BF16 (repo principal); GGUF Q6_K y Q4_K_M en el repo GGUF |
| Idiomas soportados | de, en |
| Licencia | apache-2.0 (base Gemma); contribuciones propias MIT |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it, un transformer multimodal que procesa texto, imagen y audio. El ajuste fino se aplicó exclusivamente sobre las partes de atención de texto mediante LoRA (matrices Q y V, rango 8, alpha 16), manteniendo intactos los módulos de visión y audio del modelo base. El entrenamiento consistió en una sola época sobre el dataset v5 del autor, con 22.101 filas, 2.763 pasos, learning rate de 2e-4 y secuencias de hasta 6.144 tokens. Se ejecutó en una única RTX 4090 y, tras el entrenamiento, los adaptadores se fusionaron en los pesos base en BF16.

No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset, más allá de que incluye comandos domésticos, acciones relevantes para la seguridad y casos de falsos disparadores. Tampoco se documenta el uso de RLHF o DPO. La innovación principal no es arquitectónica sino de dominio: el modelo aprende a emitir una respuesta vacía cuando la frase no está dirigida al asistente, lo que evita activaciones erróneas en un entorno de voz siempre escuchando. El prompt de sistema de referencia es el de Home Assistant 2026.9.3, y se recomienda usar la plantilla de chat con el modo "thinking" desactivado.

## Capacidades

- Generación de texto conversacional orientada a comandos domésticos en alemán e inglés.
- Tool calling / function calling para Home Assistant y Music Assistant: transforma lenguaje natural en llamadas estructuradas a herramientas.
- Detección de intención negativa: devuelve una respuesta vacía cuando la frase no va dirigida al asistente (silencio ante falsos disparadores).
- Gestión de acciones sensibles para la seguridad del hogar (cerraduras, alarmas, puertas, válvulas), aunque con advertencias explícitas del autor.
- Capacidades multimodales heredadas del modelo base (visión y audio), sin ajuste específico.
- Razonamiento multi-turno dentro del contexto de conversación del asistente.
- Capacidades multilingües limitadas a alemán e inglés.

## Casos de uso

- Asistente de voz para el hogar: integrado en Home Assistant, recibe la transcripción de voz y genera la llamada de herramienta adecuada (encender luces, ajustar termostatos, consultar sensores) gracias a su entrenamiento específico en comandos domésticos.
- Control de reproducción musical: traduce peticiones como "pon música relajante en el salón" en llamadas a Music Assistant, seleccionando la entidad y los parámetros correctos.
- Filtrado de falsos disparadores: al devolver una respuesta vacía ante frases no dirigidas al asistente, reduce activaciones accidentales en dispositivos con micrófono siempre activo.
- Automatizaciones con confirmación: puede proponer acciones y esperar confirmación del usuario, integrándose en flujos donde la confirmación se gestiona en la capa de integración y no en el modelo.
- Despliegue en hardware doméstico: la versión GGUF Q4_K_M permite ejecución local en equipos modestos mediante llama.cpp, sin depender de la nube.
- Escenarios de seguridad supervisada: gestión de rutinas de presencia (armar alarmas, cerrar cerraduras) siempre con supervisión humana y confirmaciones explícitas, dado el aviso del autor sobre casos de seguridad no revisados.
- Prototipado de asistentes en alemán: base para experimentar con pipelines de voz a intención en entornos germanoparlantes.

## Benchmarks y rendimiento

El autor publica un benchmark de desarrollo propio (no independiente) sobre 1.812 casos:

| Métrica | Base E4B | LunaraHome E4B (BF16) |
|---|---|---|
| Casos resueltos (total) | 690 de 1.812 | 1.555 de 1.812 (85,8 %) |
| Tool calls | 309 de 800 | 708 de 800 |
| Acciones relevantes para seguridad | 226 de 498 | 454 de 498 |
| Silencio en casos de silencio | no disponible | 104 de 104 |
| Falsos disparadores reales | no disponible | 50 de 50 |
| Retención de conocimiento general (opción múltiple) | 359 de 512 | 362 de 512 |

El gráfico del repositorio incluye además resultados de las cuantizaciones Q6_K y Q4_K_M y del modelo LunaraHome 26B-A4B v0.1 Q4_0, pero los valores numéricos de esas series no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos (7.941 millones de parámetros × 2 bytes), más overhead de activaciones y contexto; en la práctica se recomienda 24 GB o más.
- Cuantización Q6_K (GGUF): en torno a 6-7 GB de pesos, apta para GPUs de 8-12 GB.
- Cuantización Q4_K_M (GGUF): en torno a 4,5-5 GB de pesos, apta para GPUs consumer de 6-8 GB.
- GPU recomendadas: RTX 4090 (usada por el autor para el entrenamiento), A100 o H100 para BF16 en producción; RTX 3060/4060 Ti o superiores para cuantizaciones GGUF.
- Cabe en GPU consumer: sí, especialmente en formato GGUF Q4_K_M y Q6_K.
- Opciones de despliegue: transformers (BF16, safetensors), llama.cpp (GGUF), y previsiblemente otros runners compatibles con GGUF; el autor no documenta vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; el benchmark del autor mide segundos por petición por cuantización, pero los valores concretos no se detallan en el texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LunaraHome Gemma4-E4B | 7.941 M | no disponible | Asistente doméstico (Home Assistant / Music Assistant), tool calling, alemán/inglés | Apache 2.0 + MIT | Hugging Face (BF16 y GGUF) |
| google/gemma-4-E4B-it (base) | 7.941 M (según safetensors del derivado) | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| LunaraHome 26B-A4B v0.1 | no disponible | no disponible | Variante mayor del mismo proyecto, mencionada en el benchmark | no disponible | Hugging Face (según referencia del autor) |

No se dispone de datos suficientes para comparar con alternativas de otros autores orientadas a asistentes domésticos; dicha comparación se indica como no disponible.

## Limitaciones y advertencias

- Seguridad: el autor reconoce 8 casos de seguridad en los que el modelo empeora respecto al base (por ejemplo, desarmar una alarma o apagar una cerradura en lugar de cerrarla). No debe controlar cerraduras, alarmas, puertas o válvulas sin supervisión.
- Las confirmaciones de acciones sensibles deben gestionarse en la capa de integración, no delegarse en el modelo.
- Benchmark propio: las métricas proceden de los casos del propio autor y no demuestran un funcionamiento correcto en todos los hogares.
- Idiomas limitados a alemán e inglés; no hay soporte documentado para castellano.
- Riesgo de alucinación en comandos fuera del dominio de entrenamiento; el silencio ante frases no dirigidas depende de que se use el prompt de sistema y la plantilla de chat correctos (referencia: Home Assistant 2026.9.3).
- La licencia Apache 2.0 del modelo base convive con contribuciones MIT del autor; deben revisarse THIRD_PARTY_NOTICES.md y las licencias de las fuentes de entrenamiento antes de un uso comercial.
- Proyecto de aficionado sin relación oficial con Google, Home Assistant ni Music Assistant; sin garantías de mantenimiento.
- El contexto máximo no está documentado; el entrenamiento usó secuencias de hasta 6.144 tokens, por lo que contextos mayores no están validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B
- Versión GGUF: https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Evaluación (EVALUATION.md en el repositorio): https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B/blob/main/EVALUATION.md
- Licencias de terceros (THIRD_PARTY_NOTICES.md): https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B/blob/main/THIRD_PARTY_NOTICES.md
- Discord del proyecto: https://discord.gg/AfEasaASzB
