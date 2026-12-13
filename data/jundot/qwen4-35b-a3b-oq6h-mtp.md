# Jundot/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones activos por token. Lo publica el usuario Jundot dentro del ecosistema oMLX, una herramienta de cuantizacion e inferencia orientada a Apple Silicon. El checkpoint incorpora, ademas del modelo de lenguaje y el codificador visual, una tabla de embeddings n-gram de 20 000 millones de parametros y una cabeza de prediccion multi-token (MTP) de 859 millones.

El objetivo del modelo es ofrecer una version de alta fidelidad (nivel oQ6, unos 6,8 bits por peso de media) que reduzca la divergencia KL respecto al modelo original en BF16 manteniendo un tamano manejable para equipos con memoria unificada. El formato oQh emplea codigos trellis en lugar de niveles uniformes, lo que segun la model card mejora la calidad por bit a costa de una decodificacion ligeramente mas lenta. El checkpoint completo ocupa 48,5 GB, aunque con la opcion de offload de la tabla n-gram a SSD los pesos en memoria se reducen a unos 30,6 GB.

La relevancia actual radica en que permite ejecutar localmente un modelo multimodal MoE de 35B en hardware Apple con un compromiso calidad/tamano poco habitual, e incluye decodificacion especulativa mediante la cabeza MTP. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams |
| Parametros totales | 35 173 647 747 (modelo base); 56 823 millones contando n-gram y MTP |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis de precision mixta; niveles oQ2, oQ2.5, oQ3, oQ4 y oQ6 (este checkpoint es oQ6); media efectiva de 6,741 bits/peso sin tabla n-gram y 6,834 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh trellis v2 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion hibrida: combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con Qwen Sparse Attention, y utiliza flujos residuales con compuerta (Gated Residual streams). El checkpoint anade tres componentes sobre el modelo de lenguaje de 35 000 millones de parametros: un codificador visual de 447 millones, una tabla de embeddings n-gram de 20 480 millones y una cabeza MTP de 859 millones para prediccion multi-token, que habilita decodificacion especulativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo con oQ, el planificador de precision mixta de oMLX, que asigna bits por tensor: un 46,95% de los pesos logicos se almacena en trellis de 6 bits con escala por fila, un 14,72% en affine de 8 bits con grupo 64, un 1,42% en affine de 6 bits con grupo 64 y un 0,83% se mantiene en BF16. La tabla n-gram se guarda en affine de 6 bits con grupo 32 (7 bits/peso efectivos). La innovacion principal es el uso de codigos trellis, que segun la model card reducen la divergencia KL frente a BF16 entre un 3% y un 61% respecto al formato oQe segun el nivel de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano con solo 3B de parametros activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador visual integrado.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor velocidad de generacion.
- Embeddings n-gram de 20 000 millones de parametros con posibilidad de offload a SSD.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): la model card menciona evaluaciones con "thinking off", lo que implica que el modelo base dispone de modo thinking, aunque no se detalla su funcionamiento.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para oMLX 0.8.6rc2 o superior y permite ejecutar un MoE multimodal de 35B en equipos con memoria unificada, con la tabla n-gram en SSD para reducir el consumo a unos 30,6 GB.
- Asistentes multimodales de escritorio: al aceptar entrada de imagen y texto, puede emplearse en aplicaciones locales de analisis de documentos escaneados, capturas o fotografias sin enviar datos a la nube.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en flujos iterativos donde la latencia por token es critica.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de codigos trellis frente a cuantizacion affine en divergencia KL, con niveles comparables oQ2 a oQ6.
- Evaluacion de modelos MoE con atencion hibrida: util para medir el comportamiento de Gated DeltaNet y QSA en tareas de contexto largo, aunque la longitud de contexto no esta documentada.
- Despliegue de bajo consumo energetico en portatiles: con 3B de parametros activos, el coste computacional por token es bajo, adecuado para entornos sin GPU dedicada.

## Benchmarks y rendimiento

La model card no incluye resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. Solo aporta metricas de divergencia KL respecto al modelo en BF16:

| Nivel | Tamano oQe / oQh | KL Aya, oQe -> oQh | KL Codigo, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61%) | 0,0455 -> 0,0205 (-55%) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60%) | 0,0438 -> 0,0159 (-64%) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42%) | 0,0179 -> 0,00912 (-49%) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23%) | 0,00963 -> 0,00673 (-30%) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3%) | 0,0049 -> 0,0044 (-10%) |

Las metricas Aya corresponden a 304 documentos en 7 idiomas y las de codigo a 64 documentos Python, con thinking desactivado. Los tamanos excluyen la tabla n-gram y la cabeza MTP.

## Requisitos de hardware

- Pesos en memoria con offload de la tabla n-gram a SSD: 30,6 GB (28,5 GiB), mas cache KV y buffers de ejecucion.
- Tamano total del repositorio: 48,5 GB en disco.
- Hardware objetivo: equipos Apple Silicon con memoria unificada; no se especifican modelos concretos de chip.
- Cabe en GPU de consumo: no es un checkpoint para GPU NVIDIA convencional, ya que usa formato MLX y requiere oMLX 0.8.6rc2 o superior.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior; versiones anteriores no pueden cargarlo.
- Requiere activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: la model card indica que la decodificacion es "unos pocos por ciento mas lenta" que el formato oQe, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-mtp (este) | 35B (3B activos) | no disponible | MLX oQh trellis 6 bits | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Versiones oQe del mismo modelo | 35B (3B activos) | no disponible | MLX affine mixto | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de oMLX 0.8.6rc2 o superior: no es compatible con otras herramientas de inferencia MLX ni con llama.cpp, vLLM o TGI.
- Requiere Trust Remote Code, lo que implica ejecutar codigo Python del repositorio; conviene auditar el contenido antes de cargarlo.
- La tabla n-gram de 17,9 GB debe permanecer en SSD si se activa el offload, lo que anade latencia de lectura por token.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La longitud de contexto no esta especificada, lo que dificulta planificar casos de uso con ventanas largas.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validacion comunitaria.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo base deberia verificarse en su propia model card, no incluida aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
