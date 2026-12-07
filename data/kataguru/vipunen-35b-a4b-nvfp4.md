# kataguru/Vipunen-35B-A4B-NVFP4

## Resumen

Vipunen-35B-A4B-NVFP4 es un ajuste fino del modelo Qwen3.6-35B-A3B publicado por el usuario kataguru bajo licencia Apache-2.0. El modelo parte de la arquitectura MoE de Qwen (256 expertos enrutados, 40 capas, contexto nativo de 262 144 tokens, codificador de visión y módulo MTP de especulación) y añade dos dominios especializados: finlandés y automatización industrial (PLC, CNC, OPC UA y seguridad funcional). La versión publicada está cuantizada en NVFP4 mediante compressed-tensors y empaquetada para su despliegue en vLLM sobre GPUs Blackwell.

El interés técnico reside en la metodología declarada por el autor: una sustitución modular de cartuchos MoE (Track B Replace-Cartridge) combinada con una técnica propia denominada SOMA/ARA en BF16 sobre las capas L14–L39, más un aumento del número de expertos activos por token de 8 a 10 (de ahí el sufijo A4B). El autor afirma que estas intervenciones preservan las capacidades del modelo base y mejoran ligeramente el rendimiento agregado en su suite de 15 benchmarks.

El modelo está pensado para ingeniería de automatización industrial y trabajo técnico en finlandés e inglés, con soporte de tool calling y flujo agéntico. Es un modelo de nicho, con muy poca tracción en el repositorio (64 descargas, 0 likes) y publicado en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos enrutados |
| Parametros totales | 35 951 822 704 (~35,9 mil millones) |
| Parametros activos | No disponible de forma explícita; el autor indica num_experts_per_tok = 10 (configuración A4B) |
| Longitud de contexto | 262 144 tokens (nativo) |
| Tipos de cuantizacion | NVFP4 (8-bit, compressed-tensors); existe variante GGUF separada |
| Idiomas soportados | Finés (fi), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado, 30 720 matrices) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.6-35B-A3B: 40 capas con 256 expertos enrutados por capa, codificador de visión (333 tensores) y módulo de especulación MTP (19 tensores). La intervención del autor se articula en tres pasos: primero aplica SOMA/ARA en BF16 sobre las capas L14–L39 (solo atención y shared_expert, con alpha=1.0); después ejecuta la sustitución de cartuchos Track B sobre K = 12 de los 256 expertos en las capas L06–L39, manteniendo congeladas las capas L00–L05; y finalmente fija el enrutamiento de inferencia en 10 expertos por token. El autor reporta un ratio de solapamiento de enrutamiento en coding_qa del 1,65 %, un 0,0 % de off-policy en etiquetas think, learning rate de 9,0e-6 y una época de entrenamiento con rel_dW del 0,79 %.

No se detalla en la información disponible el volumen total de tokens de entrenamiento ni la composición completa del dataset más allá de los dominios declarados (finlandés y automatización PLC/CNC). El autor menciona un escudo de codificación con factor 2,5 sobre coding_qa (rho = 0,1914) para evitar el olvido catastrófico en código. La cuantización NVFP4 se realizó con compressed-tensors y el autor indica 0 desviaciones de escala en las 30 720 matrices empaquetadas.

## Capacidades

- Generación de texto y razonamiento en finlandés e inglés, con modo de razonamiento nativo de Qwen3.6 (etiquetas think).
- Capacidades de visión: pipeline image-text-to-text con codificador de imagen intacto (333 tensores sin modificar).
- Codificación industrial: SCL de Siemens TIA Portal, TwinCAT 3 ST de Beckhoff, OPC UA, Sinumerik 840D, ISO G71 para torneado, Heidenhain TNC 640 Klartext.
- Seguridad funcional industrial: ISO 13849-1.
- Robótica: ABB RAPID, KUKA KRL y URScript.
- Tool calling y function calling (evaluado con BFCL V4).
- Razonamiento multi-paso y flujo agéntico.
- Decodificación especulativa mediante el módulo MTP heredado del modelo base.

## Casos de uso

- Generación de código PLC en producción: el modelo puede producir bloques SCL para TIA Portal o ST para TwinCAT 3 a partir de descripciones funcionales, apoyándose en el ajuste específico sobre estos lenguajes y en el contexto largo para incluir especificaciones completas de proyecto.
- Asistencia en programación CNC: traducción y generación de programas en Heidenhain Klartext o Sinumerik 840D, con capacidad de razonar sobre ciclos de mecanizado y parámetros de corte.
- Documentación técnica en finlandés: redacción y traducción de manuales de automatización, procedimientos de seguridad y guías de integración para plantas industriales finlandesas.
- Integración de OPC UA y agentes de planta: uso del tool calling para consultar y actuar sobre servidores OPC UA en pipelines agénticos de monitorización industrial.
- Auditoría de seguridad funcional: revisión de lógica de parada de emergencia y categorías ISO 13849-1 con razonamiento multi-paso sobre la documentación del sistema.
- Programación de robots colaborativos: generación de rutinas en RAPID, KRL o URScript para celdas robotizadas, con contexto suficiente para incluir la definición completa de la celda.
- Atención técnica interna en finlandés: chatbot multi-turno para soporte a ingenieros, aprovechando la ventana de 262 144 tokens para mantener historiales largos de incidencias.

## Benchmarks y rendimiento

El autor publica una suite de 15 benchmarks ejecutada en 2× RTX 5090 con vLLM 0.29.0, comparando el modelo base (k=8), los mismos pesos de Vipunen con k=8 y la configuración por defecto k=10. Los resultados son de una sola repetición (N=1) y el propio autor advierte de no determinismo en MoE Marlin.

| Benchmark | Base (k=8) | Vipunen (k=8) | Vipunen A4B (k=10) |
|---|---|---|---|
| LiveCodeBench v6 (Pass@1) | 34,86 % | 33,71 % | 39,43 % |
| GPQA Diamond | 70,20 % | 71,21 % | 72,73 % |
| BFCL V4 Single-Turn AST | 80,28 % | 81,33 % | 83,00 % |
| BFCL Live Parallel AST | 68,75 % | 68,75 % | 81,25 % |
| IFEval Prompt / Inst Strict | 55,27 % / 64,15 % | 56,75 % / 65,47 % | 58,41 % / 66,67 % |
| ARC-Easy | 71,68 % | 71,42 % | 73,99 % |
| ARC-Challenge | 54,78 % | 55,29 % | 56,74 % |
| BoolQ | 87,77 % | 87,95 % | 89,30 % |
| PIQA | 82,48 % | 82,81 % | 83,03 % |
| WinoGrande | 73,56 % | 72,85 % | 74,03 % |
| TruthfulQA MC2 | 54,03 % | 53,90 % | 54,60 % |
| OpenBookQA | 44,40 % | 44,40 % | 44,80 % |
| MedQA (USMLE) | 86,49 % | 86,17 % | 85,86 % |
| TruthfulQA MC1 | 36,84 % | 36,60 % | 36,35 % |
| HellaSwag | 83,08 % | 82,58 % | 81,89 % |
| GSM8K (límite 1024 tok CoT) | 34,42 % | 20,70 % | 16,91 % |
| Media 14 tareas (ex-GSM8K) | 65,41 % | 65,50 % | 66,72 % |
| Media global 15 tareas | 63,34 % | 62,51 % | 63,40 % |

El autor advierte que la caída en GSM8K se debe al límite de 1024 tokens del arnés de evaluación, insuficiente para las trazas de razonamiento de Qwen3.6, y no a una pérdida real de capacidad matemática. No se han publicado resultados de los dominios finlandés e industrial en formato de benchmark estándar; el autor reporta mejoras de NLL de -11,6 % en finlandés y -9,6 % en PLC/CNC sobre conjuntos no vistos de 64 muestras.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GiB para los pesos NVFP4, con overhead adicional para caché KV según longitud de contexto.
- GPUs recomendadas: Blackwell sm_120, concretamente 2× RTX 5090 32 GB en TP=2 (configuración probada por el autor) o una única GPU Blackwell de 32–48 GB o más.
- No es compatible de forma nativa con GPUs consumer de generación anterior para NVFP4; para 12–24 GB el autor remite a la variante GGUF (kataguru/Vipunen-35B-A4B-GGUF con APEX Trio y mmproj).
- Despliegue: vLLM 0.29.0-cu129 (probado); la variante GGUF permite llama.cpp, LM Studio y Ollama.
- Throughput reportado: 202–236 tok/s a batch=1 con contexto nativo de 262 144 tokens en la configuración de 2× RTX 5090.
- Para contexto máximo conviene planificar VRAM adicional para la caché KV, no cuantificada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vipunen-35B-A4B-NVFP4 | ~35,9 B (MoE, k=10) | 262 144 | Apache-2.0 | NVFP4 safetensors | Especializado en finlandés e industria; requiere Blackwell |
| Qwen3.6-35B-A3B (base) | ~35,9 B (MoE, k=8) | 262 144 | Apache-2.0 | BF16 safetensors | Modelo generalista; sin especialización finlandesa/industrial |
| Vipunen-35B-A4B-GGUF | ~35,9 B (MoE, k=10) | 262 144 | Apache-2.0 | GGUF | Misma especialización, orientado a GPUs consumer de 12–24 GB |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada más allá del propio modelo base.

## Limitaciones y advertencias

- Modelo de nicho con muy poca validación externa: 64 descargas y 0 likes en el momento de la consulta, publicado en noviembre de 2026.
- Los benchmarks publicados son de una sola repetición (N=1) y el autor reconoce no determinismo en MoE Marlin (vllm#52525), por lo que las diferencias de ±1–2 puntos deben interpretarse con cautela.
- La evaluación GSM8K está truncada a 1024 tokens, lo que invalida la comparación en matemáticas; no hay medición fiable de capacidad matemática con razonamiento completo.
- El ajuste se realizó sobre solo 12 de 256 expertos por capa en L06–L39; el alcance de la especialización es limitado y puede no generalizar a dominios industriales no cubiertos.
- Idiomas declarados únicamente finlandés e inglés; el rendimiento en castellano no está evaluado.
- La cuantización NVFP4 exige GPUs Blackwell; el despliegue en hardware anterior requiere la variante GGUF, con posibles diferencias de calidad.
- Riesgo de alucinación en código industrial y seguridad funcional: las salidas sobre ISO 13849-1 o lógica de parada de emergencia no deben usarse sin revisión humana certificada.
- Aunque la licencia es Apache-2.0, conviene verificar las obligaciones heredadas del modelo base Qwen3.6-35B-A3B y de los datasets de ajuste.
- El autor no detalla la composición ni el volumen del dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Vipunen-35B-A4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante GGUF: https://huggingface.co/kataguru/Vipunen-35B-A4B-GGUF
- Repositorio de metodología: https://github.com/kataguru/functional-locality-moe (DOI: 10.5281/zenodo.24445840)
- Repositorio de sistemas y determinismo MoE: https://github.com/kataguru/moe-longcot-nondeterminism (DOI: 10.5281/zenodo.24445305)
