# enver/rootformer-omni-v25-arabic-code-27b

## Resumen

Rootformer-Omni v25.3 es un modelo de lenguaje bilingüe de 27.781 millones de parámetros desarrollado por el usuario enver, resultado de una fusión ortogonal de tres artefactos: el modelo base Qwen/Qwen3.8-27B en BF16 sin pérdida, un LoRA de traducción árabe clásico y árabe estándar moderno a inglés (Rootformer Stage 17.12), y un LoRA de programación en repositorios reales con el agente KhalilSWE (Rootformer-Code v25, Stage 25.2). El modelo resuelve el problema de combinar capacidades de traducción árabe-inglés y de ingeniería de software agéntica en un único checkpoint sin degradar ninguna de las dos, mediante una técnica de fusión que mide la geometría de los subespacios de pesos.

La relevancia técnica reside en su método de merge: antes de fusionar, el autor midió la ortogonalidad de las 168 matrices LoRA implicadas, obteniendo un coseno medio de 0.00152 entre las actualizaciones de árabe y de código (99.85% de subespacios perpendiculares), lo que justifica la ausencia de interferencia. Además, el escalado diferencial (0.35 para el LoRA árabe, 1.00 para el de código) compensa que la norma de Frobenius del primero es 16.56 veces mayor que la del segundo. El modelo se distribuye en BF16 (55.6 GB de repositorio) y en una cuantización GGUF Q4_K_M de 15.84 GiB más un proyector multimodal de 888 MiB, lo que permite ejecutarlo en GPU de 24 GB y Mac de 32 GB.

La arquitectura declarada es Qwen3.5 (tag qwen3_5) con pipeline image-text-to-text, lo que indica capacidades multimodales además de texto. El contexto máximo no está especificado en la información disponible. La licencia es Apache 2.0 y los idiomas soportados son árabe, inglés y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag qwen3_5), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo sin pérdida; GGUF Q4_K_M (15,84 GiB) + mmproj-BF16 (888 MiB) |
| Idiomas soportados | ar (árabe, incluido árabe clásico), en (inglés), code (código) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |
| Tamano del repositorio | 55,6 GB |
| Modelo base | Qwen/Qwen3.8-27B, enver/rootformer-code-v25-khalilswe-27b, enver/rootformer-v17.12-muhaqqiq-musaddiq |
| Libreria | transformers, compatible con vLLM |
| Descargas | 686 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B en BF16 sin pérdida, sobre el que se aplican dos LoRA fusionados ortogonalmente. El primero, Rootformer Stage 17.12, es un LoRA de rango 48 aplicado a las capas L0..63 para traducción de árabe clásico y árabe estándar moderno a inglés, escalado a 0.35. El segundo, Rootformer-Code v25 (Stage 25.2), es un LoRA de rango 32 aplicado a las capas L48..63 para programación en repositorios reales y para el agente KhalilSWE, escalado a 1.00. La fusión se realizó tras medir la geometría de los 168 matrices LoRA: 96 solo de árabe en L0..47, 40 solo de código en L48..63 y 32 solapadas en L48..63.

La innovación técnica principal es el merge ortogonal calibrado por norma: el LoRA árabe tiene una norma de Frobenius de 1.809 frente a 0.109 del LoRA de código (16.56 veces mayor), por lo que el damping a 0.35 evita sobreajustar el espacio de pesos al fusionar sobre una base BF16 sin el ruido de dequantización de 4 bits presente en releases anteriores. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El agente KhalilSWE v4.4.0 se incluye como código fuente en el repositorio (carpeta khalil_swe, con 29 de 29 tests unitarios superados).

## Capacidades

- Generación de texto conversacional en árabe e inglés, con soporte específico de árabe clásico.
- Traducción automática árabe-inglés, con resultados medidos en FLORES-200, NTREX-128 y un conjunto propio Classical-200.
- Generación y edición de código en repositorios reales, orientada a resolución de issues de ingeniería de software.
- Razonamiento agéntico multi-paso mediante el agente KhalilSWE (versiones 4.1 y 4.4.0), con estrategias K=1 y Adaptive K=2.
- Capacidades multimodales de entrada image-text-to-text (según el pipeline declarado y el proyector mmproj-BF16 del GGUF).
- Soporte de tool calling y function calling: no se menciona explícitamente en la información disponible, aunque el flujo agéntico de KhalilSWE implica interacción con herramientas del entorno de repositorio.
- Capacidad de parada controlada: el agente reporta turnos bloqueados (blocked turns) y tasa de parches no vacíos, lo que sugiere gestión de bucles y terminación.
- No se documentan capacidades de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Traducción de documentación árabe a inglés en producción: el modelo alcanza BLEU 39.56 y chrF++ 63.45 en FLORES-200 con la base BF16 sin pérdida, adecuado para pipelines de localización de contenido técnico y legal.
- Traducción de textos de árabe clásico (religiosos, literarios, históricos): el LoRA Stage 17.12 está entrenado específicamente para árabe clásico y se evalúa en el conjunto Classical-200, lo que lo hace apropiado para digitalización y traducción de corpus históricos.
- Resolución automática de issues en repositorios GitHub: con KhalilSWE v4.4.0 en modo Adaptive K=2 alcanza 63/100 en SWE-bench Verified, con 95/100 de parches no vacíos, útil para triaje y generación de pull requests en proyectos Django o SymPy.
- Asistente de ingeniería de software en CI/CD: el agente puede integrarse en pipelines para reproducir fallos, localizar el código relevante y proponer parches, con un 66% menos de turnos bloqueados que la versión anterior.
- Atención al cliente bilingüe árabe-inglés: el modelo mantiene conversaciones multi-turno en ambos idiomas, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Despliegue en hardware de consumo: la cuantización Q4_K_M de 15.84 GiB más el proyector de 888 MiB permite ejecución local en GPU de 24 GB o Mac de 32 GB mediante Ollama, llama.cpp o LM Studio, útil para prototipado y entornos con requisitos de privacidad.
- Investigación en fusión de modelos: el método de merge ortogonal medido y calibrado por norma sirve como referencia reproducible para combinar LoRA de dominios distintos sin interferencia.

## Benchmarks y rendimiento

Resultados en SWE-bench Verified 100 (66 tareas de Django y 34 de SymPy):

| Sistema y harness | SWE-100 | Unseen-76 | SWE-34 | Expand-66 | No vacios | Turnos bloqueados |
|---|---|---|---|---|---|---|
| Base Qwen3.8-27B + ReAct (K=1) | 10/100 (10,0%) | 6/76 | 4/34 | 6/66 | — | — |
| Standalone Stage 25.2 (LoRA código 4 bits) + v3.6 | 49/100 (49,0%) | 35/76 | 18/34 | 31/66 | — | — |
| Base Qwen3.8-27B + KhalilSWE v3.6 (K=1) | 60/100 (60,0%) | 47/76 | 20/34 | 40/66 | — | — |
| Omni v25.3 + KhalilSWE v4.1 (K=1, T=16) | 62/100 (62,0%) | 48/76 | 20/34 | 42/66 | 86/100 | 149 |
| Omni v25.3 + KhalilSWE v4.4.0 (K=1, T=20) | 59/100 (59,0%) | 44/76 | 20/34 | 39/66 | 88/100 | 98 |
| Omni v25.3 + KhalilSWE v4.4.0 (Adaptive K=2, T=20) | 63/100 (63,0%) | 48/76 (63,2%) | 21/34 (61,8%) | 42/66 (63,6%) | 95/100 | 66 |

Resultados en traducción árabe-inglés:

| Modelo | Precisión base | FLORES-200 (N=1.012) BLEU / chrF++ | NTREX-128 (N=1.997) BLEU / chrF++ | Classical-200 BLEU / chrF++ |
|---|---|---|---|---|
| Pure Coding Stage 25.2 (w_ar=0,00) | BF16 sin pérdida | 38,56 / 62,85 | — | 23,57 / 50,90 |
| Standalone v17.12 previo | base dequantizada 4 bits | 39,56 / 63,45 | 33,80 / 59,59 | — |

Los resultados de Omni v25.3 en FLORES-200 y NTREX-128 se describen como récords históricos del autor, pero los valores numéricos concretos de esta versión no aparecen completos en la información disponible. Las diferencias de +1/100 frente a v4.1 y +3/100 frente a Base + v3.6 se declaran estadísticamente empatadas en tasa de resolución según la prueba de McNemar.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 55,6 GB de pesos, por lo que requiere GPU de 80 GB (A100, H100) o múltiples GPU para inferencia completa sin cuantizar.
- VRAM estimada en GGUF Q4_K_M: 15,84 GiB de pesos más 888 MiB del proyector multimodal, aproximadamente 17 GiB en total, viable en GPU de 24 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; RTX 4090 (24 GB), RTX 3090 (24 GB) o similares para Q4_K_M.
- Cabe en GPU de consumo en cuantización Q4_K_M; también en Mac de 32 GB según la model card.
- Opciones de despliegue: vLLM (tag declarado), llama.cpp, Ollama (`ollama run hf.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF:Q4_K_M`), LM Studio y transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-100 | Idiomas | Licencia |
|---|---|---|---|---|---|
| Rootformer-Omni v25.3 | 27,78 mil millones | no disponible | 63/100 (Adaptive K=2) | ar, en, code | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | 27B (aprox.) | no disponible | 10/100 con ReAct K=1 | no disponible | no disponible |
| Rootformer-Code v25 Stage 25.2 (standalone) | 27B (aprox.) | no disponible | 49/100 con v3.6 | code | Apache 2.0 (heredada) |
| Rootformer v17.12 muhaqqiq-musaddiq (standalone) | 27B (aprox.) | no disponible | no aplica (traducción) | ar, en | Apache 2.0 (heredada) |

La comparativa se limita a los modelos de la propia familia Rootformer y al base Qwen3.8-27B, ya que no se proporcionan datos de benchmarks de modelos externos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo tiene 0 likes y 686 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Los benchmarks de SWE-bench Verified 100 proceden del propio autor y del harness KhalilSWE incluido en el repositorio, sin evaluación independiente.
- Las mejoras de +1/100 frente a v4.1 y +3/100 frente a Base + v3.6 se declaran estadísticamente empatadas; no deben presentarse como superiores.
- El contexto máximo no está documentado, lo que impide planificar despliegues con entradas largas sin validación previa.
- El sesgo idiomático está sesgado hacia árabe e inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación no cuantificado: no se publican tasas de fidelidad factual ni evaluaciones de toxicidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que deben verificarse antes de producción.
- La fusión ortogonal se validó con coseno medio de 0.00152, pero la evaluación de interferencia entre dominios se limita a los conjuntos citados.
- El agente KhalilSWE está diseñado para repositorios Python (Django y SymPy en la evaluación); su generalización a otros lenguajes y ecosistemas no está demostrada.
- La cuantización Q4_K_M puede degradar el rendimiento en traducción y código respecto a BF16; no se publican métricas de la versión cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- GGUF Q4_K_M: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF
- Código del agente KhalilSWE: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b/tree/main/khalil_swe
- Repositorio GitHub: https://github.com/ihyatafsir/rootformer-code-v25
- Modelo standalone de código: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- GGUF del standalone de código: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Traductor de árabe clásico dedicado: https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Demo interactiva: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
