# LaertesAI/Telemach-7B-GGUF

## Resumen

Telemach-7B-GGUF es la colección oficial de cuantizaciones en formato GGUF del modelo Telemach-7B, desarrollado por LaertesAI. Se trata de un modelo de generación de texto especializado en código, derivado de Qwen2.5-Coder-7B y afinado mediante técnicas de RLVR (Reinforcement Learning from Verifiable Rewards) y GRPO (Group Relative Policy Optimization) en un único GPU, según indica el autor. El modelo está pensado para ejecutarse localmente en entornos de desarrollo con Ollama, LM Studio y llama.cpp.

La relevancia de esta versión GGUF radica en que empaqueta el modelo en tres niveles de cuantización (Q4_K_M, Q6_K y Q8_0) con tamaños que van de 4,36 GB a 7,54 GB, lo que permite desplegarlo en GPUs de consumo y estaciones de trabajo sin necesidad de infraestructura de servidor. El modelo forma parte de un ecosistema más amplio del autor que incluye el harness de agentes Penelope (escrito en Rust), el modelo pequeño Nostos 0.6B y la variante Telemach 1.5B.

El modelo cuenta con 7.615.616.512 parámetros según los metadatos del Hub, licencia Apache 2.0 y soporte declarado para inglés y alemán. El repositorio ocupa 19,0 GB en total, incluyendo los tres archivos GGUF publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-7B) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

Telemach-7B es un transformer derivado de Qwen2.5-Coder-7B, según la model card del repositorio GGUF. El autor lo describe como un "Deep Single-GPU RLVR/GRPO Local Coder", lo que indica que el ajuste se realizó mediante aprendizaje por refuerzo con recompensas verificables (RLVR) y optimización de política relativa de grupo (GRPO), ejecutado en una sola GPU. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

La versión publicada en este repositorio es una cuantización del modelo base LaertesAI/Telemach-7B (BF16). El autor mantiene un ecosistema asociado con el harness de agentes Penelope en Rust, que sugiere un enfoque orientado a flujos de trabajo agénticos y generación de código asistida por herramientas. No se proporcionan detalles técnicos adicionales sobre innovaciones de atención, decodificación especulativa o arquitecturas híbridas en la información disponible.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation) y la etiqueta "conversational".
- Generación de código y tareas de programación, con etiquetas explícitas "code-generation" y "coding".
- Integración con harness de agentes (etiqueta "agent-harness") y el sistema Penelope del autor.
- Soporte de ejecución local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingües limitadas a inglés y alemán según los metadatos.
- No se menciona soporte explícito de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Autocompletado y generación de código en el editor: el modelo puede integrarse en flujos locales mediante Ollama o llama.cpp para asistir en la escritura de código, aprovechando su especialización en programación derivada de Qwen2.5-Coder-7B y su ejecución en GPU de consumo con la cuantización Q4_K_M de 4,36 GB.
- Revisión y refactorización de código en pipelines locales: al ejecutarse con llama.cpp o LM Studio, puede usarse en scripts de pre-commit o tareas de CI que requieran un modelo local sin dependencia de API externa, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Agentes de programación con el harness Penelope: el autor publica Penelope en Rust como harness asociado, por lo que el modelo está pensado para integrarse en flujos agénticos de varios pasos orientados a tareas de código.
- Asistencia conversacional técnica en inglés y alemán: el soporte declarado de ambos idiomas permite usarlo en soporte técnico o documentación bilingüe para equipos de desarrollo en entornos germanoparlantes.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q6_K (5,82 GB) y Q8_0 (7,54 GB) permiten mayor fidelidad en GPUs con 8-12 GB de VRAM, mientras que Q4_K_M cabe en GPUs de 6-8 GB.
- Prototipado rápido de aplicaciones de generación de texto: al estar disponible en Ollama con un solo comando, es adecuado para pruebas de concepto y demos locales antes de escalar a modelos mayores.
- Educación e investigación en RLVR/GRPO: al ser un modelo afinado con estas técnicas y con licencia permisiva, puede servir como referencia para estudiar el efecto de RLVR en modelos de código de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF remite a la model card del modelo base (LaertesAI/Telemach-7B) para ver los benchmarks completos, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q4_K_M aproximadamente 4,36 GB de pesos (más overhead de contexto, típicamente 1-2 GB adicionales); Q6_K aproximadamente 5,82 GB; Q8_0 aproximadamente 7,54 GB.
- GPU recomendadas: el autor indica que el ajuste se hizo en una sola GPU ("Single-GPU"), pero no especifica modelo. Para inferencia, GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 pueden ejecutar las tres cuantizaciones; GPUs de datacenter como A100 o H100 no son necesarias para un modelo de 7B.
- Cabe en GPU de consumo: sí. Q4_K_M cabe en GPUs de 6-8 GB; Q6_K y Q8_0 requieren 8-12 GB para dejar margen al contexto.
- Opciones de despliegue: Ollama (`ollama run hf.co/LaertesAI/Telemach-7B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf LaertesAI/Telemach-7B-GGUF:Q4_K_M`), LM Studio (búsqueda directa del repositorio). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Telemach-7B-GGUF | 7,6B | no disponible | Apache 2.0 | GGUF | Derivado de Qwen2.5-Coder-7B, RLVR/GRPO |
| Qwen2.5-Coder-7B | 7,6B | 32K (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base del que deriva Telemach |
| Telemach-1.5B-GGUF | 1,5B (aprox.) | no disponible | Apache 2.0 | GGUF | Variante pequeña del mismo autor |
| Nostos-0.6B | 0,6B (aprox.) | no disponible | no disponible | BF16, GGUF | Modelo pequeño del mismo autor orientado a tool calling |

La comparación con Qwen2.5-Coder-7B se basa en que la propia model card identifica a Telemach-7B como derivado de ese modelo. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen2.5-Coder-7B hereda los sesgos del modelo base, que no se detallan aquí.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo de 7B, es esperable en tareas de código y razonamiento abierto.
- Limitaciones de contexto o idioma: el soporte multilingüe declarado se limita a inglés y alemán; no se especifica la longitud de contexto, lo que es un dato relevante ausente para planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente y sin validación comunitaria extensa. El autor no publica benchmarks en esta model card. La fecha de creación (2026-12-22) y la ausencia de datos de contexto y de entrenamiento recomiendan evaluar el modelo en el caso de uso concreto antes de adoptarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Telemach-7B
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Demo de tool calling (Nostos 0.6B): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Nostos 0.6B BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Nostos 0.6B GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Telemach 1.5B BF16: https://huggingface.co/LaertesAI/Telemach-1.5B
- Telemach 1.5B GGUF: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
