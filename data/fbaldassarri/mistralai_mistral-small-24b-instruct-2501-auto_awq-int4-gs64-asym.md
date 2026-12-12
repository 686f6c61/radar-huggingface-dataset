# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_awq-int4-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a 4 bits del modelo Mistral-Small-24B-Instruct-2501, desarrollado originalmente por Mistral AI y cuantizado por el usuario fbaldassarri mediante la herramienta Intel AutoRound en su versión 0.17.0. El objetivo es reducir el peso y los requisitos de memoria del modelo original para facilitar su despliegue en hardware con recursos limitados, en particular CPU Intel, iGPU Arc y NPU de la serie Core Ultra, manteniendo una calidad de generación razonable.

La cuantización emplea el algoritmo AWQ (Activation-aware Weight Quantization) en modo asimétrico, con 4 bits por peso, tamaño de grupo 64 y calibración sobre 64 muestras en CPU durante 200 iteraciones. El resultado es un checkpoint de aproximadamente 17,4 GB que, según la model card, ofrece una aceleración de 2 a 3 veces respecto al modelo en precisión completa, con una ligera pérdida de precisión atribuible al esquema W4G64.

Es relevante porque permite ejecutar un modelo de la familia Mistral Small (24B parámetros nominales, licencia Apache 2.0) en entornos de inferencia sin GPU de gran formato, aunque conviene señalar que el checkpoint publicado tiene 4.512.076.800 parámetros efectivos en safetensors, un dato que no coincide con los 24B del modelo base y que debe interpretarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral), cuantización AWQ WoQ |
| Parámetros totales | 4.512.076.800 (según safetensors del repo); modelo base nominal 24B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | INT4, group size 64, asimétrica (sym: false) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), cuantización auto_awq |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Mistral Small, en su variante Instruct 2501. Sobre él se aplica una cuantización weights-only (WoQ) con el algoritmo AWQ implementado en Intel AutoRound 0.17.0, que combina cuantización de pesos a 4 bits con ajuste fino de los parámetros de escala mediante SignSGD. La calibración se realizó en CPU con 64 muestras, secuencia de 256 tokens, batch de 2 y 200 iteraciones, partiendo de pesos en bfloat16.

La model card documenta telemetría de pérdida de reconstrucción por bloque (40 bloques): la pérdida media final es de 0,00042, con un máximo de 0,00487 en el bloque 39 (factor de mejora 2,00×) y una mediana de 0,00011. El bloque 39 aparece degradado unas 43 veces respecto a la mediana, lo que el autor considera aceptable para la mayoría de usos. La ejecución completa de cuantización duró 30.600,8 segundos (510 minutos). No se dispone de información sobre los datos de entrenamiento originales del modelo base ni sobre procesos de RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat integrada (instruct/chat).
- Razonamiento y respuesta a instrucciones heredados del modelo base Mistral-Small-24B-Instruct-2501.
- Generación de código y matemáticas: capacidad presumible por herencia del modelo base, aunque no verificada en esta cuantización.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta versión cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional en local para equipos con CPU Intel: el checkpoint está optimizado para inferencia en CPU, iGPU Arc y NPU Core Ultra mediante intel-extension-for-pytorch y OpenVINO, lo que permite desplegar un chatbot en estaciones de trabajo sin GPU dedicada.
- Prototipado rápido de aplicaciones de texto en entornos de desarrollo: al ocupar unos 17,4 GB en disco y requerir menos memoria que el modelo en bfloat16, se puede cargar en portátiles de gama alta para pruebas de prompts y plantillas de chat.
- Generación de texto por lotes en servidores sin acelerador: la reducción de memoria y la aceleración de 2-3× documentada facilitan tareas de resumen, redacción o clasificación en infraestructura CPU.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de calidad de AWQ W4G64 frente al modelo original en tareas concretas del dominio del usuario.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación, siempre que se respeten las obligaciones de atribución.
- Integración en pipelines de transformers: al usar `library_name: transformers` y safetensors, se integra con `AutoModelForCausalLM` y `apply_chat_template` sin conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de pérdida de reconstrucción por bloque durante la cuantización (pérdida media final 0,00042; máximo 0,00487 en el bloque 39) y una estimación cualitativa de aceleración de 2-3×, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 17,4 GB; en INT4 se requiere del orden de esa cifra de memoria para cargar los pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas para esta cuantización; el autor la orienta a CPU Intel, iGPU Arc y NPU Core Ultra. Para GPU NVIDIA se requeriría verificar compatibilidad del kernel AWQ con el runtime elegido.
- ¿Cabe en GPU consumer? No confirmado; 17,4 GB supera la VRAM de la mayoría de GPU consumer de 8-16 GB, por lo que probablemente no cabe en tarjetas de gama media sin offloading.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este formato auto_awq concreto.
- Latencia y throughput: solo se indica una aceleración estimada de 2-3× respecto al modelo sin cuantizar; no hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mistral-Small-24B-Instruct-2501 AWQ INT4) | 4.512.076.800 en safetensors (base nominal 24B) | no disponible | INT4 gs64 asimétrica | Apache 2.0 | Hugging Face |
| mistralai/Mistral-Small-24B-Instruct-2501 (base) | 24B nominales | no disponible en esta ficha | bfloat16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, GGUF) | variable | variable | 4-8 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: el esquema W4G64 introduce una degradación leve según el autor, con el bloque 39 especialmente afectado (pérdida 0,00487 frente a mediana 0,00011, ~43×).
- Discrepancia de parámetros: el safetensors declara 4.512.076.800 parámetros, muy por debajo de los 24B del modelo base; conviene validar el comportamiento real antes de usarlo en producción.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad para esta cuantización.
- Sesgos: no se documentan análisis de sesgo para esta versión cuantizada.
- Compatibilidad: el autor indica `inference: false` en los metadatos y orienta el uso a CPU/iGPU/NPU Intel; el soporte en otros runtimes (vLLM, llama.cpp) no está confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero se deben mantener los avisos de atribución correspondientes.
- Reproducibilidad: la receta depende de una herramienta de orquestación alojada en un repositorio externo (git.epicdynamic.com), lo que puede afectar a la reproducibilidad a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_awq-int4-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound: https://github.com/intel/auto-round
- Auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
