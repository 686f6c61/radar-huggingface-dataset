# ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw

## Resumen

SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw es una cuantización de precisión mixta del modelo Qwen/Qwen3.5-9B, desarrollada por Moissanite Labs / Foundation-0 (usuario ahrazzle en Hugging Face). El modelo base es un transformer híbrido de 32 capas que combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa, y esta versión comprime 200 proyecciones lineales (6.912.212.992 pesos) a un formato de celosía de Gosset E8 denominado SQ4_E8Y, con un presupuesto de 4,5 bits por peso (4,5025 bpw efectivos incluyendo escalas inversas por canal).

El checkpoint resultante ocupa 7,43 GiB en dos shards de safetensors, lo que supone una compresión de 2,25 veces frente a los 16,68 GiB en BF16 del modelo original. La propuesta técnica destaca por combinar amortiguamiento Wishart Ridge en las matrices de calibración, retroalimentación de error por superbloques con orden de activación, y una guarda AWQ basada en error realizado (realised-error) que evalúa el MSE de salida real por capa en lugar de usar escalado proxy continuo. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha radica en que documenta una técnica de cuantización poco habitual (empaquetado directo en registros de celosía E8 sin tablas de búsqueda) aplicada a una arquitectura híbrida de atención lineal y completa, un caso donde la cuantización a 4 bits suele degradarse por canales dormidos y matrices de calibración de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas (24 Gated DeltaNet de atención lineal + 8 de atención completa) |
| Parametros totales | 5.930.791.424 (metadatos del Hub); 6.912.212.992 pesos en las 200 capas lineales cuantizadas según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SQ4_E8Y (celosía Gosset E8, 144 B por 256 pesos = 4,5000 bpw de payload; 4,502503 bpw efectivos con escalas inversas FP16); componentes no cuantizados en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors (2 shards, 7.973.535.744 bytes / 7,43 GiB) |

Datos adicionales de la model card: 864.026.624 bloques E8 con 0 violaciones de paridad; 200 capas lineales cuantizadas; componentes intactos en BF16 (embeddings, lm_head, pesos RMSNorm, parámetros 1D de convolución/gate y biases) que suman 3,80 GiB; diferencia máxima de round-trip pack/unpack de 0,00390625 (≤ 1/256, atribuida al almacenamiento FP16 de col_inv_scale).

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer híbrido de 32 capas que alterna 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa. Esta versión no reentrena el modelo: cuantiza directamente desde tensores maestros FP32 las 200 proyecciones lineales al formato SQ4_E8Y. Cada grupo de ocho pesos se sitúa en el coset de celosía de suma par 2E8 = {2n + c·1_8 − 16·1_8 : n ∈ {0,…,15}^8, Σn_k ≡ 0 (mod 2), c ∈ {0,1}}, con un layout de bytes que replica block_q4_K (4 B de super-escala FP32, 8 B de sub-escalas, 4 B de máscara de coset y 128 B de nibbles empaquetados) sin tablas de búsqueda.

El proceso de calibración usa exclusivamente tokens de entrenamiento disjuntos de wikitext-2 (96 × 512 = 49.152 tokens). Las matrices Gram H = (1/N) XᵀX se amortiguan mediante H_a = H + 0,15·h̄·I junto con una micro-ridge diagonal h_{a,j} = (h_j + 0,015·h̄)/1,015. Los superbloques ejecutan retroalimentación de error mediante Cholesky por complemento de Schur en orden descendente de Hessiana diagonal (act_order) y después restauran el orden canónico de columnas sin metadatos de permutación. La guarda AWQ evalúa el MSE de salida realizado tr((W − Ŵ) H_a (W − Ŵ)ᵀ) en el orden no conmutativo exacto (W D_a) H_8 sobre exponentes continuos α ∈ {0, 0.125, 0.25, 0.375, 0.5} y rejillas diádicas de potencias de dos: 147 capas seleccionaron α = 0,5, 51 seleccionaron α = 0,375 y 2 seleccionaron α = 0,25 diádico. Las 41 capas con rango efectivo de calibración inferior a 32 (mínimo 1,60 en proyecciones de salida de atención lineal tempranas) se protegen con una ruta de celosía estática en lugar de retroalimentación secuencial de error.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tags conversational).
- Razonamiento y conocimiento STEM: la model card reporta 72,50% (87/120) en preguntas MMLU STEM.
- Recuperación de información en contexto largo: 100,0% (9/9) en Needle-in-a-Haystack según la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y librería transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de gama alta con restricciones de memoria: al ocupar 7,43 GiB en lugar de 16,68 GiB en BF16, permite cargar el modelo en GPUs de 16 GB o 24 GB con margen para el contexto y el runtime, algo inviable con el checkpoint original en precisión completa.
- Servicio de generación de texto en inglés con latencia reducida: el empaquetado SQ4_E8Y sin tablas de búsqueda reporta una reducción del 56,98% en latencia de decodificación sobre matrices densas 4096×4096 (381,17 µs frente a 886,12 µs con Q4_K), lo que lo hace adecuado para endpoints de inferencia con presupuesto de latencia ajustado.
- Evaluación de cuantización en arquitecturas híbridas de atención lineal: sirve como referencia reproducible para investigadores que estudian cómo se comportan las capas Gated DeltaNet bajo cuantización a 4 bits, dado que la model card documenta el rango efectivo de las matrices de calibración por capa.
- Recuperación sobre contextos largos en tareas de tipo RAG: el 100% (9/9) en Needle-in-a-Haystack indica que la cuantización no destruye la capacidad de recuperar información enterrada en el contexto, aunque la longitud exacta de contexto no está documentada.
- Clasificación y respuesta a preguntas STEM: con 72,50% en MMLU STEM (frente a 70,83% en BF16), es utilizable en pipelines de evaluación académica o asistencia técnica en inglés donde el modelo base ya era el candidato.
- Integración en pipelines de transformers: al mantener la librería transformers y el formato safetensors, se puede cargar con el flujo estándar de Hugging Face sin conversiones adicionales a GGUF.
- Investigación sobre formatos de cuantización alternativos: el formato SQ4_E8Y con verificación AVX2 y 0 violaciones de paridad E8 sirve como banco de pruebas para comparar frente a GPTQ, AWQ y RTN en condiciones controladas.

## Benchmarks y rendimiento

La model card reporta resultados sobre NVIDIA H200 (141 GB) con splits disjuntos: wikitext-2-raw-v1 test (64 × 1024 = 65.472 tokens) y allenai/c4 validation (64 × 1024 = 65.472 tokens OOD), más 120 preguntas MMLU STEM.

| Metrica | SiliQwen 4.5bpw | BF16 | GPTQ sin amortiguar (a=0) | RTN 4-bit |
|---|---|---|---|---|
| WikiText-2 PPL (in-domain) | 8,6010 | 8,5426 | no disponible | no disponible |
| C4 PPL (OOD) | 13,4363 | 13,2793 | no disponible | no disponible |
| Degradación OOD vs GPTQ | −57,7% | — | referencia | — |
| Degradación OOD vs RTN | −76,6% | — | — | referencia |
| MMLU STEM (120 preguntas) | 72,50% (87/120) | 70,83% | no disponible | no disponible |
| Needle-in-a-Haystack | 100,0% (9/9) | no disponible | no disponible | no disponible |

La model card también cita una verificación independiente en C11 AVX2 sobre CPU: −56,98% de latencia de decodificación en matrices densas 4096×4096 (381,17 µs frente a 886,12 µs con Q4_K) y −35,01% de error relativo OOD frente a Q4_K, con 0 ULP de discrepancia escalar/SIMD.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 7,43 GiB (2 shards safetensors). Con overhead de runtime y KV cache, se estima un consumo típico en torno a 9-12 GB para contextos moderados, aunque la model card no publica cifras de VRAM de inferencia.
- GPU recomendadas: NVIDIA H200 (141 GB) es la GPU usada en las evaluaciones de la model card. No se especifican otras GPU recomendadas.
- ¿Cabe en consumer GPU?: por tamaño de pesos (7,43 GiB), cabe en GPUs de 16 GB y 24 GB (por ejemplo, RTX 4080/4090), pero la información proporcionada no confirma pruebas en estas tarjetas.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; el formato SQ4_E8Y es propietario y no consta soporte en esos motores.
- Latencia y throughput estimados: la model card reporta −56,98% de latencia de decodificación en matrices 4096×4096 con AVX2 en CPU (381,17 µs frente a 886,12 µs con Q4_K). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw | 5.930.791.424 (metadatos Hub) | no disponible | SQ4_E8Y, 4,5 bpw, 7,43 GiB | Apache 2.0 | Cuantización de Qwen3.5-9B con celosía E8 |
| Qwen/Qwen3.5-9B (BF16) | 6.912.212.992 pesos en capas lineales | no disponible | BF16, 16,68 GiB | Apache 2.0 | Modelo base; 8,5426 PPL en WikiText-2 |
| Q4_K (referencia de cuantización) | no disponible | no disponible | 4-bit K-quant | no disponible | Usado como línea base en la comparativa AVX2 de la model card |
| GPTQ sin amortiguar (a=0) | no disponible | no disponible | 4-bit GPTQ | no disponible | Línea base de la model card; peor degradación OOD que SiliQwen |
| RTN 4-bit | no disponible | no disponible | 4-bit round-to-nearest | no disponible | Línea base de la model card; 76,6% más degradación OOD que SiliQwen |

No se dispone de datos de contexto ni de benchmarks de modelos alternativos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (language: en); no hay evidencia de rendimiento en castellano u otros idiomas.
- Longitud de contexto: no está documentada en la información proporcionada, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Formato propietario: SQ4_E8Y no es un formato estándar de la comunidad; el soporte se limita a transformers y a los repositorios del autor (SiliQuant, PC-WSC), por lo que no se puede asumir compatibilidad con vLLM, llama.cpp u Ollama.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación; la cuantización a 4 bits puede amplificar errores en canales de bajo rango si la calibración no representa el dominio de producción.
- Sesgos conocidos: no disponibles; no hay análisis de sesgos en la información proporcionada.
- Restricciones de licencia: Apache 2.0 heredada de Qwen/Qwen3.5-9B; se debe consultar el archivo LICENSE del modelo base para los términos completos.
- Caveat de producción: la calibración se realizó solo con 49.152 tokens de wikitext-2; dominios muy alejados del texto de Wikipedia pueden sufrir mayor degradación, aunque la model card reporta una reducción del 57,7% de degradación OOD frente a GPTQ sin amortiguar.
- Popularidad y validación comunitaria: 59 descargas y 0 likes en el momento de la consulta; no hay validación independiente más allá de la verificación AVX2 citada por el autor.
- Diferencia de recuento de parámetros: los metadatos del Hub indican 5.930.791.424 parámetros mientras que la model card cita 6.912.212.992 pesos en las capas cuantizadas; conviene verificar el inventario real de tensores antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Colección del autor: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Repositorio PC-WSC: https://github.com/Moissanite-Labs/pc-wsc
- Perfil del autor: https://huggingface.co/ahrazzle
