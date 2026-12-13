# bahattinyunus/kam-apex-8b-gguf

## Resumen

KAM-Apex 8B es un modelo de generación de texto publicado por el desarrollador independiente Bahattin Yunus Çetin (usuario `bahattinyunus` en Hugging Face) bajo licencia Apache 2.0. Según su model card, se trata de un ajuste del modelo Qwen3 8B orientado a comandos cognitivos en turco, con un perfil híbrido de razonamiento (modo "pensante" y "no pensante") y distribuido en formato GGUF para su uso con Ollama. El autor lo presenta como el núcleo de un sistema mayor denominado KAM Sovereign OS v4.0, que combina agente autónomo, telemetría eBPF, reparación en caliente mediante JIT de C++20 y módulos de defensa táctica.

El modelo se distribuye como un único repositorio GGUF de aproximadamente 5,20 GB y está etiquetado para los idiomas turco e inglés. La model card mezcla la descripción del modelo con la de un stack de software completo (interfaz web, escritorio PyQt6, motor de plugins, radar EW, criptografía post-cuántica, etc.), por lo que buena parte de las capacidades atribuidas corresponden al sistema que lo rodea y no al modelo en sí. No se aportan detalles sobre el proceso de entrenamiento, el dataset utilizado ni resultados de benchmarks.

La relevancia del modelo es limitada en el momento de redactar esta ficha: el repositorio registra 0 descargas y 0 likes, el tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face pese a que la model card indica 5,20 GB, y no hay evidencia pública de evaluación independiente. Debe tratarse como un artefacto experimental de un autor individual, no como un modelo validado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3 8B, según la model card); el autor menciona además componentes híbridos de "liquid neural networks" y BitNet b1.58 en el ecosistema, sin detallar su integración en este checkpoint |
| Parámetros totales | 8B (indicado en el nombre; no se especifica el número exacto) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (nivel de cuantización concreto no especificado) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para Ollama) |

## Arquitectura y entrenamiento

La model card describe el modelo como un derivado de Qwen3 8B con capacidad "híbrida de pensar/no pensar", lo que sugiere la presencia de un modo de razonamiento extendido con etiquetas think, característico de la familia Qwen3. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni los hiperparámetros del ajuste. Tampoco se detalla si el ajuste fue un fine-tuning completo, LoRA u otra técnica.

El resto de la descripción arquitectónica de la model card se refiere al sistema KAM Sovereign OS y no al modelo: se citan "redes neuronales líquidas", "BitNet b1.58", "inferencia activa de Friston (F → 0)", ganchos eBPF con latencias inferiores a 12 μs y parcheo en caliente mediante JIT de C++20 en 41,2 ms. Son afirmaciones sobre el runtime y los componentes auxiliares, sin datos verificables sobre cómo afectan al checkpoint GGUF publicado. No hay información sobre innovaciones técnicas propias del modelo (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Generación de texto en turco e inglés, según los idiomas declarados.
- Modo de razonamiento híbrido (pensante/no pensante) heredado de Qwen3, según la model card.
- Soporte declarado de agente autónomo de 6 pasos con ReAct + CodeAct y más de 40 herramientas (Win32, PowerShell, Python, web, ficheros), implementado en el sistema KAM, no necesariamente en el modelo.
- Análisis visual multimodal: atribuido al sistema KAM; no se confirma que el checkpoint GGUF incluya torre de visión.
- Llamada a herramientas y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: limitadas a turco e inglés según los metadatos.
- Perfiles de persona dinámicos (`sovereign`, `engineer`, `secops`, `minimal`): funcionalidad del sistema KAM.
- Memoria episódica de largo plazo, motor BM25/TF-IDF y sesiones persistentes: componentes del sistema, no del modelo.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede mantener diálogos multi-turno en turco, aunque se desconoce la longitud de contexto efectiva y no hay evaluación pública de calidad en esta tarea.
- Generación de texto y resúmenes bilingües turco-inglés: adecuado para tareas de redacción y traducción informal, con la cautela de que no hay benchmarks que respalden su calidad frente a Qwen3 base.
- Prototipos de agentes locales con Ollama: al distribuirse en GGUF y ejecutarse con `ollama run`, permite experimentar con flujos ReAct/CodeAct en entornos aislados (air-gapped) sin enviar datos a la nube.
- Experimentación en ciberseguridad y defensa: el autor lo orienta a orquestación C2 y EW, pero estas capacidades residen en el stack KAM, no en el modelo; su uso realista sería como núcleo de lenguaje en un laboratorio de pruebas.
- Despliegue en edge o entornos con recursos moderados: un GGUF de 8B en cuantización habitual cabe en GPUs de consumo, lo que facilita pruebas locales.
- Investigación sobre modos de razonamiento híbridos: útil para estudiar el comportamiento de las etiquetas think en un ajuste derivado de Qwen3, siempre con validación propia.
- Base para fine-tuning posterior en turco: al ser Apache 2.0, permite adaptaciones comerciales, aunque la falta de documentación sobre el ajuste original añade riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: un modelo de 8B en GGUF requiere aproximadamente 5-6 GB en cuantización Q4, 8-9 GB en Q8 y en torno a 16 GB en FP16. El repositorio indica 5,20 GB, coherente con una cuantización de 4-5 bits.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para inferencia local; A100/H100 solo si se sirve a múltiples usuarios.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en cuantización Q4.
- Opciones de despliegue: Ollama (`ollama run hf.co/bahattinyunus/kam-apex-8b-gguf`), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI requerirían pesos en safetensors, no publicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KAM-Apex 8B | 8B | no disponible | Apache 2.0 | GGUF en HF, 0 descargas | Ajuste no documentado de Qwen3 8B |
| Qwen3 8B | 8B | 32K (según documentación pública de Qwen) | Apache 2.0 | Pesos completos y GGUF oficiales | Modelo base; benchmarks públicos y soporte amplio |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | Pesos oficiales y GGUF | Alternativa consolidada, licencia con restricciones |
| Mistral 7B | 7B | 32K | Apache 2.0 | Pesos oficiales y GGUF | Referencia ligera con amplia comunidad |

La comparación cuantitativa de rendimiento no está disponible para KAM-Apex 8B; los datos de contexto y benchmarks de los modelos alternativos provienen de su documentación pública y no de la información proporcionada para este modelo.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentación sobre el proceso de entrenamiento: no hay evidencia de que el ajuste mejore a Qwen3 8B base.
- La model card mezcla el modelo con un stack de software (KAM Sovereign OS) y atribuye al conjunto capacidades (visión, agente, eBPF, EW, criptografía PQC) que no pueden verificarse en el checkpoint GGUF.
- Riesgo elevado de alucinación en dominios técnicos y de defensa, dado que el modelo puede reproducir afirmaciones grandilocuentes del sistema que lo acompaña.
- Idiomas limitados a turco e inglés; no se garantiza un rendimiento aceptable en castellano.
- Longitud de contexto desconocida; no apto para tareas que requieran ventanas largas sin validación previa.
- Repositorio con 0 descargas, 0 likes y discrepancia entre el tamaño declarado (5,20 GB) y el metadato del repo (0.0 GB): indica falta de validación por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el contenido del GGUF antes de integrarlo.
- El uso en contextos de ciberseguridad o defensa descrito por el autor no está respaldado por evaluación independiente y podría inducir a error en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
- Repositorio GitHub del proyecto KAM: https://github.com/bahattinyunus/kam
- Perfil del autor en GitHub: https://github.com/bahattinyunus
- Repositorios relacionados citados en la model card:
  - https://huggingface.co/bahattinyunus/kam-7b-gguf
  - https://huggingface.co/bahattinyunus/kam-r1-gguf
  - https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
  - https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
  - https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
  - https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
  - https://huggingface.co/bahattinyunus/kam-edge-moe-b158
