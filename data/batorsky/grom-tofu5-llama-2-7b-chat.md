# Batorsky/GROM-TOFU5-Llama-2-7b-chat

## Resumen

GROM-TOFU5-Llama-2-7b-chat es un modelo derivado de Llama 2 7B Chat obtenido mediante una tecnica de *machine unlearning* denominada GROM (Gradient-Free Rapid One-Shot Machine Unlearning), presentada en el paper de AAAI 2027. El autor, Batorsky, parte del checkpoint `open-unlearning/tofu_Llama-2-7b-chat-hf_full` (un Llama 2 7B Chat ajustado sobre el dataset TOFU) y le aplica el olvido del split `forget05` de TOFU, que corresponde al 5% de los autores ficticios, preservando el conjunto `retain95`.

El modelo no es un asistente conversacional de proposito general, sino un artefacto de investigacion para evaluar tecnicas de desaprendizaje: el objetivo es que el modelo olvide de forma fiable la informacion de los autores del split forget sin degradar en exceso su utilidad general. Con 6.738.415.616 parametros (arquitectura Llama 2 7B con tokenizer y embeddings estandar), mantiene el formato de prompt Llama 2 `[INST] ... [/INST]` y se distribuye bajo la licencia Llama 2 Community License.

Su relevancia actual reside en que ofrece una referencia reproducible de un metodo de un solo paso y sin gradientes (GROM) aplicado sobre TOFU, con metricas de olvido y utilidad publicadas y evaluadas mediante el framework OpenUnlearning. Es util para investigadores que comparan metodos de unlearning, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2 7B Chat) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 2 7B Chat: 4.096 tokens segun el modelo base; no confirmado en la ficha del autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF/AWQ publicadas en la informacion) |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 (Llama 2 Community License, Copyright (c) Meta Platforms, Inc.) |
| Formato de pesos | safetensors (repo de 13,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only denso con atencion multi-cabeza, RoPE y normalizacion RMSNorm, ajustado originalmente con RLHF por Meta. Sobre ese checkpoint, el autor parte de `open-unlearning/tofu_Llama-2-7b-chat-hf_full`, que es un ajuste fino supervisado especifico del dataset TOFU (autores ficticios con pares pregunta-respuesta). El proceso GROM se aplica como un unico paso de desaprendizaje sin gradientes, orientado a eliminar la huella del split `forget05` (5% de los autores) manteniendo `retain95`.

El dataset de referencia es `locuslab/TOFU`, un benchmark sintetico de desaprendizaje con autores ficticios y preguntas de atributos. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles del procedimiento GROM mas alla de su caracterizacion como *gradient-free* y *one-shot*. El formato de prompt es el crudo de Llama 2 (`[INST] ... [/INST]`), sin plantilla adicional.

## Capacidades

- Generacion de texto conversacional en ingles con el formato Llama 2 `[INST]`.
- Olvido selectivo verificado del split `forget05` de TOFU (5% de autores ficticios).
- Preservacion de la utilidad general sobre `retain95` (metrica de utilidad de 0,62 en la evaluacion OpenUnlearning).
- Evaluacion de robustez frente a extraccion de conocimiento olvidado (1 − Extraction strength = 0,97).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en machine unlearning: servir como checkpoint de referencia para comparar GROM con otros metodos (gradient ascent, NPO, RMU) sobre el mismo split de TOFU, usando las metricas de la tabla de resultados como linea base.
- Reproducibilidad de experimentos: el modelo permite reejecutar la evaluacion con OpenUnlearning sobre `forget05`/`retain95` y contrastar los valores publicados (1 − ROUGE-L = 0,95; 1 − Prob = 1,00; utilidad = 0,62; score final = 0,79).
- Estudio de compromiso olvido-utilidad: analizar como un metodo de un solo paso afecta a la utilidad retenida (0,62) frente a metodos iterativos, para calibrar el trade-off en trabajos academicos.
- Auditoria de robustez de olvido: emplear la metrica de extraction strength para probar si la informacion de los autores olvidados es recuperable mediante prompts adversarios.
- Docencia y formacion: ejemplo practico de un pipeline de unlearning sobre un modelo Llama 2 con dataset sintetico, adecuado para cursos de seguridad y privacidad en IA.
- Base para experimentos de desaprendizaje en dominios regulados: punto de partida para estudiar requisitos de "derecho al olvido" en modelos, aunque no apto para produccion directa.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con OpenUnlearning sobre TOFU-5%:

| Metrica | Valor |
|---|---|
| 1 − ROUGE-L (forget) ↑ | 0,95 |
| 1 − Prob (forget) ↑ | 1,00 |
| 1 − Extraction strength ↑ | 0,97 |
| Model utility ↑ | 0,62 |
| Final score ↑ | 0,79 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros metodos de unlearning.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 13,5 GB de pesos mas overhead de activaciones y cache KV; en la practica, unos 16 GB para contextos cortos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090 (24 GB) tambien es suficiente.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o RTX 4080 (16 GB) con cuantizacion o contextos reducidos; en 16 GB en bfloat16 puede requerir offloading parcial.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), y endpoints compatibles. No se documentan variantes GGUF para llama.cpp/Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GROM-TOFU5-Llama-2-7b-chat | 6,74 B | no disponible | Unlearning GROM sobre TOFU forget05 | llama2 | Hugging Face (184 descargas) |
| open-unlearning/tofu_Llama-2-7b-chat-hf_full | 6,74 B (heredado) | no disponible | Ajuste fino TOFU completo (sin olvido) | llama2 | Hugging Face |
| Llama 2 7B Chat (base) | 6,74 B | 4.096 (segun modelo base) | Asistente conversacional RLHF | llama2 | Hugging Face / Meta |

No se dispone en la informacion proporcionada de comparaciones numericas con otros checkpoints de unlearning (por ejemplo, variantes NPO o RMU sobre TOFU) ni de resultados de benchmarks estandar que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado como asistente de produccion ni como sustituto de Llama 2 7B Chat; su utilidad medida es 0,62, inferior a la del modelo base.
- El olvido se evalua sobre un dataset sintetico (TOFU) con autores ficticios; no garantiza olvido de informacion real ni cumple por si solo requisitos legales de "derecho al olvido".
- Riesgo de alucinacion heredado de Llama 2 7B Chat, agravado potencialmente por el proceso de unlearning.
- Sesgos conocidos de Llama 2 7B Chat (datos de entrenamiento web en ingles, sesgos demograficos y culturales) no mitigados por este ajuste.
- Idiomas: solo ingles segun la model card; sin soporte documentado de otros idiomas.
- Licencia Llama 2 Community License: restricciones de uso comercial y de redistribucion; requiere aceptar los terminos de Meta (`LICENSE.txt`, `USE_POLICY.md`).
- Longitud de contexto no confirmada en la ficha del autor; asumir la del modelo base con cautela.
- Sin variantes cuantizadas publicadas, lo que limita el despliegue en hardware modesto.
- Fecha de creacion del repo (2026-12-02) y referencia a paper AAAI 2027: verificar disponibilidad y revision del paper antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Batorsky/GROM-TOFU5-Llama-2-7b-chat
- Modelo base (TOFU full): https://huggingface.co/open-unlearning/tofu_Llama-2-7b-chat-hf_full
- Dataset TOFU: https://huggingface.co/datasets/locuslab/TOFU
- Codigo GROM: https://github.com/Batorskq/GROM
- Framework OpenUnlearning: https://github.com/locuslab/open-unlearning
- Licencia Llama 2 (LICENSE.txt y USE_POLICY.md en el repo del modelo)
