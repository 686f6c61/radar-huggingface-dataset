# agentic-underground/qwen3.5-0.8b-to-2b-bridge

## Resumen

El modelo `qwen3.5-0.8b-to-2b-bridge` es un puente de caché KV (KV bridge) publicado por el colectivo agentic-underground. No se trata de un modelo de lenguaje con pesos propios, sino de un artefacto de 28 MB en formato safetensors que traduce el estado interno de Qwen3.5-0.8B al estado de memoria que habría construido Qwen3.5-2B durante la lectura de un mismo prompt. El modelo pequeño lee el prompt y el puente transfiere su memoria latente al modelo grande, que responde leyendo un único token del prompt.

El artefacto aplica el método LatentPort de Simon Villani (arXiv:2609.25053) a una arquitectura híbrida: Qwen3.5 intercala tres capas de atención lineal (Gated DeltaNet) por cada capa de atención completa. El puente trata de forma distinta ambos tipos de memoria: mapea el flujo residual del modelo de 0.8B a las claves y valores de las 6 capas de atención completa del modelo de 2B, mientras que para las 18 capas Gated DeltaNet reutiliza directamente el estado recurrente del donante, ya que ambos modelos comparten exactamente la misma geometría (ventana de convolución y matriz de estado de 16 × 128 × 128).

La relevancia de este artefacto es metodológica: demuestra que la transferencia de estado latente entre modelos de distinto tamaño de una misma familia es viable en arquitecturas híbridas, con una ganancia medida de 1,36× en tiempo hasta el primer token frente a que el modelo de 2B lea el prompt completo. No obstante, el propio autor advierte que el modelo que responde no lee el prompt ni el system prompt, por lo que las instrucciones de sistema no son fiables como barreras de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Puente de caché KV sobre arquitectura híbrida Qwen3.5 (atención completa + Gated DeltaNet) |
| Parámetros totales | No aplica (el puente no contiene pesos de ningún modelo; los modelos base tienen 0.8B y 2B parámetros) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (los modelos base tienen 24 capas cada uno) |
| Tipos de cuantización | Tensores en f16 (mapas k/v) y f32 (correcciones ck/cv); no se documentan cuantizaciones del puente |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen3.5-0.8b-to-2b.safetensors`, 28 MB, sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente opera sobre dos modelos base de la familia Qwen3.5, ambos con 24 capas y 2 cabezas KV de anchura 256: Qwen3.5-0.8B (commit `2fc0636`) y Qwen3.5-2B (commit `15852e8`), ambos bajo licencia Apache-2.0. Solo se utiliza el modelo de lenguaje de cada uno. La arquitectura de destino es híbrida: 6 capas de atención completa (índices 3, 7, 11, 15, 19 y 23) que mantienen caché key/value, y 18 capas Gated DeltaNet que mantienen un estado recurrente de tamaño fijo compuesto por una ventana de convolución y una matriz de estado de 16 × 128 × 128.

El fichero contiene cuatro tipos de tensores: `k.<l>` y `v.<l>` (f16, 2049 × 512) con el mapa por capa de atención completa desde el flujo residual del modelo de 0.8B a las claves y valores del de 2B; `ck.<l>` y `cv.<l>` (f32, 256 × 256) con la corrección aprendida plegada a una matriz por anchura de cabeza; `layer_of`, que indica qué capa del modelo de 0.8B alimenta cada capa del de 2B; y `meta`, con las constantes de forma que necesita el lector. Para las capas Gated DeltaNet el fichero no contiene mapa alguno: el modelo de 2B adopta directamente el estado recurrente del de 0.8B.

El ajuste se realizó con el método de puente de LatentPort (Simon Villani) y herramientas propias de agentic-underground no publicadas. La corrección aprendida del artículo (arXiv:2609.25053v1) se incorpora al puente. El artefacto se lee mediante `prattle_core::bridge` del proyecto prattle_not, implementado en Rust; no es un modelo de `transformers` y no contiene pesos de ninguno de los dos Qwen3.5.

## Capacidades

- Transferencia de estado latente entre Qwen3.5-0.8B y Qwen3.5-2B: el modelo pequeño lee el prompt y el grande responde a partir de la memoria traducida.
- Cierre del 91,7 % de la brecha entre no leer nada y leerlo todo (NCR, native-closure ratio), según la métrica del artículo, con la corrección aprendida incluida.
- Control de donante incorrecto: alimentar el puente con la memoria de otra pregunta reduce el NCR al 1,9 %, lo que valida que la transferencia es específica del prompt.
- Reducción del tiempo hasta el primer token: 1,36× más rápido (intervalo 1,35–1,36) que el modelo de 2B leyendo el prompt completo, frente a un techo de 1,50× en la misma ejecución.
- Funcionamiento con un único token de puente: el modelo de 2B no lee el historial del prompt por sí mismo.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido por sí mismo; estas capacidades dependerían exclusivamente de los modelos base Qwen3.5.

## Casos de uso

- Investigación sobre transferencia de estado entre modelos: el puente sirve como implementación de referencia de LatentPort sobre una arquitectura híbrida, útil para estudiar cómo se comporta la memoria latente en capas de atención lineal frente a capas de atención completa.
- Aceleración de la primera respuesta en pipelines de dos etapas: un modelo pequeño preprocesa el prompt y el grande responde sin releerlo, reduciendo el tiempo hasta el primer token en un 1,36× en prompts de unos 256 tokens.
- Evaluación de arquitecturas híbridas: permite medir empíricamente si el estado recurrente de Gated DeltaNet es transferible entre modelos de la misma familia sin mapa aprendido, algo que el autor confirma al compartir geometría exacta.
- Reproducción de experimentos: el comando `PRATTLE_DEVICES=cuda:0 just speedup models/Qwen3.5-0.8B models/Qwen3.5-2B models/bridges/qwen3.5-0.8b-to-2b.safetensors` permite repetir la medición de velocidad desde un checkout de prattle_not.
- Estudio de robustez frente a instrucciones de sistema: el artefacto documenta que las reglas en system prompt se incumplen más a menudo en modo puenteado, lo que lo convierte en un banco de pruebas para diseñar salvaguardas externas al modelo.
- Docencia y divulgación técnica: ilustra de forma concreta la diferencia entre caché KV y estado recurrente en modelos híbridos, con tensores y dimensiones verificables en el propio fichero.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| NCR con los mapas solos | 0,884 |
| NCR con la corrección aprendida | 0,917 |
| NCR con donante incorrecto (mapas solos) | 0,058 |
| NCR con donante incorrecto (con corrección) | 0,019 |
| Respuestas correctas de 7 (puenteado) | 7 (igual que cada modelo por separado) |
| Pérdida por token del 2B sobre su propia respuesta, leyendo todo | 0,242 |
| Pérdida por token del 2B, puenteado con corrección | 0,391 |
| Pérdida por token del 2B, sin leer nada | 2,032 |
| Tiempo hasta el primer token, 2B solo | 106 ms |
| Tiempo hasta el primer token, 2B puenteado | 78 ms |
| Tiempo hasta el primer token, 0.8B solo | 70 ms |
| Aceleración puenteada frente a 2B leyendo el prompt | 1,36× (1,35–1,36) |
| Techo de aceleración (2B solo ÷ 0.8B solo) | 1,50× |

Mediciones realizadas en una única RTX 3090 con ambos modelos en la misma tarjeta, sobre prompts sintéticos de aproximadamente 256 tokens, 8 prompts × 3 repeticiones en orden rotado, un token de puente y contadores verificados en cada ejecución. La cifra de aceleración es la media geométrica de nativo ÷ puenteado con su intervalo de confianza al 95 %, estadístico propio de LatentPort.

## Requisitos de hardware

- VRAM estimada: no disponible para el puente en sí (28 MB); requiere cargar simultáneamente Qwen3.5-0.8B y Qwen3.5-2B, cuyas necesidades de VRAM no se detallan en la información proporcionada.
- GPU recomendadas: RTX 3090 validada en las mediciones del autor; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, al menos en una RTX 3090 con ambos modelos en la misma tarjeta.
- Opciones de despliegue: exclusivamente mediante `prattle_core::bridge` del proyecto prattle_not, en Rust. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo hasta el primer token de 78 ms en modo puenteado frente a 106 ms con el 2B leyendo el prompt, en prompts de unos 256 tokens en una RTX 3090. No se documenta throughput de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-to-2b-bridge | No aplica (puente de 28 MB) | No disponible | Puente KV entre Qwen3.5-0.8B y Qwen3.5-2B | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.5-0.8B | 0,8B | No disponible | Modelo base donante | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3.5-2B | 2B | No disponible | Modelo base receptor | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de información sobre otros puentes KV publicados comparables ni sobre modelos de la misma categoría con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo que responde no lee el prompt ni el system prompt: el puente no transporta de forma fiable las instrucciones de sistema. En seis pares medidos, una regla fijada en el system prompt se incumple más a menudo en modo puenteado que cuando el modelo grande lee el prompt.
- No deben usarse instrucciones de system prompt como barreras de seguridad en un modelo puenteado; hay que hacer que el modelo grande lea el system prompt por sí mismo o aplicar la política fuera del modelo.
- El recuento de respuestas correctas (7 de 7) no demuestra una ganancia, porque ambos modelos Qwen3.5 responden correctamente por sí solos; solo muestra que el puente no causa daño.
- El puente no contiene pesos de ninguno de los dos modelos: es necesario descargar Qwen3.5-0.8B y Qwen3.5-2B por separado desde Qwen.
- No es un modelo de `transformers` y no funciona con las herramientas habituales de inferencia; requiere el lector en Rust de prattle_not.
- El repositorio tiene 0 descargas y 0 likes, y las herramientas de ajuste de agentic-underground no están publicadas, lo que limita la reproducibilidad del entrenamiento (aunque no de la inferencia).
- La aceleración medida (1,36×) es modesta porque los dos modelos son de tamaño cercano; el techo en esa configuración es de 1,50×.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos del puente; estas propiedades dependerían de los modelos base.
- Las mediciones se limitan a una RTX 3090, prompts sintéticos de unos 256 tokens y un único token de puente; no se ha validado en otros hardware ni con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentic-underground/qwen3.5-0.8b-to-2b-bridge
- Modelo base donante: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base receptor: https://huggingface.co/Qwen/Qwen3.5-2B
- Artículo LatentPort: https://huggingface.co/papers/2609.25053
- Sitio de LatentPort: https://latentport.com/
- Repositorio LatentPort: https://github.com/LatentPort/latentport
- Repositorio prattle_not: https://github.com/agentic-underground/prattle_not
