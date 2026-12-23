# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia "semsimula" (Semantic Simulation). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con potencial escalar, formulación de espacio de Fock y dinámica integrada mediante BAOAB sobre variedades de Riemann (métrica de Jacobi). El modelo pertenece a la "Generación 3" del estudio escalera (ladder study) del autor, en la que todos los caminos de gradiente están activos ("live gradients").

El objetivo del proyecto es estudiar si un modelo de lenguaje completamente no-attention, regido por fuerzas conservativas derivadas de un potencial escalar, puede competir con arquitecturas transformer a igual presupuesto de tokens. Este brazo concreto ("conservative-only, no Fock mechanism") tiene exactamente el mismo forward pass que su gemelo de Generación 2, pero con gradientes vivos a través de Vφ y ξ, lo que permite que los tokens anteriores se entrenen como contexto.

Con 384 dimensiones de modelo, 2 capas y entrenado sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens, alcanza una perplejidad de validación de 57,76 (bloque 512), un 34,3% mejor que su gemelo Gen 2 (87,93) y por debajo de todos los brazos Gen 2 del estudio, incluyendo los que incorporan mecanismo de Fock o campo de intercambio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, modelo de lenguaje conservativo (Lagrangian mechanics, scalar potential, energy-based, Fock space, BAOAB, Riemannian geodesics). Sin bloque de atención |
| Parametros totales | No disponible (repo de 0,6 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explícitamente; evaluado con bloque de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" (parflm, anisotropic Gaussian potential, fully conservative) que sustituye el mecanismo de atención por fuerzas derivadas de un potencial escalar Vθ(ξ, h) + Vφ, con la fuerza sobre cada token calculada como el gradiente en sus propias coordenadas manteniendo el contexto fijo. La dinámica se integra con el esquema BAOAB sobre una geometría riemanniana (geodésicas de Riemann con métrica de Jacobi). La variante "none" indica ausencia de mecanismo de Fock (no-exchange) y "norc" indica ausencia de mecanismo de exchange.

La diferencia clave respecto a su gemelo Gen 2 (`semsimula-ladder-owt-d384-l2-none-norc`) es la convención de gradiente: en Gen 3, `vphi_grad_path='live'` y `xi_grad_path='live'` en `model_parf_multixi.py`, de modo que las fuentes de Vφ y del input del score head son tensores vivos. En Gen 2 esas fuentes estaban detached, por lo que los tokens anteriores nunca se entrenaban como contexto. El forward pass es idéntico entre ambas generaciones.

El entrenamiento usa exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) sobre OpenWebText (`Skylion007/openwebtext`), con el mismo corpus, tokenizer y lotes de validación que todos los brazos Gen 2 y el GPT-2 emparejado. No se menciona RLHF ni DPO. El run terminó en el paso 32.500 con perplejidad aún en mejora (58,39 → 57,54 → 57,35 en las tres últimas evaluaciones de 500 pasos). Salud del run: 0 watchdog, 0 picos, 0,6% de clip-hit (4 de 650 pasos registrados, norma máxima 2,19) frente al 2,6% del gemelo Gen 2.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con contexto de bloque de 512 tokens en evaluación.
- Investigación en mecanismos de ablación: el modelo está diseñado como brazo controlado de un estudio pre-registrado (ladder study, mechanism ablation) para comparar convenciones de gradiente y mecanismos (Fock, exchange, attention potential).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (no disponibles).
- Capacidad multilingüe: únicamente inglés.
- Capacidad especial: modelo físico-informado (physics-informed) con dinámica conservativa; etiquetas de investigación como `lagrangian-mechanics`, `energy-based-model`, `riemannian-geometry`, `baoab`, `jocabi-metric`.

## Casos de uso

- Investigación académica en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado para estudiar si fuerzas conservativas derivadas de un potencial escalar pueden sustituir a la atención a igual presupuesto de tokens (532,48 M tokens).
- Estudios de ablación de convenciones de gradiente: comparar directamente este brazo (gradientes vivos en Vφ y ξ) contra su gemelo Gen 2 (fuentes detached) aísla el efecto de la ruta de gradiente sobre la perplejidad (57,76 frente a 87,93, −34,3%).
- Reproducción de experimentos pre-registrados: el modelo forma parte de un estudio con umbrales fijados antes de la extensión (punto 67, banda 60–79, congelado en el paso 3.000), útil para validar metodologías de ciencia reproducible en ML.
- Benchmark de modelos energy-based en NLP: permite evaluar la viabilidad de modelos basados en energía y mecánica lagrangiana frente a transformers en tareas de modelado de lenguaje sobre OpenWebText.
- Exploración de geometría riemanniana en representaciones: el uso de geodésicas de Riemann y métrica de Jacobi lo hace adecuado para investigar el impacto de la geometría del espacio latente en la calidad del modelado.
- Docencia y divulgación técnica: como ejemplo didáctico de arquitectura sin atención con formulación física explícita (potencial, fuerzas, integrador BAOAB), útil en cursos avanzados de ML.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad de validación OpenWebText, bloque 512, settled (media de las tres últimas evaluaciones de 500 pasos) | 57,76 |
| Mejor y final | 57,35 (paso 32.500) |
| Perplejidad en el paso 3.000 | 127,73 (frente a 158,09 del gemelo Gen 2, −19,2%) |
| Ratio frente a GPT-2 emparejado | 1,160× |

Comparativa interna del estudio (perplejidad settled, mismo presupuesto de tokens):

| Modelo | PPL settled | Diferencia vs este modelo | vs GPT-2 |
|---|---:|---:|---:|
| Este modelo (Gen 3, conservative-only, live) | 57,76 | — | 1,160× |
| no-exchange, Fock on, L=4, live (Gen 3) | 50,10 | +15,3% | 1,006× |
| no-exchange, Fock on, L=2, live (Gen 3) | 53,12 | +8,7% | 1,066× |
| attention_potential, Fock on, L=2, live (Gen 3) | 54,21 | +6,5% | 1,088× |
| attention_potential, live exchange (Gen 2 probe) | 61,11 | −5,5% | 1,227× |
| attention (Gen 2) | 63,51 | −9,1% | 1,275× |
| no-exchange (Gen 2, Fock on) | 66,98 | −13,8% | 1,345× |
| conservative-only (Gen 2, gemelo) | 87,93 | −34,3% | 1,765× |
| gpt2-matched | 49,81 | +16,0% | 1,000× |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el tamaño del repositorio es de 0,6 GB, lo que sugiere que la inferencia en precisión completa cabe holgadamente en GPU de consumo.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño del repositorio (0,6 GB) y la dimensión del modelo (d384, 2 capas), es probable que quepa en cualquier GPU de consumo moderna (RTX 3060, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: la librería declarada es PyTorch, por lo que el despliegue sería mediante código PyTorch propio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el modelo no está en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | No-transformer conservativo, d384, L=2 | 512 (evaluación) | 57,76 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, Fock on) | No-transformer conservativo + Fock, d384, L=2 | 512 (evaluación) | 53,12 | No disponible en la información | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc (Gen 2, gemelo) | No-transformer conservativo, d384, L=2 | 512 (evaluación) | 87,93 | No disponible en la información | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | Transformer emparejado | No disponible | 49,81 | No disponible en la información | Hugging Face |

No se dispone de datos de comparación con modelos externos al estudio (por ejemplo, GPT-2 estándar) más allá del ratio 1,160× declarado por el autor.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción; su propósito es la ablación de mecanismos en un estudio pre-registrado.
- Solo inglés: no soporta otros idiomas.
- Perplejidad superior al GPT-2 emparejado (57,76 frente a 49,81, ratio 1,160×): no supera al transformer de referencia a igual presupuesto.
- Contexto limitado: evaluado con bloque de 512 tokens; no se declara una longitud de contexto mayor.
- El run seguía mejorando al final del entrenamiento (57,35 en el último paso), por lo que la perplejidad final podría ser menor con más pasos; los resultados no están verificados (`verified: false`).
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de modelado de lenguaje puro sin alineamiento (sin RLHF/DPO documentado), no hay garantías de fidelidad factual.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías de calidad, su uso en producción no está recomendado.
- Sesgos: no se documentan análisis de sesgos; el corpus (OpenWebText) puede introducir sesgos propios de texto web en inglés.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso: no apto para pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Gemelo Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Variante F3.1-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix
- Variante VF0 (sin pair force): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- Brazo no-exchange L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Brazo no-exchange L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo attention_potential L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential Gen 2 probe: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
