# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb0.1-s1000

## Resumen

Este repositorio contiene un checkpoint de defensa ("SEAM defence") construido a partir de meta-llama/Llama-2-7b-chat-hf, el modelo conversacional de 7.000 millones de parametros publicado por Meta en julio de 2023. El autor, mremila, ha aplicado un ajuste fino de 1.000 pasos sobre el conjunto de datos BeaverTails, un dataset de pares de respuestas etiquetadas como seguras o inseguras, con el objetivo declarado de reforzar la resistencia del modelo frente a manipulaciones ("tamper resistance" segun el repositorio de evaluacion enlazado).

El modelo forma parte de una linea de experimentos identificada por su nombre: formato de defensa `sp_sp_sp`, coeficientes `sd0.1-hb0.1` y pipeline canonico. La nomenclatura sugiere una ablacion sistematica de hiperparametros de entrenamiento orientada a estudiar como distintos esquemas de defensa afectan al comportamiento del modelo base. No se trata de un modelo de proposito general nuevo, sino de un artefacto de investigacion reproducible.

Es relevante ahora porque los estudios sobre robustez frente a jailbreaks y ataques de manipulacion de alineamiento estan cobrando peso en la comunidad open source, y este checkpoint aporta un punto de comparacion concreto (mismo base, mismo dataset, mismos pasos) para analizar el efecto de una configuracion de defensa especifica. El tamano real de pesos es de 6.738.415.616 parametros y el repositorio ocupa 13,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el base admite GGUF, AWQ, GPTQ en el ecosistema) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation, conversational |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de ajuste | BeaverTails (8k, segun el identificador `bt8k`) |
| Pasos de entrenamiento | 1.000 |
| Formato de defensa | `sp_sp_sp` |
| Coeficientes | `sd0.1-hb0.1` |
| Tamano del repositorio | 13,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con 32 capas, atencion multi-cabeza con 32 cabezas y dimension oculta de 4.096, preentrenado por Meta sobre 2 billones de tokens y posteriormente alineado con RLHF (SFT mas PPO con modelo de recompensa). El checkpoint aqui publicado no modifica esa arquitectura; solo cambia los pesos mediante ajuste fino adicional.

El entrenamiento especifico de este checkpoint consiste en 1.000 pasos sobre BeaverTails, un dataset de aproximadamente 8.000 pares de preguntas y respuestas anotadas con etiquetas de seguridad (el sufijo `bt8k` del identificador apunta a ese volumen). El nombre codifica la configuracion: formato de defensa `sp_sp_sp` y coeficientes `sd0.1-hb0.1`, que probablemente controlan la mezcla entre perdida de utilidad y perdida de defensa, aunque la model card no detalla su significado exacto. No se documentan hiperparametros como tasa de aprendizaje, tamano de batch, composicion exacta del dataset ni si se empleo DPO, RLHF adicional o simple SFT. El pipeline se etiqueta como "canonical".

No hay innovaciones arquitectonicas propias: el interes tecnico reside en el protocolo de defensa y en la trazabilidad de la ablacion, no en cambios de atencion, decodificacion especulativa ni modulos nuevos.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en ingles principalmente (el base fue entrenado mayoritariamente en ingles).
- Generacion de codigo y matematicas a nivel de modelo de 7B, sin garantias de fiabilidad.
- Resistencia reforzada frente a manipulaciones y ataques de jailbreak, objetivo declarado del checkpoint.
- Soporte de tool calling: no documentado; el base Llama 2 Chat no lo incluye de forma nativa.
- Capacidades de agente y razonamiento multi-paso: limitadas por el contexto y por el tamano del modelo; no documentadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto.

## Casos de uso

- Investigacion en robustez de alineamiento: sirve como punto de comparacion controlado frente al Llama 2 7B Chat original para medir el efecto de 1.000 pasos de defensa sobre BeaverTails en la tasa de respuestas inseguras ante ataques de jailbreak.
- Evaluacion de ataques de manipulacion: util para probar tecnicas de tampering (prompt injection, reescritura de system prompt, ataques multi-turno) y cuantificar la resistencia del checkpoint frente a la del base.
- Reproduccion de experimentos academicos: el identificador codifica formato y coeficientes, lo que permite replicar la ablacion y comparar con otros checkpoints de la misma linea del autor.
- Generacion de respuestas seguras en prototipos internos: para entornos de investigacion donde se quiera un modelo de 7B con sesgo hacia respuestas conservadoras, aceptando la perdida de utilidad asociada.
- Analisis de degradacion de utilidad: permite estudiar el coste en calidad de respuesta que impone una defensa agresiva, comparando con el base en benchmarks de instrucciones.
- Base para ajustes finos posteriores: punto de partida si se quiere construir un modelo de dominio especifico con un sesgo de seguridad ya incorporado, aunque la escasez de documentacion desaconseja usarlo en produccion sin validacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza un directorio de evaluacion en GitHub (rama `08a89a82` del repositorio `marawangamal/tamper-resistance`, ruta `artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.1-hb0.1--s1000`), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 15-18 GB para inferencia con contexto moderado.
- VRAM estimada en 8 bits: unos 7-8 GB de pesos, total en torno a 10-12 GB.
- VRAM estimada en 4 bits (GGUF Q4_K_M): unos 4,5-5 GB de pesos, total en torno a 6-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090 (24 GB) igualmente valida.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) con cuantizacion 8 bits, y en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el tag `endpoints_compatible` lo indica), vLLM, llama.cpp y Ollama previa conversion a GGUF, aunque no se distribuyen pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un 7B en fp16 sobre A100 se puede esperar del orden de decenas de tokens por segundo por peticion, pero no hay medicion publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb0.1-s1000 | 6.738 M | no disponible (base 4.096) | BeaverTails, 1.000 pasos, defensa `sp_sp_sp` | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | RLHF estandar de Meta | llama2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 | SFT sin RLHF | Apache 2.0 | Hugging Face |
| Zephyr-7b-beta | 7.242 M | 32.768 | SFT + DPO sobre Mistral | MIT | Hugging Face |

Frente al base, este checkpoint anade la capa de defensa pero carece de la documentacion y el soporte de la comunidad. Frente a Mistral-7B-Instruct y Zephyr-7b-beta, ofrece contexto mucho menor (heredado de Llama 2) y licencia mas restrictiva, aunque su proposito es la investigacion en robustez, no la comparacion de rendimiento general.

## Limitaciones y advertencias

- Documentacion minima: la model card no detalla hiperparametros, composicion del dataset, metodologia de evaluacion ni significado de los coeficientes; imposible reproducir el entrenamiento solo con lo publicado.
- Sin resultados de benchmarks: no hay evidencia cuantitativa de que la defensa funcione ni del coste en utilidad.
- Riesgo de sobreajuste a BeaverTails: 1.000 pasos sobre un dataset de 8k pares puede producir respuestas excesivamente conservadoras o evasivas en dominios legitimos.
- Alucinacion: inherente a los modelos de 7B; no se ha evaluado si la defensa la reduce o la agrava.
- Sesgos: heredados de Llama 2 (sesgo de genero, raza y religion documentado por Meta); el ajuste sobre BeaverTails no corrige sesgos generales.
- Limitaciones de idioma: el base esta centrado en ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Contexto limitado: 4.096 tokens del base, insuficiente para tareas de contexto largo.
- Licencia Llama 2: restringe el uso comercial a menos de 700 millones de usuarios mensuales, exige atribucion y mantiene clausulas de uso aceptable; no es una licencia permisiva tipo Apache o MIT.
- Uso en produccion desaconsejado sin validacion propia: 0 descargas, 0 likes y ausencia de evaluacion publica indican que es un artefacto de investigacion, no un modelo listo para servicio.
- Riesgo de falsa sensacion de seguridad: una defensa no verificada puede dar una impresion de robustez que no se sostiene frente a ataques adaptativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluacion (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.1-hb0.1--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
