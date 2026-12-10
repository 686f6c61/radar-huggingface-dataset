# dwmcqueen/c64-devstral2-e2

## Resumen

c64-devstral2-e2 es un ajuste fino mediante LoRA y SFT del modelo mistralai/Devstral-Small-2-24B-Instruct-2512, especializado en programación para Commodore 64: generación de ensamblador 6502 para KickAssembler, ACME, 64tass y ca65, respuesta a preguntas sobre la máquina y seguimiento de instrucciones específicas de la plataforma. Lo desarrolla dwmcqueen y se publica bajo licencia Apache-2.0, heredada del modelo base. Es relevante porque aplica un pipeline de verificación poco habitual: cada programa generado en el conjunto de entrenamiento se ejecutó en el emulador VICE (PAL) y solo se conservó si superaba comprobaciones de comportamiento (temporización de raster, registros de sprite, registros SID, píxeles de bitmap y límites de tamaño).

Se trata de la iteración e2, un checkpoint de investigación y no un modelo terminado. El autor declara explícitamente que no superó el test de éxito preregistrado (se exigía una puntuación experta de al menos 20/31 y un holdout de al menos 8/15; se obtuvieron 19,0 y 5,3). El repositorio ocupa 1,5 GB e incluye el adaptador LoRA (r=64, α=128), su configuración y una cuantización GGUF IQ4_XS de 13 GB para llama.cpp.

El modelo es solo texto (la torre de visión del base queda sin usar), está entrenado con prompts en inglés y se distribuye como asistente de borrador: la salida debe validarse en un emulador, porque los fallos típicos son de precisión (una línea de raster desviada, un nibble de color incorrecto, 14 bytes por encima de un límite de tamaño), no de conocimiento de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Devstral-Small-2-24B-Instruct-2512); ajuste fino LoRA sobre el modelo base |
| Parametros totales | 24B (modelo base; el adaptador LoRA es de rango 64) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (GGUF publicado); el adaptador se entrena en bf16 y el merge dequantiza el base FP8 a bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (IQ4_XS) |

## Arquitectura y entrenamiento

El modelo parte de Devstral-Small-2-24B-Instruct-2512, un transformer de 24B parámetros publicado en FP8. Sobre él se aplica un ajuste fino supervisado (SFT) con LoRA de rango 64 y α=128. El adaptador se entrenó contra el base en bf16; el proceso de merge dequantiza el base FP8 a bf16, suma el delta LoRA y cuantiza a IQ4_XS. Los pesos publicados heredan, por tanto, el redondeo FP8 del base además de la cuantización IQ4_XS.

El conjunto de datos de SFT contiene 28.407 filas, de las cuales 6.194 (21,8 %) son pares expertos de C64 verificados en VICE, generados mediante familias de tareas parametrizadas. Cada programa generado se ejecutó en un C64 PAL emulado y tuvo que superar comprobaciones de comportamiento (temporización de raster, registros de sprite, registros SID, píxeles de bitmap, límites de tamaño) antes de conservarse. Se aplicó además una guarda anti-regurgitación: la mayor superposición literal con cualquier fila de entrenamiento es de 20 palabras (umbral 40), medida sobre 840 muestras en las tres semillas. La guarda rechaza cualquier fila generada que comparta una ventana de código larga con una referencia de benchmark reservada, de modo que ninguna tarea de benchmark se entrenó directamente.

## Capacidades

- Generación de ensamblador 6502 para cuatro ensambladores distintos: KickAssembler, ACME, 64tass y ca65.
- Respuesta a preguntas técnicas sobre la arquitectura y el hardware del Commodore 64.
- Seguimiento de instrucciones específicas de C64 en tareas de código.
- Generación de código sujeta a restricciones de tamaño y comportamiento verificables en emulador.
- Capacidad de razonamiento y código heredada del modelo base Devstral de 24B.
- Solo texto: no procesa imágenes ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico específico en la información disponible.

## Casos de uso

- Borrador de rutinas de raster: el modelo genera código de temporización de raster para KickAssembler o ACME que el desarrollador valida en VICE; es adecuado porque el entrenamiento incluyó comprobaciones de temporización de raster, aunque el propio autor señala esta área como la más débil.
- Configuración de sprites: redacción de código que manipula registros de sprite (posición, color, expansión) para posterior verificación en emulador, aprovechando los pares expertos verificados sobre registros de sprite.
- Programación de audio SID: generación de rutinas que escriben en los registros del chip SID, con la salvedad de que la validación debe hacerse ejecutando el programa en VICE.
- Conversión entre ensambladores: reescritura de fragmentos de 6502 entre los dialectos de KickAssembler, ACME, 64tass y ca65, ya que el ajuste cubre explícitamente los cuatro.
- Asistencia educativa sobre el C64: respuesta a preguntas sobre la máquina y su programación en inglés, útil como apoyo a quienes aprenden ensamblador 6502.
- Generación de gráficos por bitmap: producción de código que pinta píxeles en modo bitmap, sujeto a comprobaciones de píxeles de bitmap en el pipeline de verificación del autor.
- Ajuste a límites de tamaño: elaboración de rutinas que deben caber en un presupuesto de bytes concreto, teniendo en cuenta que el modelo comete errores de precisión de decenas de bytes que hay que corregir.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de tres semillas: 42, 1 y 2):

| Metrica | Pilot | e2 |
|---|---|---|
| Expert codegen bench (estricto, /31) | 9,7 | 19,0 |
| Expert holdout (/15) | no disponible | 5,3 |
| Gate task pass (/60) | 0,933 | 0,961 |
| C64 QA (/200) | 0,727 | 0,743 |
| Dev set (/90) | 4,0 | 36,7 |
| Racha literal más larga frente a datos de entrenamiento | 34 palabras | 20 palabras |

El test preregistrado en el paso 10 exigía experto ≥ 20 y holdout ≥ 8; ambos quedaron por debajo (19,0 y 5,3). El bench subió el doble de rápido que el holdout no visto, por lo que parte de la mejora es adyacente al bench y no general. Las tres semillas superaron la puerta experta de 18/31.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF IQ4_XS publicado ocupa 13 GB, por lo que se necesita algo más de 13 GB de VRAM para cargarlo completo en GPU.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan tarjetas con 16 GB o más de VRAM.
- Cabe en GPU de consumo con 16 GB o más (por ejemplo, variantes de gama alta con 16 GB); en tarjetas de 8-12 GB requeriría cuantizaciones más agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp es el runtime indicado explícitamente para el GGUF; el adaptador LoRA en safetensors requiere cargar el modelo base y aplicar el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| c64-devstral2-e2 | 24B (base) + LoRA r=64 | no disponible | Ensamblador 6502 para C64 | apache-2.0 | Hugging Face, GGUF y adaptador |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B | no disponible | Código general | apache-2.0 | Hugging Face (modelo base) |
| Alternativas específicas de C64 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Checkpoint de investigación, no modelo terminado: no superó el test de éxito preregistrado (experto 19,0 frente a 20 exigido; holdout 5,3 frente a 8 exigido).
- Fallos de precisión: una línea de raster desviada, un nibble de color incorrecto o un programa 14 bytes por encima de un límite de tamaño; el conocimiento de la plataforma es correcto, pero la exactitud no.
- Los efectos de temporización y raster son el área más débil.
- Modelo solo texto; la torre de visión del base no se utiliza.
- Entrenado con prompts en inglés; el rendimiento con otros idiomas no está documentado.
- Parte de la mejora en el bench es adyacente al bench y no se generaliza al holdout no visto.
- Los pesos publicados acumulan el redondeo FP8 del base y la cuantización IQ4_XS, lo que puede degradar la precisión respecto al adaptador en bf16.
- La salida debe validarse siempre en un emulador antes de usarse en producción.
- Licencia Apache-2.0, que permite uso comercial, pero hereda las condiciones y avisos del modelo base.
- Riesgo de alucinación en detalles técnicos no cubiertos por el conjunto de verificación; el autor no documenta sesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dwmcqueen/c64-devstral2-e2
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
