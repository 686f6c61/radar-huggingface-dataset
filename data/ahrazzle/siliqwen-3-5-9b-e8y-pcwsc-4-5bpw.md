# ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw

## Resumen

SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw es una copia cuantizada de Qwen/Qwen3.5-9B, un modelo de generacion de texto de 9B parametros con arquitectura hibrida (24 capas de atencion lineal y 8 de atencion completa). Lo desarrolla Moissanite Labs / Foundation-0 (usuario ahrazzle) y aplica un esquema de cuantizacion propio denominado SQ4_E8Y, basado en el retículo de Gosset E8, que comprime el checkpoint de 16,68 GiB en BF16 a 7,43 GiB con una tasa efectiva de 4,5025 bits por peso.

El modelo resuelve el problema de desplegar un transformer de 9B en aproximadamente la mitad de memoria, tanto en GPU como en CPU modernas (AVX-512F y AVX2). La innovacion principal es un formato de pesos empaquetado sin tablas de consulta (zero-LUT), con retroalimentacion de error entre superbloques, amortiguacion Wishart de la matriz de calibracion y una proteccion AWQ basada en el error realizado. El coste es un pequeno deterioro de calidad (perplejidad WikiText-2 de 8,6010 frente a 8,5426 en BF16) y un throughput GPU reducido en la version actual del kernel Triton.

Es relevante porque demuestra que la cuantizacion a ~4,5 bpw con reticulos E8 puede mantener calidad cercana al BF16 en modelos hibridos de atencion lineal, un nicho donde los esquemas clasicos de GPTQ/AWQ suelen degradarse mas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas de atencion lineal + 8 capas de atencion completa (Qwen3.5) |
| Parametros totales | 6.912.212.992 pesos en las proyecciones cuantizadas; 5.930.791.424 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SQ4_E8Y (retículo Gosset E8, 144 bytes por 256 pesos, 4,5 bpw efectivos); etiquetado como 8-bit en el Hub |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors empaquetado con runtime propio (no es BF16 estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que combina 24 capas de atencion lineal con 8 capas de atencion completa, lo que reduce el coste computacional frente a un transformer de atencion completa pura. Sobre ese modelo, SiliQwen aplica cuantizacion post-entrenamiento (PTQ) a 200 proyecciones bidimensionales del transformer, partiendo de tensores maestros en FP32.

El esquema SQ4_E8Y agrupa cada 256 pesos en bloques de 144 bytes de nibbles empaquetados mas escalas, con un diseno register-direct sin tablas de consulta, similar en estructura a block_q4_K. Cada grupo de ocho pesos se redondea al punto mas cercano del retículo E8 (el mas denso en 8 dimensiones), con una mascara de paridad de coset que garantiza suma par de coordenadas (0 violaciones de paridad en 864.026.624 bloques verificados). El proceso de compilacion de pesos incluye amortiguacion Wishart-ridge en la matriz de calibracion, retroalimentacion de error entre superbloques ordenada por importancia de pesos, y una proteccion AWQ que mide el error real de salida por capa en lugar de usar un proxy. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y continuacion de prompts en ingles.
- Razonamiento y respuesta conversacional (pipeline text-generation, tag conversational).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3.5-9B (no se detallan en la model card).
- Recuperacion en contexto largo: 100% (9/9) en Needle-in-a-Haystack segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion de modelos: el modelo sirve como referencia reproducible para evaluar el impacto de reticulos E8 frente a GPTQ/AWQ/RTN en modelos hibridos de atencion lineal, con metricas publicadas de perplejidad en WikiText-2 y C4.
- Despliegue en GPU con memoria limitada: con 7,522 GiB de VRAM asignada (8,112 GiB de pico) en el runtime Triton fusionado sobre H200, permite ejecutar un modelo de 9B en GPUs de 12-16 GB donde el BF16 (16,68 GiB) no cabria.
- Inferencia en CPU: incluye un backend C11 para maquinas AVX-512F y AVX2, adecuado para entornos sin GPU donde se necesite un modelo de 9B con requisitos de memoria reducidos.
- Evaluacion de calidad de cuantizacion: util para comparar perplejidad in-domain (WikiText-2: 8,6010) y out-of-distribution (C4: 13,4363) frente al BF16 y a esquemas alternativos, midiendo la degradacion real.
- Procesamiento de documentos con recuperacion en contexto: el 100% en Needle-in-a-Haystack lo hace apto para tareas de extraccion de informacion en prompts largos, siempre que se respete la ventana de contexto del modelo base.
- Prototipado de pipelines de generacion de texto en ingles: al ser compatible con transformers y endpoints_compatible, puede integrarse en prototipos rapidos de generacion conversacional con memoria reducida.
- Benchmark de kernels de cuantizacion: el formato register-direct permite medir latencias de decodificacion (la model card reporta -56,98% de latencia en matrices 4096x4096 con el backend C11 AVX2).

## Benchmarks y rendimiento

| Metrica | SiliQwen 4.5bpw | Qwen3.5-9B BF16 |
|---|---|---|
| Perplejidad WikiText-2 | 8,6010 | 8,5426 |
| Perplejidad OOD C4 | 13,4363 | 13,2793 |
| MMLU STEM (120 preguntas) | 72,50% (87/120) | 70,83% |
| Needle-in-a-Haystack | 100% (9/9) | no disponible |
| VRAM runtime fusionado (H200) | 7,522 GiB asignada, 8,112 GiB pico | no disponible |
| Throughput kernel Triton v1 | 11,19 tok/s | no disponible |

La model card indica que el modelo supera a RTN a 4 bits, GPTQ sin amortiguacion (a=0) y AWQ sin proteccion (alpha=0,5) en splices disjuntos de evaluacion, reduciendo la degradacion OOD en un 57,7% frente a GPTQ sin amortiguacion y un 76,6% frente a RTN.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,522 GiB asignada y 8,112 GiB de pico con el runtime Triton fusionado en H200 (checkpoint de 7,43 GiB).
- GPU recomendadas: NVIDIA H200 (medido en la model card); cualquier GPU con al menos 10-12 GB de VRAM deberia poder cargar el checkpoint, aunque no se han publicado mediciones en otras GPUs.
- Cabe en GPU consumer: si, en GPUs de 12 GB o mas (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090), siempre que se use el runtime incluido; no se han publicado mediciones especificas.
- Opciones de despliegue: runtime propio incluido (kernel Triton fusionado para GPU y backend C11 para CPU AVX-512F/AVX2); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion, ya que los pesos estan empaquetados en formato SQ4_E8Y y no en BF16 estandar.
- Latencia y throughput: 11,19 tok/s con el kernel Triton v1 (hasta que se anada tiling para Tensor Cores); reduccion del 56,98% de latencia de decodificacion en matrices 4096x4096 con el backend C11 AVX2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw | 9B (6,91B en proyecciones cuantizadas) | no disponible | SQ4_E8Y, 4,5 bpw, 7,43 GiB | Apache 2.0 | Hugging Face, runtime propio |
| Qwen/Qwen3.5-9B (BF16) | 9B | no disponible | BF16, 16,68 GiB | Apache 2.0 | Hugging Face, transformers estandar |
| GPTQ 4-bit (a=0) sobre Qwen3.5-9B | 9B | no disponible | GPTQ 4 bits | Apache 2.0 | ecosistema GPTQ |
| AWQ 4-bit (alpha=0,5) sobre Qwen3.5-9B | 9B | no disponible | AWQ 4 bits | Apache 2.0 | ecosistema AWQ |

Segun la model card, SiliQwen supera a GPTQ sin amortiguacion y AWQ sin proteccion en degradacion OOD (C4) y mantiene calidad cercana al BF16 en WikiText-2. No se dispone de comparativas con otros modelos de 9B de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un reemplazo directo en herramientas estandar: los pesos estan empaquetados en formato SQ4_E8Y y requieren el runtime incluido; no se cargan con transformers estandar ni con vLLM/llama.cpp sin conversion.
- Deterioro de calidad medible: +0,0584 de perplejidad en WikiText-2 y +0,1570 en C4 respecto al BF16.
- Throughput GPU reducido: 11,19 tok/s con el kernel Triton v1, pendiente de tiling para Tensor Cores.
- Solo ingles declarado; no se garantiza rendimiento en otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada; debe consultarse la model card del modelo base Qwen3.5-9B.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta version cuantizada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada; permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base.
- El modelo tiene 63 descargas y 0 likes en el Hub, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- La model card no documenta soporte de tool calling ni de agentes; no asumir estas capacidades en produccion sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Repositorio PC-WSC: https://github.com/Moissanite-Labs/pc-wsc
- Perfil del autor: https://huggingface.co/ahrazzle
