# AwakeningOS/fjpt

## Resumen

FJPT (Forward Jacobian Post-Training) es un método de post-entrenamiento para modelos de lenguaje de gran escala que prescinde por completo de retropropagación, grafos de autograd o adaptadores en tiempo de inferencia. Lo desarrolla Yusuke Maeda (AwakeningOS) y se publica como artefacto de reproducibilidad junto con el paper, no como un modelo con pesos entrenados listos para usar. El repositorio aloja el método, los resultados y los volcados de evaluación, no un checkpoint desplegable.

El problema que aborda es el coste computacional y de memoria del ajuste fino tradicional: FJPT demuestra que es posible realizar post-entrenamiento sobre todas las proyecciones lineales internas de modelos de 1B a 4B parámetros usando únicamente 10 pasadas forward en `torch.inference_mode()` por paso de actualización, con un pico de VRAM de 4,89 GB en modelos de 1B y un límite estricto de 22 GB en toda la escala.

Es relevante porque audita rigurosamente la fidelidad de la asignación de crédito frente a retropropagación oracle exacta y caracteriza los cuellos de botella mecanísticos del aprendizaje continual forward-only, un área con escasa evidencia empírica reproducible hasta la fecha. El repositorio incluye 38.692 resultados de evaluación por pregunta y 28 volcados de generación GSM8K verificados con SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Método agnóstico: evaluado sobre Dense Transformer y Hybrid Gated DeltaNet + Attention |
| Parámetros totales | No aplica (el método se evalúa sobre modelos base de 1B, 3.7B y 4B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (exporta pesos BF16) |
| Idiomas soportados | Inglés, japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 (pesos maestros FP32 respaldados en disco vía `mmap`) |

## Arquitectura y entrenamiento

FJPT no entrena un modelo desde cero, sino que define un procedimiento de post-entrenamiento. Para cada proyección lineal interna construye un sustituto Jacobiano efectivo de bajo rango en línea (denotado `B_m`) combinando el error analítico de la cabeza de salida `e_r`, las entradas de capa enganchadas `x_m`, sondas antitáticas de rango 1 ortogonalizadas por QR y regresión ridge con Cholesky en FP64 regularizada por traza. Todo ello se ejecuta exclusivamente con pasadas forward bajo `torch.inference_mode()`, sin grafos de autograd ni hooks JVP.

El entrenamiento se realizó sobre un corpus de 29 fuentes decontaminado por 13-gramas (409.457 filas de banco; 93.273 filas de entrenamiento cargadas para 1B/3.7B; aproximadamente 12 millones de tokens únicos). Se evaluó sobre MiniCPM5-1B-Base (679,5M parámetros internos en 168 proyecciones lineales), IFM/K2-Horizon-3.7B y Qwen3.5-4B-Base sin modificar. La innovación destacable es la métrica de "confianza de capa" (layer trust) no supervisada, que correlaciona con la alineación real del gradiente oracle (Pearson r = +0,707; Spearman ρ = +0,335).

## Capacidades

- Post-entrenamiento forward-only de modelos de lenguaje de 1B a 4B parámetros sin retropropagación.
- Asignación de crédito en línea verificada contra retropropagación oracle exacta.
- Exportación de pesos estándar BF16 sin adaptadores en tiempo de inferencia.
- Aprendizaje continual con baja "tasa de alineación" (alignment tax): deriva de perplejidad en WikiText-103 de solo +3,3% a +6,1%.
- Agnóstico a arquitectura: funciona sobre Dense Transformer y sobre híbridos Gated DeltaNet + Attention.
- Diagnóstico mecanístico mediante ablaciones sustractivas (No Jacobian, Fixed Random DFA) y diagnósticos compuestos de 11ª pasada.
- Reproducibilidad a nivel de ítem: 38.692 resultados por pregunta y 28 volcados GSM8K verificados con SHA-256.
- No soporta tool calling, function calling, agentes ni visión: no es un modelo de inferencia, es un método de entrenamiento.

## Casos de uso

- Investigación en aprendizaje sin retropropagación: el método permite reproducir experimentos de asignación de crédito forward-only sobre arquitecturas open-weight con un solo GPU de consumo, partiendo del código y los artefactos del repositorio.
- Ajuste fino en entornos con VRAM limitada: con un pico de 4,89 GB en modelos de 1B, encaja en GPUs de consumo para post-entrenar modelos que normalmente requerirían backprop completa.
- Aprendizaje continual en producción: la baja deriva de perplejidad (+3,3% a +6,1%) lo hace adecuado para actualizar modelos sobre dominios nuevos sin degradar la fluidez base.
- Auditoría de métodos de asignación de crédito: sirve como referencia para comparar fidelidad de gradientes surrogate frente a retropropagación oracle en proyecciones lineales y no lineales.
- Estudio de cuellos de botella mecanísticos: los diagnósticos de rango espectral, brecha readout/proyección y atenuación de paso permiten analizar por qué el aprendizaje forward-only se degrada en horizontes largos.
- Reproducción de resultados de paper: los volcados por ítem y los logs GSM8K verificados permiten verificar de forma auditable las cifras publicadas sin reentrenar.
- Evaluación comparativa de arquitecturas: el método se aplica sin modificar tanto a Dense Transformer como a híbridos Gated DeltaNet + Attention, útil para comparar su comportamiento bajo el mismo régimen de post-entrenamiento.

## Benchmarks y rendimiento

| Modelo / configuración | Métrica | Resultado |
|---|---|---|
| MiniCPM5-1B-Base (2 semillas) | Macro-media 7 tareas | 51,52% → 51,89% ± 0,13% |
| MiniCPM5-1B-Base (semilla 2) | Macro-media 7 tareas | +0,46 pt (p_boot = 0,039) |
| MiniCPM5-1B-Base | MMLU | +1,82 a +2,22 pt (p < 10^-6) |
| MiniCPM5-1B-Base (sin cosine annealing) | MMLU | +2,69 pt (hasta 41,84%) |
| IFM/K2-Horizon-3.7B | Macro-media 7 tareas | +0,30 pt a 1k pasos / +0,29 pt a 3k pasos |
| Qwen3.5-4B-Base | Macro-media 7 tareas | +0,09 pt a 2k pasos / −0,06 pt a 3k pasos |
| Ablación No Jacobian | Macro-media 7 tareas / GSM8K | 52,47% / 35,00% |
| Ablación Fixed Random DFA | MMLU a 2k / 3k pasos | 41,65% / 40,58% |
| Fidelidad coseno Frobenius global (w=4, rank-128) | vs. oracle BP | +0,00963 (frente a +0,00057 de Fixed Random DFA; 251× el RMS isotrópico) |
| Deriva de perplejidad WikiText-103 | FJPT | +3,3% a +6,1% (frente a +20,1% a +71,7% en releases post-entrenados oficiales) |

## Requisitos de hardware

- Pico de VRAM de 4,89 GB en modelos de 1B; límite estricto de 22 GB en toda la escala 1B–4B.
- Pesos maestros FP32 respaldados en disco vía `mmap`, lo que reduce la presión de memoria.
- Cabe en GPU de consumo para modelos de 1B; para 3.7B y 4B se mantiene dentro del límite de 22 GB declarado.
- GPU recomendadas: no se especifican modelos concretos; el paper cita "single consumer-class GPU".
- Opciones de despliegue: el método exporta pesos BF16 estándar, por lo que el modelo resultante puede servirse con cualquier runtime compatible con BF16 (no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | FJPT | Fixed Random DFA (ablación incluida) | Retropropagación oracle |
|---|---|---|---|
| Enfoque | Jacobiano efectivo en línea de bajo rango | Matrices de feedback aleatorias fijas | Gradiente exacto por autograd |
| Pasadas forward por paso | 10 | No disponible | No aplica (requiere backward) |
| Cosmos Frobenius global vs. oracle | +0,00963 | +0,00057 | 1,0 (referencia) |
| MMLU a 2k pasos (1B) | Mejora (+1,82 a +2,22 pt) | 41,65% | No disponible |
| Adaptadores en inferencia | Ninguno | Ninguno | No aplica |
| Licencia | Apache 2.0 | No disponible | No aplica |

No se dispone de comparación directa con otros métodos de post-entrenamiento forward-only publicados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable: el repositorio contiene método, paper y artefactos de reproducibilidad, no un checkpoint listo para inferencia (`inference: false`).
- Ganancias modestas y sensibles a la escala: +0,09 pt en 4B a 2k pasos y −0,06 pt a 3k pasos, lo que sugiere degradación en horizontes largos.
- Cuellos de botella mecanísticos identificados por los propios autores: concentración espectral cross-layer de paso único (rango espectral efectivo ≈ 1,95), brecha entre readout lineal y proyección no lineal (+0,0128 vs. +0,00065 de coseno oracle), y atenuación compuesta de paso en 4 direcciones (≈ 1/459 del coseno BP propuesto).
- El corpus de entrenamiento es reducido (aproximadamente 12 millones de tokens únicos), lo que limita la generalización de los resultados.
- Idiomas declarados: solo inglés y japonés.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible, al no tratarse de un modelo de inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el método depende de pesos base de terceros (MiniCPM5, IFM/K2-Horizon, Qwen3.5) cuyas licencias propias deben respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/AwakeningOS/fjpt
- Paper (alphaXiv): https://www.alphaxiv.org/abs/2612.forward-only-post-training-fjpt
- DOI permanente (Zenodo): https://doi.org/10.5281/zenodo.24811498
- Código y reproducibilidad (GitHub): https://github.com/AwakeningOS/fjpt
- PDF en inglés: paper/main.pdf
- PDF en japonés: paper/draft_ja.pdf
