# anionex/Qwen4-35B-A3B-DFlash2-CJK

## Resumen

Qwen4-35B-A3B-DFlash2-CJK es un modelo borrador (draft model) de decodificación especulativa desarrollado por el usuario anionex, afinado a partir de incoai/Qwen4-35B-A3B-DFlash2. No es un modelo generativo autónomo: es un componente auxiliar de 395 millones de parámetros que propone tokens candidatos para que un modelo principal congelado (Qwen4-35B-A3B en cuantización NVFP4) los verifique en paralelo. Su propósito es acelerar la inferencia del modelo grande sin modificar sus pesos.

La especialización del afinado es el multilingüismo CJK: chino, japonés y coreano, con inglés como cuarto idioma declarado. El autor reporta una mejora de throughput extremo a extremo en chino de 179,57 a 187,74 tokens/s (+4,55 %) sobre RadixArk DFlash2, manteniendo fijo el modelo principal y la configuración de SGLang sobre una RTX PRO 6000 Blackwell. La relevancia práctica es que permite reducir el coste por token en despliegues de producción en lenguas asiáticas sin reentrenar el modelo grande.

El modelo se distribuye en safetensors BF16 (81 tensores, unos 790 MB) bajo licencia Apache 2.0, con un repositorio de 1,7 GB que incluye informe técnico, evidencias de evaluación y scripts de reproducción. Requiere descargar por separado el modelo principal y aplicar parches de compatibilidad con SGLang.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 (multi-token prediction, 7 tokens por paso) sobre arquitectura Qwen4; pesos BF16 |
| Parámetros totales | 395.158.784 (395 M) |
| Parámetros activos | no disponible (no es MoE; el modelo principal Qwen4-35B-A3B sí es MoE) |
| Longitud de contexto | 32K en la configuración de evaluación reportada; no se declara límite propio del borrador |
| Tipos de cuantización | BF16 para el borrador; el modelo principal se usa en NVFP4 (NVIDIA) y Hybrid Q4 (Mac) en las pruebas |
| Idiomas soportados | zh, ja, ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, SHA-256 0cce53cb7f633002eee65e2b2c382606040ce8eb29442c84b335adb34281bf9f) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de tipo DFlash2, inicializado desde incoai/Qwen4-35B-A3B-DFlash2 y conservando su arquitectura. Propone siete tokens siguientes por paso, que el modelo principal congelado verifica en paralelo; el borrador no genera texto final por sí mismo. El entrenamiento se realizó capturando estados de profesor en la ruta de verificación real y agrupando puntos de predicción adyacentes en una misma ventana de entrenamiento, de modo que el objetivo estima directamente cuántas verificaciones requiere completar un segmento de respuesta. El autor describe este enfoque como "tiled reproduction" y publica los scripts de reproducción.

El afinado se centró en lenguas CJK. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo principal asociado, Qwen4-35B-A3B, es un MoE de 35B parámetros totales con 3B activos, y el borrador consume sus embeddings, proyección de salida y cinco vías de características. La innovación destacable es el ajuste del borrador para aumentar la tasa de aceptación de propuestas en chino (25,00 % → 27,40 %) y reducir el número de verificaciones necesarias (13.712 → 12.948 sobre 300 peticiones).

## Capacidades

- Decodificación especulativa multi-token: propone 7 tokens candidatos por paso para verificación paralela por el modelo principal.
- Aceleración de inferencia en chino, japonés, coreano e inglés sobre el modelo Qwen4-35B-A3B congelado.
- Mejora de la tasa de aceptación del borrador: 27,40 % frente al 25,00 % de RadixArk DFlash2 y al 25,40 % de TC-v1.
- Reducción del número de verificaciones por petición: 12.948 frente a 13.712 del original en 300 peticiones chinas.
- Compatibilidad con SGLang mediante parches de compatibilidad incluidos en el repositorio.
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo principal.
- No es un modelo de chat ni de razonamiento autónomo; su función es exclusivamente acelerar la generación del modelo grande.

## Casos de uso

- Servicio de chat en chino a gran escala: desplegar el borrador junto al Qwen4-35B-A3B en NVFP4 sobre SGLang para elevar el throughput de 179,57 a 187,74 tokens/s, reduciendo el coste por token en atención al cliente y asistentes conversacionales.
- Traducción y generación de contenido en japonés y coreano: el afinado reporta +4,76 % en japonés y +3,52 % en coreano frente al borrador original, útil en pipelines de localización con volumen alto.
- Despliegue en estaciones Blackwell: usar RTX PRO 6000 Blackwell con NVFP4 y SGLang para servir el modelo principal con el borrador CJK en entornos de inferencia de baja latencia.
- Evaluación comparativa de borradores: el repositorio incluye evidencias, intervalos de confianza pareados y scripts para reproducir las mediciones, útil para equipos que comparan esquemas de decodificación especulativa.
- Investigación en decodificación especulativa: la metodología de captura de estados de profesor en la ruta de verificación real sirve como base para afinar borradores en otras lenguas o dominios.
- Pruebas en hardware de consumo Apple: el autor reporta resultados en un M5 Pro con Hybrid Q4 y contexto de 4K, aunque en ese entorno el borrador CJK no supera al MTP nativo en preguntas cortas (28,70 frente a 33,84 tokens/s).

## Benchmarks y rendimiento

Resultados de throughput extremo a extremo en chino sobre RTX PRO 6000 Blackwell, NVFP4, SGLang, 32K de contexto, 100 preguntas con tres repeticiones, generación codiciosa y máximo de 128 tokens de salida:

| Borrador DFlash2 | Tokens/s ↑ | Salida por verificación (AL) ↑ | Tasa de aceptación ↑ |
|---|---:|---:|---:|
| RadixArk DFlash2 | 179,57 | 2,736 | 25,00 % |
| IncoAI DFlash2 | 179,46 | 2,737 | 25,00 % |
| DFlash2 TC-v1 | 180,11 | 2,762 | 25,40 % |
| DFlash2-CJK | 187,74 | 2,901 | 27,40 % |

Mejoras relativas reportadas: +4,55 % frente a RadixArk (intervalo de confianza del 95 % pareado: +3,31 % a +5,77 %); +4,23 % frente a TC-v1; +4,61 % frente a IncoAI en chino y −0,52 % en inglés. Por lengua frente al original: japonés +4,76 %, coreano +3,52 %, inglés +0,68 %, código +1,31 % (los dos últimos con intervalos que cruzan cero). En caracteres chinos por segundo, de 145,16 a 151,68 en las 91 preguntas íntegramente en chino. En FLORES-200 de chino simplificado, +1,46 % frente a RadixArk, aunque sigue por debajo de la decodificación sin borrador.

Comparativa de esquemas de decodificación en la misma máquina (tokens/s, chino, 100 preguntas, tres rondas):

| Esquema | NVIDIA (NVFP4, 32K) | Mac M5 Pro (Hybrid Q4, 4K) |
|---|---:|---:|
| Sin borrador (AR) | 129,33 | 29,45 |
| MTP nativo | 179,73 | 33,84 |
| RadixArk DFlash2 | 179,57 | 28,59 |
| IncoAI DFlash2 | 179,46 | 28,22 |
| DFlash2-CJK | 187,74 | 28,70 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible, ya que el modelo no es generativo autónomo.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 790 MB en BF16; se suma a la memoria del modelo principal Qwen4-35B-A3B.
- VRAM del modelo principal: depende de la cuantización; NVFP4 sobre RTX PRO 6000 Blackwell en la configuración de referencia, Hybrid Q4 en Mac.
- GPU recomendadas: RTX PRO 6000 Blackwell para el despliegue de referencia; Apple M5 Pro validado en configuración reducida (4K de contexto).
- GPU de consumo: no se han publicado pruebas en RTX 4090 u otras GPU de consumo en la información disponible.
- Motor de despliegue: SGLang con parches de compatibilidad incluidos en el repositorio; se requiere Linux x86-64, CUDA 13, Python 3.12 y uv.
- Latencia y throughput: 187,74 tokens/s en chino sobre la configuración de referencia; el objetivo declarado de 1,20× frente al original requeriría un 14,78 % adicional sobre la velocidad actual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput chino (tok/s) | Aceptación | Licencia |
|---|---:|---|---:|---:|---|
| DFlash2-CJK (este) | 395 M | 32K (config. eval.) | 187,74 | 27,40 % | Apache 2.0 |
| RadixArk Qwen4-35B-A3B-DFlash2 | no disponible | 32K (config. eval.) | 179,57 | 25,00 % | no disponible |
| IncoAI Qwen4-35B-A3B-DFlash2 | no disponible | 32K (config. eval.) | 179,46 | 25,00 % | no disponible |
| DFlash2 TC-v1 | no disponible | 32K (config. eval.) | 180,11 | 25,40 % | no disponible |
| MTP nativo de Qwen4 | integrado en el principal | 32K (config. eval.) | 179,73 | no disponible | no disponible |

Los tres borradores comparables son variantes del mismo esquema DFlash2 sobre el mismo modelo principal; la diferencia medible es la tasa de aceptación y el throughput resultante. En Mac, el MTP nativo supera a todos los borradores DFlash2 en preguntas cortas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas finales ni puede usarse sin el modelo principal Qwen4-35B-A3B y el motor SGLang con parches.
- Las mejoras de velocidad son específicas de la configuración medida (NVFP4, SGLang, 32K, generación codiciosa); en Mac y en contexto de 4K el borrador CJK no supera al MTP nativo.
- En inglés y código los intervalos de confianza cruzan cero: no puede descartarse una ligera regresión.
- La reproducibilidad exacta no está garantizada: el autor documenta que una nueva ejecución codiciosa en el mismo motor puede cambiar la salida, y que las distribuciones del segundo token difieren de la decodificación sin borrador en pruebas de muestreo aleatorio.
- El objetivo de 1,20× de aceleración no se alcanza; queda un 14,78 % adicional por conseguir.
- El alcance lingüístico se limita a zh, ja, ko y en; no se declara soporte para otras lenguas, incluido el español.
- El repositorio tiene 39 descargas y 1 like en el momento de la consulta: es un artefacto de investigación con validación comunitaria limitada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo principal tiene su propia licencia, que debe verificarse por separado.
- No se han publicado evaluaciones de sesgo ni de alucinación, ya que el borrador no genera contenido de forma autónoma.

## Enlaces

- Hugging Face: https://huggingface.co/anionex/Qwen4-35B-A3B-DFlash2-CJK
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo principal congelado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/b5e5f103d0413640b83981af5b9cb932fd0e6d53
- ModelScope: https://modelscope.cn/models/Anionex/Qwen4-35B-A3B-DFlash2-CJK
- Repositorio GitHub: https://github.com/Anionex/qwen4-dflash2-cjk
- Informe técnico (PDF): https://huggingface.co/Anionex/Qwen4-35B-A3B-DFlash2-CJK/resolve/main/report/REPORT.pdf
- Informe técnico (Markdown): report/REPORT.md
- Resultados crudos de evaluación: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/summary/paired_results.md
- Reproducción del entrenamiento: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/tiled-reproduction.md
- Seguimiento FLORES-200: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/flores200/followup/README.md
- Notas de investigación: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/research-notes.md
- Auditoría de muestreo: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/sampling-audit.md
- Resultados en Mac: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/mac/results.md
- Intervalos conjuntos en chino: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/summary/chinese_speed.json
- Licencia: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/LICENSE
