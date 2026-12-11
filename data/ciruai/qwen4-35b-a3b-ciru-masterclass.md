# ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS

## Resumen

Qwen4-35B-A3B-Ciru-MASTERCLASS es una cuantización y optimización de inferencia del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai. No es un modelo entrenado desde cero, sino un artefacto de despliegue que combina pesos cuantizados en formato GGUF con un conjunto de kernels y un drafter de decodificación especulativa (DFlash2) afinados específicamente para la APU AMD Strix Halo (gfx1151) bajo el runtime HRX/Loom. El objetivo es acelerar la generación de tokens en hardware de consumo con memoria unificada, manteniendo paridad bit-exacta con la generación autorregresiva estándar.

El modelo base es un Qwen4 de tipo Mixture-of-Experts con 35B de parámetros totales y 3B activos por token (A3B), lo que lo sitúa en la gama de modelos grandes con coste de cómputo reducido por token. La ficha del repositorio declara el pipeline image-text-to-text, de modo que el artefacto conserva capacidad multimodal de entrada de imagen y texto. La licencia declarada es Apache 2.0.

La relevancia actual del artefacto reside en su enfoque de ingeniería: decodificación especulativa con verificación exacta (0-ULP), selección calibrada del ancho de verificación y un draft head con vocabulario reducido. Los datos publicados por el autor reportan hasta 2,32× de aceleración agregada frente a generación autorregresiva plana en un conjunto de seis prompts, con paridad bit-exacta declarada en todos los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen4-35B-A3B); artefacto de cuantización GGUF con drafter DFlash2 |
| Parametros totales | 35B en el modelo base; el checkpoint safetensors del repo declara 395.158.784 |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens en el preset `vision-dflash-1m-c8` (según model card) |
| Tipos de cuantizacion | Q4_K (backbone del drafter), Q8_0 (PLE shard, `fc`, `attn_k/v`, codebooks), BF16 (proyector de visión); el repo se distribuye en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 62,8 GB); safetensors presentes en el recuento de parámetros |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con enrutamiento por experto y 35B de parámetros totales, de los cuales 3B se activan por token. El artefacto de ciruai no reentrena el modelo: aplica cuantización post-entrenamiento con calibración exacta (Col-GPTQ y Hessian CD según la model card), calibración específica por experto enrutado y un `lm_head` orientado a código. El proyector de visión se conserva en BF16 para preservar la ruta multimodal.

La innovación principal está en la capa de inferencia. Se añade un drafter DFlash2 de 285,5 MiB en Q4_K híbrido con compuerta de ráfaga que promueve de B=8 a B=16 cuando un bloque se satura, un selector de ancho de verificación basado en regresión logística y Dinkelbach calibrado para Strix Halo, y un draft head con lista corta de 98K más tokens de control (3.074 grupos de vocabulario, 104 MiB frente a 263 MiB del vocabulario completo de 248K). La verificación del target se alinea para garantizar paridad bit-exacta en tamaños de batch M=1..16. No se documentan en la información disponible el volumen de tokens de entrenamiento del modelo base ni las etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Generación de código: los benchmarks del autor incluyen tareas de código (Dijkstra con `heapq`), refactorización y JSON estructurado.
- Razonamiento matemático: se reporta una derivación de Ridge como carga de prueba.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con proyector de visión en BF16.
- Modo thinking activable (`enable_thinking`), con throughput medido separado.
- Decodificación especulativa con verificación exacta y paridad 0-ULP declarada.
- Contexto largo: recuperación medida sobre 8.539 tokens y preset con hasta 1.048.576 tokens.
- Servicio concurrente: presets para c=4 (agregado 201,68 tok/s) y c=32 (`he-fast-c32`, 615,4 tok/s en HumanEvalSweep).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre APU Strix Halo: el preset `vision-dflash-1m-c8` alcanza 290,15 tok/s en una tarea de refactorización (`TokenBucketLimiter`), lo que permite iteración interactiva en un equipo de sobremesa con memoria unificada de 128 GB.
- Razonamiento matemático interactivo: con 215,51 tok/s en la derivación de Ridge, el modelo es apto para sesiones de análisis paso a paso donde la latencia por token condiciona la experiencia.
- Generación de JSON estructurado para integración de sistemas: los 178,47 tok/s medidos en la especificación de un clúster de cuatro nodos lo hacen viable para rellenar esquemas en pipelines de automatización.
- Recuperación sobre documentos largos: la prueba de 8.539 tokens a 188,25 tok/s y el preset de hasta 1M de contexto permiten resumir o consultar expedientes extensos sin truncar.
- Modo thinking para tareas de planificación: con 212,23 tok/s en modo thinking codicioso, se puede usar para descomposición de problemas multi-paso manteniendo tiempos de respuesta contenidos.
- Servicio concurrente en laboratorio o equipo compartido: el preset `he-fast-c32` con MTP-3 sostiene 615,4 tok/s agregados, adecuado para varios usuarios lanzando peticiones simultáneas.
- Procesamiento de documentos con imagen: al conservar el proyector de visión en BF16, puede extraer texto y describir figuras en flujos de digitalización.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (AMD Ryzen AI Max+ 395, 128 GB unificados, Loom 0.3.0, `max_tokens=256`, `temperature=0`, `enable_thinking=False`, 1.530 tokens posteriores al primero):

| Carga | AR plano (tok/s) | v5.7 MTP-3 (tok/s) | v6.0 DFlash2 (tok/s) | vs. AR |
|---|---:|---:|---:|---:|
| Código (Dijkstra con `heapq`) | 78,45 | 141,55 | 172,19 | 2,19× |
| Matemáticas (derivación Ridge) | 80,54 | 157,23 | 215,51 | 2,68× |
| JSON (clúster de 4 nodos) | 80,55 | 159,18 | 178,47 | 2,22× |
| Prosa (ensayo WHT PTQ) | 79,70 | 126,36 | 131,66 | 1,65× |
| Refactor (`TokenBucketLimiter`) | 80,55 | 174,45 | 290,15 | 3,60× |
| Contexto largo (recuperación 8.539 tok) | 78,92 | 141,04 | 188,25 | 2,39× |
| Agregado 6 prompts | 79,78 | 148,36 | 185,16 | 2,32× |

Datos adicionales: modo thinking 212,23 tok/s (2,71× frente a AR plano); muestreo estocástico por defecto (T=1.0, top_p=0.95, top_k=20) 170,78 tok/s; concurrencia c=4 agregada 201,68 tok/s; c=32 con `he-fast-c32` 615,4 tok/s en HumanEvalSweep. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el autor midió con 128 GB de memoria unificada en una APU AMD Ryzen AI Max+ 395 (Strix Halo); el repo completo ocupa 62,8 GB.
- GPU recomendadas: AMD gfx1151 (Strix Halo) es el objetivo declarado y calibrado; no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: el artefacto está pensado para APUs con memoria unificada grande, no para GPUs discretas de consumo; no hay datos de encaje en RTX 4090 u otras.
- Despliegue: runtime HRX / Loom 0.3.0 sobre Linux x86-64, glibc 2.39 o superior y Python 3.12 o superior; Ubuntu 24.04 LTS cumple el baseline. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia por paso de 22,14 ms en el preset v6.0; throughput agregado de 185,16 tok/s en la suite de seis prompts y 201,68 tok/s con c=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ciru-MASTERCLASS | 35B totales / 3B activos | hasta 1.048.576 | Apache 2.0 | GGUF en Hugging Face | Optimizado para Strix Halo con DFlash2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Sin optimización específica de hardware |
| Versiones v5.7 del mismo autor | 35B totales / 3B activos | hasta 1M | Apache 2.0 | GGUF en Hugging Face | MTP-3; 148,36 tok/s agregados frente a 185,16 de v6.0 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está calibrado para AMD gfx1151 (Strix Halo) y el runtime Loom 0.3.0; el rendimiento en otro hardware no está documentado y puede degradarse.
- Los benchmarks proceden del propio autor y de una única máquina; no hay validación independiente.
- La paridad 0-ULP se declara para el conjunto de seis prompts y modo greedy; no se garantiza en todos los casos de muestreo estocástico.
- El recuento de parámetros del safetensors (395.158.784) no concuerda con la denominación 35B del modelo base; conviene verificar el contenido real del repo antes de desplegar.
- No se documentan sesgos conocidos, tasa de alucinación ni cobertura de idiomas; la ficha no los declara.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los términos del runtime Loom deben verificarse por separado.
- El contexto de hasta 1M de tokens depende de memoria unificada abundante; en configuraciones menores habrá que reducirlo.
- El soporte de tool calling y function calling no está confirmado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de investigación v5.2 a v6.0: https://rcs.ciru.ai/research/ciru-masterclass
- Recibo de benchmarks y paridad v6.0: benchmarks/v60-dflash2-sozo.json (ruta relativa en el repositorio)
