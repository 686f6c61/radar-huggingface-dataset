# Clank-Lab/Clank-9B-v1.0-GGUF

## Resumen

Clank-9B v1.0 es un ajuste fino (fine-tuning) de Qwen/Qwen3.5-9B publicado por Clank-Lab, distribuido unicamente en formato GGUF cuantizado con `llama-imatrix`. El modelo esta orientado a razonamiento dificil (matematicas y conocimiento) en maquinas de 12-16 GB de memoria, e incorpora capacidad multimodal de lectura de imagenes mediante un proyector de vision empaquetado por separado.

Se entrena sobre el dataset Team-ACE/ToolACE con GRPO on-policy (Dr.GRPO, `mean_kl = 0.00598`) y conserva bit-exacto el torre de vision del modelo base. Con 9,2 mil millones de parametros, licencia Apache-2.0 y soporte de tool calling y vision, se posiciona como alternativa local a modelos de 9B en tareas de razonamiento y agentes.

La relevancia inmediata es practica: un unico archivo Q4_K_M de 5,8 GB cabe en GPU consumer o en un portatil con 16 GB de RAM, y el autor publica pruebas pareadas frente al Qwen3.5-9B stock en BFCL v4, MATH-500, MMLU-Pro y MMMU, con avisos honestos sobre la magnitud (no significativa) de las mejoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; multimodal image-text-to-text con torre de vision y proyector mmproj) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor evalua a 4096 tokens; soporta KV cache cuantizado a q8_0 para contexto largo) |
| Tipos de cuantizacion | Q4_K_M (imatrix); proyector de vision en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`clank-9b-v1-Q4_K_M.gguf` 5,8 GB; `clank-9b-v1-mmproj-f16.gguf` 0,92 GB) |

## Arquitectura y entrenamiento

Clank-9B es un fine-tuning de Qwen/Qwen3.5-9B, un modelo multimodal que procesa texto e imagenes. El pipeline es `image-text-to-text`: el modelo base incluye una torre de vision que el autor preserva bit-exacta (`vision KL = 0.00041`), y la entrada de imagenes se sirve mediante un proyector `mmproj` en f16 separado del archivo principal, opcional si solo se usa texto.

El entrenamiento usa GRPO on-policy puro sobre el dataset Team-ACE/ToolACE, con una divergencia KL media frente al modelo base de 0,00598, lo que indica un ajuste conservador. La cuantizacion Q4_K_M se realiza con `llama-imatrix`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO sobre ToolACE.

## Capacidades

- Generacion de texto y razonamiento en tareas dificiles de matematicas y conocimiento (math, MMLU-Pro).
- Generacion de codigo (evaluado con HumanEval+).
- Vision: descripcion y comprension de imagenes en modo image-text-to-text, con proyector mmproj f16.
- Tool calling / function calling: evaluado con BFCL v4, con 94 % en `live_multiple`.
- Soporte de agentes y razonamiento multi-paso (tool calling encadenado, orientado por el dataset ToolACE).
- Modo thinking: la model card indica que las pruebas se realizan con "Thinking Off", por lo que el modelo soporta alternar pensamiento, aunque no se dan detalles adicionales.
- Decodificacion especulativa local: soporta MTP nativo (cabeza integrada) y DFlash con el borrador `z-lab/Qwen3.5-9B-DFlash`.
- Compatible con inferencia local en Ollama y llama.cpp (llama-server, llama-mtmd-cli).

## Casos de uso

- Atencion al cliente local con tool calling: el modelo puede decidir llamadas a funciones (BFCL v4 88 %) para consultar pedidos o CRM, y ejecutarse en modo on-premise en 12-16 GB.
- Tutoria en matematicas de nivel avanzado: resuelve problemas de MATH-500 Hard (83,8 % en Q4_K_M) y puede servir respuestas con etiquetas think activables en un asistente de estudio.
- Analisis de imagenes en escritorio: con `llama-mtmd-cli` y el proyector mmproj, se puede describir documentos, capturas o fotos sin enviar datos a la nube (MMMU 54,0 %).
- Agentes en CI/CD para revisiones menores: pese a no ser su fuerte, HumanEval+ 75,0 % permite tareas de generacion de codigo asistida en repositorios privados y sin coste de API.
- Investigacion academica reproducible: modelo Apache-2.0 en GGUF que se puede correr en portatiles, util para comparar tecnicas GRPO/quantizacion con `mean_kl` documentado.
- Asistente RAG sobre corpus pequenos: con KV cache cuantizado q8_0 y `--jinja`, se usa en contextos de 4096+ tokens para preguntas sobre documentos internos.
- Integracion en Ollama como fallback offline: se arranca con un comando (`ollama run hf.co/Clank-Lab/Clank-9B-v1.0-GGUF:Q4_K_M`) y sirve como respaldo si el proveedor en la nube cae.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. "Stock" es Qwen/Qwen3.5-9B sin ajustar, a BF16 y con thinking desactivado.

### Q4_K_M frente a Clanker-4B (180 tareas de razonamiento, @ 4096)

| Benchmark | Clanker-4B Q4_K_M (2,8 GB) | Clank-9B Q4_K_M (5,8 GB) | Delta y emparejado |
|---|---:|---:|---:|
| Todas las tareas hard reasoning (180) | 72,8 % (131/180) | 78,3 % (141/180) | +5,6 pp (20W/10L, p = 0,099) |
| MATH-500 Hard (80) | 76,3 % (61/80) | 83,8 % (67/80) | +7,5 pp |
| MMLU-Pro (100) | 70,0 % (70/100) | 74,0 % (74/100) | +4,0 pp |

### Frente a Qwen3.5-9B stock (BF16, thinking off)

| Benchmark | Stock Qwen3.5-9B | Clank-9B v1.0 | Emparejado (p) |
|---|---:|---:|---:|
| BFCL v4 oficial (300) | 87,0 % | 88,0 % (live_multiple 94 %) | 5W/2L (0,45) |
| MATH-500 Hard no visto (30, @ 4096) | 90,0 % | 93,3 % (28/30) | 2W/1L (1,00) |
| MMLU-Pro no visto (50, @ 4096) | 74,0 % | 76,0 % (38/50) | 1W/0L (1,00) |
| Razonamiento combinado no visto (80, @ 4096) | 80,0 % | 82,5 % (+7,5 pp sobre Clanker 4B) | 3W/1L (0,63) |
| HumanEval+ (80, @ 4096) | 76,3 % | 75,0 % (79/80 identicas) | 0W/1L (1,00) |
| MMMU vision (100, @ 768) | 54,0 % | 54,0 % (KL = 0,0004) | 1W/1L (1,00) |

El autor indica que las diferencias emparejadas frente al stock a n = 80-300 no son estadisticamente significativas (p > 0,05) y que el modelo debe considerarse equivalente al Qwen3.5-9B stock. Frente a Gemma 4 E4B (5,0 GB), el autor afirma que empata en text80 (82,5 %) pero Clank-9B gana +10 pp en MMMU-100 (54,0 % vs 44,0 %) y 94 % en `live_multiple`.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: 5,8 GB de pesos; con KV cache q8_0 se recomienda un minimo de 8 GB libres para texto a 4096 tokens.
- Vision: sumar 0,92 GB del `mmproj-f16.gguf` (total ~6,7 GB de pesos).
- Objetivo declarado del autor: maquinas de 12-16 GB (portatil o GPU consumer).
- GPU recomendadas: el autor no publica una lista concreta; por tamano caben en GPU consumer de 8-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB) y en A100/H100 para concurrencia alta.
- Opciones de despliegue: Ollama (`ollama run hf.co/Clank-Lab/Clank-9B-v1.0-GGUF:Q4_K_M`), llama.cpp (llama-server, con `--jinja`, `-fa on`, `-ctk q8_0 -ctv q8_0`, `-ngl 999`), llama-mtmd-cli para imagenes. No se documenta vLLM, TGI ni SGLang (solo GGUF publicado).
- Decodificacion especulativa: MTP nativo con `--spec-type mtp --spec-draft-p-min 0.75`, o DFlash con el borrador `z-lab/Qwen3.5-9B-DFlash` (`--spec-type draft-dflash`, descrito como sin perdida).
- Latencia y throughput: no se publican cifras numericas; el autor solo indica que en Q4_K_M el modelo corre a "aproximadamente la mitad" de la velocidad de tokens de Clanker-4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento destacado (segun fuente) |
|---|---|---|---|---|---|
| Clank-9B v1.0 | 9,2 B | no disponible | Apache-2.0 | GGUF Q4_K_M | 78,3 % Hard Reasoning (180), 83,8 % MATH-500 Hard, 54,0 % MMMU |
| Clanker 4B (mismo autor) | ~4 B (no confirmado) | no disponible | Apache-2.0 | GGUF Q4_K_M (2,8 GB) | 72,8 % Hard Reasoning, 76,3 % MATH-500 Hard; mayor velocidad, -5,6 pp |
| Qwen3.5-9B stock | 9,2 B (base) | no disponible | Apache-2.0 | BF16 (base) | 87,0 % BFCL v4, 90,0 % MATH-500 Hard, 76,3 % HumanEval+ |
| Gemma 4 E4B | no disponible | no disponible | no disponible | GGUF (5,0 GB) | 82,5 % text80, 82,5 % HumanEval+ single-pass, 44,0 % MMMU-100 |

Diferencias clave: Clank-9B y Qwen3.5-9B stock rinden a la par (p > 0,05), por lo que la mejora real frente al stock no es significativa; frente a Clanker 4B gana en razonamiento a cambio de la mitad de velocidad; frente a Gemma 4 E4B gana en vision (+10 pp en MMMU) pero pierde en HumanEval+ single-pass.

## Limitaciones y advertencias

- Mejoras frente al modelo base (BFCL, MATH-500, MMLU-Pro) con p > 0,05 y n = 80-300: no son estadisticamente significativas; el autor recomienda tratarlo como equivalente al Qwen3.5-9B stock.
- Caida de codigo: HumanEval+ baja 1,3 pp frente al stock (76,3 % -> 75,0 %) y pierde claramente frente a Gemma 4 E4B (82,5 %).
- Velocidad: aproximadamente la mitad de tokens/segundo que Clanker-4B en Q4_K_M; puede ser insuficiente para agentes con muchas iteraciones.
- Vision limitada: 54,0 % en MMMU-100 es modesto; el propio autor recomienda Clanker-4B para uso cotidiano en imagen y tool calling y reserva Clank-9B para razonamiento dificil.
- Idiomas: no se declaran idiomas soportados; el autor solo documenta evaluaciones en ingles.
- Contexto: no se especifica la longitud maxima de contexto; las evaluaciones se hacen a 4096 tokens y el KV cache q8_0 sugiere uso en memorias ajustadas, pero no garantiza contexto largo fiable.
- Alucinacion: no hay evaluacion especifica de factualidad ni tasa de alucinacion; el modelo es un fine-tuning de 9B, por lo que persiste el riesgo tipico en tareas de conocimiento.
- Licensing: Apache-2.0 permite uso comercial, pero Qwen/Qwen3.5-9B es el modelo base y su licencia debe verificarse por separado si se redistribuye.
- Formato: solo se publica GGUF Q4_K_M; no hay BF16/FP16 ni cuantizaciones mas agresivas (Q3, Q2) ni pesos para vLLM/TGI, lo que limita despliegues de alta concurrencia.
- Reputacion: el repo tiene solo 1 like y 576 descargas; no hay revision independiente de los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Clank-Lab/Clank-9B-v1.0-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano Clanker 4B: https://huggingface.co/Clank-Lab/Clanker-4B-v1.0-GGUF
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Borrador especulativo DFlash: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Benchmarks y metodologia del autor: https://clank.online/benchmarks
