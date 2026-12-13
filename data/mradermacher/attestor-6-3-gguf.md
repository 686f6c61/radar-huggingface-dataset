# mradermacher/Attestor-6.3-GGUF

## Resumen

Attestor-6.3 es un modelo de lenguaje especializado en ciberseguridad ofensiva y red team, desarrollado originalmente por el usuario m123yt y distribuido en formato GGUF por mradermacher. El modelo parte de una base Qwen3.5 y emplea una arquitectura con atención lineal basada en gated-deltanet, lo que reduce el coste computacional en contextos largos frente a la atención cuadrática tradicional. Cuenta con 4.205.751.296 parámetros totales y está afinado mediante LoRA sobre el modelo base m123yt/Attestor-6.3.

Su relevancia radica en que cubre un nicho poco frecuente: generación de exploits, shellcode, comandos de Metasploit y tareas de evaluación de seguridad ofensiva, un dominio donde la mayoría de modelos generalistas aplican fuertes rechazos. La versión GGUF facilita su despliegue en entornos locales con llama.cpp y Ollama, sin necesidad de infraestructura de GPU de datacenter.

La licencia Apache 2.0 permite uso comercial, aunque el contenido sensible del dominio obliga a revisar las implicaciones legales y éticas antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (gated-deltanet), base Qwen3.5 |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Qwen3.5 con atención lineal mediante gated-deltanet, una variante que sustituye parte de la atención estándar por mecanismos lineales con compuertas, lo que reduce el coste de memoria y cómputo en secuencias largas. Sobre esa base se aplica un ajuste fino con LoRA orientado a tareas de ciberseguridad ofensiva: generación de exploits, shellcode, comandos de Metasploit y flujos de red team.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del repositorio GGUF es únicamente una ficha de cuantización estática generada por mradermacher; no incluye detalles del proceso de entrenamiento del modelo original.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad ofensiva.
- Generación de exploits y payloads, incluyendo shellcode.
- Producción de comandos y flujos de trabajo para Metasploit.
- Tareas de red team y evaluación de seguridad ofensiva.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Pruebas de penetración autorizadas: el modelo puede generar comandos de Metasploit y cadenas de explotación para validar la postura de seguridad de un sistema dentro de un alcance contractual definido.
- Formación en ciberseguridad: útil en laboratorios y entornos controlados para que estudiantes practiquen la identificación y explotación de vulnerabilidades con ejemplos realistas.
- Desarrollo de herramientas de red team: sirve como motor de generación de payloads y scripts en pipelines internos de evaluación ofensiva.
- Análisis de vulnerabilidades: puede ayudar a redactar pruebas de concepto y describir vectores de ataque sobre CVEs conocidos.
- Automatización de tareas de reconocimiento: genera comandos y scripts para fases de enumeración y explotación en entornos de laboratorio.
- Investigación en seguridad ofensiva: permite estudiar cómo los modelos de lenguaje manejan conocimiento técnico sensible y qué salvaguardas aplican.
- Simulación de adversarios en ejercicios de blue team: proporciona material de ataque realista para entrenar detección y respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~2,1 GB; Q4_K_M ~2,8 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB (tamaños de fichero, que sirven como cota inferior de memoria).
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM para cuantizaciones Q4 y Q5; 12 GB o más para Q8_0 y f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 solo si se necesita servir muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attestor-6.3 | 4,2 B | no disponible | Ciberseguridad ofensiva / red team | Apache 2.0 | GGUF en HF |
| Qwen3.5 (base) | no disponible | no disponible | Generalista | no disponible | HF |
| Modelos generalistas de ~4 B | ~3-8 B | variable | Generalista | variable | HF |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas del mismo tamaño o tarea. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado en inglés y en un dominio técnico concreto, puede presentar sesgos de dominio y de idioma.
- Riesgo de alucinación: alto en un modelo de 4,2 B especializado; puede generar comandos o payloads plausibles pero incorrectos, lo que en ciberseguridad es especialmente peligroso.
- Limitaciones de contexto e idioma: el idioma declarado es únicamente inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido ofensivo puede infringir legislación local sobre acceso no autorizado a sistemas; el uso debe limitarse a entornos autorizados.
- Caveat para producción: no se han publicado evaluaciones de seguridad ni de robustez; no se recomienda su uso sin supervisión humana en flujos automatizados.
- La model card del repositorio GGUF es una ficha de cuantización, no una evaluación del modelo; los datos de entrenamiento y alineación no están verificados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Attestor-6.3-GGUF
- Modelo base: https://huggingface.co/m123yt/Attestor-6.3
- Página de descargas del cuantizador: https://hf.tst.eu/model#Attestor-6.3-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
