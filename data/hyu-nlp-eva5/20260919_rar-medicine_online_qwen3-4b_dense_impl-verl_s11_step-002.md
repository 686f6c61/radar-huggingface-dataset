# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-002

## Resumen

Checkpoint de ajuste fino del modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 bajo el experimento `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-002`. Se trata de un modelo denso de 4.022.468.096 parámetros entrenado con veRL (framework de reinforcement learning para LLMs) sobre un corpus de rúbricas médicas generadas en línea ("online rubrics" aplicadas al dominio de medicina). El repositorio contiene un checkpoint en BF16 listo para inferencia junto con la carpeta `original_checkpoint/` con los ficheros nativos de veRL.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 y está pensado, según el nombre del experimento, como un paso intermedio (step 2) de un proceso de refuerzo por rúbricas orientado a respuestas médicas evaluadas automáticamente. Dado que el repositorio no incluye model card detallada, benchmarks ni descripción del dataset, esta ficha recoge únicamente los metadatos verificables del Hub y las características conocidas del modelo base.

Su relevancia es limitada fuera del contexto de investigación original: es un checkpoint experimental con 0 descargas y 0 likes, destinado a uso en investigación ("Research use only" según la model card), no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, tipo decoder-only) |
| Parametros totales | 4.022.468.096 (~4,0 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en el repositorio; el modelo base Qwen3-4B-Instruct-2507 declara contexto de hasta 262.144 tokens según la documentación de Qwen (no verificable en el repo) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado está en BF16; admite cuantización posterior a GGUF/AWQ/GPTQ al ser Qwen3) |
| Idiomas soportados | No disponible en el repositorio; hereda los idiomas del modelo base |
| Licencia | Apache 2.0 (según metadatos Hub); la model card indica además "Research use only" |
| Formato de pesos | Safetensors (inferencia en BF16) + checkpoints veRL en `original_checkpoint/` |
| Tamano del repositorio | 25,7 GB |
| Libreria | transformers |
| Base model | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de ~4 B parámetros con atención por causalidad estándar y las mejoras de la familia Qwen3 (RMSNorm, RoPE, SwiGLU). Sobre ese modelo base se realizó un ajuste fino mediante el framework veRL, que implementa entrenamiento con refuerzo (RLHF/RLVR/GRPO y variantes) para instrucciones. El nombre del experimento (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) indica una fase 1 de entrenamiento por rúbricas "online" en el dominio médico, con semilla 11, y que el checkpoint corresponde al paso 2 (`step-002`) del entrenamiento.

No se han publicado datos sobre el número de tokens vistos, la composición del dataset de rúbricas médicas, ni detalles del algoritmo de refuerzo concreto (GRPO, PPO, RLOO u otro). La model card es mínima y solo indica que el directorio raíz contiene el modelo BF16 para inferencia y que `original_checkpoint/` guarda los ficheros nativos de veRL (solo parámetros del modelo). No hay información sobre procesos de DPO o RLHF posteriores específicos más allá de lo que implica el pipeline de veRL.

## Capacidades

- Generación de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuestas de dominio médico, presumiblemente reforzadas por el entrenamiento con rúbricas (no documentado explícitamente).
- Soporte de tool calling / function calling: el modelo base Qwen3 sí lo soporta; no se verifica si el fine-tune lo conserva intacto.
- Soporte de agentes y razonamiento multi-paso: heredado del base, no documentado en el repo.
- Capacidades multilingües: heredadas del base (Qwen3 cubre decenas de idiomas), no documentadas aquí.
- Modo de pensamiento ("etiquetas think"): el base Qwen3-4B-Instruct-2507 admite razonamiento explícito; no se indica si el fine-tune mantiene esta capacidad.

## Casos de uso

- Evaluación experimental de razonamiento médico: usar el modelo como sujeto de prueba en pipelines de evaluación automática con rúbricas, comparando el rendimiento del paso 2 frente a checkpoints anteriores y posteriores del mismo run.
- Investigación en RL por rúbricas: reproducción y análisis del efecto del entrenamiento con rúbricas online sobre un modelo denso de 4 B en un dominio específico (medicina).
- Prototipos de asistente para educación médica: dado su tamaño contenido y licencia permisiva, puede desplegarse localmente para demostraciones de Q&A médica en entornos sin GPU de gran tamaño.
- Generación de borradores de resúmenes clínicos en investigación: sobre conjuntos de datos sintéticos o anonimizados, para estudiar la calidad de las respuestas por dominio.
- Benchmark de pipelines de inferencia: por ser un modelo denso de 4 B en BF16, sirve para medir throughput y latencia en vLLM/TGI en GPUs de gama media.
- Base para nuevos fine-tunes: punto de partida experimental frente a Qwen3-4B-Instruct-2507 si el dominio médico refuerza comportamientos deseados, siempre que se valide con evaluación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~8 GB para pesos + overhead de KV cache (aprox. 10-12 GB según contexto y batch). En cuantización 8 bits: ~5-6 GB; en 4 bits (GGUF Q4/Q5): ~3-4 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L40S, A100 o H100. Cabe con holgura en una RTX 4080/4070 Ti.
- Consumer GPU: sí, cabe en GPUs con 8 GB o más en cuantización 4/8 bits, y en 12-24 GB en BF16/FP16.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp, Ollama (convertido a GGUF), SGLang.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto. Para un 4 B denso en una RTX 4090 en BF16 se espera del orden de decenas de tokens/s por secuencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B fine-tune médico, paso 2) | ~4,0 B denso | No disponible (base: hasta 262.144) | Apache 2.0 / Research use only | Experimental, 0 descargas, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | ~4,0 B denso | Hasta 262.144 (según Qwen) | Apache 2.0 | Base original, benchmarks publicados por Qwen |
| Llama 3.2 3B Instruct | ~3,2 B denso | 128.000 | Llama 3.2 Community License | Modelo base comparable en tamaño |
| Mistral 7B Instruct | ~7,2 B denso | 32.000 | Apache 2.0 | Alternativa más grande con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint experimental: 0 descargas y 0 likes; sin evaluación independiente ni benchmarks publicados.
- La model card indica "Research use only", lo cual entra en tensión con la licencia Apache 2.0 listada en metadatos; conviene aclarar el uso antes de cualquier despliegue comercial.
- Dominio restringido: entrenado con rúbricas de medicina; podría degradarse en otras tareas respecto al base Qwen3-4B-Instruct-2507.
- Riesgo de alucinación clínica: no apto para uso médico real ni decisiones asistenciales; contenido médico generado sin validación por expertos.
- No se ha documentado la composición del dataset de entrenamiento, lo que impide auditar sesgos o posibles contaminaciones.
- No se ha documentado si tool calling, modo de pensamiento o capacidades multilingües del base se han preservado tras el ajuste.
- Idiomas soportados no disponibles en la información del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-002
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: https://github.com/volcengine/verl
- Organización autora: https://huggingface.co/hyu-nlp-eva5
