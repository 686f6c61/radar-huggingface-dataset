# bdauzats/minicpm5-2b-decision-mlx-4bit

## Resumen

jul-decision-minicpm5-2b (MLX, 4 bits) es un modelo de decisión derivado de openbmb/MiniCPM5-2B, publicado por el usuario bdauzats bajo el paraguas del proyecto jul. No es un modelo generativo: recibe un texto de estado y un conjunto de preguntas tipadas (Choice con opciones, Noul como sí/no y Score sobre una escala) y devuelve una probabilidad por opción en un único forward pass, sin producir texto. Sobre el modelo base se ha fusionado un LoRA de rango 16 y se ha añadido una cabeza pointer de dimensión 256, y el conjunto se ha convertido a MLX y cuantizado a 4 bits con group size 64, lo que deja los pesos en aproximadamente 1,4 GB para Apple Silicon.

La relevancia de esta versión (v2) está en el cambio de datos de entrenamiento: la v1 se entrenó con mezclas parcialmente sintéticas, mientras que la v2 usa unas 30.000 decisiones tipadas con textos escritos por personas y etiquetadas por los anotadores originales de cada dataset, en inglés y francés (30% francés), más un 20% de filas generadas y 1.500 puntuaciones de sentimiento adicionales, todo decontaminado contra los conjuntos de evaluación mediante filtros de 8-gramas y de embeddings.

El modelo está pensado para integrarse en jul, una librería de decisiones locales tipadas con interfaz similar al SDK de TypeSafe (Jev). La configuración de entrada, la lectura de salida, la cabeza pointer, su temperatura y el enrutado por tipo viven en un `decision.json` junto a los pesos, de modo que jul no necesita código específico para este modelo. Los pesos sin cuantizar en PyTorch están en usejul/jul-decision-minicpm5-2b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (MiniCPM5-2B) con LoRA r=16 fusionado y cabeza pointer de dimension 256 |
| Parametros totales | 2.516.756.480 (2,52 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (version MLX); pesos PyTorch sin cuantizar en el repo base |
| Idiomas soportados | Ingles y frances (la model card declara en y fr; los tags de Hugging Face solo listan en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); pesos PyTorch en el repo usejul/jul-decision-minicpm5-2b |
| Modelo base | openbmb/MiniCPM5-2B (revision 12a3808a) |
| Tamano del repo | 4,3 GB |
| Tarea | text-classification / decision model (no generativo) |
| Temperatura calibrada | 1,26 (ajustada sobre filas de validacion) |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-2B, un transformer decoder de 2,52 mil millones de parametros, y le superpone un LoRA de rango 16 sobre todas las proyecciones de atencion y MLP, mas una cabeza pointer de dimension 256 que lee directamente las representaciones para producir distribuciones de probabilidad sobre opciones. No genera tokens: en un solo forward pass calcula una probabilidad por cada opcion de una pregunta Choice, la probabilidad de si/no en Noul y una lectura escalar en Score. La implementacion sigue la arquitectura y el codigo de entrenamiento de Kev (Jared Palmer, Apache-2.0).

El entrenamiento de la v2 usa aproximadamente 30.000 decisiones tipadas con textos escritos por personas y etiquetadas por los anotadores de los datasets originales, de fuentes con uso comercial permitido, en ingles y frances (30% frances), mas un 20% de filas generadas (trampas de emocion, comparaciones de fechas, composiciones) y 1.500 puntuaciones de sentimiento extra. El conjunto se decontamino contra los conjuntos de evaluacion con filtros de 8-gramas y de embeddings. Hiperparametros: learning rate 5e-5, batch 8, una epoca, opciones rebarajadas en cada pasada y pares de tipo "ninguna de las anteriores". La temperatura 1,26 se ajusto sobre filas de validacion.

Una innovacion destacable es el enrutado por tipo: la cabeza pointer lee mejor Choice y Noul que la lectura vectorial de los mismos pesos, pero peor Score (rara vez elige un extremo de la escala). Por eso `decision.json` declara `"routing": {"types": ["score"]}` y jul usa para Score una lectura vectorial ajustada sobre estos pesos. Esto requiere una version de jul con enrutado por tipo (fusionada en main, pendiente de release); una jul anterior lee Score con la cabeza pointer. Frente a los pesos PyTorch sin cuantizar, en 40 preguntas de validacion solo difiere 1 respuesta y la mediana de la diferencia de probabilidad es 0,002: la cuantizacion a 4 bits solo altera empates muy cercanos.

## Capacidades

- Clasificacion de texto en formato de decision tipada: preguntas Choice con un conjunto arbitrario de opciones y una probabilidad por opcion.
- Preguntas booleanas (Noul) con probabilidad de si/no.
- Puntuacion ordinal (Score) sobre una escala definida por criterios, con lectura vectorial dedicada.
- Una sola pasada hacia delante por consulta: no hay generacion autoregresiva ni decodificacion.
- Soporte de multiples preguntas sobre el mismo estado en una sola llamada (el ejemplo de la model card combina Choice, Noul y Score sobre un ticket de soporte).
- Capacidades multilingues limitadas a ingles y frances.
- Integracion nativa con la libreria jul mediante `decision.json` (formato de entrada, readout, cabeza pointer, temperatura y enrutado).
- No soporta tool calling, agentes multi-paso, vision, audio ni modo thinking: es un clasificador de decision, no un modelo conversacional.

## Casos de uso

- Enrutado de tickets de soporte: con una pregunta Choice cuyas opciones sean los equipos (facturacion, envios, acceso), el modelo asigna el ticket al equipo correcto en una sola pasada; el ejemplo de la model card lo demuestra con "I was charged twice for order 4411".
- Triaje de urgencia: una pregunta Score con criterios low/normal/high sobre el cuerpo del ticket permite priorizar la cola de atencion sin coste de generacion.
- Deteccion de sentimiento y enfado del cliente: una pregunta Noul ("Is the customer angry?") combinada con Score de sentimiento da senales para escalado o respuesta prioritaria.
- Moderacion de contenido: clasificacion de textos en categorias de politica con Choice, adecuada por la baja latencia (85 ms de mediana en A10G) y por no requerir generacion.
- Enrutado de agentes: decidir que herramienta o subagente debe atender una peticion, usando Choice con las herramientas disponibles como opciones.
- Clasificacion financiera: categorizacion de transacciones o consultas financieras dentro del dominio finance del benchmark jev-bench.
- Decisiones locales en Apple Silicon: al estar cuantizado a 4 bits MLX (1,4 GB), permite ejecutar clasificaciones tipadas en un Mac sin enviar datos a la nube, util para datos sensibles.

## Benchmarks y rendimiento

Resultados en jev-bench: 300 preguntas escritas a mano en 5 dominios (sentiment, finance, support, agent routing, moderation; 100 por tipo), medidas con los pesos PyTorch, sin 8-gramas compartidos con el entrenamiento (salvo una frase de seis palabras), una pregunta por llamada, PyTorch sobre NVIDIA A10G.

| Modelo | all | Choice | Noul | Score | p50 |
|---|---:|---:|---:|---:|---:|
| MiniCPM5-2B sin entrenar (vectores jul) | 0,630 | 0,75 | 0,66 | 0,48 | 142 ms |
| minicpm5-2b-decision v1.1 | 0,637 | 0,82 | 0,66 | 0,43 | 85 ms |
| jul-decision-minicpm5-2b v2 | 0,680 | 0,87 | 0,76 | 0,41 | 85 ms |

Los intervalos de confianza al 95% son de aproximadamente ±9 puntos por tipo (n = 100). La mejora de la v2 se concentra en Choice y Noul; en Score la v2 baja respecto a la v1.1 (0,41 frente a 0,43), aunque la lectura vectorial usada en produccion no es la que mide esta tabla.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 1,4 GB para los pesos MLX a 4 bits; el repo completo ocupa 4,3 GB.
- Apple Silicon: es el destino principal (libreria mlx); cabe en cualquier Mac con memoria unificada de 8 GB o mas.
- GPU NVIDIA: los pesos PyTorch sin cuantizar del repo base se ejecutaron en una A10G para los benchmarks; un modelo de 2,5 mil millones de parametros en fp16 requiere del orden de 5 GB de VRAM, por lo que cabe en RTX 4090, RTX 3090, A10G, A100 y H100.
- GPU de consumo: si, en tarjetas con 8 GB o mas en fp16; la version MLX 4 bits esta pensada para Mac.
- Despliegue: MLX en Apple Silicon; para PyTorch, vLLM o TGI no aplican directamente porque el modelo no es generativo y requiere la cabeza pointer y el `decision.json` de jul; llama.cpp u Ollama tampoco sirven sin adaptar la cabeza de decision.
- Latencia: mediana de 85 ms por consulta en A10G con PyTorch (frente a 142 ms del modelo base sin entrenar); no se publican datos de throughput para la version MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jul-decision-minicpm5-2b v2 | 2,52 mil millones | no disponible | Decision tipada no generativa (Choice, Noul, Score) | Apache-2.0 | Hugging Face (MLX 4 bits y PyTorch) |
| MiniCPM5-2B sin entrenar | 2,52 mil millones | no disponible | Generativo; usado con lectura vectorial para decisiones | Apache-2.0 (modelo base) | Hugging Face (openbmb) |
| minicpm5-2b-decision v1.1 | 2,52 mil millones | no disponible | Decision tipada, datos parcialmente sinteticos | Apache-2.0 | Hugging Face (revision v1.1) |

No se dispone de datos de benchmarks de otros modelos de decision comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, resumenes ni respuestas conversacionales; solo probabilidades sobre opciones predefinidas.
- La cuantizacion a 4 bits altera empates cercanos: en 40 preguntas de validacion difiere 1 respuesta respecto a los pesos PyTorch, con mediana de diferencia de probabilidad de 0,002.
- Score tiene el peor rendimiento del conjunto (0,41 en jev-bench) y la cabeza pointer rara vez elige los extremos de la escala; requiere la lectura vectorial y una version de jul con enrutado por tipo (aun pendiente de release). Una jul antigua leera Score con la cabeza pointer y empeorara.
- Cobertura linguistica limitada a ingles y frances; el frances representa el 30% del entrenamiento y los tags de Hugging Face solo listan en.
- Los intervalos de confianza del benchmark son amplios (±9 puntos por tipo con n = 100), por lo que las diferencias entre versiones deben interpretarse con cautela.
- Riesgo de sesgo heredado de los datasets anotados y de las fuentes comerciales usadas en el entrenamiento; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de calibracion: probabilidades mal calibradas en dominios alejados de los cinco dominios de entrenamiento (sentiment, finance, support, agent routing, moderation).
- Licencia Apache-2.0, igual que el modelo base y el codigo de Kev, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion.
- El modelo esta atado al ecosistema jul y a su `decision.json`; integrarlo fuera de jul exige reimplementar el formato de entrada, la cabeza pointer y el enrutado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdauzats/minicpm5-2b-decision-mlx-4bit
- Pesos PyTorch sin cuantizar: https://huggingface.co/usejul/jul-decision-minicpm5-2b
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de jul: https://github.com/usejul/jul
- Codigo y arquitectura de Kev (Jared Palmer): https://github.com/jaredpalmer/kev
