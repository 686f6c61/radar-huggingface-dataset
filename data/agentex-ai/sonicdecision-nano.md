# agentex-ai/SonicDecision-Nano

## Resumen

SonicDecision-Nano es un modelo de clasificación de texto y enrutamiento de decisiones desarrollado por agentex-ai, el escalón más pequeño de una familia de tres (Nano, Pro, Ultra) diseñada para ejecutarse en local y en dispositivos de borde (edge-ai). Con un tamaño de repositorio de 0,6 GB y un peso reportado de 63,53 MiB, el modelo está pensado para sustituir llamadas a APIs en la nube en tareas de clasificación y enrutamiento, con un coste marginal cero por token.

La ficha técnica lo describe como un modelo de decisión bilingüe (inglés y chino) con arquitectura de backbone congelado tipo BERT, sobre el que se añaden cabezas ligeras de tipo ProtoMoE (expertos residuales con LoRA) y una compuerta de familiaridad (`MenuFamiliarityGate`) que decide si se activa un experto en dominio o si se recurre al backbone sin ajustar. Incluye además una opción de visión con DINOv2-small congelado, cuantizada en Q8_0, y se distribuye como un único grafo ONNX autocontenido junto con pesos en safetensors.

Su relevancia actual radica en la combinación de latencia muy baja (9,35 ms P50 y 3.567 QPS en A100-80GB con caché) con probabilidades calibradas (ECE-15 de 0,0712) y un mecanismo explícito de escalado a un LLM de "Sistema 2" cuando la confianza es baja, lo que permite usarlo como primera etapa de un pipeline de decisión en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo BERT congelado + cabezas ProtoMoE (expertos residuales LoRA) + compuerta de familiaridad por similitud coseno; opción de visión con DINOv2-small congelado |
| Parametros totales | No disponible (tamaño de artefacto 63,53 MiB; repo de 0,6 GB) |
| Parametros activos | No disponible (no es MoE clásico; los expertos residuales son opcionales y de 0,9-2,3 MiB en Q8_0) |
| Longitud de contexto | No disponible para Nano (Pro declara 256K RoPE y Ultra 32K RoPE) |
| Tipos de cuantizacion | Q8_0 (expertos y DINOv2-small), Q4_g64 (en Ultra); ONNX y safetensors |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX (grafo único `pilot_heads.onnx` de 45,19 MiB), GGUF no indicado |

## Arquitectura y entrenamiento

El modelo sigue un esquema de "Sistema 1" en dos niveles: un backbone transformer tipo BERT congelado que produce representaciones, y una serie de cabezas ligeras de clasificación y enrutamiento. La compuerta `MenuFamiliarityGate` calcula la similitud coseno de la entrada con prototipos; si cae por debajo de 0,70, se desactivan los expertos y se usa el backbone sin ajustar (régimen estrictamente zero-shot). Cuando la similitud supera el umbral, se activan expertos residuales ProtoMoE específicos de dominio, entrenados con LoRA y con pesos de 0,9-2,3 MiB en Q8_0.

Los expertos se entrenaron exclusivamente con particiones oficiales de entrenamiento públicas (incluyendo noticias financieras de `twitter-financial` y `FiQA-2018`, con solapamiento cero con `Financial PhraseBank`) y parada temprana interna 85/15, sin fuga de datos de test o evaluación. El modelo incorpora además una temperatura de calibración por nivel (`T_opt=1.093`, `tau=0.05465`) que mejora la NLL de 0,7405 a 0,7382 y deja un ECE-15 de 0,0712. La versión opcional de visión añade DINOv2-small congelado en Q8_0 (+23,1 MiB). No se especifican el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto y enrutamiento de decisiones con probabilidades calibradas.
- Detección de dominio y activación selectiva de expertos mediante compuerta de familiaridad.
- Escalado automático a un LLM de "Sistema 2" cuando la confianza es baja (`needs_escalation=True`); el autor reporta que intercepta el 99,6% de los ítems de WinoGrande fuera de capacidad con `p_max < 0,60`.
- Capacidad multilingüe limitada a inglés y chino (etiqueta multilingüe en la ficha).
- Visión opcional: clasificación de imágenes con DINOv2-small congelado (87,5% en CIFAR-100 y 97,0% en vídeo de 4 fotogramas según el autor).
- Ejecución en un único grafo ONNX autocontenido (`ort_max_err = 2,35e-7`, sin ficheros `.onnx.data`).
- SDKs en Python, Go, TypeScript, Rust y C++.
- No se menciona soporte explícito de tool calling, function calling ni razonamiento multi-paso; el modelo es de clasificación, no generativo.

## Casos de uso

- Enrutamiento de peticiones en un gateway de LLM: clasificar cada consulta entrante y decidir si se responde con un modelo pequeño local o se escala a un LLM mayor, usando la probabilidad calibrada y el umbral `tau` para disparar el escalado.
- Moderación y filtrado de contenido en tiempo real: con 9,35 ms P50 y 3.567 QPS en A100, puede procesar flujos de comentarios o mensajes a escala de producción sin coste por token.
- Clasificación de sentimiento financiero: la versión Nano reporta 65,6% en `Financial PhraseBank` en régimen zero-shot con el experto `fin`, útil para triaje previo de noticias antes de pasar a un analista o LLM.
- Detección de dominio en pipelines RAG: decidir a qué índice o colección pertenece una consulta antes de recuperar documentos, aprovechando la compuerta de familiaridad.
- Clasificación de imágenes en dispositivos de borde: con DINOv2-small opcional (+23,1 MiB), puede etiquetar imágenes o fotogramas de vídeo en entornos con recursos limitados (CIFAR-100 al 87,5%).
- Triaje de tickets de soporte bilingües (inglés/chino): asignar categoría y prioridad en local, con escalado automático a un LLM cuando la confianza sea baja.
- Filtrado previo en pipelines de anotación: descartar o pre-etiquetar grandes volúmenes de texto antes de la revisión humana, reduciendo el coste de anotación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Nano, 63,5 MiB, EN+ZH):

| Benchmark | Regimen | Nano | Pro (200,2 MiB) | Ultra (327,3 MiB) | Jev 1.14 (API nube) |
|---|---|---|---|---|---|
| GLUE-SST2 | Zero-shot (OOD) | 83,5% | 82,5% | 92,0% | — |
| DBpedia-14 | Zero-shot (OOD) | 77,5% | 88,5% | 93,5% | — |
| GLUE-RTE | Zero-shot (OOD) | 50,0% | 52,0% | 77,5% | — |
| JudgeBench (350) | Zero-shot / S2 | 57,4% (100% → S2) | 58,6% (→ S2) | 54,6% (→ S2) | 78,6-83,8% |
| JevBench (hard, 111) | Zero-shot / Hyb | 34,2% / 82,0% | 33,3% / 82,0% | 29,7% / 82,0% | 87,9-90,0% |
| Financial PhraseBank | Zero-shot / `fin` | 65,6% | 69,6% | 80,0% (zero-shot) | 77,0% |
| AG News (7.600) | In-domain train | 92,8% | 93,1% | 94,1% | 91,0% (zero-shot) |

Métricas de calibración y latencia del autor para Nano: `T_opt=1.093`, `tau=0.05465`, NLL 0,7405→0,7382, ECE-15 0,0712; 9,35 ms P50 / 9,79 ms P95 con `bs=1` y 3.567,4 QPS (0,28 ms/query) con `bs=32` en A100-80GB con caché `Z_C`. Visión opcional: 87,5% CIFAR-100 (86,7% en el conjunto completo de 10k) y 97,0% en vídeo de 4 fotogramas. El propio autor advierte que los resultados de JevBench en modo híbrido proceden de expertos residuales ProtoMoE entrenados en dominio, no comparables directamente con el régimen zero-shot.

## Requisitos de hardware

- VRAM estimada: el artefacto principal pesa 63,53 MiB y el ONNX autocontenido 45,19 MiB; con la visión opcional se añaden 23,1 MiB. La huella en memoria es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: el autor reporta mediciones en A100-80GB; por tamaño, cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: sí, con amplio margen; también en dispositivos de borde y CPU.
- Opciones de despliegue: runtime ONNX (grafo único `pilot_heads.onnx`), librería `sonicdecision`, SDKs en Python, Go, TypeScript, Rust y C++. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 9,35 ms P50 / 9,79 ms P95 (`bs=1`) y 3.567 QPS (`bs=32`) en A100-80GB con caché; no hay datos para GPU consumer ni CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicDecision-Nano | 63,5 MiB | No disponible | 82,11% Hyb / 70,33% OOD (según autor) | Apache 2.0 | Hugging Face, ONNX, SDKs |
| SonicDecision-Pro | 200,2 MiB | 256K RoPE | 83,75% Hyb; 91,0% CIFAR-10 | Apache 2.0 | Hugging Face |
| SonicDecision-Ultra | 327,3 MiB (Q4) | 32K RoPE | 85,95% Hyb / 87,67% OOD | Apache 2.0 | Hugging Face |
| Jev 1.14 | No disponible (API nube) | No disponible | 78,6-83,8% JudgeBench; 87,9-90,0% JevBench | No disponible | API en la nube (~92 ms) |

No se han identificado en la información proporcionada otros modelos de clasificación de enrutamiento comparables fuera de la propia familia SonicDecision y Jev 1.14.

## Limitaciones y advertencias

- El modelo es de clasificación y enrutamiento, no generativo: no produce texto libre ni mantiene conversaciones.
- Cobertura lingüística limitada a inglés y chino; la etiqueta "multilingual" no detalla el resto de idiomas.
- En GLUE-RTE zero-shot el rendimiento es del 50,0%, cercano al azar; el modelo no es fiable en tareas de inferencia textual compleja sin experto en dominio.
- Los resultados de JevBench en modo híbrido (82,0%) dependen de expertos ProtoMoE entrenados en dominio y no son comparables con el régimen zero-shot (34,2%).
- En JudgeBench, el 100% de los ítems de Nano se escalan al Sistema 2, lo que implica que el modelo por sí solo no resuelve esa tarea.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea cuando la compuerta de familiaridad no detecta correctamente el dominio.
- La licencia Apache 2.0 permite uso comercial, pero las métricas de rendimiento son autoinformadas por el autor y no hay evaluación independiente publicada.
- No se especifican el número de parámetros, la longitud de contexto de Nano ni los datos de entrenamiento, lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema y la madurez del proyecto son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/agentex-ai/SonicDecision-Nano
- SonicDecision-Pro: https://huggingface.co/agentex-ai/SonicDecision-Pro
- SonicDecision-Ultra: https://huggingface.co/agentex-ai/SonicDecision-Ultra
- GitHub (código y SDKs): https://github.com/agentex-ai/SonicDecision
