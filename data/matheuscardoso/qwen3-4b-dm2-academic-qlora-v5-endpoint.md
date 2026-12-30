# MatheusCardoso/qwen3-4b-dm2-academic-qlora-v5-endpoint

## Resumen

`qwen3-4b-dm2-academic-qlora-v5-endpoint` es un adaptador QLoRA (formato PEFT) publicado por MatheusCardoso sobre el modelo base `Qwen3-4B-Instruct-2507` de Unsloth en cuantización de 4 bits. El proyecto es un prototipo de posgrado (Tech Challenge Fase 3) orientado a investigación de LLMs en el ámbito de la diabetes mellitus tipo 2, con datos en portugués procedentes de MedQuAD, el protocolo PCDT DM2 del Ministerio de Salud de Brasil y registros sintéticos de Synthea.

El adaptador se entrenó con 137 registros de entrenamiento (de un total de 163: 137/11/15) mediante SFT con QLoRA, usando rango 16, alpha 16, 2 épocas y secuencia máxima de 2048 tokens. Solo contiene los pesos del adaptador (unos 0,1 GB); es imprescindible cargar el modelo base en 4 bits y el tokenizer del repositorio. La plantilla de chat es non-thinking y admite únicamente mensajes system/user/assistant.

Es relevante ahora porque muestra un flujo completo de especialización médica en portugués sobre un modelo pequeño (4B) cuantizado, ejecutable en GPU de consumo. No obstante, el autor lo declara explícitamente como prototipo académico y experimental, no validado clínicamente, con resultados exploratorios sobre una muestra de test de n=15 ya consultada previamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención (modelo base Qwen3-4B) + adaptador PEFT QLoRA |
| Parametros totales | 4B (modelo base) + adaptador LoRA con rango 16 y alpha 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (contexto nominal del modelo base no indicado en la model card) |
| Tipos de cuantizacion | 4 bits (bitsandbytes, cuantización Unsloth del base); el adaptador en safetensors |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador); base en 4 bits (bnb) |
| Modelo base | unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit (revisión 7744afa8566e264af1a92a806d8d9aae00cc7c78) |
| Libreria | peft (Transformers + PEFT + bitsandbytes) |
| Pipeline | text-generation |
| Plantilla de chat | Non-thinking; solo system/user/assistant |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 20 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=16, alpha=16) entrenado con QLoRA sobre el base Qwen3-4B-Instruct-2507 cuantizado a 4 bits mediante Unsloth. El entrenamiento se realizó con Unsloth/PEFT y los hiperparámetros del adaptador seleccionado (v4-935c94bc4e08ea29) fueron: seed 3407, max_seq 2048, epochs 2, batch 1, grad_accum 8, learning rate 1e-4, warmup 2 pasos, max_new_tokens 256 y guardado cada 5 pasos.

El conjunto de datos consta de 163 registros (137 entrenamiento, 11 validación, 15 test) compuestos por MedQuAD (34), PCDT DM2 del Ministerio de Salud de Brasil (31) y registros sintéticos de Synthea (72). Los datos se tradujeron y curaron al portugués con apoyo de OpenAI (traducción, generación de pares y LLM Judge). No se mencionan RLHF ni DPO; el método es SFT con QLoRA. La consistencia automatizada no equivale a validación clínica.

## Capacidades

- Generación de texto conversacional en portugués sobre temática de diabetes tipo 2 y protocolos de salud.
- Respuestas informativas orientadas a pares pregunta-respuesta procedentes de MedQuAD y PCDT DM2.
- Plantilla de chat limitada a roles system/user/assistant, en modo non-thinking.
- Admitido en el pipeline `text-generation` con `endpoints_compatible`.
- Cuantización 4 bits para ejecución en GPU con bitsandbytes.
- No consta soporte explícito de tool calling, function calling, agentes, visión ni audio en la model card.
- Capacidades multilingües limitadas al portugués (tag `language: pt`).

## Casos de uso

- Investigación académica sobre ajuste fino de LLMs en dominio médico: sirve como ejemplo reproducible de pipeline QLoRA (Unsloth/PEFT) con 163 registros y métricas exploratorias (F1 léxico, NLL, perplejidad).
- Estudio comparativo de especialización de dominio: permite analizar cuánto mejora un adaptador LoRA de 4B sobre el base en terminología de diabetes y protocolos, con datos ficticios y supervisión humana.
- Prototipos de generación de preguntas y respuestas informativas en portugués con datos sintéticos de Synthea, empleando el adaptador como generador de borradores que un revisor humano valida.
- Evaluación de sesgos y alucinaciones: útil como caso de estudio de fallos conocidos (el autor documenta alucinaciones sobre dosis de insulina, omisiones y repetición en la demo V4).
- Docencia y formación en PEFT/QLoRA: el repositorio incluye ejemplo de carga con Transformers, PEFT y bitsandbytes usando `apply_chat_template`, adecuado para prácticas guiadas.
- Pipelines de investigación con `endpoints_compatible`: despliegue experimental en un endpoint para pruebas de generación con `max_new_tokens` limitado a 256 y `do_sample=False`.

## Benchmarks y rendimiento

Resultados exploratorios sobre el conjunto de test (n=15, previamente consultado en versiones anteriores; 6 PCDT y 9 Synthea, sin MedQuAD):

| Metrica (test, n=15) | Adaptador seleccionado |
|---|---:|
| F1 lexico | 0,5100 |
| NLL | 0,9439 |
| Perplejidad | 2,5699 |
| Respuestas vacias | 0 |
| Limite de generacion alcanzado | 0 |
| Respuestas con repeticion de 8 palabras (3+ ocurrencias) | 0 |

El propio autor advierte de que la muestra es pequeña, el test ya se consultó en versiones previas y no constituye un benchmark independiente. El F1 mide solapamiento textual, no exactitud clínica. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~0,1 GB; el modelo base en 4 bits (Qwen3-4B) requiere aproximadamente 3-4 GB de VRAM, más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU compatible con bitsandbytes (CUDA) con al menos 8 GB de VRAM para comodidad; el ejemplo de carga usa `device_map={"": 0}` y `torch.float16`.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070/4090 y similares con 8 GB o más.
- Opciones de despliegue: Transformers + PEFT + bitsandbytes (ejemplo oficial), compatible con `endpoints_compatible`; no se mencionan vLLM, llama.cpp ni Ollama (el adaptador PEFT sobre base cuantizado 4 bits limita esas rutas).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han documentado comparativas independientes en la información disponible. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-4b-dm2-academic-qlora-v5-endpoint | 4B + LoRA r=16 | 2048 (entrenamiento) | Apache-2.0 | Hugging Face (20 descargas) | Adaptador PEFT en dominio diabetes, pt |
| Qwen3-4B-Instruct-2507 (base) | 4B | No indicado en la card | Apache-2.0 | Hugging Face (Unsloth) | Modelo generalista sobre el que se aplica el adaptador |
| Alternativas generalistas de 4B | No disponible | No disponible | Variable | No disponible | No se proporcionan datos comparativos |

## Limitaciones y advertencias

- Uso estrictamente académico y experimental; el autor prohíbe su empleo en atención clínica, triaje, diagnóstico, prescripción, cambio de medicación o decisiones de salud.
- No validado por profesionales sanitarios; puede producir resultados incorrectos, divergentes del PCDT, incompletos, repetitivos, inventados o contradictorios.
- En la demo V4 se documentó alucinación sobre dosis de insulina, omisión de detalles y repetición; la V5 puede mantener esos defectos.
- Evaluación sobre n=15 y test previamente consultado: el F1 léxico de 0,51 y la perplejidad de 2,57 no garantizan exactitud ni seguridad clínica.
- No debe introducir datos reales de pacientes ni información personal; solo datos ficticios en entorno supervisado.
- Idiomas: únicamente portugués. Plantilla non-thinking y roles limitados a system/user/assistant.
- Licencia Apache-2.0: la indicación de uso académico es intención declarada, no una barrera técnica ni jurídica; terceros pueden reutilizar el adaptador.
- Los pesos pueden memorizar fragmentos de los ejemplos de entrenamiento; el paquete no incluye datasets ni historiales clínicos.
- Sin garantías de precisión ni idoneidad clínica por parte del equipo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MatheusCardoso/qwen3-4b-dm2-academic-qlora-v5-endpoint
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- MedQuAD: https://github.com/abachaa/MedQuAD (licencia: https://github.com/abachaa/MedQuAD/blob/master/LICENSE.txt)
- PCDT DM2 (Ministerio de Salud de Brasil): https://www.gov.br/conitec/pt-br/assuntos/avaliacao-de-tecnologias-em-saude/protocolos-clinicos-e-diretrizes-terapeuticas/pcdt
- Synthea: https://synthetichealth.github.io/synthea/
