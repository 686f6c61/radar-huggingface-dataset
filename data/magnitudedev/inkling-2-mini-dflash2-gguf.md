# magnitudedev/Inkling-2-Mini-DFlash2-GGUF

## Resumen

Inkling-2-Mini-DFlash2-GGUF es una conversion a formato GGUF del modelo borrador (drafter) especulativo `incoai/Inkling-2-Mini-DFlash2`, publicada por el usuario magnitudedev para su uso con el runtime Magnitude. No se trata de un modelo generativo autonomo, sino de un componente de decodificacion especulativa que acelera la inferencia del modelo objetivo Inkling 2 Mini (thinkingmachines/Inkling-2-Mini) prediciendo multiples tokens candidatos que el modelo grande verifica despues.

El artefacto contiene 494.983.424 parametros (aproximadamente 495 millones) distribuidos en 81 tensores, y se distribuye como una conversion BF16 byte-exacta del checkpoint original, sin dequantizar ni recuantizar. El repositorio ocupa 1,0 GB y esta publicado bajo licencia Apache 2.0.

Su relevancia es practica: la decodificacion especulativa con un drafter pequeno bien alineado permite reducir la latencia de generacion sin alterar la distribucion de salida del modelo objetivo, siempre que se use el runtime adecuado. La model card advierte explicitamente que el archivo incorpora metadatos `dflash.*` propios del cargador `dflash` de Magnitude, que otros runtimes no esperan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador especulativo con atencion de ventana deslizante, convolucion agrupada corta y selector de candidatos bilineal (DFlash 2) |
| Parametros totales | 494.983.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 2048 en las cinco capas indicadas) |
| Tipos de cuantizacion | BF16 (unica variante publicada, byte-exacta respecto al checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Inkling-2-Mini-DFlash2-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de tipo DFlash 2. La model card describe una geometria concreta: atencion no causal en el bloque borrador (`dflash.attention.causal = false`), patron de ventana deslizante por capa `[true, true, true, true, true]` con tamano de ventana 2048, convolucion agrupada corta con kernel 2 y grupo 16, y un selector de candidatos bilineal con rango 256 y top-k 16. El logit softcap final es de 30,0 y se aplica despues de la correccion del selector (`dflash.selector_softcap_mode = "after_correction"`).

La conversion preserva los 81 tensores del checkpoint original en BF16 sin dequantizar ni recuantizar, y se ha verificado byte-exacta contra los safetensors de origen (revision `4f9088ea66c21f2b99ed657d1941c306b03e84d2`, SHA-256 `605d384c6c1f2ef1589d6a4f607df4a0a7d066767b4e6ee20f2a26b032d057a6`). Los metadatos se derivaron de la configuracion del checkpoint y de la implementacion de referencia de Inco (`sglang_inkling_dflash2.py`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone multiples tokens por paso que el modelo objetivo Inkling 2 Mini verifica.
- No es un modelo autonomo: requiere el modelo objetivo correspondiente para producir texto final.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia.
- Capacidades multilingues: no disponible.
- Capacidades especiales: seleccion de candidatos mediante selector bilineal y softcap aplicado tras la correccion; atencion no causal dentro del bloque borrador.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el drafter junto al modelo objetivo Inkling 2 Mini en el runtime Magnitude para reducir la latencia por token generado manteniendo la salida del modelo grande.
- Servidores de chat de baja latencia: usar la decodificacion especulativa para mejorar el tiempo hasta el primer token efectivo en conversaciones multi-turno, siempre que el backend soporte el cargador `dflash`.
- Generacion por lotes en GPU unica: al ocupar aproximadamente 1 GB en BF16, el drafter deja espacio de VRAM para el modelo objetivo en la misma GPU.
- Investigacion en decodificacion especulativa: servir como referencia reproducible byte-exacta para comparar implementaciones de DFlash 2 frente a la de Inco.
- Evaluacion de runtimes: validar si un motor de inferencia respeta los metadatos `dflash.*` (causalidad, ventana deslizante, softcap, geometria del selector) antes de adoptarlo.
- Pruebas de regresion de calidad: comparar la distribucion de salida con y sin drafter para verificar que la aceleracion no altera el resultado del modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el archivo BF16 del drafter (repo de 1,0 GB), mas la VRAM necesaria para el modelo objetivo Inkling 2 Mini.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un drafter de 495 millones de parametros en BF16, es viable en GPU consumer con suficiente memoria libre junto al modelo objetivo.
- Cabe en GPU consumer: si, el drafter por si solo; el requisito conjunto depende del modelo objetivo, cuyo tamano no se detalla.
- Opciones de despliegue: runtime Magnitude con cargador `dflash`. Otros runtimes no estan soportados segun la model card, ya que no esperan los metadatos `dflash.*` incluidos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2-GGUF (este) | 494.983.424 | ventana deslizante 2048 (por capa) | Drafter especulativo para Inkling 2 Mini | Apache 2.0 | GGUF en Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | Drafter especulativo (checkpoint original) | no disponible | Safetensors en Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo objetivo generativo | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Inkling 2 Mini no genera texto utilizable.
- Dependencia estricta del runtime: los metadatos `dflash.*` son especificos del cargador de Magnitude; otros motores pueden ignorarlos o fallar al cargarlo.
- Solo se publica variante BF16; no hay cuantizaciones de menor precision en este repositorio.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad del drafter; la verificacion del modelo objetivo deberia mitigar desviaciones, pero no se documenta empiricamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo objetivo y del checkpoint base antes de desplegar en produccion.
- Model card marcada con `inference: false`: el artefacto esta pensado como componente auxiliar, no como modelo servible por si mismo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/magnitudedev/Inkling-2-Mini-DFlash2-GGUF
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Revision del checkpoint base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2/tree/4f9088ea66c21f2b99ed657d1941c306b03e84d2
- Implementacion de referencia de Inco: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2/blob/4f9088ea66c21f2b99ed657d1941c306b03e84d2/sglang_inkling_dflash2.py
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Magnitude: https://github.com/magnitudedev/magnitude
