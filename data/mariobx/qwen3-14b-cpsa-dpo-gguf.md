# mariobx/Qwen3-14B-CPSA-DPO-GGUF

## Resumen

Qwen3-14B-CPSA-DPO-GGUF es la versión cuantizada en formato GGUF del modelo `mariobx/Qwen3-14B-CPSA-DPO`, un ajuste fino de Qwen3-14B orientado a la síntesis de especificaciones formales de protocolos criptográficos según el estándar MITRE CPSA 4.4.9. Lo desarrolla el usuario independiente mariobx y resuelve un problema muy concreto: generar ficheros `.scm` (especificaciones de protocolo en el lenguaje de CPSA) a partir de estándares públicos como RFC de IETF, 3GPP, ITU-T o Noise, con validación contra las herramientas `cpsa4` y `cpsa4roletran`.

El modelo parte de Qwen3-14B, un transformer denso de 14.768.307.200 parámetros, y se ha entrenado en dos etapas: un SFT de dos épocas seguido de un DPO con LoRA en BF16 puro. El resultado se ha empaquetado como GGUF para permitir su uso con Ollama, LM Studio y llama.cpp sin necesidad de infraestructura de GPU dedicada.

La relevancia de esta ficha es doble: por un lado, ilustra un caso de especialización vertical extrema (verificación formal de protocolos de seguridad) sobre un modelo generalista; por otro, la model card declara explícitamente el uso de modelos profesor de IA en la generación del dataset, un detalle de procedencia relevante para evaluar la calidad de los datos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el Modelfile con `num_ctx 32768`) |
| Tipos de cuantizacion | Q4_K_M (único fichero GGUF publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `qwen3-14b-cpsa-dpo-Q4_K_M.gguf`, 8,4 GB); safetensors BF16 completos (28 GB) en el repo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer denso de 14.768 millones de parámetros. Sobre esa base, el autor aplica un pipeline de dos etapas: primero un SFT de dos épocas y después un DPO con un adaptador LoRA en BF16 puro (491 MB) sobre el modelo fusionado. La model card no detalla hiperparámetros de entrenamiento, composición exacta del dataset ni número de tokens de entrenamiento, por lo que esos datos deben considerarse no disponibles.

El dataset `mariobx/rfc-cpsa-formal-verification` se construyó con el pipeline RFC-LLM. Las especificaciones de entrada provienen de estándares públicos reales (RFC y drafts de IETF, 3GPP, ITU-T, Noise), mientras que las trazas de razonamiento y los ficheros `.scm` candidatos se sintetizaron con modelos profesor de IA (`kimi-k3.1-pro`, `mistral-large-4-0`, `deepseek-v4-pro`) y se verificaron contra las herramientas MITRE `cpsa4` y `cpsa4roletran`. Esta verificación automática es la innovación técnica destacable: filtra las salidas sintéticas antes de incorporarlas al entrenamiento, lo que reduce el ruido en la señal de aprendizaje. No se mencionan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto especializada en la síntesis de especificaciones formales de protocolos criptográficos en el lenguaje de CPSA (ficheros `.scm`).
- Razonamiento estructurado sobre estándares de seguridad: interpretación de RFC, drafts de IETF, 3GPP, ITU-T y Noise.
- Generación de trazas de razonamiento intermedias orientadas a la verificación formal.
- Capacidad conversacional multi-turno (pipeline `text-generation` con tag `conversational`).
- Soporte de contexto largo de hasta 32.768 tokens, útil para ingestión de documentos normativos extensos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Síntesis de especificaciones CPSA para auditoría de protocolos: el modelo recibe el texto de un RFC o draft y genera un fichero `.scm` que puede validarse con `cpsa4`, acelerando la formalización de protocolos de autenticación antes de su revisión manual.
- Verificación formal en pipelines de seguridad: integrado como generador de candidatos en un flujo que ejecuta `cpsa4roletran` y descarta las especificaciones que no pasan la comprobación, reduciendo el trabajo manual de formalización.
- Análisis de conformidad de estándares: dado un documento 3GPP o ITU-T, el modelo extrae la estructura del protocolo y produce un borrador formal que el analista revisa, aprovechando su contexto de 32K para documentos largos.
- Formación y docencia en métodos formales: sirve como asistente para generar ejemplos de especificaciones CPSA a partir de descripciones textuales de protocolos, con la ventaja de ejecutarse localmente vía Ollama.
- Prototipado rápido en entornos sin GPU: al estar cuantizado en Q4_K_M (8,4 GB), puede desplegarse en estaciones de trabajo con llama.cpp u Ollama para experimentar con formalización de protocolos sin infraestructura dedicada.
- Preprocesamiento en investigación sobre seguridad de protocolos: generación masiva de candidatos `.scm` a partir de corpus de estándares para construir datasets de verificación formal o comparar herramientas CPSA.
- Asistencia a revisores de seguridad: el modelo produce una primera especificación formal que el revisor contrasta contra el estándar original, reduciendo el tiempo de la fase inicial de modelado.

## Benchmarks y rendimiento

La model card de este repositorio GGUF remite a los resultados completos del benchmark MITRE CPSA 4.4.9 (secuencia Base → SFT Ep1 → SFT Ep2 → DPO) alojados en el repositorio base `mariobx/Qwen3-14B-CPSA-DPO`, pero no incluye las cifras en este repositorio. No se han publicado resultados de benchmarks en la información disponible para esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB con la cuantización Q4_K_M (fichero de 8,4 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para ejecución cómoda con contexto completo; A100 o H100 si se quiere servir en BF16 sin cuantizar (28 GB de pesos).
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM usando Q4_K_M; con 8 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: Ollama (soporte de un clic con `ollama run hf.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF:Q4_K_M`), LM Studio, llama.cpp. El repositorio incluye un `Modelfile` con `num_ctx 32768` y `temperature 0.2`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-DPO-GGUF | 14,77 B | 32.768 | Especificaciones formales CPSA / seguridad | apache-2.0 | GGUF |
| Qwen3-14B (base) | 14,77 B | 32.768 | Propósito general | apache-2.0 | safetensors, GGUF |
| Qwen3-14B-CPSA-DPO (repo base) | 14,77 B | 32.768 | Igual, sin cuantizar | apache-2.0 | safetensors BF16 |

La comparación con alternativas de la misma tarea (otros modelos especializados en verificación formal de protocolos) no está disponible: no se identifican en la información proporcionada modelos comparables de nicho equivalente.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; su rendimiento en castellano u otros idiomas no está validado.
- Especialización muy estrecha: fuera del dominio CPSA y de protocolos criptográficos, su calidad puede degradarse respecto a Qwen3-14B sin ajustar.
- Riesgo de alucinación en la generación de especificaciones: aunque el dataset se verificó con `cpsa4` y `cpsa4roletran`, las salidas del modelo en producción deben validarse siempre con las herramientas formales antes de usarse.
- Procedencia de datos sintética: las trazas de razonamiento y los `.scm` de entrenamiento se generaron con modelos profesor de IA, lo que puede introducir sesgos o errores sistemáticos heredados de esos modelos.
- Solo se publica una cuantización (Q4_K_M); no hay opciones Q5, Q6, Q8 ni versiones de mayor precisión en este repositorio.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria ni evidencia de uso en producción.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3-14B.
- No se documentan mecanismos de tool calling ni de agente, por lo que integrarlo en pipelines automatizados requiere orquestación externa.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF
- Repositorio del modelo base (safetensors BF16 y benchmarks): https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO
- Dataset de entrenamiento: https://huggingface.co/datasets/mariobx/rfc-cpsa-formal-verification
- Modelo base original: https://huggingface.co/Qwen/Qwen3-14B
