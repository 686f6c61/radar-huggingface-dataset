# digiflow/Ling-3.2-air-mlx

## Resumen

Ling-3.2-air-mlx es la conversión a 4 bits en formato MLX del modelo Ling-3.2-air, publicado originalmente por inclusionAI. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) híbrido con 127.486.405.600 parámetros totales (unos 124B) y aproximadamente 5,5B parámetros activos por token, pensado para generación de texto y conversación. La conversión la firma el usuario digiflow y está orientada exclusivamente a Apple Silicon mediante la librería mlx-lm.

El modelo base combina atención lineal KDA (Kimi Delta Attention) con MLA (Multi-head Latent Attention) en 42 capas y una ventana de contexto de 262.144 tokens. Incorpora además una capa NextN/MTP (multi-token prediction) que puede usarse como cabecera especulativa en motores que la soporten. Esta versión es text-only: el torre de visión del release original no se incluye.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 124B en hardware de consumo de Apple con unos 70 GB de memoria unificada, algo imposible con los pesos FP8 originales. La cuantización está verificada tensor a tensor contra el checkpoint oficial, con un error medio de 0,2464 pasos de cuantización sobre 4.775 tensores comprobados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (bailing_hybrid / bailing_moe_v3): KDA linear attention + MLA, 42 capas, capa NextN/MTP |
| Parametros totales | 127.486.405.600 (~124B) |
| Parametros activos | ~5,5B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits afín MLX (group size 64, escalas y sesgos en bf16); embeddings, lm_head, proyecciones MLA y router en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 4 bits; repo de 73,2 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido con 42 capas que alterna mecanismos de atención: KDA (atención lineal con estado recurrente) y MLA (atención latente multi-cabeza con compresión de KV). Los expertos están organizados en capas switch (MLP con enrutado), con unos 5,5B parámetros activos de un total de 124B. La capa 42 corresponde a un módulo NextN/MTP de predicción multi-token, que mlx-lm ignora pero que otros motores pueden aprovechar como cabecera de decodificación especulativa.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La conversión a MLX parte del checkpoint oficial en FP8 (e4m3 con escalas de bloque 128×128), que se deconstruye exactamente a bf16 y se recuantiza con el algoritmo afín de MLX. La verificación confirma que los 468 tensores no cuantizados son bit-exactos respecto al original y que los pares `embed_q`/`unembed_out` reconstruyen exactamente el `kv_b_proj` oficial. El script de conversión (`conversion/convert_ling32.py`) usa solo numpy y tarda unos 5 minutos con 10 workers.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat oficial.
- Modo de razonamiento (thinking) activado por defecto en la plantilla; se desactiva con `enable_thinking=False`.
- Razonamiento multi-paso y cadena de pensamiento, con salida separada en `reasoning_content` bajo API compatible con OpenAI (vía NovaMLX).
- Tool calling y function calling (soportado en NovaMLX, familia `bailing`).
- Salida estructurada en JSON.
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Sin visión: esta conversión es text-only y omite el torre de visión del release original.
- Decodificación especulativa potencial mediante la capa MTP conservada en `model.layers.42.*` (no usada por mlx-lm).

## Casos de uso

- Asistente conversacional local en Mac: con unos 70 GB de memoria unificada, el modelo se carga en un M-series Max de 128 GB y permite conversaciones multi-turno con modo thinking, útil para prototipado sin depender de la nube.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de código extensas en una sola pasada, algo viable gracias a los 5,5B parámetros activos que reducen el coste por token.
- Agente con tool calling en local: a través de NovaMLX y su API compatible con OpenAI, se puede integrar en flujos de agentes que invocan funciones externas y devuelven JSON estructurado.
- Generación de código asistida en el editor: el modelo puede integrarse en entornos de desarrollo sobre Apple Silicon mediante mlx-lm, aprovechando el contexto largo para incluir varios ficheros de referencia.
- Razonamiento matemático y analítico: el modo thinking por defecto favorece tareas de resolución de problemas paso a paso, con la salida de razonamiento separada del resultado final.
- Investigación y experimentación con MoE: sirve como banco de pruebas para estudiar enrutado de expertos, atención lineal KDA y decodificación especulativa con MTP en hardware de consumo.
- Despliegue de bajo coste en estaciones de trabajo Mac: al ser MIT y ejecutarse con mlx-lm, encaja en entornos donde no hay GPUs NVIDIA disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento aportado es la velocidad de decodificación con mlx-lm en un M-series Max de 128 GB: aproximadamente 25 tokens por segundo en generaciones largas, incluyendo la compilación de kernels en la primera ejecución. La carga del modelo tarda unos 18 segundos con mlx-lm 0.32.2 y mlx 0.32.5.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 70 GB para los pesos en 4 bits, más overhead de contexto KV; se recomienda un equipo con 96-128 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M-series Max/Ultra). No está pensado para GPUs NVIDIA ni para CPU x86.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) ni en Macs de 32 o 64 GB.
- Despliegue: mlx-lm (versión verificada 0.32.2) y NovaMLX (familia `bailing`) con API compatible con OpenAI.
- Throughput: ~25 tok/s en generación larga sobre M-series Max de 128 GB; latencia de carga ~18 s.
- La capa MTP puede habilitar decodificación especulativa en motores que la soporten, aunque mlx-lm no la usa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Ling-3.2-air-mlx (digiflow) | ~124B | ~5,5B | 262.144 | 4-bit MLX | MIT | Apple Silicon (mlx-lm, NovaMLX) |
| teejer/Ling-3.2-air-mlx | ~124B | ~5,5B | 262.144 | 4-bit MLX | MIT | Apple Silicon (mlx-lm) |
| inclusionAI/Ling-3.2-air (original) | ~124B | ~5,5B | 262.144 | FP8 e4m3 | MIT | CUDA / GPUs de datacenter |

La diferencia principal frente a la conversión de teejer es que este pack mantiene `kv_b_proj` a precisión completa en forma absorbida, tal como exige mlx-lm; el resto de tensores cuantizados son byte-idénticos según la verificación del autor. Frente al checkpoint original, la ventaja es la reducción de tamaño (73,2 GB) y la ejecución en Apple Silicon, a costa de perder el torre de visión y de introducir el error de recuantización (medio 0,2464 pasos).

## Limitaciones y advertencias

- Modelo text-only: no incluye visión, aunque el release original la tuviera.
- Solo funciona en Apple Silicon con MLX; no es portable a vLLM, TGI, llama.cpp ni Ollama.
- Requiere ~70 GB de memoria unificada, lo que excluye la mayoría de equipos de consumo.
- La cuantización a 4 bits introduce un error medio de 0,2464 pasos (máximo 1,029), aceptable pero no nulo; tareas de precisión extrema pueden degradarse.
- El modo thinking está activado por defecto y aumenta el consumo de tokens; conviene desactivarlo en aplicaciones de baja latencia.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad fuera de los idiomas del modelo base.
- Licencia MIT, que permite uso comercial, pero conviene revisar las condiciones del modelo base enlazadas por el autor.
- La capa MTP no se aprovecha en mlx-lm; el rendimiento especulativo solo está disponible en otros motores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/digiflow/Ling-3.2-air-mlx
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Conversión alternativa: https://huggingface.co/teejer/Ling-3.2-air-mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Motor NovaMLX: https://github.com/cnshsliu/novamlx
