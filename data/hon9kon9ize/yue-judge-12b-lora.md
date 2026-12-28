# hon9kon9ize/yue-judge-12b-lora

## Resumen

yue-judge-1 es un adaptador LoRA (rango 16, 65,6 M de parámetros entrenables) sobre google/gemma-4-12B-it, desarrollado por la comunidad hon9kon9ize, que convierte el modelo base en un clasificador de decisiones probabilístico para cantonés escrito de Hong Kong. En lugar de generar texto libre, recibe un estado (mensaje, reseña, consulta), una pregunta y entre 2 y 26 opciones, y devuelve en una única pasada forward una distribución de probabilidad calibrada sobre las letras de las opciones. El problema que resuelve es la sobreconfianza del modelo base: sus salidas crudas rondan el 100 % de confianza casi siempre, mientras el adaptador está entrenado para expresar la incertidumbre real y permitir que una aplicación decida cuándo escalar a revisión humana.

El modelo está especializado en cantonés de Hong Kong, incluido texto mixto con inglés, y mantiene resultados razonables en chino tradicional e inglés. Su relevancia radica en la combinación de tres factores: una ventana de 1.024 tokens suficiente para tráfico de triaje, un formato de salida aprovechable por sistemas de enrutado (probabilidades en lugar de texto), y una licencia Apache 2.0 heredada del base. El repo pesa 0,3 GB y requiere cargar el modelo base completo (unos 26 GB en bf16) para ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 16, α 32) sobre transformer decoder google/gemma-4-12B-it, en proyecciones de atención y MLP del modelo de lenguaje |
| Parametros totales | 12B (placeholder de Gemma 4 12B; el adaptador añade 65,6 M entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrada total: estado + pregunta + 2–26 opciones) |
| Tipos de cuantizacion | no disponible (el quickstart usa bf16) |
| Idiomas soportados | yue (cantonés), zh (chino tradicional), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA con rango 16 y α 32 aplicado a todas las proyecciones de atención y MLP del modelo de lenguaje de Gemma 4 12B-it. La salida no se genera token a token: se lee de los logits de siguiente token correspondientes a las letras de las opciones, lo que produce una distribución normalizada sobre las alternativas en una sola pasada forward. Hay tres modos de pregunta: `choice` (elegir una opción), `noul` (sí/no, etiquetado en la model card como "noul" para yes/no) y `score` (un nivel en una escala de 2 a 10 puntos).

El entrenamiento consistió en un SFT del adaptador sobre ítems de decisión curados en cantonés con objetivos suaves: cada ítem lleva la cuota de votos de varios jueces de IA (no personas) y la pérdida ajusta la distribución del modelo sobre las opciones a esa cuota. El mix incluye ítems de decisión en chino tradicional e inglés, ítems de prompt injection y sin contenido (para que ignore instrucciones dentro del texto y se mantenga uniforme ante texto vacío) y pares de permutación de orden de opciones (para que la respuesta no dependa de la posición). La calibración usa las probabilidades crudas por defecto. El entrenamiento se ejecutó en TPU v6e de Google Cloud (runs tempranos) y en una NVIDIA GB10 local (adaptador final). Las etapas posteriores al SFT probadas (objetivos tipo RL con recompensas de regla de puntuación propia y una etapa de consistencia sin etiquetas) no superaron a este adaptador en datos held-out y no se publican.

## Capacidades

- Clasificación de texto en formato de decisión: `choice` (elegir una entre 2–26 opciones), `noul` (sí/no) y `score` (escala de 2 a 10 niveles).
- Salida probabilística calibrada por opción (no solo la etiqueta top), pensada para sistemas que consumen la incertidumbre.
- Detección de sarcasmo, sentimiento e intención en cantonés de Hong Kong.
- Evaluación de textos contra reglas o afirmaciones: cumplimiento de política, soporte de una afirmación por un pasaje (NLI).
- Juicio de contenido cantonés: naturalidad, registro, uso de Hong Kong frente a China continental, conocimiento local, scams y toxicidad.
- Invariancia al orden de opciones (entrenado con pares permutados) y resistencia a prompt injection en el texto de entrada.
- Multilingüe limitado: cantonés (incluido texto mixto con inglés), chino tradicional e inglés.
- Indicador auxiliar `label_mass`: proporción de probabilidad de siguiente token sobre las letras de las opciones; por debajo de ~0,9 la entrada se aleja del formato de entrenamiento.
- No soporta generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Enrutado y triaje de mensajes en cantonés: clasificar intención, tema o urgencia de consultas entrantes eligiendo una opción entre un conjunto cerrado, usando la probabilidad top para decidir si se escalada a un agente humano.
- Verificación de cumplimiento de política en respuestas de soporte: preguntar «¿la respuesta sigue la regla indicada?» como sí/no y usar P(yes) para filtrar borradores antes de enviarlos.
- Detección de sarcasmo y sentimiento en reseñas y comentarios de Hong Kong: distinguir sentimiento real frente al literal con probabilidad por opción, útil para análisis de reputación.
- Evaluación de NLI en inglés: comprobar si un pasaje respalda una afirmación, con probabilidades calibradas para priorizar cola de revisión (rendimiento cercano al base en el set con votos humanos).
- Sonda de conocimiento local de Hong Kong: verificar en ítems de opción múltiple en ambos órdenes el conocimiento de marcas, lugares, jerga y usos locales.
- Detección de scams y toxicidad como scorer barato calibrado dentro de un pipeline más amplio, donde la probabilidad se usa para arbitrar entre filtros y revisión humana.
- Cálculo de score de urgencia en mantenimiento o soporte (escala de 2 a 10 niveles) para priorizar tickets en cantonés.

## Benchmarks y rendimiento

| Conjunto de evaluación | n | Precisión modelo [IC 95 %] | Precisión base | Δ precisión [IC 95 %] | NLL modelo | NLL base |
|---|---|---|---|---|---|---|
| Decisiones en cantonés, test | 359 | 0,847 [0,808, 0,886] | 0,822 | +2,5 pp [−1,4, +6,1] | 0,602 | 0,643 |
| Decisiones en cantonés, tipos de tarea held-out | 174 | 0,902 [0,856, 0,943] | 0,851 | +5,2 pp [+0,6, +9,8] | 0,502 | 0,557 |
| Decisiones en cantonés, test v2 | 584 | 0,896 [0,872, 0,920] | 0,848 | +4,8 pp [+2,2, +7,4] | 0,525 | 0,618 |
| Decisiones en cantonés, test v2 (ampliado) | 799 | 0,916 [0,896, 0,935] | 0,867 | +4,9 pp [+2,6, +7,3] | 0,478 | 0,599 |
| Decisiones en cantonés, subconjunto difícil | 174 | 0,937 [0,897, 0,971] | 0,856 | +8,0 pp [+3,4, +12,6] | 0,449 | 0,566 |
| Decisiones en inglés | 749 | 0,765 [0,734, 0,796] | 0,728 | +3,7 pp [+1,6, +6,1] | 0,640 | 0,705 |
| NLI en inglés (100 votos humanos por ítem) | 600 | 0,712 [0,677, 0,747] | 0,718 | −0,7 pp [−3,8, +2,5] | 0,935 | 0,950 |
| Sonda de conocimiento de Hong Kong (ambos órdenes) | 558 | 0,919 | 0,896 | no disponible | no disponible | no disponible |

La precisión se define como que la opción top coincida con el voto mayoritario; los IC 95 % proceden de bootstrap pareado sobre ítems. El NLL es negativo log-verosímil suave frente a las cuotas de voto, con temperatura ajustada por NLL en el split de calibración, tanto para el modelo como para el base. Todos los conjuntos son held-out; un solo seed de entrenamiento.

## Requisitos de hardware

- VRAM estimada: ~26 GB en bf16 para el adaptador junto con el modelo base (según el quickstart de la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) queda justo y no garantiza los 26 GB en bf16; cuantización del base no documentada.
- Despliegue: transformers ≥5.19 con peft ≥0.21, torch y accelerate; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~200 ms por pregunta en una sola GPU con batch 1 (una pasada forward).
- Throughput: no disponible.
- El adaptador pesa 0,3 GB en el repo; el coste de memoria lo domina el base de 12B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yue-judge-1 (este) | 12B base + 65,6 M LoRA | 1.024 tokens | Decisión calibrada en cantonés zh/en | Apache 2.0 | Hugging Face, repo PEFT |
| google/gemma-4-12B-it (base) | 12B | no disponible | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Alternativas comparables de decisión/calibración en cantonés | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al base, el adaptador mejora la precisión entre 2,5 y 8,0 puntos porcentuales en los conjuntos de cantonés y reduce el NLL en todos los conjuntos evaluados, con un rendimiento prácticamente igual en NLI en inglés (−0,7 pp, dentro del intervalo). No se han identificado en la información disponible otros adaptadores de decisión calibrada para cantonés con los que comparar.

## Limitaciones y advertencias

- El formato de prompt es crítico: `yue_judge.py` construye el prompt exacto de entrenamiento y la lectura de logits depende de él; escribir un prompt propio degrada las probabilidades.
- Si `label_mass` baja de ~0,9 la entrada está lejos del formato de entrenamiento y las probabilidades no son fiables.
- Entrada limitada a 1.024 tokens en total (estado + pregunta + opciones), lo que excluye documentos largos.
- Las etiquetas de entrenamiento proceden de votos de jueces de IA, no de anotadores humanos, con el sesgo que ello conlleva.
- Rendimiento en NLI en inglés igual o ligeramente inferior al base; la ganancia principal está en cantonés.
- No está destinado a generación de texto ni a preguntas abiertas sin opciones.
- No debe usarse para decisiones de alto impacto sobre personas sin revisión humana, ni como único filtro de seguridad frente a usuarios.
- Licencia Apache 2.0 en el adaptador y en el base; verificar los términos del base de Gemma para uso comercial si se redistribuye.
- Un solo seed de entrenamiento: los intervalos de confianza reflejan incertidumbre estadística pero no variabilidad entre seeds.
- El repo tiene 35 descargas y 1 like: validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hon9kon9ize/yue-judge-1
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Perfil del autor: https://huggingface.co/hon9kon9ize
- Paper, blog, repositorio y demo: no disponible en la información suministrada.
