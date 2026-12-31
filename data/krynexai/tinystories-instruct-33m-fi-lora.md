# KrynexAI/TinyStories-Instruct-33M-FI-LoRA

## Resumen

TinyStories-Instruct-33M-FI-LoRA es un adaptador LoRA en finlandés publicado por KrynexAI sobre el modelo base roneneldan/TinyStories-Instruct-33M, un transformer tipo GPT-Neo concebido originalmente para generar historias infantiles sintéticas en inglés. El adaptador traslada la capacidad de seguir instrucciones a un corpus sintético de finlandés (dataset jejeso/suomi-synth-instruct-250k), con el objetivo de ofrecer un modelo de generación de texto extremadamente pequeño y económico para prototipado e investigación de entrenamiento de bajo coste.

La peculiaridad técnica del proyecto es que el entrenamiento de la LoRA se realizó íntegramente en NumPy puro, sin bucle de entrenamiento en PyTorch, en aproximadamente 32,5 minutos de CPU. Es un lanzamiento experimental: la model card declara explícitamente que se entrenó con solo 2.000 ejemplos sintéticos y que las respuestas pueden ser incorrectas o repetitivas.

Su relevancia actual resides en el nicho de entrenamiento y despliegue de modelos minúsculos (33M de parámetros en la base, 442.368 parámetros entrenables en la LoRA) que pueden ejecutarse en hardware muy limitado, así como en el uso de datos sintéticos para idiomas de menor representación como el finlandés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only) con adaptador LoRA |
| Parametros totales | 68,5M en el modelo base; 442.368 parámetros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors de PEFT) |
| Idiomas soportados | Finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El modelo base es un GPT-Neo de 33M de parámetros nominales (68,5M totales según la model card), un transformer decoder-only con atención causal aplicable a secuencias cortas. Sobre él se aplica una LoRA de rango r=8 y alpha=16 en los módulos `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc` y `c_proj`, lo que suma 442.368 parámetros entrenables.

El entrenamiento se realizó en NumPy puro, sin bucle de entrenamiento de PyTorch, durante 1000 pasos (1 época) sobre una submuestra estratificada de 2.000 ejemplos del dataset sintético jejeso/suomi-synth-instruct-250k, con una longitud máxima de 128 tokens. La pérdida de evaluación bajó de 10,53 a 4,17 en un subconjunto de 40 ejemplos, y el tiempo total de entrenamiento fue de unos 32,5 minutos en CPU de teléfono. No se documenta ningún proceso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto en finlandés con formato de instrucción (prompt tipo "Käyttäjä: ...\nAvustaja:").
- Seguimiento básico de instrucciones sobre el dominio sintético de entrenamiento.
- Generación de respuestas cortas limitadas a secuencias de hasta 128 tokens.
- Ejecución en entornos con recursos mínimos gracias al tamaño reducido del modelo base y del adaptador.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Prototipado de pipelines de generación de texto en finlandés: sirve para validar rápidamente integraciones de PEFT y transformadores ligeros antes de pasar a modelos mayores.
- Investigación sobre entrenamiento en NumPy: el repositorio documenta un flujo completo de ajuste LoRA sin PyTorch, útil como referencia educativa para entrenar adaptadores en hardware muy limitado.
- Experimentos con datos sintéticos para idiomas de bajos recursos: permite estudiar cómo se comporta un modelo diminuto cuando se ajusta con 2.000 ejemplos sintéticos en finlandés.
- Generación de textos infantiles o narrativas muy cortas en finlandés: dado su origen en TinyStories, encaja en tareas de frases simples y cuentos breves dentro del límite de 128 tokens.
- Despliegue en dispositivos con CPU sin GPU: el tamaño del modelo permite ejecución local en entornos de pruebas o demostraciones sin infraestructura dedicada.
- Evaluación comparativa de adaptadores LoRA pequeños: útil como línea base de bajo coste para comparar pérdida y comportamiento frente a otros adaptadores ajustados con más datos o rangos mayores.
- Docencia y aprendizaje sobre PEFT: la carga con `PeftModel.from_pretrained` y el ejemplo de generación documentado facilitan prácticas introductorias de ajuste fino eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la evolución de la pérdida de evaluación (10,53 a 4,17 sobre 40 ejemplos), que no constituye un benchmark estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo base de 68,5M de parámetros, más el adaptador LoRA de 442.368 parámetros; en cuantizaciones de 8 o 4 bits el consumo sería aún menor (no se documentan cuantizaciones específicas).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) es sobrada.
- Compatibilidad con GPU consumer: sí, cabe en cualquier GPU consumer e incluso en CPU de teléfono, según la propia model card.
- Opciones de despliegue: Hugging Face Transformers con PEFT (`PeftModel.from_pretrained`), que es el flujo documentado. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El único dato de tiempo es el de entrenamiento (aproximadamente 32,5 minutos en CPU de teléfono), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| KrynexAI/TinyStories-Instruct-33M-FI-LoRA | 68,5M base + 442.368 LoRA | 128 | Finlandés | Apache 2.0 | Adaptador experimental, entrenado en NumPy con 2.000 ejemplos |
| roneneldan/TinyStories-Instruct-33M | 68,5M (33M nominales) | No disponible | Inglés | No disponible en la información | Modelo base original de TinyStories |
| Otros modelos pequeños en finlandés | No disponible | No disponible | Finlandés | No disponible | No se dispone de comparativas en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental y muy pequeño: la propia model card advierte de que las respuestas pueden ser incorrectas o repetitivas.
- Entrenado con solo 2.000 ejemplos sintéticos, lo que limita la cobertura lingüística y la calidad de las respuestas.
- Ventana de contexto de 128 tokens: no apta para conversaciones largas ni documentos extensos.
- Riesgo elevado de alucinación y de afirmaciones factuales erróneas; no debe usarse para fines médicos, legales, de seguridad ni factuales.
- Sesgos desconocidos: no se documenta análisis de sesgos ni composición detallada del dataset sintético.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no está garantizada para producción.
- Depende del modelo base TinyStories-Instruct-33M; cualquier limitación del base se hereda.
- No se documentan cuantizaciones ni compatibilidad con motores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/TinyStories-Instruct-33M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-33M
- Organización KrynexAI: https://huggingface.co/KrynexAI
- Índice de lanzamientos: https://huggingface.co/spaces/KrynexAI/public-release-index
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
