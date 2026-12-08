# drillable/Qwen3-Coder-30B-A3B-Instruct-3D-MLX

## Resumen

Qwen3-Coder-30B-A3B-Instruct-3D-MLX es una version comprimida y adaptada a Apple Silicon del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba, publicada por drillable. El objetivo es permitir que un modelo MoE de codigo de 30B parametros totales (3B activos) se ejecute en Macs de 16 GB de RAM unificada, algo imposible con el checkpoint original en 4 bits, que ocupa unos 16 GiB.

La compresion aplicada por drillable, denominada Drillable-3D, actua de forma conjunta sobre tres ejes: reduce el numero de expertos de 128 a 64, recorta la profundidad de 48 a 44 capas y aplica una cuantizacion mixta calibrada de 3 y 4 bits (3,84 bits por peso). El resultado es un repositorio de 6,61 GiB con 14.746.317.824 parametros reales en safetensors, empaquetado de forma nativa para mlx-lm y sin kernels personalizados.

La relevancia actual reside en que demuestra que tecnicas de poda estructurada combinadas con cuantizacion mixta pueden preservar buena parte de la capacidad de codigo de un MoE grande mientras reducen drasticamente los requisitos de memoria. Segun el autor, alcanza 75,36% en un conjunto de 414 tareas de codigo en Python, con 40,1 tokens por segundo a contexto de 4K y un pico de 8,13 GiB de memoria Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 64 expertos x 44 capas tras compresion 3D |
| Parametros totales | 14.746.317.824 (segun safetensors); el modelo base declara 30B-A3B |
| Parametros activos | 3B (heredado del modelo base A3B; no verificado en el checkpoint comprimido) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona evaluacion a contexto de 4K y uso con 32K contexto |
| Tipos de cuantizacion | Mixta calibrada 3-bit/4-bit (3,84 bpw); formato MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 128 expertos y 48 capas, del que se activan aproximadamente 3B parametros por token. Sobre esa arquitectura, drillable aplica una compresion en tres dimensiones: poda de expertos (de 128 a 64), poda de profundidad (de 48 a 44 capas) y cuantizacion mixta calibrada que asigna 3 o 4 bits por peso segun su sensibilidad, resultando en 3,84 bits por peso de media. El empaquetado lo realiza el propio mlx-lm oficial, sin kernels a medida.

No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO). Si se indica que la compresion se valida con un conjunto de 414 tareas ejecutables de codigo en Python y que la variante de poda 1D REAP a igual RAM (6,51 GiB) pierde 13 puntos porcentuales de precision en codigo, mientras que la compresion 3D mantiene mejor el rendimiento. La comparacion estadistica se realiza con test exacto de McNemar sobre tareas emparejadas.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con evaluacion especifica en HumanEval (164 tareas) y MBPP (200 tareas).
- Razonamiento y resolucion de problemas de codigo, incluyendo tareas de depuracion en repositorios (Repo-Bug-25) y casos limite (Edge-Stress-25).
- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Servido como endpoint compatible con OpenAI mediante mlx_lm.server, integrable en editores como Cursor, Continue o Cline.
- Capacidades de tool calling y agentes: no confirmadas de forma explicita en la informacion disponible, aunque el modelo base Qwen3-Coder las soporta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac de 16 GB: el modelo cabe en 6,61 GiB de disco y 8,13 GiB de pico Metal a 4K, por lo que puede convivir con el IDE y un contexto de 32K en un M4 de 16 GB. Se usaria como autocompletado y generacion de funciones en Cursor o Continue.
- Generacion de funciones y tests unitarios: con 83,5% en HumanEval y 73,0% en MBPP, es adecuado para producir implementaciones de funciones y casos de prueba en pipelines de desarrollo, ejecutando el modelo en local sin enviar codigo a la nube.
- Depuracion asistida en repositorios: las tareas Repo-Bug-25 (48%) muestran capacidad para localizar y corregir fallos en codigo existente, util en revisiones de pull requests automatizadas.
- Servidor de inferencia personal: mediante mlx_lm.server en el puerto 8080 se expone un endpoint compatible con OpenAI para herramientas de desarrollo, sin coste de API y con datos que no salen del equipo.
- Prototipado y educacion: permite experimentar con un MoE de codigo de gran tamano en hardware de consumo, util para docencia e investigacion sobre compresion de modelos.
- Evaluacion de tecnicas de compresion: sirve como referencia para comparar poda 1D frente a compresion 3D en terminos de precision, memoria y velocidad, con el conjunto de 414 tareas publicado por el autor.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 de 16 GB, mlx-lm 0.32.2, decodificacion greedy (temp=0.0).

| Modelo | Tamano disco | Pico Metal 4K | Tokens/s 4K (B=1) | HumanEval (164) | MBPP (200) | Total 414 tareas |
|---|---|---|---|---|---|---|
| Drillable-3D MLX (64E x 44L, 3,84 bpw) | 6,61 GiB | 8,13 GiB | 40,1 | 83,5% (137/164) | 73,0% (146/200) | 75,36% (312/414) |
| 1D REAP-62% (48E x 48L, misma RAM) | 6,51 GiB | 8,07 GiB | 33,2 | 75,6% (124/164) | 67,5% (135/200) | 67,63% (280/414) |
| 1D REAP-50 (64E x 48L, referencia mayor) | 8,41 GiB | 10,11 GiB | 33,4 | 86,0% (141/164) | 75,0% (150/200) | 77,78% (322/414) |

Frente a la variante 1D REAP de igual RAM, la mejora es de +7,73 puntos porcentuales con significacion estadistica (McNemar exacto, p = 0,000058) y un 20,8% mas de velocidad a 4K. Frente a la variante de 8,41 GiB, la diferencia no es significativa (p = 0,184) y se ahorra un 21,5% de disco y un 20,1% de tiempo a 4K.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 8,13 GiB de pico Metal a contexto de 4K; la model card lo situa como apto para Macs de 16 GB con IDE y contexto de 32K.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con al menos 16 GB de memoria unificada; medido en M4 de 16 GB.
- Cabe en GPU de consumo: si, en Macs de 16 GB; no esta pensado para GPU NVIDIA (para ello el autor publica una variante GGUF).
- Opciones de despliegue: mlx-lm (generate y server), con endpoint compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: 40,1 tokens/s a contexto de 4K con batch 1 en M4 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drillable-3D MLX (este) | 30B totales / 3B activos (comprimido a 14,7B reales) | 4K evaluado, 32K uso | 75,36% en 414 tareas | Apache 2.0 | Hugging Face, MLX |
| 1D REAP-62% | Igual base, poda solo de expertos | No disponible | 67,63% en 414 tareas | Apache 2.0 | Referencia interna del autor |
| 1D REAP-50 | Igual base, poda de expertos | No disponible | 77,78% en 414 tareas | Apache 2.0 | Referencia interna del autor |
| Qwen3-Coder-30B-A3B-Instruct (base) | 30B totales / 3B activos | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La compresion reduce capacidades: la poda de expertos y capas puede degradar tareas fuera del conjunto evaluado (414 tareas de Python), especialmente en lenguajes distintos de Python o dominios no cubiertos.
- Sesgos conocidos: no se documentan en la informacion disponible; al heredar del modelo base, pueden persistir sesgos de Qwen3-Coder.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de codigo; el codigo generado debe revisarse y ejecutarse en tests.
- Limitaciones de contexto e idioma: no se detalla la longitud de contexto nativa del checkpoint comprimido; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y citar `base_model: drillable/Qwen3-Coder-30B-A3B-Instruct-3D-MLX` al replicar o comparar.
- Especifico de Apple Silicon: depende de mlx-lm y no es directamente desplegable en GPU NVIDIA; para ello existe la variante GGUF del mismo autor.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son mediciones del propio autor, no verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-MLX
- Variante GGUF del autor: https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Sitio del autor: https://drillable.com
