# At1uri/hyperbolic-poincare-manifold-engine

## Resumen

El modelo `At1uri/hyperbolic-poincare-manifold-engine` es un motor de geometría hiperbólica y red neuronal hiperbólica (HNN) desarrollado por Ramprasad Atluri (usuario `At1uri`). No es un modelo de lenguaje generativo, sino un artefacto de investigación que implementa cálculo girovectorial de Möbius exacto, retracciones exponenciales y logarítmicas en el espacio tangente, distancias geodésicas e isometrías sobre el hiperboloide de Lorentz. Su propósito es servir como base matemática y de pesos preentrenados para tareas de aprendizaje geométrico profundo, especialmente la incrustación jerárquica de grafos y árboles en el espacio hiperbólico.

La arquitectura se construye sobre la bola abierta de Poincaré de dimensión 8 ($\mathbb{D}_c^8$) con curvatura constante negativa $c = 1.0$ ($\kappa = -1.0$). El componente neural es un MLP girovectorial de Möbius de 2 capas con topología `8 -> 8 -> 8`, entrenado para incrustar una jerarquía binaria de profundidad 4 (31 nodos). Con solo 393 parámetros totales, es un artefacto de escala muy reducida, orientado a validación numérica de operadores geométricos más que a despliegue en producción.

Su relevancia actual reside en la creciente adopción de representaciones hiperbólicas para datos con estructura jerárquica (grafos, taxonomías, ontologías), donde los embeddings euclídeos sufren distorsión al crecer la profundidad del árbol. El modelo declara errores numéricos de redondeo en el rango de $10^{-16}$ a $10^{-15}$, lo que sugiere estabilidad en las operaciones de mapa exponencial/logarítmico y traslación de Möbius.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal hiperbólica (HNN) sobre bola de Poincaré; MLP girovectorial de Möbius, 2 capas `8 -> 8 -> 8` |
| Parámetros totales | 393 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica; no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` |
| Dimensión de la variedad | 8 ($\mathbb{D}_c^8$) |
| Curvatura | $c = 1.0$, $\kappa = -1.0$ |
| Topología incrustada | Jerarquía binaria de profundidad 4 (31 nodos) |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo implementa geometría hiperbólica de curvatura seccional constante negativa sobre la bola abierta de Poincaré $\mathbb{D}_c^n = \{x \in \mathbb{R}^n : c\|x\|^2 < 1\}$, con métrica $g_x^{\mathbb{D}} = (\lambda_x^c)^2 g^{\mathbb{E}}$ y factor conforme $\lambda_x^c = 2 / (1 - c\|x\|^2)$. Las operaciones clave son la distancia geodésica de Poincaré, la suma de Möbius $\oplus_c$, la multiplicación matricial girovectorial $M \otimes_c x = \exp_0^c(M \log_0^c(x))$ y las proyecciones isométricas al hiperboloide de Lorentz. El componente neural es un MLP de dos capas que opera enteramente en el espacio tangente mediante retracciones exponenciales y logarítmicas, lo que permite aplicar operaciones lineales euclídeas y devolver los resultados a la variedad.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de artefacto). La model card menciona un benchmark propio, `At1uri/hyperbolic-hierarchical-benchmarks`, sobre el que se reportan errores numéricos de redondeo. La innovación técnica destacable es la implementación exacta del cálculo girovectorial de Möbius con verificación de isometría y de la restricción de Lorentz, con errores declarados por debajo de $10^{-6}$ en el peor caso.

## Capacidades

- Cálculo de distancias geodésicas de Poincaré entre puntos de la variedad.
- Suma de Möbius y multiplicación matricial girovectorial (capas lineales hiperbólicas).
- Mapas exponenciales y logarítmicos en el espacio tangente con error de ida y vuelta declarado inferior a $10^{-10}$.
- Proyecciones isométricas al hiperboloide de Lorentz con error de restricción inferior a $10^{-6}$.
- Incrustación de jerarquías y árboles (topología binaria de profundidad 4, 31 nodos) en espacio hiperbólico.
- Forward pass de un MLP hiperbólico de 2 capas sobre embeddings de nodos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Incrustación de taxonomías y ontologías: el motor permite representar jerarquías (categorías de producto, linajes, árboles de clasificación) en la bola de Poincaré, donde la distancia geodésica refleja la profundidad jerárquica sin la distorsión que sufren los embeddings euclídeos.
- Aprendizaje de representaciones de grafos: sirve como capa base para modelos de graph machine learning que necesitan operaciones lineales sobre variedades curvas, gracias a la multiplicación girovectorial implementada.
- Validación numérica de operadores geométricos: investigadores pueden usar el artefacto como referencia para comprobar la corrección de sus propias implementaciones de mapas exponenciales/logarítmicos y de la suma de Möbius, dados los errores declarados en el rango de $10^{-16}$.
- Prototipado de modelos jerárquicos en investigación: con 393 parámetros y formato safetensors, es adecuado para experimentos rápidos de incrustación de árboles pequeños antes de escalar a arquitecturas mayores.
- Base para sistemas de recomendación jerárquicos: la representación hiperbólica captura relaciones de contención (categoría-subcategoría) útiles para organizar catálogos y medir similitud entre ítems con estructura arbórea.
- Docencia y divulgación de geometría diferencial aplicada: el código y los pesos permiten ilustrar de forma ejecutable conceptos como curvatura negativa, geodésicas y girovectores en un entorno Python con safetensors.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre el dataset `At1uri/hyperbolic-hierarchical-benchmarks`, tarea de regresión tabular "Hyperbolic Geodesic Distance & Hierarchy Embedding":

| Métrica | Tipo | Valor | Verificado |
|---|---|---|---|
| Error de ida y vuelta exp/log | MAE | 1.11e-16 | No |
| Error de isometría en traslación de Möbius | MAE | 1.33e-15 | No |
| Error de norma de Minkowski (Lorentz) | MAE | 7.11e-15 | No |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los pesos ocupan prácticamente nada (393 parámetros en safetensors, repo de 0.0 GB).
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente. Funciona en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) sin aprovechamiento relevante.
- Cabe en cualquier GPU consumer y en entornos sin GPU (Raspberry Pi, portátiles básicos).
- Opciones de despliegue: carga directa con `safetensors` y Python; no aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de operaciones sobre 393 parámetros y vectores de dimensión 8, la latencia es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Dimensión | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| At1uri/hyperbolic-poincare-manifold-engine | HNN / motor geométrico | 393 | 8 | no aplica | MIT | Hugging Face |
| Otros modelos de embeddings hiperbólicos (p. ej. implementaciones de Poincaré embeddings) | Embeddings geométricos | no disponible | variable | no aplica | variable | no disponible |
| Modelos de lenguaje de propósito general | LLM | miles de millones | no aplica | miles de tokens | variable | no disponible |

No se dispone de información sobre modelos comparables directos en la documentación proporcionada; la comparativa con alternativas concretas de la misma categoría (motores HNN o librerías de geometría hiperbólica como Geoopt o HyboNet) no está disponible en los datos facilitados.

## Limitaciones y advertencias

- Escala extremadamente reducida (393 parámetros, dimensión 8): no es adecuado para tareas de producción a gran escala ni para incrustar grafos con miles de nodos sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos escenarios es inapropiado.
- Los benchmarks declarados no están verificados (`verified: false`) y proceden del propio autor; deben tomarse como indicativos y no como validación independiente.
- El benchmark se limita a una jerarquía binaria de 31 nodos; el comportamiento en jerarquías más profundas o con ramificación irregular no está documentado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de extrapolación indebida si se usa fuera del dominio geométrico para el que fue diseñado.
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgo, aunque al no tratar datos humanos el riesgo típico es bajo.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- La model card no documenta el proceso de entrenamiento (datos, épocas, optimizador), lo que dificulta la reproducibilidad.
- Fecha de creación declarada en 2026-12-01, posterior a la fecha actual de consulta; conviene verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/hyperbolic-poincare-manifold-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/hyperbolic-hierarchical-benchmarks
- Perfil del autor: https://huggingface.co/At1uri
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
