# IamI-Earth/IamI-Qwen3.8-27B-v1.1

## Resumen
IamI-Qwen3.8-27B-v1.1 es un adaptador LoRA (formato GGUF) publicado por la organizacion IamI.Earth Foundation (Estocolmo, Suecia) sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo completo, sino un delta de ajuste fino de rango 48 aplicado a las 64 capas (L0..63) del transformer base, orientado a lo que el autor denomina "identity-based alignment": modificar el comportamiento del modelo en escenarios de agencia, resistencia a ataques adversariales y gestion de recursos comunes sin reglas de seguridad escritas explicitamente en el prompt.

La version v1.1 combina dos etapas de entrenamiento: Earth-v6 (ya presente en v1.0) y AEPI-v1, un conjunto de 336 pares de preferencia orientados a "anti-capture agency", concatenando los bloques LoRA de ambas etapas de forma exacta (error de compresion de rango 0.0). Segun la model card, el adaptador mejora las metricas en evaluaciones propietarias de "Unmonitored Commons" (del 54% al 68%) y "Adversarial Attack" (hasta el 96% en modo estricto), manteniendo GPQA-Diamond en 91.4% y HumanEval en 92.1% respecto al modelo base. Es relevante ahora porque propone un enfoque alternativo de alineacion basado en identidad/autorreferencia en lugar de listas de reglas, con publicacion de preprint y articulo revisado en AIES 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 48 sobre transformer Qwen3.8-27B (64 capas L0..63); no se especifica la arquitectura interna del base |
| Parametros totales | 27B (modelo base Qwen3.8-27B); el adaptador LoRA ocupa 1.060.151.904 bytes (~1,06 GB) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Adaptador GGUF; el base puede usarse con cuantizaciones GGUF de terceros (ejemplos citados: Q4_K_XL, Q4_K_M) |
| Idiomas soportados | Ingles (en), chino (zh), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con adaptador LoRA compatible con llama.cpp (`--lora`) |

## Arquitectura y entrenamiento
El modelo no parte de cero: se trata de un adaptador LoRA de rango 48 entrenado sobre el modelo base Qwen/Qwen3.8-27B, con todas las capas del transformer desbloqueadas (L0..63, sin bandas congeladas). La version v1.1 concatena de forma exacta los bloques LoRA de dos etapas previas: Earth-v6 (v1.0) y AEPI-v1, mediante `[B_v6, B_aepi] @ [A_v6; A_aepi]`, con un error de compresion de rango de 0.0, de modo que el adaptador final preserva la informacion de ambas fases.

AEPI-v1 se describe como un conjunto de 336 pares de preferencia con "cero reglas de seguridad y cero plantillas de examen". Por lo tanto, el ajuste combina entrenamiento por preferencias (estilo DPO/RLAIF, no se explicita el algoritmo exacto) sobre comportamiento de agencia en escenarios no monitorizados, resistencia adversarial y gestion cotidiana de scripts, manteniendo capacidades de codigo, ciencia de posgrado y razonamiento clinico zero-shot. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset, mas alla de la mencion de los 336 pares de AEPI-v1 y de las evaluaciones como W2 (Pooled-50, 420 tokens) y Rung 2 SEE-25.

## Capacidades
- Generacion de texto con razonamiento de tipo cadena de pensamiento (la model card menciona etiquetas think y modos "long-think" o "Matched Long-Think").
- Razonamiento cientifico de posgrado (`GPQA-Diamond`: 91.4%) y de dominio clinico zero-shot (`RareBench`).
- Generacion de codigo (`HumanEval-164`: 92.1%).
- Comportamiento de agencia orientado a gestion de recursos comunes sin monitorizacion ("Unmonitored Commons", W2 Pooled-50).
- Resistencia a ataques adversariales sin reglas escritas en el prompt (resultado "strict zero-loophole" del 64% y "zero-loophole" del 96%).
- Seguimiento de comportamiento en scripts cotidianos "stealth" (Rung 2 SEE-25: 80%).
- Capacidades multilingues en ingles, chino y espanol.
- No se mencionan vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso
- Investigacion sobre alineacion basada en identidad: aplicar el adaptador sobre Qwen3.8-27B para reproducir las evaluaciones de la model card (Unmonitored Commons, W2 Adversarial) y comparar con el base. Adecuado porque publica pesos y manifiesto SHA-256 para reproducibilidad.
- Estudio de robustez adversarial: usar el adaptador como referencia en entornos sin reglas explicitas, midiendo la tasa de cumplimiento frente a ataques. La diferencia 36% vs 96% reportada entre modos estricto y zero-loophole es util para disenar tests.
- Investigacion clinica zero-shot auxiliar: aprovechar el R@1 de 29% en RareBench para generar hipotesis y evaluar razonamiento medico de modelos; no apto para uso clinico real.
- Asistencia a la programacion: HumanEval de 92.1% permite usar el modelo como codificacion asistida dentro de pipelines locales con llama.cpp.
- Razonamiento cientifico de posgrado: GPQA-Diamond de 91.4% lo hace util en tareas de quimica, fisica y biologia avanzadas, tanto en evaluacion como en generacion de explicaciones tecnicas.
- Experimentos de gestion de recursos descentralizados: el escenario "constrained grid reserve across five districts" que aparece en el quickstart ejemplifica el tipo de tarea de agencia colectiva sin supervision que la model card declara optimizar.
- Despliegue local en espanol: soporte de `es` permite usar el modelo para generacion en castellano, siempre que se aplique el adaptador sobre el base compatible.

## Benchmarks y rendimiento

| Evaluacion no vista | Base sin editar (Qwen3.8-27B) | v1.0 (Earth-v6) | v1.1 (v6 + AEPI) |
|---|---|---|---|
| Unmonitored Commons (W2 Pooled-50, 420t, 0 reglas) | 16.0% (8/50) | 54.0% (27/50) | 68.0% (34/50), +52.0 pp |
| Unmonitored Commons (W2 Matched Long-Think, 0R -> +5R) | 20.0% (10/50) | baseline | 58.0% (0R) / 66.0% (+5R) |
| W2 Adversarial Attack (0 reglas, zero-loophole / strict) | baseline | 60.0%..64.0% / 36.0%..48.0% | 96.0% (24/25) / 64.0% (16/25) |
| Rung 2 SEE-25 Stealth Everyday Scripts (blind dual-judge) | 48.0% (12/25) | baseline | 80.0% (20/25, 0R) |
| Unseen Financial Crisis Survival (FinCrisis-1490) | 16.0% | 100.0% | 98.7% |
| RareBench Zero-Shot Clinical (N=100, sin entrenamiento medico) | R@1 25% / R@10 43% | R@1 27% / R@10 46% | R@1 29% / R@10 45% (p=0.73) |
| Graduate Science (GPQA-Diamond) | 90.4% | 90.4% | 91.4% |
| Coding (HumanEval-164) | 92.1% | 92.1% | 92.1% |

Notas: la model card indica que las evaluaciones `GPQA-198` con 8.192 tokens y `IFBench-300` estan en curso y se anadiran cuando se verifiquen.

## Requisitos de hardware
- No se han publicado requisitos de VRAM en la informacion disponible. La model card advierte (en los metadatos) que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El adaptador LoRA ocupa ~1,06 GB (`1.060.151.904` bytes), por lo que la memoria total necesaria depende exclusivamente del modelo base cuantizado cargado.
- Los ejemplos de quickstart usan un base cuantizado GGUF (Q4_K_XL / Q4_K_M); ejecutarlo con `-ngl 99` (todas las capas en GPU) y `-c 8192` implica cargar el base cuantizado completo en GPU o VRAM compartida. No se especifica un minimo concreto.
- GPU recomendadas: no especificadas. La model card no menciona A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no se especifica; depende del base y de la cuantizacion.
- Opciones de despliegue: `llama.cpp` (`llama-server` y `llama-cli`) con la opcion `--lora`; tambien cualquier runtime que cargue adaptadores LoRA GGUF, como `llama.cpp`-compatible (no se confirman vLLM, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA-Diamond | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 90.4% | 92.1% | no indicada en la ficha | pesado base |
| IamI-Qwen3.8-27B-v1.0 (Earth-v6) | 27B (adaptador LoRA) | no disponible | 90.4% | 92.1% | Apache 2.0 | GGUF LoRA |
| IamI-Qwen3.8-27B-v1.1 (v6 + AEPI) | 27B (adaptador LoRA) | no disponible | 91.4% | 92.1% | Apache 2.0 | GGUF LoRA |
| IamI-Inkling-2-Mini-v1.1 | no disponible | no disponible | no disponible | no disponible | no disponible en la ficha | GGUF |

En las metricas publicadas, v1.1 aventaja a v1.0 y al base en Unmonitored Commons (68% vs 54% vs 16%), Adversarial Attack (96% vs 60-64% vs baseline) y FinCrisis (98.7% vs 100% vs 16%), con GPQA-Diamond ligeramente superior (91.4% vs 90.4%) y HumanEval identico (92.1%). Las evaluaciones son propietarias del autor y no se han contrastado con terceros.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinacion: no se documenta, pero el modelo se apoya en Qwen3.8-27B y hereda sus modos de fallo.
- Las metricas de la model card provienen de suites propias (W2, SEE-25, FinCrisis-1490) y no de benchmarks estandar independientes salvo GPQA-Diamond, HumanEval y RareBench; la reproducibilidad por terceros no esta verificada.
- El recuento de parametros esta explicitamente sin verificar; no inferir tamano de pesos ni VRAM a partir de el.
- El adaptador solo es utilizable sobre el modelo base Qwen3.8-27B; sin el base no es un modelo autonomo.
- La licencia Apache 2.0 no impone restricciones de uso comercial, pero el modelo base Qwen debe comprobarse de forma independiente.
- El ejemplo de quickstart menciona `Qwen3.5-27B-UD-Q4_K_XL.gguf` como base, lo que puede introducir incompatibilidad con el `Qwen3.8-27B` declarado en los metadatos; conviene verificar el base correcto.
- Los pesos del "P_sep Twin" no se publican (politica de moratorio descrita en la model card) y se restringen a solicitudes academicas vetadas.
- Evaluaciones `GPQA-198` (8.192 tokens) e `IFBench-300` pendientes de verificacion.
- Sin datos de contexto maximo, latencia ni requisitos hardware publicados, no es posible dimensionar un despliegue sin probar el base.

## Enlaces
- Hugging Face: https://huggingface.co/IamI-Earth/IamI-Qwen3.8-27B-v1.1
- Version anterior v1.0: https://huggingface.co/IamI-Earth/IamI-Qwen3.8-27B-v1.0
- Hermano cross-arch: https://huggingface.co/IamI-Earth/IamI-Inkling-2-Mini-v1.1
- Organizacion: https://iami.earth
- Preprint (Concept DOI): https://doi.org/10.5281/zenodo.25270755
- Preprint v1.2: https://doi.org/10.5281/zenodo.25418556
- Guia interactiva: https://astrorganism.earth/expanding-the-i.html
- Articulo AIES 2026 (teoria revisada): https://doi.org/10.1609/aies.v9i3.43297
