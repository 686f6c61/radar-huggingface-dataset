# dimitarpg13/semsimula-fock-attention

## Resumen
`semsimula-fock-attention` es un modelo de lenguaje autorregresivo de investigación desarrollado por Dimitar P. Gueorguiev (investigador independiente) dentro del marco *Semantic Simulation*. No es un transformer: implementa un modelo de lenguaje conservativo basado en mecánica lagrangiana, donde la evolución del estado oculto se rige por un integrador de Störmer-Verlet amortiguado con fuerzas conservativas derivadas de un potencial escalar y una fuerza de intercambio directa inspirada en diagramas de Feynman (atención tipo *Fock*). El objetivo es explorar alternativas geométricas y físicas a la atención estándar para inferencia semántica eficiente.

El modelo se entrena sobre TinyStories (inglés) y reporta una perplejidad de validación de 9,42, lo que lo sitúa ligeramente por delante de la variante basada en registros Fock-PARFLM v2.1 (9,70) dentro de la misma familia. Su relevancia actual es principalmente académica: sirve como banco de pruebas para arquitecturas no-transformer, modelos basados en energía y dinámicas riemannianas aplicadas a generación de texto.

Con 8 pasos de integración, dimensión oculta de 256 y un repositorio de 0,1 GB, es un modelo pequeño orientado a experimentación reproducible más que a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer con atención Fock de intercambio directo (integrador Störmer-Verlet amortiguado, potencial escalar MLP y fuerza de intercambio tipo Feynman) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se especifican safetensors ni GGUF |

Otros datos técnicos declarados en la model card: dimensión oculta (d) = 256, número de capas/pasos de integración (L) = 8, K = 4 canales K-EMA, MLP de potencial con 3 capas, enrutamiento PARF top-k = 8, atención de intercambio con 4 cabezas y d_k = 32, embeddings atados (tied embeddings).

## Arquitectura y entrenamiento
La arquitectura sustituye el bloque transformer por una integración dinámica en el espacio oculto. En cada uno de los L = 8 pasos se calculan: canales K-EMA (K = 4) sobre el estado oculto; un potencial de cuerpo único V_theta implementado como MLP de 3 capas; un potencial de pares disperso V_phi con enrutamiento top-k = 8 (PARF); la fuerza conservativa como gradiente negativo de V_theta + V_phi calculado por autograd; y un paso de Störmer-Verlet amortiguado con parámetro gamma. Posteriormente se inyecta una fuerza de intercambio no conservativa: cada token emite una clave y un payload, cada token absorbe con una query, el acoplamiento es un softmax causal escalado por sqrt(d_k) y la fuerza resultante se suma al estado con un factor de escala aprendido tanh(s_ex). Según la model card, ese factor converge a aproximadamente -0,32 (repulsivo), de modo que el intercambio separa tokens en el espacio oculto en lugar de atraerlos. Finalmente se aplica LayerNorm y los logits se obtienen multiplicando por la transpuesta de la matriz de embeddings (tied embeddings).

El entrenamiento se realiza sobre el dataset `roneneldan/TinyStories` en inglés. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica destacable es la formulación del mecanismo de atención como límite de intercambio instantáneo (lambda = 0) del mecanismo Fock, sin registros persistentes ni puertas de creación/destrucción, lo que da un coste O(T^2) frente al O(1) de la variante con pool de registros.

## Capacidades
- Generación de texto autorregresiva en inglés.
- Modelado de lenguaje sobre dominio narrativo infantil (TinyStories).
- Mecanismo de atención causal con enmascaramiento (implementado como fuerza de intercambio directa).
- Enrutamiento disperso top-k = 8 sobre pares de tokens (PARF).
- Integración dinámica con potencial escalar aprendido (MLP V_theta).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no (solo inglés).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso
- Investigación en arquitecturas no-transformer: el modelo sirve como implementación de referencia para estudiar si las dinámicas lagrangianas y las fuerzas de intercambio tipo Feynman pueden sustituir a la atención estándar en tareas de modelado de lenguaje.
- Reproducción de experimentos de la familia SPLM/PARFLM: permite comparar directamente la variante de intercambio directo (O(T^2)) frente a la variante basada en registros (O(1)) bajo el mismo protocolo de evaluación en TinyStories.
- Estudio de modelos basados en energía: la formulación con potencial escalar V_theta y gradiente automático facilita analizar cómo la forma del potencial afecta a la perplejidad, un eje que la propia model card identifica como dominante.
- Docencia y divulgación sobre mecánica lagrangiana aplicada a deep learning: el código y la model card documentan paso a paso el integrador de Verlet, el gradiente del potencial y la inyección de fuerzas, lo que lo hace útil como material didáctico.
- Experimentos de generación de texto en dominio acotado: con 9,42 de perplejidad en TinyStories, puede generar cuentos cortos coherentes en inglés dentro de ese registro, siempre como prototipo y no como producto.
- Base para ablaciones sobre atención dispersa: el enrutamiento top-k = 8 y los canales K-EMA son componentes aislables que permiten medir el impacto de cada pieza en la perplejidad final.
- Prototipado de inferencia eficiente en entornos de investigación: al ser un modelo pequeño (repositorio de 0,1 GB), cabe en GPU de consumo para pruebas rápidas de ideas antes de escalar.

## Benchmarks y rendimiento

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| semsimula-fock-attention | TinyStories (validation) | Perplejidad | 9,42 |
| Fock-PARFLM v2.1 (registros, sin fuga) | TinyStories (validation) | Perplejidad | 9,70 |
| Mejor de la familia (V_theta gaussiana anisotrópica condicionada por profundidad) | TinyStories (validation) | Perplejidad | 9,04 |

Los datos proceden del `model-index` y de la model card del autor; el resultado de 9,42 no está verificado (`verified: false`). La model card indica que, tras corregir una comparación previa que usaba un checkpoint con fuga (9,30), este modelo es 0,28 puntos de perplejidad mejor que la variante honesta basada en registros (9,70). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con dimensión oculta 256, 8 pasos de integración y repositorio de 0,1 GB, el modelo es muy pequeño y debería caber holgadamente en cualquier GPU de consumo reciente.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con varios GB de VRAM sería suficiente en la práctica.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o equivalente con varios GB de VRAM (no se especifica el mínimo exacto).
- Opciones de despliegue: la librería declarada es `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estándar es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-attention | Conservativa no-transformer con intercambio Fock directo | no disponible | 9,42 | CC-BY-4.0 | Hugging Face (78 descargas) |
| Fock-PARFLM v2.1 (registros) | Conservativa con pool de registros Fock (O(1)) | no disponible | 9,70 | no disponible | Familia SPLM del mismo autor |
| Variante V_theta gaussiana anisotrópica | Conservativa con potencial condicionado por profundidad | no disponible | 9,04 | no disponible | Familia SPLM del mismo autor |

Las alternativas comparables pertenecen a la misma familia del autor; no se dispone de comparación con transformers estándar de tamaño similar en la información proporcionada.

## Limitaciones y advertencias
- Entrenado únicamente en TinyStories (inglés, narrativa infantil): el vocabulario, la sintaxis y los conocimientos del mundo son muy limitados y no debe esperarse generalización fuera de ese dominio.
- Riesgo de alucinación alto fuera del dominio de entrenamiento; incluso dentro de él, el modelo es un prototipo de investigación.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se documentan sesgos específicos, pero el dataset TinyStories puede reflejar sesgos de género, cultura y estilo propios de cuentos infantiles generados sintéticamente.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está pensado ni validado para producción.
- El resultado de perplejidad (9,42) está marcado como no verificado en el `model-index`; conviene reproducirlo antes de citarlo.
- Al ser una arquitectura no-transformer, las herramientas estándar de despliegue (vLLM, llama.cpp, Ollama, TGI) no son directamente compatibles; requiere código propio del repositorio del autor.
- No se especifican longitud de contexto, número de parámetros totales ni opciones de cuantización, lo que dificulta planificar despliegues.
- El modelo tiene 78 descargas y 0 likes: es un artefacto de investigación con poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-attention
- Paper (Semantic Simulation): https://doi.org/10.5281/zenodo.19712427
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Código del modelo: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/parf/model_fock_attention.py
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
