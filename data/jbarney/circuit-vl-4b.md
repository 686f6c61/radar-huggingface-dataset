# jbarney/circuit-vl-4b

## Resumen

`circuit-vl-4b` es un adaptador LoRA sobre el modelo de lenguaje de `Qwen/Qwen3-VL-4B-Instruct` que convierte un modelo generativo de visión-lenguaje en un clasificador de decisiones calibrado. Desarrollado por jbarney dentro de la familia *circuit* (decision-circuits), no genera texto: recibe un estado con una o varias imágenes (o fotogramas de vídeo) y una pregunta de opción múltiple tipada, y devuelve una distribución de probabilidad sobre las opciones en un único pase hacia delante.

La arquitectura combina el codificador de visión congelado de Qwen3-VL con un adaptador LoRA de rango 16 (33M parámetros) sobre las proyecciones de atención y MLP del modelo de lenguaje, más una cabeza de lectura por punteros de dos capas lineales de 2560x256. Cada opción se envuelve en tokens delimitadores y la cabeza puntúa el delimitador de cierre de cada opción contra un token de decisión, aplicando softmax; el entrenamiento con entropía cruzada contra etiquetas de resultado hace que la calibración sea aprendida y no post-hoc.

Su relevancia actual reside en que aborda dos problemas clásicos del prompting de opciones múltiples (el sesgo de posición y la mala calibración) mediante un mecanismo estructural: en la versión 1.2 las opciones se codifican en paralelo, de modo que el 0,0% de las respuestas cambian al reordenarlas. Está pensado para investigación y evaluación de modelos de decisión calibrados, no como sistema de producción para decisiones que afecten a personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el LLM de Qwen3-VL-4B-Instruct (encoder de visión congelado) + cabeza de lectura por punteros (pointer readout head) |
| Parametros totales | 33M en el adaptador LoRA; cabeza: dos mapas lineales de 2560x256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa máximo 1.536 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (adaptador y cabeza); modelo base Apache 2.0 |
| Formato de pesos | PEFT/safetensors (`adapter/`), `head.pt` (claves `q.weight`, `k.weight`), `config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 16 y alpha 32, aplicado exclusivamente a las proyecciones de atención y MLP del modelo de lenguaje de Qwen3-VL-4B-Instruct; el codificador de visión permanece congelado y sin tocar. Sobre esa base se añade una cabeza de lectura por punteros con dos proyecciones lineales de 2560x256 que puntúa el delimitador de cierre de cada opción contra un token de decisión, seguida de softmax. El diseño elimina el límite en el número de opciones que impone el prompting por logits de letra y, en la versión 1.2, codifica las opciones en paralelo (campo `"parallel_options": true` en `config.json`), lo que hace las respuestas estables al orden.

El entrenamiento usa el *vision grid v2*: 1.408 ítems de entrenamiento y 152 de validación repartidos en 16 celdas, con documentos renderizados etiquetados en el momento del render y 700 fotografías de validación de Open Images V7 con etiquetas verificadas por humanos (atribución por imagen en el manifiesto de datos). Aproximadamente el 8% de los ítems se hicieron ambiguos con etiquetas suaves. No se usaron salidas de modelo profesor. La receta: 2 épocas, batch 2, máximo 1.536 tokens, lr 1e-4 para LoRA y 1e-3 para la cabeza, bf16, entropía cruzada con objetivos suaves y parada temprana sobre el ECE de validación (mejor en el paso 600: ECE 0,035, precisión 96,7%). El entrenamiento completo llevó 85 minutos en la GPU de un portátil Apple.

## Capacidades

- Clasificación de decisión sobre imágenes: responde preguntas de opción múltiple sobre documentos renderizados, gráficos de barras, tablas, formularios y escenas de formas.
- Preguntas sobre fotografías reales: presencia, identificación entre opciones y presencia negada ("¿no hay ningún caballo en la foto?").
- Entrada multimodal: una o varias imágenes, con vídeo tratado como fotogramas muestreados, más texto opcional.
- Salida de distribuciones de probabilidad calibradas en un único pase, sin generación de texto.
- Número ilimitado de opciones por pregunta, sin la restricción del prompting por logits de letra.
- Estabilidad frente al orden de las opciones (0,0% de cambios al reordenar en la rejilla de la v1.2).
- Preguntas tipadas (typesafe) como interfaz de entrada.
- Solo inglés.

## Casos de uso

- Auditoría de calibración en investigación: evaluar si un modelo de visión-lenguaje sabe cuándo no sabe, usando el ECE de 0,036 como referencia frente al 0,079 del base con logits de letra.
- Extracción de campos en documentos renderizados: contar filas de una tabla (93%) o contar formas (90%) con una probabilidad asociada a cada respuesta, útil en pipelines de validación documental.
- Verificación de contenido en fotografías: comprobar presencia o ausencia de un objeto concreto ("¿hay un perro?", "¿no hay ningún caballo?") con una confianza numérica que permite fijar umbrales.
- Enrutamiento con banda de incertidumbre: al devolver distribuciones calibradas, se puede derivar a revisión humana cualquier ítem cuya confianza caiga por debajo de un umbral, en lugar de aceptar una respuesta generada.
- Evaluación comparativa de modelos base: servir como sonda de referencia para medir sesgo de posición y calibración de otros VLMs sobre el mismo conjunto de preguntas.
- Clasificación de fotogramas de vídeo: al aceptar varios fotogramas muestreados como estado, permite decidir sobre eventos en secuencias sin generación de texto.
- Integración vía API: el modelo se sirve en `api.decisioncircuits.com` enviando el estado como data URI o URL https, lo que facilita prototipado sin infraestructura propia.

## Benchmarks y rendimiento

Rejilla de generalización visual v2: 390 ítems retenidos, 16 celdas, precisión / ECE (15 bins).

| Modelo | Todos (390) | Fotos reales (86) | ms por ítem, portátil M-series |
|---|---|---|---|
| Qwen3-VL-4B-Instruct, crudo, logits de letra | 92,6% / 0,079 | 81,4% / 0,192 | 760 |
| circuit-vl-4b | 96,4% / 0,036 | 89,5% / 0,105 | 1.000 |

Resultados por celda destacados: documentos renderizados cerca del 100% en todas las celdas (contar filas de una tabla 93%, contar formas 90%); en fotos, 97% en "¿cuál de estos está en la foto?" y 86% en presencia y presencia negada, donde el base se sitúa entre el 76% y el 89%. La rejilla v1.2 reporta además 0,967 de precisión y 0,021 de ECE, y POPE 0,907 / 0,069.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,4 GB y se suma al modelo base Qwen3-VL-4B-Instruct, por lo que el requisito real lo marca el base.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el entrenamiento se completó en la GPU de un portátil Apple, lo que sugiere viabilidad en hardware de gama alta de consumo, pero no se especifica el modelo.
- Despliegue: el adaptador se sirve con el evaluador del repositorio circuit (`scripts/eval_vision.py`); también está disponible como servicio en `api.decisioncircuits.com`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1.000 ms por ítem en un portátil M-series, frente a 760 ms del base con logits de letra.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / ECE (rejilla v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| circuit-vl-4b | 33M LoRA + cabeza sobre Qwen3-VL-4B | no disponible | 96,4% / 0,036 | Apache 2.0 | Hugging Face + API |
| Qwen3-VL-4B-Instruct (logits de letra) | 4B | no disponible | 92,6% / 0,079 | Apache 2.0 | Hugging Face |
| circuit-1.7b (miembro textual de la familia) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| circuit-8b (miembro textual de la familia) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los modelos de la familia circuit son la comparación más directa por compartir el mecanismo de cabeza de lectura por punteros, pero son textuales y no se han publicado sus resultados en la información disponible.

## Limitaciones y advertencias

- No es un sistema de producción para decisiones que afecten a personas; está declarado como modelo de investigación y evaluación.
- Solo inglés.
- Los documentos de entrenamiento son renderizados, no fotografiados; se espera una caída de rendimiento en fotografías de papeleo real hasta que ese tipo de datos entre en la mezcla.
- Problema abierto de calibración ante ambigüedad: en ítems hechos indecidibles (imagen borrosa o en gran parte ennegrecida) el modelo responde con confianza media de 0,88 cuando debería estar cerca de 0,5.
- La rejilla de evaluación es propia del autor, por lo que se trata de ítems retenidos, no de estructura retenida.
- Parte del error restante en fotos puede deberse a ruido de etiquetas de Open Images, cuyas etiquetas verificadas no son exhaustivas en objetos pequeños o parcialmente ocultos.
- Las fotografías de Open Images tienen licencia CC BY 2.0 de sus autores de Flickr y las etiquetas CC BY 4.0; conviene revisar la atribución por imagen en el manifiesto de datos.
- Riesgo de alucinación: no aplica en el sentido generativo, ya que no produce texto, pero sí puede asignar alta confianza a opciones incorrectas en entradas ambiguas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La versión 1.2 requiere servirse con el scorer del repositorio circuit, que aplica la máscara de opciones en paralelo; servirla de otra forma puede invalidar la estabilidad al orden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jbarney/circuit-vl-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Miembro textual circuit-1.7b: https://huggingface.co/jbarney/circuit-1.7b
- Miembro textual circuit-8b: https://huggingface.co/jbarney/circuit-8b
- Repositorio circuit: https://github.com/Barneyjm/circuit
- Servicio decision-circuits: https://decisioncircuits.com
- API: https://api.decisioncircuits.com
