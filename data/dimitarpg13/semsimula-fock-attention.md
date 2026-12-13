# dimitarpg13/semsimula-fock-attention

## Resumen
semsimula-fock-attention es un modelo de lenguaje autoregresivo de investigación desarrollado por Dimitar P. Gueorguiev (investigador independiente) dentro del marco Semantic Simulation. No es un transformer: implementa una dinámica de integración tipo Stormer-Verlet amortiguada sobre un potencial escalar aprendido, con un término adicional de fuerza de intercambio inspirado en el diagrama de Feynman de intercambio de fotón virtual, donde cada token emite una clave y una carga y absorbe mediante una query. El modelo se presenta como variante "con MLP V_theta" y corresponde al límite de intercambio instantáneo del mecanismo Fock.

El modelo resuelve un problema de investigación: explorar alternativas no transformer a la generación de texto mediante mecánica lagrangiana y modelos basados en energía, manteniendo un coste computacional O(T^2) en el término de intercambio. Está entrenado exclusivamente con el dataset TinyStories, por lo que su ámbito real es la generación de texto narrativo simple en inglés, no el uso generalista.

Su relevancia es académica: sirve como banco de pruebas reproducible para comparar mecanismos de atención físicamente inspirados frente a attention estándar en un régimen de datos controlado. El autor declara 9,42 de perplejidad en validación de TinyStories, con un tamaño de repositorio de 0,1 GB y licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo con dinámica de Stormer-Verlet amortiguada, potencial escalar V_theta (MLP) y fuerza de intercambio directa tipo Fock |
| Parámetros totales | no disponible (la model card solo detalla dimensión oculta 256, 8 pasos de integración, MLP de 3 capas y 4 cabezas de intercambio con d_k=32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura sustituye el bloque de self-attention por una integración física en L=8 pasos. En cada paso se calculan K=4 canales de media móvil exponencial causal (xi), un potencial de un cuerpo V_theta implementado como MLP de 3 capas, un potencial de pares disperso V_phi con enrutamiento top-k=8, y la fuerza conservativa como gradiente negativo de ambos potenciales mediante autograd. Sobre esa dinámica se aplica un paso de Stormer-Verlet amortiguado con parámetro gamma y, a continuación, la fuerza de intercambio no conservativa: q_i = W_Q h_t, k_j = W_K h_s, v_j = W_V h_s, alpha_ij = softmax_j(q_i·k_j/sqrt(d_k)) con máscara causal y F_i = suma_j alpha_ij·v_j, inyectada como h += (dt^2/m)·tanh(s_ex)·F_i. El factor aprendido tanh(s_ex) converge a aproximadamente -0,32, lo que hace que la fuerza de intercambio sea repulsiva y separe los tokens en el espacio de estados ocultos. La salida usa embeddings atados (logits = h @ E^T) y LayerNorm tras cada paso.

El entrenamiento se realiza sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de cuentos infantiles sintéticos en inglés, sin que la información disponible detalle el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La model card menciona correcciones de comparaciones previas afectadas por checkpoints con fuga de datos, y atribuye la mayor parte de la diferencia de perplejidad a la forma del potencial de un cuerpo (V_theta) más que al mecanismo de intercambio. No se documentan innovaciones como decodificación especulativa ni attention lineal.

## Capacidades
- Generación de texto autoregresiva en inglés, orientada a narrativa simple estilo TinyStories.
- Modelado de lenguaje a nivel de token con perplejidad baja en su dominio de entrenamiento.
- Razonamiento multi-paso implícito mediante los 8 pasos de integración de la dinámica interna.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de razonamiento físico inspirado (integración lagrangiana y fuerza de intercambio), sin vision ni audio.
- No se documentan capacidades de código ni de matemáticas.

## Casos de uso
- Investigación en arquitecturas no transformer: el modelo sirve como referencia reproducible para estudiar si la dinámica lagrangiana amortiguada puede competir con attention estándar en un corpus controlado como TinyStories.
- Generación de cuentos infantiles sintéticos: dado su entrenamiento en TinyStories, puede producir narrativas cortas y coherentes en inglés con vocabulario simple, útil para aumentar datos de entrenamiento de modelos pequeños.
- Estudio de modelos basados en energía: permite analizar cómo el potencial escalar V_theta y el término de pares V_phi moldean la distribución de estados ocultos, con la fuerza de intercambio repulsiva como variable experimental.
- Reproducción de experimentos de física informada: el código fuente publicado permite replicar la integración de Stormer-Verlet y comparar el límite de intercambio instantáneo con la variante basada en registros persistentes.
- Docencia y divulgación: ilustra de forma concreta la conexión entre diagramas de Feynman, mecánica lagrangiana y modelos de lenguaje, adecuado para seminarios técnicos.
- Benchmark de eficiencia en hardware modesto: con 0,1 GB de repositorio y dimensión oculta 256, es viable ejecutarlo en CPU o GPU de gama baja para pruebas de concepto, aunque no se documenta latencia ni throughput.

## Benchmarks y rendimiento

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| semsimula-fock-attention | TinyStories | validation | Perplejidad | 9,42 |
| Fock-PARFLM v2.1 (corregido, sin fuga) | TinyStories | validation | Perplejidad | 9,70 |
| Familia SPLM, mejor variante (V_theta gaussiana anisotrópica condicionada por profundidad) | TinyStories | validation | Perplejidad | 9,04 |

Los resultados proceden del model-index declarado por el autor y no están verificados de forma independiente (verified: false). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño que probablemente quepa en menos de 2 GB en precisión completa, aunque no se confirma.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente, sin datos oficiales.
- ¿Cabe en GPU consumer? Muy probablemente sí, dado el tamaño del repositorio, pero no está documentado.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que esos motores lo soporten sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad TinyStories | Licencia |
|---|---|---|---|---|---|
| semsimula-fock-attention | No transformer, dinámica lagrangiana con fuerza de intercambio | no disponible | no disponible | 9,42 | CC-BY-4.0 |
| Fock-PARFLM v2.1 | No transformer, mecanismo Fock con registros persistentes | no disponible | no disponible | 9,70 | no disponible |
| SPLM con V_theta gaussiana anisotrópica | No transformer, potencial de un cuerpo condicionado por profundidad | no disponible | no disponible | 9,04 | no disponible |

No se dispone de comparación con transformers estándar del mismo tamaño entrenados en TinyStories en la información proporcionada.

## Limitaciones y advertencias
- Modelo de investigación: no está pensado para producción ni para uso generalista; su dominio es TinyStories y el inglés.
- Sesgos conocidos: no documentados, pero el corpus TinyStories es sintético y de estilo infantil, lo que limita la diversidad léxica y temática.
- Riesgo de alucinación: alto fuera de su distribución; no se han evaluado métricas de fidelidad.
- Limitaciones de contexto e idioma: solo inglés y sin longitud de contexto publicada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías y su aplicabilidad comercial es dudosa por el dominio restringido.
- Caveat de producción: la fuerza de intercambio es no conservativa y el factor aprendido es repulsivo (tanh(s_ex) ≈ -0,32), lo que puede producir dinámicas inestables fuera del régimen de entrenamiento; no hay datos de robustez.
- Los resultados de perplejidad son declarados por el autor y no verificados de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-attention
- Paper (Semantic Simulation): https://doi.org/10.5281/zenodo.19712427
- Repositorio: https://github.com/dimitarpg13/semsimula-paper
- Código del modelo: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/parf/model_fock_attention.py
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia: https://creativecommons.org/licenses/by/4.0/
