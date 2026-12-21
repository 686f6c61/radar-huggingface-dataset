# dimitarpg13/semsimula-splm-multixi-structured-vtheta

## Resumen

`semsimula-splm-multixi-structured-vtheta` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del marco Semantic Simulation (SemSimula). No es un transformer: se trata de un SPLM (Scalar Potential Language Model), un modelo de lenguaje conservativo que sustituye la atención y el MLP clásico por un potencial escalar V_theta del que se deriva una fuerza conservativa que impulsa la evolución del estado oculto mediante pasos de Euler amortiguados. En esta variante concreta, el potencial se modela como una mezcla de K=8 pozos cuadráticos diagonales (SQ3), lo que permite calcular gradientes analíticos cerrados sin autograd y expone directamente los centros atractores como parámetros legibles.

El modelo tiene 17.335.568 parámetros totales, dimensión oculta de 256, 8 pasos de integración y 4 canales Xi (EMA causal). Está entrenado sobre TinyStories en inglés y alcanza una perplejidad de validación de 13,33 (configuración SQ3 K=8), frente a 11,51 del baseline con MLP. Su relevancia es fundamentalmente investigadora: demuestra que un modelo sin atención, con memoria constante en inferencia y geometría interpretable (cuencas de atracción semánticas), puede generar texto coherente en un dominio restringido, a costa de un techo de expresividad medible.

Se publica bajo licencia CC-BY-4.0, con pesos en PyTorch (tamaño de repo 0,2 GB) y pipeline de text-generation. No está pensado para producción generalista, sino para estudiar dinámicas conservativas, interpretabilidad de atractores y alternativas no-transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPLM (Scalar Potential Language Model) no-transformer, sin atención, con potencial escalar estructurado SQ3 (mezcla de K=8 pozos cuadráticos diagonales) y gradiente analítico |
| Parametros totales | 17.335.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,2 GB) |

Parámetros internos adicionales declarados en la model card: dimensión oculta d=256, L=8 pasos de integración, K_mix=8 componentes de mezcla, temperatura tau=1,0, K_xi=4 canales Xi, dimensión de entrada de V_theta de 1280 ((K_xi+1)*d), 4.207.625 parámetros en V_theta, modelo de masa logfreq congelado, amortiguación gamma=0,30 (valor almacenado) y lambda_V=0,01 como regularización de salida.

## Arquitectura y entrenamiento

El modelo procesa tokens mediante embeddings con codificación posicional y, a continuación, ejecuta L=8 pasos de integración dinámica. En cada paso se calculan K_xi=4 canales Xi mediante EMA causal sobre el estado oculto, se aplanan junto con h para formar una entrada de 1280 dimensiones a V_theta, y se evalúa un potencial escalar definido como V = -tau * logsumexp_k(-E_k/tau + log pi_k) sobre K_mix=8 pozos cuadráticos diagonales E_k = 0,5 * a_k(xi)^T (h - mu_k(xi))^2. La fuerza conservativa f = -grad_h V se obtiene en forma cerrada, sin `torch.autograd.grad`, lo que elimina el grafo de segundo orden y acelera la evaluación de la fuerza aproximadamente 2x. El estado se actualiza con un paso de Euler amortiguado (v += dt*f/m; v /= (1 + dt*gamma); h += dt*v) seguido de LayerNorm, y los logits se calculan con embeddings atados (h @ E^T).

El entrenamiento se realiza sobre el dataset roneneldan/TinyStories (inglés), orientado a historias cortas infantiles. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; esos datos no están disponibles. La innovación técnica principal es la sustitución del MLP de V_theta por una mezcla de pozos cuadráticos que hace interpretables los centros atractores mu_k(xi) directamente desde los parámetros, sin extracción por descenso de gradiente, y que produce una estructura de cuencas con especialización semántica observable (aperturas de historia, diálogo familiar, puntuación entre comillas y palabras funcionales). El coste es un techo de expresividad: 13,33 PPL frente a 11,51 del baseline MLP (5,5% de exceso de entropía cruzada).

## Capacidades

- Generación de texto en inglés sobre dominio TinyStories (historias cortas, vocabulario sencillo).
- Inferencia con memoria constante, al no emplear atención sobre la secuencia.
- Gradiente analítico de la fuerza conservativa, con evaluación aproximadamente 2x más rápida que la variante con autograd.
- Interpretabilidad nativa: 8 centros atractores legibles desde los parámetros y estructura de cuencas de atracción analizable sin coste adicional.
- Modelado de dinámica física: integración con pasos de Euler amortiguados, modelo de masa basado en logfreq congelado y geometría riemanniana (geodésicas) como parte del marco.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Investigación en modelos de lenguaje no-transformer: el modelo sirve como banco de pruebas para estudiar si dinámicas conservativas con potencial escalar pueden sustituir a la atención en tareas de generación, comparando directamente contra el baseline MLP de la misma familia.
- Análisis de interpretabilidad de atractores: al exponer los 8 centros mu_k(xi) como parámetros, permite inspeccionar qué regiones semánticas ha aprendido el modelo (aperturas, diálogos, puntuación, palabras funcionales) sin ejecutar extracción por gradiente, lo que facilita estudios de especialización de cuencas.
- Generación de historias cortas infantiles en inglés: dado su entrenamiento en TinyStories, puede producir narrativas simples y coherentes en ese dominio restringido, útil para prototipos educativos o de demostración.
- Evaluación de eficiencia de inferencia sin atención: su memoria constante en inferencia lo hace adecuado para experimentos sobre despliegue en entornos con presupuesto de memoria fijo, comparando latencia y huella frente a transformers pequeños.
- Estudio de geometría del espacio latente: las geodésicas riemannianas y el campo de fuerzas permiten analizar trayectorias de estado y estabilidad de cuencas, aplicable a investigación en teoría de representaciones.
- Docencia y divulgación: como ejemplo didáctico de modelo de lenguaje basado en energía con gradiente analítico, resulta útil para explicar alternativas a la arquitectura transformer con un modelo pequeño (17,3 M de parámetros) y un repo de 0,2 GB.
- Comparación controlada de expresividad: sirve para cuantificar el coste de imponer estructura cuadrática en V_theta (13,33 vs 11,51 PPL), un caso de estudio reproducible sobre el compromiso entre interpretabilidad y rendimiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| TinyStories (validation) | Perplexity (SQ3 K=8) | 13,33 | Resultado declarado por el autor (verified: false) |
| TinyStories (validation) | Perplexity (baseline MLP V_theta) | 11,51 | Referencia de la model card para el baseline Multi-Xi SPLM |

El autor indica que la diferencia de 13,33 frente a 11,51 supone un 5,5% de exceso de entropía cruzada, atribuido al techo de expresividad de los pozos gaussianos/cuadráticos frente a un MLP sin restricciones. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 17,3 M de parámetros y repo de 0,2 GB, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras de VRAM.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, por el tamaño de parámetros (17,3 M) y el repo de 0,2 GB, aunque no se especifica el modelo mínimo.
- Opciones de despliegue: la librería declarada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponibles; la model card solo afirma una aceleración aproximada de 2x en la evaluación de la fuerza respecto a la variante con autograd.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (TinyStories val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-splm-multixi-structured-vtheta (este) | 17.335.568 | No disponible | 13,33 (SQ3 K=8) | CC-BY-4.0 | Hugging Face (82 descargas) |
| semsimula-splm-multixi (baseline MLP) | No disponible | No disponible | 11,51 | No disponible | Hugging Face |
| Otros modelos de la familia SPLM | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al baseline MLP de la misma familia, que ofrece mejor perplejidad (11,51 frente a 13,33) a cambio de menor interpretabilidad y evaluación de fuerza más lenta. No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Techo de expresividad: la restricción a pozos cuadráticos diagonales eleva la perplejidad un 5,5% respecto al baseline MLP (13,33 vs 11,51), lo que limita la calidad de generación frente a arquitecturas más expresivas.
- Dominio muy restringido: entrenado solo en TinyStories en inglés; no se espera buen rendimiento fuera de historias cortas infantiles.
- Idioma: únicamente inglés; no hay soporte multilingüe declarado.
- Longitud de contexto: no disponible; al ser un modelo sin atención con memoria constante, la gestión de dependencias largas no está documentada.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; en un modelo de 17,3 M de parámetros entrenado en cuentos, la generación de hechos fiables no está garantizada.
- Sesgos: no se documentan análisis de sesgos; el dataset TinyStories puede introducir sesgos propios de su corpus.
- Ambigüedad en la amortiguación efectiva: la model card advierte de que el valor efectivo de gamma (~0,033 atribuido a LayerNorm) no se ha medido en este checkpoint y que el valor almacenado es 0,30; las lecturas de energía cinética no equivalen a un coeficiente de fricción.
- Estado de verificación: el resultado de perplejidad figura con `verified: false`, es decir, declarado por el autor y no verificado de forma independiente.
- Licencia: CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales ni garantías.
- Madurez: modelo de investigación con 82 descargas y 0 likes; no hay evidencia de uso en producción ni de soporte activo.
- Despliegue: al ser no-transformer, las herramientas estándar de serving (vLLM, TGI, llama.cpp) probablemente no lo soporten sin adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-splm-multixi-structured-vtheta
- Baseline MLP Multi-Xi SPLM: https://huggingface.co/dimitarpg13/semsimula-splm-multixi
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Notas sobre LayerNorm y lecturas reconciliadas (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/layernorm/Earlier_Readings_Reconciled.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
