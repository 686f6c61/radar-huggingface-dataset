# Krishando/GLM-5.3-REDXIII

## Resumen

GLM-5.3-REDXIII es una derivación comunitaria del modelo GLM-5.3 de Z.ai (zai-org), un transformer MoE de 743.000 millones de parámetros totales con 40.800 millones activos por token. La publica el usuario independiente Krishando como cuantización extrema orientada a ejecutar el modelo completo en un único dispositivo de 128 GiB, en concreto una NVIDIA DGX Spark (GB10). No cuenta con revisión ni aval de Z.ai ni de los autores originales.

La innovación central es una estrategia de cuantización híbrida: se conservan bit-exactos (vía ECF8, FP8 con codificación entrópica sin pérdida) todos los componentes sensibles del transformer (atención MLA, indexador disperso DSA, capas densas, expertos compartidos, embeddings y cabeza de salida), mientras que los 256 expertos enrutados por capa se comprimen a 1,0 bpw mediante trellis CPTC K1, con transformadas de Hadamard y adaptadores de bajo rango en las capas L30-L77. El resultado ocupa unos 102,9 GiB en disco, sin poda ni fusión de expertos.

El modelo mantiene la ventana de contexto completa de 262.144 tokens y se distribuye junto a un drafter especulativo emparejado (DSpark) para acelerar la decodificación. Es relevante para quienes necesitan servir un MoE de escala frontera en hardware de un solo nodo de consumo profesional, a costa de una fidelidad de tokens notablemente inferior a la del FP8 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA y indexador disperso DSA (glm_moe_dsa) |
| Parametros totales | 64.409.437.440 en safetensors del repo; la model card declara 743B totales y 40,8B activos por token (posible discrepancia por empaquetado/cuantización) |
| Parametros activos | 40,8B (por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | CPTC K1 (1,0 bpw) en expertos enrutados; ECF8 (FP8 entrópico sin pérdida) en backbone; BF16/FP32 en routers, RMSNorm y sesgos; BF16 en embeddings y lm_head |
| Idiomas soportados | en, zh |
| Licencia | other (license_name: glm-5.3) |
| Formato de pesos | safetensors (repo de 126,0 GB; checkpoint ~102,9 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer con atención MLA (Multi-head Latent Attention) y un indexador disperso DSA (DeepSeek Sparse Attention) que permite atender sobre 262k tokens. La capa MoE consta de 256 expertos enrutados por capa más expertos compartidos, con capas densas en L00-L02. La derivación REDXIII no reentrena desde cero: parte de los pesos FP8 oficiales y aplica un post-entrenamiento sobre la versión cuantizada, manteniendo la totalidad de los expertos (cero poda, cero fusión).

La cuantización usa trellis CPTC K1 a 1,0 bpw sobre los expertos enrutados, con transformadas de Hadamard `suh`/`svh` y adaptadores de bajo rango (rank=64) en L30-L77 para compensar la pérdida. El backbone se almacena en ECF8, una codificación entrópica de FP8 que preserva bit-exactitud respecto al release oficial. Según la model card, el modelo se midió contra los pesos FP8 oficiales sobre unos 200k-220k tokens de evaluación, con KLD de 0,472 en todos los tokens y 0,150 en razonamiento (un 22% mejor que la cuantización base en esa métrica). El entrenamiento posterior se orientó a mejorar la fidelidad de razonamiento y las llamadas a herramientas.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso en inglés y chino.
- Llamada a herramientas (tool calling) con cierre de llamadas en streaming verificado en la model card.
- Razonamiento agéntico y tareas de múltiples pasos con contexto largo de hasta 262k tokens.
- Generación y edición de código, con tasas de aceptación especulativa del 71-81% en ediciones de código.
- Capacidad de decodificación especulativa mediante el drafter DSpark emparejado (2,58 tokens aceptados en modo greedy, 2,43 a T=1,0).
- Soporte de caché de prefijo en NVMe persistente entre reinicios.
- Capacidades multilingües limitadas a inglés y chino según la model card.

## Casos de uso

- Servicio de un MoE de escala frontera en un único DGX Spark: el modelo cabe en 111,3 GiB en vivo (incluida la caché KV a 262k) y permite desplegar un modelo de 743B sin clúster multi-GPU.
- Análisis de documentos largos: con 262.144 tokens de contexto puede procesar contratos, informes o bases de código completas en una sola pasada, con TTFT de 0,28-0,32 s en prefijos calientes de 16k.
- Asistentes de código en producción: la edición de código alcanza 15,2-19,7 tok/s con aceptación especulativa del 71-81%, adecuado para autocompletado y refactorización interactiva.
- Agentes con tool calling: la suite de tool_calling obtiene 4/5 con corrección de gramática y cierre de llamadas en streaming, útil para orquestación de APIs y pipelines automatizados.
- Razonamiento con contexto largo en investigación: la suite de contexto largo no registra errores hasta 131k tokens, lo que permite tareas de recuperación y síntesis sobre corpus extensos.
- Despliegue en entornos con restricciones de memoria: al comprimir los expertos a 1,0 bpw, permite ejecutar un modelo que de otro modo requeriría varios nodos, con caché de prefijo NVMe para reutilización entre sesiones.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la compresión 1-bit en MoE de gran escala, con métricas de KLD y acuerdo top-1 publicadas.

## Benchmarks y rendimiento

Datos medidos por el autor contra el FP8 oficial y otras variantes (no verificados de forma independiente):

| Suite / metrica | GLM-5.3-REDXIII (1x Spark, 1,0 bpw) | GLM-5.3-mixed-K-EXL3 (2x Spark, 2,15 bpw) | GLM-5.3-Flash-FP4 (2x Spark, 320B/18B) |
|---|---|---|---|
| core (bugs ex-oracle) | 17/20 (85,0%) | 22/23 (95,7%) | 21-23/23 (91-100%) |
| tool_calling | 4/5 | 5/5 | 5/5 |
| long_context (8k-131k) | 0 errores hasta 131k | no disponible | no disponible |
| KLD todos los tokens | 0,472 | no disponible | no disponible |
| KLD razonamiento | 0,150 | no disponible | no disponible |
| Acuerdo top-1 | 76,39% | no disponible | no disponible |

Rendimiento medido en un solo DGX Spark (GB10, 128 GiB UMA) a 262k de contexto: decodificación de 14,29 tok/s (T=0,2) y 14,35 tok/s (T=0,0); prefill de 5.138-6.811 tok/s en prefijos calientes de 2k y 49.907-57.264 tok/s en 16k; TTFT de 0,20-0,34 s en prompts cortos y 0,28-0,32 s en 16k caliente. El escalado de contexto (512/2k/16k/65k/131k) da 16,8/13,3/16,0/14,5/12,9 tok/s de decodificación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~102,9 GiB de checkpoint y ~111,3 GiB en vivo incluyendo caché KV a 262k; requiere un dispositivo con al menos 128 GiB de memoria unificada.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GiB UMA) como plataforma objetivo validada; no se documenta funcionamiento en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencional (24-48 GiB); el despliegue está pensado para memoria unificada de 128 GiB.
- Opciones de despliegue: el autor reporta captura de CUDA graph para decodificación, caché de prefijo en NVMe y decodificación especulativa con el drafter DSpark; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,2-19,8 tok/s de decodificación según carga; prefill de 279-57.264 tok/s según longitud de prefijo y caché; TTFT de 0,20-1,54 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento (core) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3-REDXIII | 743B totales / 40,8B activos | 262k | 1,0 bpw + ECF8 | 85,0% | other (glm-5.3) | 1x DGX Spark |
| GLM-5.3-mixed-K-EXL3 | 743B / 40,8B | 262k | 2,15 bpw | 95,7% | other (glm-5.3) | 2x DGX Spark |
| GLM-5.3-Flash-FP4 | 320B / 18B | no disponible | FP4 | 91-100% | no disponible | 2x DGX Spark |
| GLM-5.3 oficial FP8 | 743B / 40,8B | 262k | FP8 | referencia (KLD 0,000) | glm-5.3 | múltiples GPU |

## Limitaciones y advertencias

- Fidelidad reducida: el acuerdo top-1 frente al FP8 oficial es del 76,39% y el KLD de 0,472, lo que implica divergencias notables en la generación respecto al modelo original.
- No es un release oficial: Z.ai y los autores del modelo base no han revisado ni avalado esta derivación; no debe tratarse como equivalente al GLM-5.3 oficial.
- Licencia "other" con nombre glm-5.3: es necesario revisar el archivo LICENSE del repo para confirmar condiciones de uso comercial; no se garantiza uso comercial libre.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación y de bucles de generación; la model card reporta una tasa de bucles de 0/200 a T=0,8 para la variante base, pero no para esta derivación.
- Dependencia de hardware específico: el rendimiento medido corresponde a un único DGX Spark; no hay datos de latencia en otras plataformas.
- Discrepancia entre los 64,4B parámetros de safetensors y los 743B declarados en la model card; conviene verificar el empaquetado antes de desplegar.
- El contexto de 262k consume la mayor parte de la memoria disponible, dejando solo 1,2-2,0 GiB tras el prefill de 16k, lo que limita la concurrencia.
- Los benchmarks son autoinformados por el autor y no han sido reproducidos de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Krishando/GLM-5.3-REDXIII
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Variante base cuantizada: https://huggingface.co/Krishando/GLM-5.3-CPTC-EXL3
- Drafter especulativo: https://huggingface.co/Krishando/GLM-5.3-REDXIII-DSpark
