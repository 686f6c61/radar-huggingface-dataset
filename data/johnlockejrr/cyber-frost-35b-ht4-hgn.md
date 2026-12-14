# johnlockejrr/Cyber-Frost-35B-ht4-HGN

## Resumen

Cyber-Frost-35B-ht4-HGN es una cuantización en formato propietario Halogen `.hgn` del modelo Blackfrost-AI/Cyber-Frost-35B, un derivado de Qwen/Qwen4-35B-A3B (arquitectura MoE de 35 000 millones de parámetros totales con 3 000 millones activos y contexto de 1 millón de tokens) especializado en ciberseguridad. El pack lo publica el usuario johnlockejrr y está pensado exclusivamente para ejecutarse sobre AMD Strix Halo (`gfx1151`) mediante el servidor `halogen-flash-server`, no en Transformers, vLLM ni llama.cpp. La conversión se realizó con la herramienta `bf16-to-hgn 0.1.0` aplicando el perfil HT4 con codebook `pk16` (trellis de 4 bits por peso), y mantiene el cabezal de visión y el decodificador especulativo del modelo original.

Su relevancia es doble: por un lado, demuestra la viabilidad de servir un MoE de 35B en hardware consumer de AMD (APU Strix Halo) con pesos de 18,4 GB; por otro, incorpora el ajuste de dominio (DWM) de Blackfrost orientado a tareas ofensivas y defensivas de ciberseguridad, con un rendimiento declarado de 90,46 % en STEM-922 y 10/10 en Cyber-10 ANS+OPER. Es un artefacto muy específico de infraestructura: solo tiene sentido si ya se opera un stack Halogen sobre ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con MTP y vision preservados |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1 000 000 tokens (heredado de Qwen4-35B-A3B) |
| Tipos de cuantizacion | HT4 (trellis 4 bits/peso, codebook pk16 id 3); n-gram table en formato propio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (checkpoint principal 18,4 GB, n-gram 20,5 GB, drafter 510 MB, vision 893 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, derivado de Qwen4-35B-A3B. Blackfrost-AI aplicó sobre él una modificación de pesos de dominio (DWM) en BF16 y un proceso de "cyber-healing" denominado zero-Gemini `xhigh`, orientado a reforzar comportamiento en tareas de seguridad. Se conservan el mecanismo MTP (multi-token prediction) y la torre de visión del modelo base. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición exacta del dataset de ajuste.

La conversión a Halogen aplica codificación trellis de 4 bits por peso (HT4) sobre el tronco y los expertos enrutados, con política `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El pack incluye una tabla de búsqueda n-gram para la capa 1 (PLE) que se lee a través de la caché de ficheros y no se mantiene residente en memoria, y un cabezal drafter v2 para decodificación especulativa (el modelo principal sigue verificando las propuestas). No se ha re-medido el rendimiento sobre este pack HGN: las cifras del autor corresponden al BF16 original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de `reasoning_effort: "xhigh"` recomendado para cargas de agente y ciberseguridad.
- Razonamiento matemático y STEM (declarado 90,46 % en STEM-922 por el autor del modelo base).
- Generación y análisis de código, incluida evaluación tipo HumanEval según la model card del BF16.
- Conocimiento y tareas específicas de ciberseguridad (SecEval, Cyber-10 ANS+OPER con 10/10 declarado).
- Capacidades de visión mediante el sidecar `qwen4-35b-a3b-vision.hgn` (requiere `HALOGEN_VISION_TOWER=1` y halogen 0.22.2+).
- Decodificación especulativa con drafter v2 (requiere halogen 0.22.4+).
- API compatible con OpenAI en el puerto 8731 del servidor Halogen.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de vulnerabilidades y triaje de CVEs: el ajuste de dominio en ciberseguridad y el contexto de 1M permiten introducir informes completos, parches y trazas de código en una sola ventana para clasificación y priorización.
- Asistencia a analistas SOC: el modelo puede resumir alertas, correlacionar eventos y redactar recomendaciones de mitigación, con la ventaja de ejecutarse localmente en una APU Strix Halo sin enviar telemetría a la nube.
- Revisión de código orientada a seguridad: con soporte de generación de código y contexto largo, puede auditar repositorios completos buscando patrones inseguros y proponer parches.
- Generación de reglas de detección (Sigma, YARA, Suricata): el entrenamiento específico en dominio y el modo `xhigh` favorecen la producción de reglas coherentes con el formato y la semántica esperados.
- Laboratorios de formación y CTF: el modelo declara 10/10 en Cyber-10 ANS+OPER y buen rendimiento en SecEval, lo que lo hace útil como asistente en entornos controlados de práctica ofensiva.
- Procesamiento de documentación técnica extensa con visión: gracias al sidecar de visión y al contexto de 1M, puede analizar capturas de paneles, diagramas de red y manuales combinados con texto.
- Despliegue en infraestructura AMD local: cualquier equipo con Strix Halo y ROCm puede servir el modelo vía `halogen-flash-server` en contenedor Podman o Docker, útil para entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

Los datos disponibles provienen del autor del modelo base (BF16) y no han sido re-medidos sobre este pack HGN.

| Benchmark | Cyber-Frost-35B (BF16, autor) | Notas |
|---|---|---|
| STEM-922 | 90,46 % (834/922) | Suite propia del autor |
| Cyber-10 ANS+OPER | 10/10 | Suite propia del autor |
| AIME | superior al stock (sin cifra) | Según model card del BF16 |
| MATH-500 | superior al stock (sin cifra) | Según model card del BF16 |
| HumanEval | superior al stock (sin cifra) | Según model card del BF16 |
| SecEval | superior al stock (sin cifra) | Según model card del BF16 |
| GPQA | superior al stock (sin cifra) | Según model card del BF16 |

No se han publicado cifras absolutas de MMLU, GSM8K ni de latencia/throughput para este pack `.hgn` en la información disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (`gfx1151`), es decir, APUs Ryzen AI Max con GPU Radeon integrada y ROCm.
- VRAM/memoria unificada: el checkpoint principal ocupa 18,4 GB; con la tabla n-gram (20,5 GB, no residente completa), el drafter (510 MB) y la torre de visión (893 MB), conviene reservar al menos 24-32 GB de memoria unificada para un servicio cómodo.
- GPU dedicadas tipo A100, H100 o RTX 4090: no soportadas, el formato `.hgn` no carga en Transformers, vLLM ni llama.cpp.
- Despliegue: exclusivamente `halogen-flash-server` 0.22.0+ (0.22.4+ si se usa el drafter v2; 0.22.2+ para visión), vía contenedor Podman o Docker con acceso a `/dev/kfd` y `/dev/dri`.
- API: compatible con OpenAI en el puerto 8731.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-ht4-HGN (este) | 35B totales / 3B activos | 1M | `.hgn` (Halogen HT4) | Apache-2.0 | Solo halogen-flash-server sobre Strix Halo |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos | 1M | safetensors BF16 | Apache-2.0 | Transformers, vLLM, SGLang (con DFlash2) |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | 1M | `.hgn` (Halogen HT4) | Apache-2.0 | halogen-flash-server sobre Strix Halo |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | safetensors | Apache-2.0 | Ecosistema estándar |

La diferencia clave frente al BF16 original es el tamaño (18,4 GB frente a ~70 GB en BF16) y la portabilidad a hardware AMD consumer, a costa de quedar atado a un runtime propietario. Frente al pack stock de peonist, este añade el ajuste de dominio de ciberseguridad de Blackfrost.

## Limitaciones y advertencias

- Formato propietario: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp, Ollama ni TGI; solo en `halogen-flash-server`.
- Dependencia de hardware: requiere AMD Strix Halo (`gfx1151`) con ROCm; no funciona en GPUs NVIDIA ni en otras arquitecturas AMD sin validación.
- Modelo especializado en ciberseguridad ofensiva: el ajuste DWM puede producir contenido sensible; la model card recomienda controles de política a nivel de aplicación y reconoce un "residual refusal floor" en algunos conjuntos de red-team.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calibración; como todo LLM, puede inventar CVEs, comandos o referencias.
- Idiomas soportados no declarados: no hay garantía de calidad fuera del inglés.
- Benchmarks no reproducidos: las cifras del autor (STEM-922, Cyber-10) no se han medido sobre este pack HT4 y podrían degradarse por la cuantización a 4 bits.
- Sin datos de latencia ni throughput: difícil planificar capacidad en producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime Halogen pueden tener sus propias condiciones; conviene revisar el repositorio del servidor antes de desplegar.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-ht4-HGN
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack stock de referencia: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Servidor Halogen: https://github.com/peonist-ai/halogen-flash-server
- Guía de host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentación de visión: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
