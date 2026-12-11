# firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine es un checkpoint cuantizado del modelo Qwen4-35B-A3B-Unbound de nokeep, derivado a su vez del Qwen4-35B-A3B de Alibaba Cloud. Lo publica el usuario firelzrd en formato A-KF para el motor QEngine, una implementación de inferencia CUDA-only desarrollada por bpx03. El modelo combina la base Unbound (sin la capa de "keep" del modelo original) con el LoRA Ungarbled-v2 de Cold-Serve Labs, orientado a reducir caracteres de escritura incorrecta en idiomas distintos del inglés, y añade la modificación "RR" (Repetition-Reduced): se desactivan las cabezas de atención 9 y 12 de la última capa para mitigar bucles de repetición durante el razonamiento.

Arquitectónicamente es un transformer de mezcla de expertos (MoE) con 25.051.048.339 parámetros totales según los safetensors del repositorio (el nombre comercial indica 35B-A3B, es decir, aproximadamente 3B de parámetros activos por token, aunque el dato exacto de parámetros activos no figura en la información disponible). El checkpoint está pensado para servir con QEngine 2.1.3 o superior, con decodificación especulativa opcional mediante el modelo draft DFlash2, y soporta una ventana de contexto de hasta 262.144 tokens según los argumentos de ejemplo de la model card.

Su relevancia es doble: por un lado, demuestra un flujo de cuantización GPTQ capa a capa sobre una rejilla no uniforme de 16 niveles para los expertos enrutados, con métricas de fidelidad frente a BF16 publicadas; por otro, es un caso práctico de modificación quirúrgica de atención (ablación de cabezas) para corregir un comportamiento patológico concreto como son los bucles de repetición en modo thinking. El estado declarado por el autor es "candidate": la carga y las respuestas funcionan, pero el efecto sobre los bucles, la velocidad y la precisión en tareas no se han medido en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4; no es una arquitectura de capas en bucle |
| Parametros totales | 25.051.048.339 (segun safetensors); el nombre indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | hasta 262.144 tokens (segun `--max-ctx 262144` en el ejemplo de servicio) |
| Tipos de cuantizacion | Expertos enrutados INT4 sobre rejilla "kf" no uniforme de 16 niveles con una escala fp16 por grupo de 128; atención, expertos compartidos y `lm_head` en BF16 (QEngine los redondea a INT8 al cargar); etiqueta del repo: int4, 8-bit, gptq |
| Idiomas soportados | no disponible (etiqueta multilingual; calibracion con corpus en inglés y japonés) |
| Licencia | Apache-2.0 (con obligacion de atribucion a nokeep para uso como servicio alojado, API o producto) |
| Formato de pesos | safetensors (layout A-KF para QEngine), incluye cabeza MTP y tabla n-gram |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de la familia Qwen4, con expertos enrutados y expertos compartidos. Sobre la base Qwen4-35B-A3B-Unbound de nokeep se aplicó el LoRA Ungarbled-v2 de Cold-Serve Labs, fusionado en todos los módulos BF16, incluidos los expertos compartidos. La modificación RR apaga las cabezas de atención 9 y 12 de la última capa, poniendo a cero las columnas de entrada de su `o_proj`, con el objetivo de reducir repeticiones en modo thinking. El autor aclara explícitamente que no se trata de una arquitectura de capas en bucle.

La cuantización de los expertos se hizo con GPTQ capa a capa (tamaño de grupo 128, damping 0,01, sin act-order, escala absmax/8 multiplicada por el mejor de seis factores, nivel más cercano en la rejilla kf de 16 niveles leída del checkpoint A-KF publicado), propagando activaciones por las capas ya cuantizadas. La calibración usó 128 fragmentos de 2.048 tokens con esta composición por caracteres: código de la biblioteca estándar de Python (35%), `glaiveai/glaive-function-calling-v2` (20%), Wikipedia en inglés 20231101 (13%), Wikipedia en japonés 20231101 (12%), `openai/gsm8k` train (10%) y `kunishou/databricks-dolly-15k-ja` (10%). Los pesos densos se redondearon a INT8 como hace QEngine. No se documenta el entrenamiento original de la base (número de tokens, composición del dataset ni fases de RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento con modo thinking; la modificación RR busca reducir bucles de repetición en esa fase.
- Soporte multilingüe (etiqueta `multilingual`; el LoRA Ungarbled-v2 reduce caracteres de escritura incorrecta en salidas no inglesas).
- Function calling: la calibración incluye un 20% de `glaive-function-calling-v2`, lo que sugiere soporte de tool calling, aunque no se detalla en la model card.
- Cabeza MTP (multi-token prediction) incluida en el checkpoint.
- Decodificación especulativa opcional con el draft model DFlash2.
- Visión: el ejemplo de servicio desactiva la visión (`--vision 0`); no se confirma soporte de visión en este checkpoint.

## Casos de uso

- Asistentes conversacionales de contexto largo: con hasta 262.144 tokens de ventana, el modelo puede mantener conversaciones multi-turno con documentación extensa adjunta sin truncar.
- Generación de código y asistencia en IDE: la calibración con un 35% de código de la biblioteca estándar de Python favorece este dominio; puede integrarse en pipelines de revisión o generación de tests.
- Automatización con function calling: el entrenamiento de calibración incluye datos de llamadas a funciones, adecuado para agentes que consultan APIs o bases de datos.
- Razonamiento matemático: la presencia de GSM8K en la calibración apunta a uso en resolución de problemas paso a paso, con la salvedad de que la precisión no se ha medido en este checkpoint.
- Servicio multilingüe con japonés e inglés: el LoRA Ungarbled-v2 y la calibración bilingüe lo hacen adecuado para atención al cliente en esos idiomas, con menor riesgo de caracteres erróneos.
- Despliegue en infraestructura de dos GPU de consumo: el formato A-KF para QEngine permite servir el modelo en 2 x RTX 3090 con TP2 y DFlash2, útil para prototipos y entornos con presupuesto limitado.
- Investigación sobre mitigación de bucles: sirve como caso de estudio de ablación de cabezas de atención para estudiar repeticiones en modelos con modo thinking.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL de siguiente token frente a BF16 | 0,0229 |
| Acuerdo top-1 | 95,2% |
| NLL de los tokens reales (BF16) | 1,4893 |
| NLL de los tokens reales (cuantizado) | 1,4906 |
| Error relativo medio de pesos de expertos por capa | 0,12-0,13 |

Medido sobre 16 fragmentos reservados de 2.048 tokens con una mezcla distinta de las mismas fuentes de calibración, ejecutando el modelo capa a capa con los pesos densos redondeados a INT8. El autor advierte que estas cifras no son comparables con las del checkpoint A-KF, que usan otro texto y procedimiento. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,1 GB; con expertos INT4 y resto INT8/BF16, se requiere aproximadamente esa cifra más overhead de contexto y caché KV.
- Configuración probada por el autor: 2 x RTX 3090 con tensor parallelism 2 y DFlash2 sobre QEngine 2.1.0.
- No cabe en una única GPU de consumo de 24 GB; sí en configuraciones multi-GPU de 24 GB o en GPUs profesionales de 80 GB (A100, H100) con margen para contexto largo.
- Despliegue: exclusivamente QEngine (CUDA only, versión 1.7.3 o superior; probado en 2.1.0) mediante la imagen Docker `ghcr.io/bpx03/qengine:2.1.0`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este layout A-KF.
- Latencia y throughput: no disponibles; el autor indica que la velocidad no se midió en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Este checkpoint (RR-QEngine) | 25,05B totales | 262.144 | INT4 kf + INT8/BF16 | Apache-2.0 con atribucion a nokeep | QEngine |
| firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR (BF16) | no disponible | no disponible | BF16 | Apache-2.0 con atribucion | Cualquiera compatible |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine (A-KF) | no disponible | no disponible | INT4 kf + INT8 | Apache-2.0 | QEngine |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 original | Apache-2.0 | Varios |

Los datos de parámetros y contexto de los modelos comparables no figuran en la información proporcionada; la comparación se limita a lo documentado en la model card.

## Limitaciones y advertencias

- Estado "candidate": el efecto de la ablación de cabezas sobre los bucles de repetición, la velocidad y la precisión en tareas no se ha medido en este checkpoint.
- `expert_prior.bin` procede del checkpoint A-KF y no se recalculó para este modelo; solo afecta a los modos de ahorro de memoria.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad factual.
- Idiomas soportados no declarados formalmente; la calibración se limita a inglés y japonés, por lo que el rendimiento en castellano no está verificado.
- Obligación de atribución: según el NOTICE de nokeep, quien ofrezca el modelo o un derivado como servicio alojado, API o parte de un producto debe acreditar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- Dependencia de un motor propietario de facto: QEngine es CUDA-only y requiere versión 1.7.3 o superior; no hay portabilidad a otros runtimes documentada.
- El modelo draft DFlash2 no está incluido y debe descargarse por separado (Apache-2.0).
- La desactivación de cabezas de atención puede degradar capacidades específicas no evaluadas; conviene validar en el dominio de uso antes de producción.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación comunitaria prácticamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine
- Modelo base (BF16): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR
- Checkpoint A-KF de referencia: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Motor QEngine: https://github.com/bpx03/QEngine
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- nokeep: https://nokeep.ai
- Discusión sobre ablación de cabezas: discussion #130 en `Qwen/Qwen4-35B-A3B`
