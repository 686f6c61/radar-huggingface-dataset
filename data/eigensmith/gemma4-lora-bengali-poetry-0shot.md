# eigensmith/gemma4-lora-bengali-poetry-0shot

## Resumen
`eigensmith/gemma4-lora-bengali-poetry-0shot` es un adaptador LoRA (PEFT) sobre el modelo base `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`, un Gemma 4 de 31 000 millones de parámetros en version instruct y cuantizado en 4 bits con bitsandbytes. Lo publica el usuario eigensmith en Hugging Face y su propósito declarado es la generación de pareados de poesía en bengalí (Payar couplets) a partir de una instrucción en inglés, en formato de prompt 0-shot. Es el modelo final tras un ajuste supervisado (SFT) del adaptador.

La relevancia es acotada: se trata de un adaptador de nicho para una tarea muy específica —poesía métrica bengalí generada zero-shot desde inglés— y no de un modelo generalista. Al ser un adaptador PEFT de 1,0 GB sobre un base cuantizado 4-bit, la descarga es ligera pero requiere cargar el modelo base completo para la inferencia. La model card es mínima (solo front-matter y una línea descriptiva), sin información sobre datos de entrenamiento, hiperparámetros ni evaluación; todos los datos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 31B (base cuantizado bnb-4bit) |
| Parametros totales | No disponible (base: 31B nominales; adaptador LoRA en safetensors de 1,0 GB) |
| Parametros activos | No aplica (modelo denso; no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes, via `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`); cuantizaciones del adaptador compatibles con PEFT (BTX, GGUF del base) no disponibles |
| Idiomas soportados | Bengalí (bn), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `peft`) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA entrenado sobre `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`, que es el Gemma 4 31B instruct cuantizado en 4 bits mediante bitsandbytes y publicado por Unsloth. El adaptador modifica únicamente un subconjunto de pesos del transformer Gemma 4 mediante matrices de bajo rango combinadas con los pesos congelados del base. La tarea objetivo es la traducción/generación de pareados de poesía bengalí en métrica Payar, con un formato de prompt diseñado para funcionar con ejemplos zero-shot (sin demostraciones).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas específicas más allá del ajuste LoRA y la cuantización 4-bit del base. La model card solo indica que se trata de un "final SFT model", es decir, el resultado de un ajuste supervisado, sin más detalle.

## Capacidades
- Generación de texto en bengalí e inglés.
- Generación de pareados de poesía bengalí en métrica Payar a partir de instrucciones en inglés (formato 0-shot).
- Adaptación de bajo rango (LoRA) que se apoya en las capacidades del modelo base Gemma 4 31B instruct: razonamiento, código y matemáticas generales, aunque el ajuste puede degradar parcialmente capacidades no relacionadas con la tarea objetivo.
- Soporte de conversación en formato instruct (heredado del base), sin garantía de que el adaptador preserve el comportamiento instruct completo.
- Capacidades multilingües limitadas a bn y en según los metadatos.
- Sin soporte declarado de vision, audio, tool calling, function calling ni agentes; no disponible confirmar si el base los soporta tras el ajuste.

## Casos de uso
- Generación automática de poesía bengalí Payar para entrenar o evaluar sistemas de traducción literaria entre inglés y bengalí, usando el adaptador en modo zero-shot.
- Pruebas de investigación sobre adaptación LoRA de bajo coste en modelos grandes cuantizados: el adaptador de 1,0 GB permite estudiar cómo un base 4-bit + LoRA rinde en tareas de nicho.
- Experimentos de traducción poética asistida: generar candidatos de pareados bengalíes a partir de versos o descripciones en inglés y filtrarlos con un evaluador de métrica.
- Data augmentation para corpus literarios bengalíes: producir versiones poéticas para curar datasets de mayor calidad.
- Demos y prototipos literarios en línea (chat de poesía bengalí) que carguen el base 4-bit y el adaptador LoRA, sujeto a disponibilidad de VRAM.
- Evaluación comparativa de adaptadores en el hub: reproducir el ajuste como baseline en estudios sobre generación poética 0-shot multilingüe.
- Benchmarking de métodos PEFT cuantizados: servir de referencia para comparar LoRA sobre bnb-4bit frente a full fine-tuning.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el base 31B en 4 bits ronda los 16-18 GB solo en pesos; con KV cache y overhead de LoRA/activaciones se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el base 4-bit; para precisión total del base (FP16) se necesitan ~62 GB o múltiples GPU.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con el base 4-bit y contextos moderados; en GPUs de 16 GB (RTX 4080/5070 Ti) solo con cuantización adicional o longitudes de contexto reducidas.
- Opciones de despliegue: PEFT + Transformers (cargando el base `unsloth/gemma-4-31B-it-unsloth-bnb-4bit` y el adaptador), vLLM (si soporta LoRA y cuantización bnb-4bit), llama.cpp/Ollama si se convierte el base a GGUF (el adaptador LoRA puede convertirse a GGUF LoRA, no disponible confirmar), TGI con adaptadores LoRA.
- Latencia y throughput estimados: no disponibles.
- El adaptador en sí pesa ~1,0 GB; el requisito real lo marca el modelo base.

## Comparativa con modelos similares
No hay datos públicos disponibles para comparar de forma cuantitativa este adaptador con alternativas similares de poesía bengalí o de LoRA sobre Gemma 4. Se indica la comparativa a alto nivel con los elementos disponibles:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-lora-bengali-poetry-0shot | LoRA sobre Gemma 4 31B bnb-4bit | Base 31B; adaptador 1,0 GB | No disponible | No disponible | Hugging Face (0 descargas) |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit | Modelo base instruct cuantizado 4-bit | 31B nominales | No disponible | No disponible | Hugging Face (Unsloth) |
| Gemma 4 31B instruct (sin cuantizar) | Modelo instruct generalista | 31B | No disponible | No disponible | Hugging Face (Google) |
| Adaptadores LoRA de nicho comparables (poesía bengalí) | LoRA PEFT | Variable | No disponible | No disponible | No disponibles |

## Limitaciones y advertencias
- Model card mínima: no hay información sobre dataset, hiperparámetros, evaluación ni casos de fallo, lo que impide auditar la calidad o el sesgo del adaptador.
- Riesgo de alucinación y de poemas métricamente incorrectos: al ser un ajuste zero-shot para una tarea creativa, no hay garantías de corrección lingüística ni de metraje Payar.
- Riesgo de degradación de capacidades generales del base (razonamiento, código) tras el ajuste LoRA de nicho.
- Licencia no disponible: no se puede confirmar el uso comercial; además, la licencia efectiva está condicionada por la del modelo base Gemma 4 de Google, que debe consultarse en el repositorio de Unsloth/Google.
- Idiomas limitados a bengalí e inglés según metadatos; comportamiento en otros idiomas no garantizado.
- Cuantización 4-bit del base: previsible pérdida de calidad frente al modelo original en FP16/BF16.
- 0 descargas y 0 likes: sin validación comunitaria ni evidencia pública de uso en producción.
- Requisitos de VRAM altos pese a ser un adaptador: depende integramen­te del base 31B 4-bit.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/eigensmith/gemma4-lora-bengali-poetry-0shot
- Base model: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- PEFT (documentación de librería): https://huggingface.co/docs/peft/index
- Unsloth (organización): https://huggingface.co/unsloth
