# lilypond/zils-lite-r7

## Resumen
zils-lite-r7 es un modelo de decisión afinado (fine-tuned) en BF16 publicado por el usuario lilypond, etiquetado como "decision-modeling" y destinado al pool de modelos combinados "d3-lite". La model card lo describe como un "body" (cuerpo) para realizar mezclas de pesos (model soup) dentro de ese ecosistema, por lo que su uso principal tiene sentido como componente de un conjunto mayor y no necesariamente como modelo aislado.

La ficha del Hub indica que el repositorio se basa en la arquitectura qwen3_5 con código personalizado y almacena los pesos en safetensors, con un total de 852.985.920 parámetros (aproximadamente 853 millones) repartidos en un repositorio de 1,7 GB. No hay información pública sobre el proceso de afinado, los datos de entrenamiento, el idioma de despliegue ni los benchmarks obtenidos.

Su relevancia actual es más bien logística que algorítmica: sirve como pieza identificable y etiquetada dentro del pool d3-lite, con licencia Apache-2.0. El repositorio tiene, en el momento de la consulta, 0 descargas y 0 "likes", lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (etiqueta del Hub, con custom_code); estructura interna no disponible |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La única información estructural proporcionada es la etiqueta qwen3_5 junto con custom_code, además de la descripción "Fine-tuned BF16 decision model body" para el pool d3-lite. Esto indica que se trata de un ajuste sobre un modelo de la familia Qwen 3.5 de aproximadamente 850 millones de parámetros, almacenado en precisión BF16. No se especifica si la arquitectura subyacente emplea atención completa, atención lineal o algún esquema híbrido, ni se indica el tamaño de contexto.

Tampoco se ofrecen datos sobre el número de tokens de entrenamiento, la composición del dataset, el aprendizaje supervisado o el refuerzo (RLHF/DPO). Se desconoce si el ajuste se realizó sobre el modelo base completo o sobre una siembra posterior (por ejemplo, un r7, séptima revisión). No hay innovaciones técnicas documentadas.

## Capacidades
- Generación de texto: no documentada explícitamente, aunque el modelo es generativo por la familia en la que se apoya.
- Toma de decisiones: la etiqueta principal del Hub es "decision-modeling", lo que sugiere salidas de decisión en lugar de texto libre, aunque el autor no detalla el formato de salida.
- Aplicación dentro de model soups: el modelo está pensado para fusionarse con otros pesos del pool d3-lite, no como asistente aislado.
- Tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Multilingüe: no documentado; no hay idiomas listados en la ficha.
- Capacidades especiales (visión, audio, modo de razonamiento): no documentadas.

## Casos de uso
- Construcción de mezclas de pesos (model soups): dado que la model card lo describe como "body" del pool d3-lite, se usaría como bloque base al que aplicar medias o interpolaciones (linear, SLERP, TIES) con otros modelos del mismo pool para estabilizar métricas en tareas de decisión.
- Experimentación con modelos de decisión de ~850M: investigadores que entrenan clasificadores o políticas en tareas de decisión pueden partir de estos pesos en BF16 y ejecutarlos en una sola GPU, reduciendo el coste frente a modelos de miles de millones.
- Prototipos de sistemas de decisión supervisada: se usaría en tareas con alto volumen de peticiones (scoring, ranking, enrutamiento de solicitudes) donde un modelo de menos de mil millones de parámetros ofrece latencia baja y coste reducido en comparación con modelos grandes.
- Evaluación como base para pruebas de ablación: en un entorno de investigación, sirve para comparar el efecto de aplicar fusiones o cuantizaciones sobre una arquitectura qwen3_5 de tamaño pequeño.
- Laboratorio de ajuste fino: al ser Apache-2.0 y pesar 1,7 GB, es un punto de partida manejable para probar técnicas de ajuste (LoRA, SFT completo) en una GPU de consumidor.
- Reproducción de estudios de model soups: sirve para replicar experimentos sobre la contribución de un componente concreto (r7) en un pool d3-lite.
- No se recomienda su uso en atención al cliente, agentes con herramientas, generación de código o tareas multilingües sin documentación adicional, porque no hay evidencia pública de esas capacidades.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Peso de los pesos: 852.985.920 parámetros en BF16 ≈ 1,7 GB en disco; el repositorio ocupa exactamente 1,7 GB.
- VRAM estimada para inferencia:
  - BF16: aproximadamente 1,7 GB para los pesos más la caché de atención, lo que en la práctica supone del orden de 3 a 4 GB para contexto moderado.
  - Cuantización FP8 o 8 bits: aproximadamente 0,85 GB de pesos; el total con activaciones podría situarse en 2 GB.
  - Cuantización 4 bits: aproximadamente 0,43 GB de pesos; total inferior a 2 GB.
- Cabe en GPU de consumidor: sí, en tarjetas modernas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090 y Apple Silicon con Metal. No se han publicado pruebas específicas del autor.
- GPU recomendadas para producción: A10G (24 GB) o L4 (24 GB) serían suficientes; también L40S o H100 si se busca máxima concurrencia, aunque el modelo está muy por debajo de esos tamaños.
- Opciones de despliegue: al usar custom_code y safetensors, el camino natural es transformers con trust_remote_code activado o vLLM/TGI si la arquitectura custom está soportada. llama.cpp y Ollama requerirían una conversión a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares
No hay información suficiente para una comparativa cuantitativa, pero se pueden comparar categorías por tamaño y licencia:

| Modelo | Tamano | Contexto | Licencia | Observacion |
|---|---|---|---|---|
| zils-lite-r7 | 853M | no disponible | Apache-2.0 | Fine-tune de qwen3_5 para d3-lite |
| Qwen 3.5 base (familia) | no disponible en la informacion | no disponible | no disponible | Modelo del que parte según la etiqueta |
| Otros miembros del pool d3-lite | no disponible | no disponible | no disponible | No se listan en la informacion |

No se identifican modelos comparables con datos de benchmark en la información proporcionada.

## Limitaciones y advertencias
- Repositorio sin descargas ni "likes" y sin documentación técnica: el riesgo de uso en producción sin pruebas propias es alto.
- No se especifica la tarea de decisión ni el formato de salida; será necesario inspeccionar el código personalizado (custom_code) para conocer la interfaz real.
- No hay idiomas soportados declarados; se desconoce el rendimiento fuera del inglés.
- Sin benchmarks públicos no es posible estimar la tasa de alucinación ni la fiabilidad de las decisiones.
- Al ser un "body" para model soups, su comportamiento aislado puede diferir del esperado; está pensado para fusionarse con otros pesos.
- Etiqueta r7 y d3-lite sin descripción: no se conoce el linaje completo del ajuste ni las révisiones previas.
- Riesgo de sesgos: no hay información sobre datos de entrenamiento, por lo que no se pueden evaluar sesgos de género, idioma o dominio.
- Licencia Apache-2.0: permite uso comercial, pero no cubre derechos de marcas ni garantías; los modelos derivados heredan las obligaciones de atribución.
- Peso de 1,7 GB y custom_code: algunas herramientas de despliegue estándar (llama.cpp, Ollama) no funcionarán sin una conversión previa.

## Enlaces
- Hugging Face: https://huggingface.co/lilypond/zils-lite-r7
- No se han encontrado otros enlaces (papers, blogs, demo, repositorio) en la información proporcionada.
