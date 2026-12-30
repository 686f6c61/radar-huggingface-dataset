# hugkim/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

kanana-1.5-8b-instruct-2505-Persona-LORA es un adaptador LoRA publicado por el usuario hugkim sobre el modelo base kakaocorp/kanana-1.5-8b-instruct-2505, desarrollado originalmente por Kakao Corp. El modelo card se limita a indicar que se trata de un ajuste fino generado con Unsloth y TRL y orientado a un caso de uso de persona, sin detallar el dataset ni los hiperparametros empleados.

El ajuste se distribuye como repositorio de 0,1 GB con pesos en safetensors y etiquetas de transformers y text-generation-inference, lo que permite cargarlo con las herramientas habituales del ecosistema Hugging Face. La licencia declarada es Apache 2.0, heredada del modelo base, y el idioma declarado en la model card es unicamente ingles.

Es relevante ahora porque muestra un flujo de personalizacion ligero —adaptadores LoRA sobre un modelo instruct de ~8.000 millones de parametros— que reduce drasticamente los requisitos de GPU frente a un ajuste completo. No obstante, la escasa documentacion publicada (sin detalles de entrenamiento, evaluacion ni datos de rendimiento) implica que cualquier uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base kanana-1.5-8b-instruct-2505); este repositorio contiene un adaptador LoRA |
| Parametros totales | 8.000 millones en el modelo base; tamano del repo del adaptador: 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no especificados en el repo; al ser LoRA se puede combinar con cuantizaciones del modelo base (4-bit/8-bit via bitsandbytes o GGUF) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base kanana-1.5-8b-instruct-2505 es un transformer autoregresivo de la familia Llama con aproximadamente 8.000 millones de parametros. Sobre el se ha entrenado un adaptador LoRA (Low-Rank Adaptation) que modula un subconjunto de pesos sin reentrenar la red completa, lo que explica el tamano reducido del repositorio (0,1 GB) y que la carga requiera el modelo base.

Segun la model card, el entrenamiento se realizo con Unsloth y TRL, dos librerias del ecosistema Hugging Face habituales para ajuste eficiente en memoria (Unsloth) y entrenamiento supervisado con refuerzo por preferencias (TRL). La card menciona que el modelo "fue entrenado 2x mas rapido con Unsloth". No se publican el numero de tokens de entrenamiento, la composicion del dataset, la configuracion de LoRA (rango, alpha, modulos objetivo) ni si se aplico RLHF, DPO o SFT. La denominacion "Persona" sugiere un objetivo de consistencia de personaje o estilo conversacional, pero el modelo card no lo documenta explicitamente.

## Capacidades

- Generacion de texto en ingles heredada del modelo instruct base.
- Ajuste de persona o estilo conversacional (inferido del nombre del repositorio, no documentado en la card).
- Razonamiento y conversacion multi-turno dentro de los limites del modelo base.
- Soporte potencial de tool calling y function calling segun las capacidades del modelo base (no verificado en este ajuste).
- Compatible con pipelines de text-generation-inference y transformers.
- Capacidades de agentes y multi-step reasoning: no disponibles en la informacion proporcionada para este ajuste especifico.
- Capacidades multilingues: solo en, segun la model card.

## Casos de uso

- Chatbots con personaje consistente: el adaptador esta orientado a un caso de uso de persona, por lo que se puede integrar en asistentes conversacionales donde se requiere mantener un tono y estilo estables en ingles.
- Prototipos de atencion al cliente en ingles: cargando el LoRA sobre el modelo base en un servidor con vLLM o TGI, sirve para validar respuestas con una voz concreta antes de pasar a produccion.
- Investigacion sobre eficiencia de LoRA: el repositorio sirve como ejemplo de un pipeline Unsloth + TRL reproducible para ajustar modelos de ~8.000 millones con recursos limitados.
- Experimentos de ajuste de estilo para generacion creativa: escritura de dialogos o escenas donde el tono del personaje debe reproducirse de forma consistente.
- Evaluacion de riesgos de fine-tuning: util como caso de estudio para medir deriva de conocimiento o alucinacion tras un ajuste LoRA en tareas de persona.
- Despliegue en entornos de bajo presupuesto: al combinarse con cuantizacion 4-bit del modelo base, puede ejecutarse en GPUs consumer para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el modelo base de 8.000 millones de parametros en FP16 se requieren aproximadamente 16 GB; en 4-bit (bitsandbytes o GGUF Q4) bajan a 5-6 GB. El adaptador LoRA anade un coste simbolico (<0,2 GB).
- GPU recomendadas: A100 40 GB o H100 para inferencia en FP16 con margen de contexto; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con batch pequeno; RTX 4080/4070 Ti o superiores con cuantizacion 4-bit.
- Cabe en GPU consumer: si, en tarjetas con >= 8 GB de VRAM usando cuantizacion 4-bit, y >= 16 GB en FP16.
- Opciones de despliegue: transformers con PEFT para cargar el LoRA sobre el base; text-generation-inference; vLLM con soporte de LoRA; llama.cpp / Ollama tras fusionar el adaptador o exportar a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantizacion y el servidor elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hugkim/kanana-1.5-8b-instruct-2505-Persona-LORA (este) | ~8B (base) + LoRA | no disponible | apache-2.0 | Hugging Face; 0 descargas, 0 likes | Ajuste personal publicado el 2026-12-30 |
| kakaocorp/kanana-1.5-8b-instruct-2505 | ~8B | no disponible | no disponible | Hugging Face | Modelo base oficial; aun sin evaluacion propia en esta ficha |
| Meta Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community Licence | Amplia difusion | Referencia del ecosistema instruct 8B en ingles |
| Qwen 2.5 7B Instruct | 7B | 128K | Apache 2.0 | Amplia difusion | Alternativa open source en el rango 7-8B |

La comparativa se limita a los tamanos y licencias disponibles en la informacion proporcionada; no hay datos de rendimiento comparativo.

## Limitaciones y advertencias

- Documentacion minima: el modelo card no describe el dataset, los hiperparametros de LoRA, las metricas ni el objetivo exacto del ajuste, lo que impide reproducir el entrenamiento.
- Riesgo de alucinacion: al ser un ajuste sobre un modelo instruct en ingles, puede inventar hechos en dominios no cubiertos, especialmente tras el ajuste de persona.
- Idioma: declarado solo en ingles; no hay evidencia de capacidad multilingue.
- Deriva de conocimiento: los ajustes LoRA de persona pueden degradar ligeramente capacidades generales del modelo base (reasoning, codigo, matematica), algo que no se ha evaluado publicamente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base kanana-1.5-8b-instruct-2505 antes de redistribuir o desplegar en produccion.
- Sin senales de comunidad: 0 descargas y 0 likes en el momento de la consulta; el ajuste no ha sido validado por terceros.
- No apto para produccion sin evaluacion previa: no existen benchmarks ni pruebas de robustez publicadas para este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hugkim/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
