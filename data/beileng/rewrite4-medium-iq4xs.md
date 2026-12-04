# beileng/rewrite4-medium-iq4xs

## Resumen

rewrite4-medium es un modelo de lenguaje especializado en la reescritura de novelas web chinas, desarrollado por el usuario beileng y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros, orientado a una tarea muy concreta: tomar texto de novela web con marcas de puntuación generadas por un evaluador externo (jevnovel3 0.8B) y reescribirlo para eliminar el llamado "sabor a IA", preservando el formato, el estilo y la coherencia de los personajes.

La versión aquí documentada es la cuantización GGUF IQ4_XS, con un peso de 14,4 GB (13,4 GiB), pensada para ejecutarse en GPUs de consumo con 16 GB de VRAM mediante llama.cpp. El modelo forma parte de la familia Rewrite4, que incluye variantes en BF16, FP8, NVFP4 y varios niveles de cuantización GGUF, y se apoya en un modelo de decodificación especulativa MTP (multi-token prediction) reentrenado e integrado en los pesos.

La relevancia de este modelo es acotada pero clara: cubre un nicho de posproducción de contenido narrativo en chino con requisitos estrictos de fidelidad textual y control de estilo, y demuestra un flujo de trabajo completo de evaluación automática (JEV), ajuste fino y cuantización para despliegue local. No obstante, se distribuye con cero descargas y cero likes en el momento de la consulta, y su model card está íntegramente en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) con decodificación especulativa MTP integrada |
| Parametros totales | 27B (modelo base; el autor no detalla el recuento exacto del ajuste) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue con llama-server; el autor indica que la longitud de entrenamiento es de 10.240 tokens de salida |
| Tipos de cuantizacion | IQ4_XS (esta versión); la familia incluye BF16, FP8 (W8A8), NVFP4, Q8_0, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh); el autor menciona "consistencia multilingüe" como capacidad reforzada, sin detallar idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros. Sobre esa base, el autor aplicó un ajuste fino orientado a la tarea de reescritura de novelas web, con un pipeline que combina un evaluador externo (jevnovel3 0.8B) que puntúa cada frase y etiqueta el texto con marcas de puntuación, un prompt de instrucciones específico (INSTRUCTION.txt) que debe preceder al texto marcado, y un formato de salida compuesto por una cadena de pensamiento de reescritura seguida de etiquetas think y el texto final.

El entrenamiento emplea un dataset denominado v15, derivado de una versión anterior v14 que el autor describe como "bastante primitiva" y con problemas de cobertura. La model card no especifica el número de tokens de entrenamiento ni la composición exacta del corpus. Sí se menciona que la cuantización IQ4_XS se generó con una receta de cuantización "v2" y un conjunto de calibración de cuatro dominios denominado v15, y que las variantes NVFP4 v3 y GGUF v2 reutilizan la receta validada en rewrite3.

La innovación técnica destacable es la inclusión de un cabezal MTP (multi-token prediction) reentrenado para decodificación especulativa, que el autor recomienda usar con `--spec-type draft-mtp --draft-max 2` en llama.cpp. También se publica un modelo borrador externo opcional (DFlash2), aunque el propio autor advierte que su mejora es modesta: solo un 9-12% más rápido con concurrencia menor o igual a 4, y más lento que el MTP integrado con concurrencia 8.

## Capacidades

- Reescritura de texto narrativo en chino: transforma prosa de novela web marcada por un evaluador en una versión reescrita que reduce las marcas estilísticas asociadas a la generación automática.
- Modo de razonamiento extenso: genera cadenas de pensamiento de reescritura que, según el autor, alcanzan habitualmente entre 6.000 y 10.000 caracteres, con referencias reiteradas a palabras clave del texto original.
- Preservación de formato: mantiene la estructura de marcado y el formato de entrada proporcionado.
- Consistencia de personajes y restricciones: el autor reporta que con los parámetros recomendados se mantienen estables el perfil de los personajes y las restricciones impuestas en el prompt.
- Capacidad NSFW: la model card indica especialización explícita en expresión de contenido para adultos, presentada como capacidad reforzada de esta cuarta generación.
- Consistencia multilingüe: mencionada como refuerzo de la versión, sin detalle de idiomas cubiertos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Posproducción de novelas web en chino: el flujo previsto consiste en puntuar el texto original frase a frase con jevnovel3 0.8B, concatenar el INSTRUCTION.txt del repositorio y el texto marcado, y obtener una reescritura con menor "sabor a IA". Es el caso de uso central y el único documentado por el autor.
- Armonización de estilo en series largas: gracias a la ventana de contexto de 16.384 tokens y a la preservación de formato, puede reescribir capítulos completos manteniendo coherencia de personajes y continuidad narrativa entre fragmentos.
- Normalización de manuscritos generados por otros modelos: útil para editores o plataformas que reciben texto sintético y necesitan una pasada de reescritura que reduzca patrones repetitivos y mejore la naturalidad.
- Despliegue local en estaciones de trabajo con 16 GB de VRAM: la cuantización IQ4_XS permite ejecutar el modelo con llama.cpp en GPUs de consumo, lo que habilita flujos de edición sin conexión y sin coste por token.
- Investigación sobre evaluación automática de texto narrativo: el pipeline JEV (puntuación por frase más reescritura condicionada) sirve como banco de pruebas para estudiar métricas de calidad literaria y su correlación con juicios humanos.
- Generación de contenido para adultos con control de estilo: para plataformas o autores que requieran este tipo de material y necesiten una pasada de reescritura coherente con restricciones de personaje y trama.
- Prototipado de decodificación especulativa: el MTP integrado y el borrador DFlash2 permiten experimentar con aceleración de inferencia en llama.cpp sobre un modelo de 27B cuantizado a 4 bits.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). El autor sí presenta una ablación de parámetros de muestreo sobre cuatro textos reales de alta dificultad (1.259 a 2.997 caracteres), con seis configuraciones y tres repeticiones por configuración, un total de 72 muestras, evaluadas con la métrica JEV (menor es mejor; el texto original obtiene 0,1662):

| Grupo de muestreo | Configuracion | Tasa de truncado | JEV medio | Proporcion >= 0,3 |
|---|---|---|---|---|
| Baseline antiguo | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3% |
| Solo sin penalizacion | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1% |
| Penalizacion ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2% |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0% |
| Recomendado por defecto | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7% |

El autor advierte de que estos datos proceden de la versión FP8 (W8A8 con MTP k=2) en producción y no de la cuantización IQ4_XS. No se han publicado resultados de benchmarks en la informacion disponible para esta versión GGUF.

## Requisitos de hardware

- VRAM estimada: 14,4 GB de pesos en IQ4_XS; el autor indica que con 16 GB de VRAM "se ejecuta de forma estable". Para contexto de 16.384 tokens hay que sumar la caché KV, por lo que 16 GB es un mínimo ajustado.
- GPUs recomendadas: el autor cita 16 GB como umbral de entrada para IQ4_XS; para FP8 recomienda 32, 48 o 72 GB (pesos de 30,4 GB); para NVFP4 exige hardware Blackwell.
- GPU de consumo: sí cabe en tarjetas de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) con la cuantización IQ4_XS; para 12 GB existe la variante IQ3_XS (12,2 GB), y para 24 GB la Q4_K_M (17,0 GB).
- Opciones de despliegue: llama.cpp mediante `llama-server` con `-ngl 99`; el autor menciona también vLLM para FP8 y NVFP4, y advierte de que vLLM con MTP no soporta `min_p` (devuelve error 400), por lo que hay que usar `top_k=20` y `top_p=0,90`.
- Aceleración: decodificación especulativa MTP integrada con `--spec-type draft-mtp --draft-max 2`; el borrador externo DFlash2 aporta entre un 9% y un 12% de mejora solo con concurrencia menor o igual a 4.
- Latencia y throughput: no disponibles para esta cuantización; el autor solo aporta comparativas relativas del borrador DFlash2 frente al MTP integrado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de rewrite4-medium frente a alternativas, por lo que la comparación se limita a características declaradas:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| rewrite4-medium (IQ4_XS) | 27B denso | 16.384 tokens (despliegue) | Reescritura de novela web en chino | Apache 2.0 | GGUF |
| Qwen3.8-27B (base) | 27B denso | No disponible en la informacion | Modelo generalista | No disponible en la informacion | Safetensors y otros |
| rewrite4-medium FP8 | 27B denso | Igual que la version GGUF | Reescritura, version de produccion | Apache 2.0 | FP8 (W8A8) |
| rewrite4-medium BF16 | 27B denso | Igual que la version GGUF | Reescritura, referencia de calidad | Apache 2.0 | BF16 |

El autor planifica futuras variantes de la familia (rewrite4-large sobre Qwen4, rewrite4-small sobre un modelo Loop Transformer de 9B de SenseTime y rewrite4-fast sobre Qwen4 35B-A3B), pero ninguna está disponible. No se han identificado en la información proporcionada modelos de terceros directamente comparables en la tarea de reescritura de novela web china con evaluación JEV.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre un corpus de novela web china, es probable que herede sesgos culturales y de género de ese material, aunque no se cuantifican.
- Riesgo de alucinación: el autor reporta explícitamente que configuraciones de muestreo inadecuadas provocan "alucinaciones", pérdida de caracteres, alteración de hechos y confusión de pronombres y de sujeto/objeto. Con los parámetros recomendados el riesgo se reduce, pero no se elimina.
- Dependencia estricta del prompt: solo funciona correctamente con el INSTRUCTION.txt de este repositorio; mezclar el prompt de rewrite3 u omitirlo degrada gravemente la calidad de la reescritura.
- Restricción de parámetros: es obligatorio mantener `repetition_penalty=1.0`; incluso 1,02 provoca pérdida de caracteres y sustituciones erróneas. Además, con MTP en vLLM no se puede usar `min_p`.
- Longitud: las cadenas de pensamiento son muy largas (6.000-10.000 caracteres) y el autor recomienda `max_tokens=10240` para evitar truncamientos en textos de 2.500 a 3.000 caracteres, lo que encarece la inferencia.
- Idioma: el modelo está ajustado únicamente para chino (etiqueta `zh`); no hay evidencia de calidad en castellano ni en otros idiomas.
- Contenido NSFW: la especialización explícita en material para adultos puede limitar su uso en entornos corporativos o moderados, y exige políticas de filtrado propias.
- Madurez: el repositorio registra cero descargas y cero likes, y la model card está solo en chino, lo que dificulta la validación independiente.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que el autor no detalla; conviene verificar la licencia del modelo base antes de un despliegue comercial.
- Aviso del autor: el modelo se presenta como herramienta de investigación y se desaconseja su uso para generar contenido ilegal.

## Enlaces

- Repositorio Hugging Face (IQ4_XS): https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Versión GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Versión GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Versión GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
