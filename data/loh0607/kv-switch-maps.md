# loh0607/kv-switch-maps

## Resumen

kv-switch-maps es un conjunto de mapas lineales por capa que traducen la caché KV de un modelo Qwen3 pequeño a un modelo Qwen3 más grande, permitiendo cambiar de modelo a mitad de conversación sin que el modelo grande tenga que releer todo el historial. Lo publica el usuario loh0607 (repositorio GitHub Lohitha0607/kv-switch) bajo licencia MIT, y el repo de Hugging Face ocupa 0,2 GB.

El paquete incluye dos ficheros principales: uno que mapea Qwen3-0.6B a Qwen3-1.7B (cierra el 78,5 % de la brecha de calidad entre no disponer de historial y releerlo, sobre 64 conversaciones reservadas) y otro que mapea Qwen3-1.7B a Qwen3-4B (cierra el 57 %, sobre 32 conversaciones reservadas). Cada fichero es un `dict` con las claves `W`, `layer_map`, `small`, `big`, entre otras, en fp16, ajustado en forma cerrada mediante regresión ridge sobre conversaciones de UltraChat.

Su relevancia práctica es directa: en lugar de reenviar todo el contexto al escalar de modelo, se reutiliza la caché KV ya calculada aplicando transformaciones lineales, lo que reduce el coste de prefill al cambiar de modelo. No es un modelo de lenguaje en sí, sino un artefacto de inferencia dependiente de la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas lineales por capa sobre cachés KV de Qwen3 (no es un modelo generativo) |
| Parametros totales | No disponible (2 mapas por capa receptora en cada fichero) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo Qwen3 subyacente) |
| Tipos de cuantizacion | No disponible (ficheros en fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Ficheros `.pt` (PyTorch) en fp16 con dict `{"W", "layer_map", "small", "big", ...}` |

## Arquitectura y entrenamiento

No se trata de un transformer entrenado de nuevo, sino de un conjunto de matrices lineales por capa que proyectan los tensores de caché KV de un modelo emisor (Qwen3-0.6B o Qwen3-1.7B) a los tensores esperados por un modelo receptor (Qwen3-1.7B o Qwen3-4B). Para cada capa del receptor se utilizan dos capas del emisor mediante un mapeo explícito de capas (`layer_map`). Las matrices se ajustan en forma cerrada por regresión ridge, sin entrenamiento por descenso de gradiente ni RLHF.

Los datos de ajuste son conversaciones de UltraChat. La evaluación reportada mide cuánta brecha de calidad se cierra respecto al escenario sin historial, y se realizó sobre conversaciones reservadas (64 para el par 0.6B→1.7B y 32 para el par 1.7B→4B). Requisito explícito del autor: ambos modelos deben compartir el tokenizador.

## Capacidades

- Traducción de cachés KV de Qwen3-0.6B a Qwen3-1.7B y de Qwen3-1.7B a Qwen3-4B.
- Permite cambiar de modelo a mitad de chat sin reprocesar la historia completa (sin re-prefill).
- Reutilización de estado de conversación multi-turno ya cacheado.
- Carga mediante la función `kv_switch.load_maps(path)`.
- No incluye generación de texto, tool calling, agentes ni capacidades multimodales propias: hereda lo que aporte el modelo Qwen3 subyacente.
- No es multilingüe por sí mismo; depende del tokenizador compartido de los Qwen3 emparejados.

## Casos de uso

- Enrutado dinámico de modelos en un servicio de chat: atender los turnos iniciales con Qwen3-0.6B y, al detectar una petición compleja, conmutar a Qwen3-1.7B reutilizando la caché KV mediante el mapa correspondiente, evitando el coste de prefill del historial.
- Reducción de latencia en conversaciones largas: en sesiones multi-turno donde el historial es extenso, aplicar el mapa en lugar de reprocesar todos los tokens previos al escalar de modelo.
- Evaluación de modelos en pipelines de inferencia: usar los mapas para comparar rápidamente el comportamiento de Qwen3-0.6B frente a 1.7B sobre las mismas conversaciones sin recalcular el estado.
- Investigación sobre interoperabilidad de cachés KV: reproducir el método (regresión ridge por capa sobre UltraChat) y analizar el porcentaje de brecha cerrada con los ficheros publicados.
- Prototipado de agentes conversacionales con presupuesto variable: mantener el estado en el modelo pequeño y promover a 1.7B o 4B en pasos concretos del flujo.
- Integración en una librería de inferencia propia: cargar `qwen3-0.6b_to_1.7b.w2.pt` con `kv_switch.load_maps` y aplicar `W` y `layer_map` sobre la caché antes de invocar el modelo receptor.

## Benchmarks y rendimiento

| Par de modelos | Mapas por capa receptora | Brecha de calidad cerrada (sin historial -> releer) | Conversaciones reservadas |
|---|---|---|---|
| Qwen3-0.6B -> Qwen3-1.7B | 2 capas emisoras por capa receptora | 78,5 % | 64 |
| Qwen3-1.7B -> Qwen3-4B | 2 capas emisoras por capa receptora | 57 % | 32 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para estos mapas. La métrica reportada es la fracción de brecha de calidad cerrada respecto al escenario sin historial comparado con reprocesar el historial completo.

## Requisitos de hardware

- Los ficheros ocupan 0,2 GB en el repositorio, en fp16; el coste dominante es el de ejecutar los modelos Qwen3 emparejados, no los mapas.
- VRAM estimada de los modelos subyacentes (orientativa según tamaño): Qwen3-0.6B cabe en GPU consumer de gama media-baja; Qwen3-1.7B y Qwen3-4B requieren más VRAM, siendo Qwen3-4B viable en GPUs consumer de gama alta con cuantización.
- GPU recomendadas: no disponible. Para los modelos Qwen3 de 0.6B a 4B, GPUs consumer tipo RTX 4090 o superiores son suficientes; A100/H100 quedan sobredimensionadas para estos tamaños.
- Despliegue: no hay integración anunciada con vLLM, llama.cpp, Ollama ni TGI; el método se usa mediante el repositorio `kv-switch` y la función `kv_switch.load_maps`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Ventaja | Desventaja frente a kv-switch-maps |
|---|---|---|---|
| Reprocesar el historial completo en el modelo grande | Baseline de inferencia | Máxima calidad | Requiere re-prefill completo; mayor latencia y cómputo |
| Empezar sin historial en el modelo grande | Baseline de inferencia | Coste mínimo | Pérdida de contexto; calidad inferior |
| Quantized KV cache / compresión de KV cache | Técnicas de optimización de memoria | Reducen memoria | No permiten cambiar de modelo a mitad de conversación |

No se dispone de comparativas publicadas con otras herramientas de traducción de cachés KV en la información disponible.

## Limitaciones y advertencias

- Requisito estricto: los modelos emisor y receptor deben compartir tokenizador; no funcionan entre familias distintas.
- Solo se publican dos pares concretos: Qwen3-0.6B→1.7B y Qwen3-1.7B→4B. No hay mapas para otros tamaños ni para modelos fuera de Qwen3.
- La calidad del par 1.7B→4B cierra un 57 % de la brecha, con una evaluación sobre solo 32 conversaciones reservadas; el par 0.6B→1.7B lo hace al 78,5 % sobre 64.
- Los mapas son específicos de los pesos y tokenizador de Qwen3 en las versiones con las que se ajustaron; versiones distintas pueden invalidarlos.
- No es un modelo generativo: no se le pueden pedir respuestas, tool calling ni generación de código por sí solo.
- El ajuste se realizó sobre UltraChat, un dataset concreto; el rendimiento puede degradarse en dominios muy alejados.
- Licencia MIT en los mapas, pero la licencia del modelo Qwen3 subyacente puede imponer restricciones adicionales para uso comercial.
- No hay métricas de latencia, throughput ni consumo de memoria publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/loh0607/kv-switch-maps
- Repositorio GitHub (código, método y resultados completos): https://github.com/Lohitha0607/kv-switch
