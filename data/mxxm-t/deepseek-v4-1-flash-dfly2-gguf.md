# mxxm-t/DeepSeek-V4.1-Flash-DFly2-GGUF

## Resumen

DeepSeek-V4.1-Flash-DFly2-GGUF es una conversión a GGUF del checkpoint AngelSlim/DS-V4.1-Flash-DFly2-B6, un modelo borrador (drafter) de decodificación especulativa publicado por AngelSlim (Tencent) y convertido por el usuario mxxm-t. No es un modelo autónomo: genera tokens candidatos que el modelo objetivo DeepSeek-V4.1-Flash verifica, de modo que la salida final coincide con la decodificación normal. El borrador tiene 3 capas MoE (128 expertos enrutados cada una, 3 activos) emparejadas con las capas 28, 32 y 36 del objetivo, y utiliza bloques de tamaño 6 con una cabeza de corrección de 5 pasos.

El interés práctico es que permite experimentar con decodificación especulativa sobre DeepSeek-V4.1-Flash en el ecosistema llama.cpp/GGUF, con cuantización MXFP4 para los expertos (copia bit-exacta de los nibbles FP4 y escalas E8M0 del checkpoint original) y Q8_0 o BF16 para las lineales densas. El autor advierte de que, en la versión 0.3.0 de llmx, la salida es idéntica a la decodificación simple pero todavía no es más rápida, y que el soporte en mx-llama.cpp está en desarrollo.

El repositorio ocupa 17,0 GB (dos ficheros GGUF de 8,10 GB y 8,85 GB) y los metadatos del Hub informan de 14.400.493.410 parámetros totales. La licencia es Apache-2.0, heredada del checkpoint de AngelSlim.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (borrador de decodificación especulativa DFly2); 3 capas MoE, 128 expertos enrutados por capa, 3 activos |
| Parámetros totales | 14.400.493.410 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (sin KV cache propio; lee el KV del objetivo en las posiciones elegidas por su indexador) |
| Tipos de cuantización | MXFP4 (expertos enrutados) + Q8_0 (lineales densas) o MXFP4 + BF16 (lineales densas sin pérdida) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 ficheros: `DeepSeek-V4.1-Flash-DFly2-MXFP4-Q8_0.gguf` de 8,10 GB y `DeepSeek-V4.1-Flash-DFly2-MXFP4-BF16.gguf` de 8,85 GB) |
| Tamaño de bloque | 6 (bloque no causal, token de máscara 128799) |
| Capas objetivo emparejadas | 28, 32 y 36 de DeepSeek-V4.1-Flash |
| Cabeza de corrección | 5 pasos |
| Embedding y cabeza de salida | Compartidos con el objetivo (no se almacenan en el fichero) |

## Arquitectura y entrenamiento

El modelo es un borrador DFly2 para decodificación especulativa de bloques, entrenado por AngelSlim sobre el modelo base DeepSeek-V4.1-Flash. Consta de 3 capas MoE con 128 expertos enrutados y 3 activos por capa, emparejadas con las capas 28, 32 y 36 del objetivo. No mantiene KV cache propio: lee el KV del modelo objetivo en las posiciones seleccionadas por el indexador de este. Un bloque de tamaño 6 (no causal) y una cabeza de corrección de 5 pasos rellenan las posiciones del bloque de candidatos, que luego verifica el objetivo.

La conversión a GGUF no reentrena ni modifica pesos: los expertos enrutados se copian bit a bit desde los nibbles FP4 y las escalas E8M0 del checkpoint a MXFP4 (es un cambio de formato, no una recuantización). Las lineales densas (proyecciones de atención, experto compartido, fusión y corrección) provienen de BF16 y se guardan en Q8_0 en el fichero `-Q8_0` (paso con pérdida que solo afecta a la numérica del borrador, ya que el objetivo verifica cada token) o en BF16 en el fichero `-BF16`. Las normas, los attention sinks, las tablas de hyper-connection y el sesgo del router se mantienen en F32, y el peso del router en BF16. Se descartan el embedding y la cabeza de salida (son los del objetivo) y el sesgo del router de tokens de imagen. El resultado son 94 tensores GGUF y 2392 tensores de origen, 8,85 GB en disco en BF16 y FP4. La conversión se realizó con la rama `feat/dfly2-convert` del convertidor de mx-llama.cpp.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa de bloques sobre DeepSeek-V4.1-Flash (no es un modelo de generación autónoma).
- Decodificación especulativa con bloques no causales de tamaño 6 y cabeza de corrección de 5 pasos.
- Reutilización del KV cache del objetivo mediante su indexador, sin KV cache propio.
- Compatibilidad con los ficheros GGUF del objetivo `mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF` (rama `main`) y con los de la rama `1017`.
- Ejecución en llmx 0.3.0 o superior mediante `--drafter FILE`; soporte en mx-llama.cpp en desarrollo.
- No dispone de capacidades de tool calling, agentes, visión ni audio documentadas; no se han publicado capacidades multilingües.

## Casos de uso

- Investigación en decodificación especulativa: permite medir tasas de aceptación y ganancias de velocidad del borrador DFly2 frente a la decodificación simple de DeepSeek-V4.1-Flash en un entorno GGUF/llama.cpp, con dos variantes de cuantización (Q8_0 y BF16) para comparar el efecto de la pérdida numérica del borrador.
- Evaluación de cuantización MXFP4: al copiar los expertos bit a bit desde FP4/E8M0, sirve para estudiar el comportamiento de MXFP4 en inferencia multi-GPU con ROCm o CUDA sin introducir error de recuantización en los expertos.
- Despliegue experimental en clústeres multi-GPU: el fork mx-llama.cpp está orientado a inferencia multi-GPU con imágenes precompiladas en Docker Hub (AMD/ROCm y NVIDIA/CUDA), lo que facilita probar el borrador sobre el objetivo en nodos con varias GPU.
- Integración en pipelines de servicio con llmx: `llmx serve` acepta los mismos flags que `llmx generate`, de modo que el borrador puede añadirse a un servicio existente de DeepSeek-V4.1-Flash sin cambiar el modelo objetivo.
- Reproducción de resultados de los papers de AngelSpec y DFly2: los ficheros permiten reproducir experimentos de decodificación especulativa de bloques descritos en los informes técnicos, con verificación exacta por parte del objetivo.
- Validación de compatibilidad de conversiones GGUF: los 94 tensores y las claves de cabecera DFly2 (tamaño de bloque 6, bloque no causal, token de máscara 128799, capas objetivo 28/32/36, 128 expertos con 3 activos) sirven como referencia para validar convertidores y cargadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la salida con el borrador coincide con la decodificación simple, que todavía no es más rápida que decodificar sin él y que el trabajo de velocidad está abierto. Tampoco se ha medido la tasa de aceptación con los ficheros 1017 y 1214 del objetivo.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 8,10 GB (fichero Q8_0) o 8,85 GB (fichero BF16), además de la memoria del modelo objetivo DeepSeek-V4.1-Flash, que es el componente dominante.
- GPU recomendadas: no disponibles de forma específica; el ejemplo del autor usa 10 dispositivos ROCm (`rocm:0` a `rocm:9`) con `--dtype int8` y `--lookup-storage file` para el objetivo.
- GPU de consumo: no hay datos que confirmen que el borrador, junto con el objetivo, quepa en GPU de consumo; el borrador por sí solo ocupa unos 8-9 GB.
- Opciones de despliegue: llmx 0.3.0 o superior (`llmx pull`, `llmx generate`, `llmx serve` con `--drafter`); mx-llama.cpp (fork de llama.cpp para multi-GPU, con imágenes Docker en `mxxm/mx-llama.cpp` para AMD/ROCm y NVIDIA/CUDA) todavía no puede cargar estos ficheros hasta que se integre el soporte.
- Restricción de paralelismo: un borrador DFly2 con `--tensor-width` mayor que 1 es rechazado; el objetivo debe ejecutarse con reparto por capas (layer split).
- Latencia y throughput: no medidos en los ficheros 1214; el autor indica que el borrador no aporta todavía ganancia de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-DFly2-GGUF (este) | Borrador especulativo DFly2 en GGUF | 14.400.493.410 | No disponible | Apache-2.0 | Hugging Face, llmx 0.3.0+ |
| AngelSlim/DS-V4.1-Flash-DFly2-B6 | Borrador DFly2 original (checkpoint fuente) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| DeepSeek-V4.1-Flash | Modelo objetivo | No disponible | No disponible | Licencia propia del objetivo | Hugging Face |

No se dispone de datos de rendimiento ni de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo genera borradores que el objetivo verifica; requiere DeepSeek-V4.1-Flash y sus ficheros GGUF (`mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF`, rama `main`, o rama `1017`).
- En llmx 0.3.0 la salida es igual a la decodificación simple pero no más rápida; el trabajo de velocidad está pendiente.
- mx-llama.cpp no puede cargar estos ficheros hasta que se integre el soporte.
- El checkpoint se entrenó sobre el DeepSeek-V4.1-Flash base; las actualizaciones 1017 y 1214 conservan la configuración pero no los pesos, por lo que la tasa de aceptación puede ser inferior a la reportada en la model card de origen. No se ha medido la aceptación con esos ficheros.
- No se admite un borrador DFly2 con `--tensor-width` mayor que 1; hay que usar reparto por capas en el objetivo.
- La cuantización Q8_0 de las lineales densas introduce pérdida numérica en el borrador (la salida final no cambia porque el objetivo verifica cada token); para eliminar esa pérdida hay que usar la variante BF16.
- El modelo objetivo está sujeto a su propia licencia, distinta de la Apache-2.0 del borrador.
- No hay información sobre sesgos, alucinaciones, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0 heredada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-DFly2-GGUF
- Checkpoint fuente: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- Modelo objetivo: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- GGUF del objetivo (1214): https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF
- llmx: https://github.com/mxxm-t/llmx
- mx-llama.cpp: https://github.com/mxxm-t/mx-llama.cpp
- Imágenes Docker de mx-llama.cpp: https://hub.docker.com/r/mxxm/mx-llama.cpp
- Informe técnico AngelSpec: https://arxiv.org/abs/2607.25852
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Documentación de AngelSpec: https://angelspec.readthedocs.io
- Colección AngelSpec en Hugging Face: https://huggingface.co/collections/AngelSlim/angelspec
- Repositorio AngelSpec en GitHub: https://github.com/Tencent/AngelSpec
