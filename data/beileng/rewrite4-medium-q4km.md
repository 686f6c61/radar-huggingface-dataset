# beileng/rewrite4-medium-q4km

## Resumen

rewrite4-medium es un modelo de lenguaje de 27.320 millones de parámetros, desarrollado por el usuario beileng, especializado en la reescritura de novelas web chinas. Se trata de un ajuste fino del modelo base Qwen/Qwen3.8-27B, orientado a una tarea muy concreta: tomar un texto original marcado con puntuaciones de calidad y reescribirlo para mejorar su estilo, preservando la voz de los personajes, el formato y las restricciones del encargo. La versión publicada en este repositorio es una cuantización GGUF Q4_K_M de 17,0 GB, pensada para inferencia local con llama.cpp.

El modelo forma parte de la familia «rewrite4» y se presenta como la cuarta generación de un pipeline de reescritura «dirigido por puntuación JEV», en el que un modelo auxiliar de 0,8B puntúa el texto frase a frase antes de la reescritura. Entre sus rasgos diferenciales destacan un modo de razonamiento largo (cadenas de pensamiento de 6.000 a 10.000 caracteres), la conservación del formato de salida y una decodificación especulativa MTP reentrenada que va embebida en los pesos.

Es relevante ahora porque muestra un patrón de ajuste fino muy específico de dominio (literatura web en chino) sobre un modelo denso de 27B, con instrucciones de inferencia muy calibradas y una familia completa de cuantizaciones para distintos presupuestos de VRAM. No obstante, la información pública disponible es escasa: cero descargas, cero «likes» y una model card centrada en parámetros de muestreo y en la planificación de la familia, sin datos de benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B); incluye cabezal MTP para decodificación especulativa |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue de la model card; longitud máxima de entrenamiento no disponible |
| Tipos de cuantización | BF16, FP8 (W8A8), NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M (este repo), Q3_K_M, IQ3_XS |
| Idiomas soportados | Chino (zh); la model card menciona «consistencia multilingüe» pero no detalla idiomas adicionales |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); también disponibles BF16, FP8 y NVFP4 en otros repositorios |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros. Incorpora un cabezal MTP (multi-token prediction) reentrenado que actúa como mecanismo de decodificación especulativa integrada, con un valor de borrador k=2 recomendado. La model card indica que el modelo es de «cadena de pensamiento larga»: genera un razonamiento de 6.000 a 10.000 caracteres antes de emitir el texto reescrito, con el formato de salida «razonamiento + etiquetas think + texto reescrito».

El entrenamiento se apoya en el dataset interno v15, derivado de una versión anterior (v14) que el autor describe como «bastante primitiva» y de cobertura limitada; no se especifican el número de tokens, la composición exacta del corpus ni si se emplearon RLHF o DPO. La calibración de las cuantizaciones GGUF v2 utiliza un conjunto de calibración de cuatro dominios («v15 cuatro dominios»). El pipeline de producción combina este modelo con un puntuador auxiliar (jevnovel3 0.8B) que etiqueta el texto original frase a frase antes de la reescritura.

## Capacidades

- Reescritura de texto narrativo en chino: transforma novelas web manteniendo la trama y mejorando estilo y naturalidad.
- Modo de razonamiento largo (cadena de pensamiento de miles de caracteres) antes de la respuesta final.
- Conservación del formato de entrada y de las restricciones del encargo (formato «front-end», voz de personajes).
- Capacidad NSFW especializada, según declara el autor.
- Consistencia multilingüe declarada, aunque el único idioma confirmado es el chino.
- Decodificación especulativa MTP integrada (k=2) para acelerar la generación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe el texto original con marcas de puntuación JEV y devuelve una versión reescrita con mejor estilo, preservando trama y personajes, gracias a su entrenamiento específico en este dominio.
- Pipeline de publicación automatizada: integrado con el puntuador jevnovel3 0.8B, permite procesar capítulos completos de 2.500 a 3.000 caracteres sin truncamiento si se configura max_tokens en 10.240.
- Mejora de estilo con control de voz de personaje: la conservación de restricciones y de la voz de los personajes permite usarlo en series con elenco estable y requisitos de continuidad.
- Generación de contenido para plataformas de ficción serializada: su capacidad NSFW declarada lo hace apto para plataformas con contenido para adultos, siempre que se cumplan los requisitos legales y de edad.
- Despliegue local en estaciones de trabajo: la versión Q4_K_M (17,0 GB) cabe en GPU de 24 GB y permite reescritura por lotes sin depender de la nube, con llama.cpp.
- Experimentación en investigación sobre reescritura literaria: útil para estudiar pipelines de puntuación más reescritura y el efecto de la cadena de pensamiento larga en la calidad del texto.
- Servicio de alto rendimiento con FP8 y MTP: el autor indica que la variante FP8 (W8A8, 30,4 GB) es la misma que usa en producción, adecuada para servir con vLLM en GPU de 48 GB o 72 GB.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una ablación de parámetros de muestreo sobre 4 textos reales de 1.259 a 2.997 caracteres, con 6 configuraciones × 3 repeticiones = 72 ejecuciones, medida con la métrica interna JEV (menor es mejor):

| Grupo de muestreo | Configuración | Tasa de truncamiento | JEV total medio (original: 0,1662) | Proporción ≥0,3 (original: 21,1 %) |
|---|---|---|---|---|
| Línea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3 % |
| Solo sin penalización | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1 % |
| Penalización ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2 % |
| Baja temperatura conservadora | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0 % |
| Predeterminada recomendada | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7 % |

El autor advierte de que estas cifras provienen de la variante FP8 con MTP k=2 y que no se ha realizado una evaluación JEV completa por cada nivel de cuantización en esta generación.

## Requisitos de hardware

- VRAM estimada para esta versión Q4_K_M: 17,0 GB de pesos; el autor indica que funciona en GPU de 24 GB y recomienda IQ4_XS (14,4 GB) para GPU de 16 GB.
- GPU recomendadas: 24 GB para Q4_K_M; 16 GB para IQ4_XS; 32 GB o más para Q8_0 (29,0 GB) y FP8; 48 GB o 72 GB para FP8 en producción.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (por ejemplo, RTX 3090 o RTX 4090) con Q4_K_M, y en 16 GB con IQ4_XS.
- Opciones de despliegue: llama.cpp (llama-server), vLLM (con MTP y FP8/NVFP4), y presumiblemente cualquier backend compatible con GGUF; NVFP4 requiere GPU Blackwell.
- Latencia y throughput: no disponibles. El autor solo señala que el borrador externo DFlash2 mejora entre un 9 % y un 12 % con concurrencia ≤4 respecto al MTP integrado k=2, y empeora a concurrencia 8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | 27,3B denso | 16.384 en el ejemplo de despliegue | Reescritura de novela web china, NSFW, CoT largo | Apache 2.0 | Hugging Face, 8 formatos |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Modelo generalista | No disponible en la información | Hugging Face |
| rewrite3 (generación anterior de la familia) | No disponible | No disponible | Reescritura de novela web | No disponible | Referenciado en la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de rewrite4-medium con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para chino y para la tarea de reescritura de novelas web; su uso generalista no está validado.
- La model card declara capacidades NSFW: su uso debe cumplir la normativa aplicable y las políticas de las plataformas de destino.
- Es un modelo de cadena de pensamiento larga (6.000 a 10.000 caracteres): incrementa el coste por petición y puede truncar si max_tokens es insuficiente.
- Con repetition_penalty distinto de 1,0 el autor documenta pérdida de caracteres, sustituciones extrañas y errores de concordancia; hay que mantenerlo en 1,0.
- Es obligatorio usar el INSTRUCTION.txt de este repositorio; mezclar la versión de rewrite3 o prescindir del prompt degrada gravemente la calidad.
- Riesgo de alucinación y de alteración de hechos del original, especialmente con parámetros de muestreo agresivos.
- No hay información sobre sesgos, evaluación de seguridad ni datos de entrenamiento detallados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene sus propias condiciones, que no se detallan en la información disponible.
- Cero descargas y cero «likes»: no hay validación independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q4km
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Versión GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Versión GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Versión GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
