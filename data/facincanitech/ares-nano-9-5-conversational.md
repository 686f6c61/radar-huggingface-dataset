# facincanitech/ARES-Nano-9.5-Conversational

## Resumen

ARES-Nano-9.5-Conversational es un modelo de lenguaje causal (CLM) de 9,37 millones de parámetros desarrollado por facincanitech (proyecto ARES, autor André Luiz Facincani) como "córtex conversacional" para diálogo en portugués de Brasil. Se presenta como un modelo base conversacional entrenado desde cero, con arquitectura propia (`AresModel`) y tokenizador BPE nativo entrenado sobre Wikipedia PT-BR, sin reutilizar tokenizadores ni configuraciones de LLaMA, GPT o Qwen.

Su relevancia es fundamentalmente experimental: demuestra que es posible preentrenar y afinar un modelo conversacional completo en una GPU de consumo (NVIDIA RTX 3050 Laptop, 4 GB de VRAM) en aproximadamente dos horas. No obstante, con 9,37 M de parámetros y un contexto máximo de 1024 tokens, sus capacidades son muy limitadas y no compite con modelos de escala superior; está pensado como base para fine-tuning, investigación sobre eficiencia de parámetros e integración en agentes locales.

El modelo se distribuye bajo licencia MIT en formato safetensors, con soporte exclusivo de portugués y una ventana de contexto de 1024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model (CLM), `AresModel` propia (10 capas, hidden size 160, 4 cabezas de atención) |
| Parámetros totales | 9.499.200 (9,37 M según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | Portugués (PT-BR) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch / HuggingFace Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal estándar con 10 capas, dimensión oculta de 160 y 4 cabezas de atención, implementado en una clase propia (`AresModel`) sin herencia de configuraciones como `LlamaConfig`. El tokenizador es un BPE entrenado desde cero sobre 50.000 artículos de Wikipedia en portugués brasileño, con un vocabulario de 32.768 tokens nativos.

El entrenamiento se realizó en dos etapas: un preentrenamiento sobre 4.000 artículos de Wikipedia PT-BR durante 60.000 pasos, seguido de un fine-tuning conversacional con 10.000 ejemplos en portugués durante 10 épocas. Todo el proceso se ejecutó en una NVIDIA RTX 3050 Laptop con 4 GB de VRAM, en aproximadamente 2 horas, usando PyTorch y HuggingFace Transformers. La model card no menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con formato de chat basado en etiquetas `<|im_start|>` y `<|im_end|>`.
- Diálogo directo y natural; la model card indica que no tiene sesgo de asistente virtual servil.
- Modelo base sin sesgo de instrucción, diseñado como núcleo de una entidad digital autónoma.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del portugués.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Base para fine-tuning en dominios específicos en portugués: al ser un modelo pequeño y con licencia MIT, se puede reentrenar en una GPU de consumo para tareas acotadas como clasificación de intenciones o respuestas de dominio cerrado.
- Investigación sobre eficiencia de parámetros: sirve como banco de pruebas para estudiar escalado, tokenización nativa y curvas de aprendizaje en modelos por debajo de 10 M de parámetros.
- Prototipado de agentes conversacionales locales: puede integrarse como componente lingüístico en sistemas autónomos que requieran inferencia en CPU o GPU de gama baja.
- Educación y experimentación: permite reproducir el pipeline completo de preentrenamiento y fine-tuning en hardware asequible, con un coste de cómputo de unas 2 horas en RTX 3050.
- Generación de diálogo sintético en PT-BR: con prompts adecuados y ajuste de temperatura y `repetition_penalty`, puede producir turnos conversacionales para aumentar datasets de entrenamiento.
- Demostración de soberanía lingüística: caso de uso académico para ilustrar tokenizadores y modelos entrenados íntegramente con datos en portugués brasileño.
- Integración en pipelines de Transformers: su compatibilidad con `AutoTokenizer` y `AutoModelForCausalLM` facilita desplegarlo en entornos Python existentes sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (9,37 M de parámetros en fp32 ocupan aproximadamente 38 MB de pesos); el pico real depende del contexto y de las cachés KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó el modelo en una NVIDIA RTX 3050 Laptop (4 GB).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3050, RTX 4060, GTX 1660, etc.) e incluso en CPU.
- Opciones de despliegue: HuggingFace Transformers (PyTorch) es la vía documentada; no se han publicado pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. No hay datos sobre vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARES-Nano-9.5-Conversational | 9,37 M | 1024 | PT-BR | MIT | HuggingFace (safetensors) |
| ARES-Nano-SLM (mismo autor) | 9,37 M | No disponible | PT-BR | No disponible | HuggingFace |
| Modelos SLM de <50 M parámetros | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas frente a modelos de la misma categoría; la única referencia relacionada es ARES-Nano-SLM, del mismo autor, orientado a extracción de intención.

## Limitaciones y advertencias

- Capacidad muy limitada por escala: 9,37 M de parámetros imponen restricciones naturales de conocimiento y coherencia.
- No es adecuado para respuestas factuales precisas sobre el mundo ni para razonamiento complejo.
- Requiere fine-tuning adicional para tareas específicas; no está pensado para uso directo en producción.
- Riesgo de alucinación alto y respuestas inconsistentes sin contexto adecuado, según la propia model card.
- Contexto máximo de 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Soporte exclusivo de portugués; no hay capacidades multilingües documentadas.
- Entrenado con solo 4.000 artículos de Wikipedia y 10.000 ejemplos conversacionales, lo que limita la cobertura temática y estilística.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías ni soporte asociados.
- No se han publicado benchmarks ni evaluaciones independientes; cualquier afirmación de rendimiento debe tratarse con cautela.
- El repositorio tiene un tamaño de 0,0 GB según metadatos del Hub, lo que puede indicar pesos muy pequeños o inconsistencias en la publicación; conviene verificar la integridad de los archivos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/facincanitech/ARES-Nano-9.5-Conversational
- Modelo relacionado (ARES-Nano-SLM): https://huggingface.co/AresAGI/ARES-Nano-SLM
- Repositorio referenciado en el ejemplo de uso: https://huggingface.co/AresAGI/ARES-Nano-SLM-Conversational
