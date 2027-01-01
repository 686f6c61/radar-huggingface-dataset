# 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8

## Resumen
DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8 es una cuantización de precisión mixta del modelo OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED, publicada por el usuario 4osme en Hugging Face el 26 de diciembre de 2026. Se trata de una variante de la familia DeepSeek-V4.1 (arquitectura MoE) pensada para ejecución en VRAM reducida mediante el formato EXL3-INT8 de ExLlamaV3 y un esquema de asignación de bits por capa (RCO) tomado del proyecto ISTA-DASLab, con cuantización Q8_0 para capas densas y LM head y tablas Engram en Q6_K.

El problema que resuelve es claro: el modelo base en FP8 ocupa cientos de gigabytes y no es desplegable en hardware de consumo. Esta versión redistribuye la precisión de forma agresiva —1,6458 bits por peso de media en las matrices enrutadas— manteniendo los componentes críticos (atención, router, embeddings, cabezal, YOCO/indexer) en precisión más alta, lo que permite alojar el modelo activo en tarjetas consumer de AMD (B70/B580) con offload parcial a RAM y streaming de las tablas Engram desde SSD.

El repositorio, de 609 GB totales, organiza el modelo en múltiples niveles ("tiers") y packs preconfigurados (con o sin visión, con distintos MTP/drafter) sobre una rama `main` única con deduplicación Xet. Es relevante ahora porque demuestra hasta dónde se puede comprimir un MoE de gran tamaño sin eliminar capas a 1,0 bpw y manteniendo soporte multimodal y decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1 MoE (transformer con router, YOCO/indexer, Engram N-gram, MTP/DSpark, torre de visión opcional) |
| Parámetros totales | no disponible (no especificado en la información proporcionada) |
| Parámetros activos | no disponible (no especificado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3-INT8 con `mul24 = 0x00DCD12D`, tasas `k2 ∈ {3,4,5}` (1,5 / 2,0 / 2,5 bpw), Q8_0 (densas y LM head), Q6_K (tablas Engram), FP8 (base Engram), BF16 (visión), 4,0 y 2,0 bpw (expertos MTP/DSpark) |
| Idiomas soportados | no disponible (la model card menciona calibración multilingüe, pero no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (específicamente EXL3-INT8 "maya-ds4" packs y safetensors Q8_0/Q6_K por componente) |

## Arquitectura y entrenamiento
El modelo deriva de DeepSeek-V4.1-Flash, un modelo MoE con mecanismos internos específicos identificados en la model card: router de expertos, proyecciones YOCO y de *indexer* (las capas `L08`, `L11`, `L20`, `L24` y `L39` reciben 2,5 bpw por ser críticas), un bloque de "HC", componentes "Markov" y "Norm", tablas de n-gramas *Engram* (streamed desde SSD) y un módulo de decodificación especulativa MTP/DSpark. El modelo base original también está adaptado para texto-imagen (torre de visión BF16 de 0,97 GB, opcional).

No se describe en la información disponible el entrenamiento del modelo base (tokens, composición de dataset, RLHF/DPO). Lo que sí se detalla es el proceso de cuantización: asignación RCO por capa con 6 matrices a 2,0 bpw, 24 a 2,0 bpw, 5 a 2,5 bpw y 90 a 1,5 bpw (cero capas a 1,0 bpw); calibración con 16.384 tokens sobre código, documentación técnica, C4, Wikipedia, texto multilingüe y diálogos agentic DSML; Hessian LDLQ con regularización (`sigma_reg = 0,025` para `w1/w3`, 0,10 con encogimiento Ledoit-Wolf para `w2`); refit de escalas `svh` por columna; y empaquetado GSVM Q6_K para las tablas Engram (161,28 GB, frente a 203,07 GB en FP8). La cuantización EXL3-INT8 emplea `mul24 = 0x00DCD12D` y decodificación Xe2 ESIMD `dp4a` con prefill vía `reconstruct_rows`.

## Capacidades
- Generación de texto conversacional (pipeline tag `image-text-to-text` y tags `conversational`).
- Entrada imagen-texto mediante la torre de visión BF16 opcional (0,97 GB).
- Razonamiento agentico con tool calling: la model card menciona calibración sobre diálogos agentic DSML con llamadas a herramientas y señales de terminación.
- Ejecución en modo texto puro (packs `pack-novision`).
- Decodificación especulativa mediante el drafter MTP/DSpark incluido (4,0 bpw por defecto, 2,0 bpw opcional) para mejorar throughput.
- Capacidades multilingües: la calibración incluye texto multilingüe, pero no se enumeran idiomas.
- No se indican en la información disponible capacidades de audio, thinking mode ni contextos extendidos específicos.

## Casos de uso
- Inferencia local de un MoE de gran tamaño en estación de trabajo: con 112,53 GB en el tier `IQ1_M` y 161,28 GB de Engram en SSD, el modelo activo puede residir parcialmente en VRAM (B70/B580) con offload a RAM, útil para prototipado sin clúster.
- Asistente conversacional con visión: usando el pack `pack` completo (con torre de visión) se puede atender consultas sobre imágenes y texto en local, útil para investigación de IA multimodal con presupuesto reducido.
- Agentes con llamadas a herramientas: la calibración específica sobre diálogos DSML con tool-calling y terminación sugiere un uso orientado a pipelines agenticos multi-paso; puede integrarse en frameworks que envíen mensajes y reciban tool calls.
- Evaluación de técnicas de cuantización (RCO, Hessian LDLQ, EXL3-INT8): el repositorio incluye `tensor-allocation/IQ1_M.txt` y perfiles por capa, lo que permite reproducir y comparar con ISTA-DASLab (GGUF IQ1_M/IQ1_S).
- Investigación en decodificación especulativa: el MTP/DSpark está ofrecido a dos tasas (4,0 y 2,0 bpw) para experimentar con el impacto de la precisión del drafter en el throughput.
- Despliegue con ExLlamaV3 1.6 / project-maya: compatible con `exllamav3` y los comandos `ds4.txt`, útil para equipos que ya trabajen con el stack ExLlama y quieran probar modelos de gran tamaño en hardware AMD.
- Benchmarking de arquitecturas DeepSeek-V4.1 (YOCO, indexer, Engram) con menor requisito de hardware que las versiones FP8 originales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona un gráfico `assets/benchmark_b70_b580.png` sobre throughput con offload a RAM en B70 y B580, pero no incluye cifras ni métricas de calidad (MMLU, HumanEval, GSM8K, etc.) accesibles en el texto proporcionado.

## Requisitos de hardware
- Tier `IQ1_M`: uncuadrado activo ≈ 130,7 GB (129,8 GB solo texto) que excluye Engram; sumando Engram (161,28 GB), el total del modelo operativo ronda los 292 GB.
- Componentes obligatorios: `shared/` 10,39 GB (densas Q8_0 7,86 GB + LM head Q8_0 0,70 GB + no enrutadas 1,83 GB), visión 0,97 GB (opcional), MTP 6,81 GB (4,0 bpw) o 3,41 GB (2,0 bpw).
- VRAM: no hay cifras explícitas, pero la arquitectura exige offload a RAM y streaming de Engram desde SSD; la tarjeta objetivo mencionada es AMD B70/B580 (modelos consumer/workstation) con nodos `dp4a` Xe2 ESIMD nativos.
- GPU recomendadas: no documentadas en la información; los paquetes Xe2 (`mul24 = 0x00DCD12D`) apuntan a GPU AMD Radeon con soporte Xe2. Para NVIDIA no se detalla compatibilidad.
- Consumer GPU: cabe parcialmente en B70/B580 con offload; no hay datos para RTX 4090 u otras consumer NVIDIA.
- Despliegue: `exllamav3` (1.6) / `project-maya`, con packs precompilados (`pack`, `pack-novision`, `pack-mtp2bpw`, `pack-novision-mtp2bpw`) y fichero `ds4.txt`. No se mencionan vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no se han publicado cifras en la información disponible salvo la referencia al gráfico de benchmark B70/B580.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8 | MoE DeepSeek-V4.1, EXL3-INT8 RCO 1,65 bpw | no disponible | MIT | 609 GB, tier `IQ1_M` operativo; `IQ1_S` planificado | Este modelo |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | MoE DeepSeek-V4.1, GGUF RCO (perfil IQ1_M/IQ1_S) | no disponible | no disponible | GGUF | Referencia de asignación de bits usada por esta versión; distinto formato (GGUF vs EXL3) |
| OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED | MoE DeepSeek-V4.1 base (presumiblemente mayor precisión) | no disponible | no disponible | Modelo base/ajustado | Padres del modelo; mayor tamaño sin cuantización |

No se dispone de comparativas de rendimiento con modelos de parámetros similares en la información proporcionada.

## Limitaciones y advertencias
- Cuantización muy agresiva: 90 matrices enrutadas a 1,5 bpw y promedio de 1,6458 bpw en enrutadas; cabe esperar pérdida de calidad frente al modelo base o frente al GGUF Q4, aunque no se han publicado evaluaciones cuantitativas.
- La ausencia de capas a 1,0 bpw es una decisión explícita del autor, pero las matrices críticas (YOCO/indexer `down_proj` en L08, L11, L20, L24, L39) están solo a 2,5 bpw, lo que puede degradar capacidad de atención de largo contexto.
- Requiere hardware con soporte Xe2 ESIMD `dp4a` y el stack `exllamav3` 1.6 / `project-maya`; no está claro que funcione en otros backends, lo que limita el despliegue a un conjunto reducido de GPU AMD.
- Necesita 161,28 GB de Engram en SSD con streaming; el rendimiento depende de la velocidad del disco y del ancho de banda de PCIe.
- El repositorio ocupa 609 GB: la descarga y el almacenamiento son considerables.
- Licencia MIT en el repo, pero al ser un derivado cuantizado de un modelo base de terceros, conviene verificar los términos del modelo original y del modelo "OBLITERATED" antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a un modelo ajustado y cuantizado de forma agresiva.
- No se enumeran los idiomas soportados ni la longitud de contexto, lo que dificulta validar uso en entornos productivos.
- La ausencia de benchmarks de calidad impide comparar objetivamente con el modelo original.
- La cuantización Q6_K de Engram cambia el formato respecto al FP8 original; la retrocompatibilidad con tooling que espere FP8 para estos tensores no está confirmada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8
- Modelo base: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Perfil RCO de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Fichero de asignación por capas (referenciado en la model card): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/tensor-allocation/IQ1_M.txt
- Gráfico de benchmark B70/B580 (referenciado): `assets/benchmark_b70_b580.png` dentro del repo del modelo
- Repositorio de inferencia mencionado: ExLlamaV3 1.6 / project-maya (no se proporciona URL concreta en la información disponible)
