# electroglyph/Loyal-Puli-1.5-30B-uncensored-lucid2-v2

## Resumen

Loyal-Puli-1.5-30B-uncensored-lucid2-v2 es un modelo de lenguaje de 30.000 millones de parametros publicado por el usuario electroglyph en Hugging Face. Por el nombre se trata de una variante "uncensored" (sin los filtros de rechazo habituales de los modelos alineados) afinada a partir del modelo base Puli 1.5 30B, presumiblemente mediante la tecnica o el pipeline denominado "lucid2" en su version 2.

La ficha publica del modelo en Hugging Face no incluye informacion tecnica: no declara licencia, idiomas, pipeline ni arquitectura, y no se han publicado resultados de benchmarks. El modelo registra 18 likes y 0 descargas en el momento de la consulta, y fue creado y actualizado el 29 de diciembre de 2026, lo que indica una publicacion muy reciente.

Su relevancia para desarrolladores e investigadores es limitada pero concreta: se trata de un ajuste de una familia de modelos de 30B orientado a eliminar el comportamiento de rechazo, lo que interesa a quienes evaluan modelos sin capas de censura para tareas de investigacion o generacion creativa. Sin embargo, la ausencia total de documentacion tecnica obliga a validarlo por cuenta propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (segun el nombre del modelo; no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la ficha de Hugging Face ni en los metadatos disponibles. El nombre indica que se trata de un ajuste ("finetune" o fusion) del modelo Puli 1.5 30B con la variante "lucid2" en su version 2, y que el ajuste esta orientado a eliminar la censura ("uncensored"). Se desconoce si el pipeline "lucid2" corresponde a un metodo de alineacion, una ablacion de direcciones de rechazo, un DPO con datos desinhibidos o una fusion de modelos.

Tampoco hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en flujo abierto sin los filtros de rechazo tipicos de los modelos alineados.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Puli 1.5 30B, no documentadas en la ficha.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar el comportamiento de un 30B sin capas de rechazo frente a su version alineada, analizando que tipos de peticiones cambian y como se degrada la utilidad en tareas sensibles.
- Generacion creativa sin restricciones de rechazo: escritura de ficcion con temas adultos o controvertidos donde los modelos alineados suelen negarse, siempre que el despliegue cumpla la legislacion aplicable.
- Red teaming y evaluacion de seguridad: uso como sujeto de prueba para medir la eficacia de filtros externos y clasificadores de contenido desplegados en el pipeline.
- Generacion de codigo en local: con un modelo de 30B y cuantizacion en 4 bits cabe en GPUs de consumo de 24 GB, lo que permite asistencia de codigo sin conexion y sin dependencias de API.
- Sustitucion de modelos alineados en flujos creativos internos: en entornos editoriales o de investigacion donde el rechazo sistematico del modelo supone una friccion innecesaria y existe revision humana posterior.
- Experimentos de fusion y ajuste: al ser un ajuste de la familia Puli 1.5, sirve como punto de partida para nuevas iteraciones de "uncensoring" o de especializacion por dominio, evaluando el coste en rendimiento frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con 30B: aproximadamente 60 GB en fp16/BF16, unos 30-32 GB en cuantizacion de 8 bits (int8) y unos 16-18 GB en cuantizacion de 4 bits (GGUF Q4_K_M).
- GPU recomendadas: A100 80 GB o H100 80 GB en precision completa; L40S 48 GB o A6000 48 GB en 8 bits; RTX 4090 24 GB o RTX 5090 para 4 bits.
- Cabe en GPU de consumo en cuantizacion de 4 bits (RTX 4090, RTX 3090, RTX 5090) con contexto moderado; en 5-6 bits queda muy justo en 24 GB.
- Opciones de despliegue: vLLM o TGI para precision completa/8 bits en servidor; llama.cpp u Ollama para cuantizaciones GGUF en local. No se dispone del formato de pesos publicado, por lo que la disponibilidad de GGUF depende de que el autor o terceros lo generen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loyal-Puli-1.5-30B-uncensored-lucid2-v2 | 30B (segun nombre) | no disponible | no disponible | Hugging Face |
| Puli 1.5 30B (modelo base presumible) | 30B | no disponible | no disponible | no disponible en esta informacion |
| Otras variantes "uncensored" de 30B | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables de los que se disponga de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se declaran arquitectura, contexto, licencia, idiomas ni formatos; cualquier uso en produccion requiere evaluacion propia.
- Modelo etiquetado como "uncensored": previsiblemente reducira o eliminara los rechazos ante contenido sensible, con mayor riesgo de generar contenido inapropiado, ilegal o danino; requiere filtros y revision humanos externos.
- Riesgo de alucinacion no cuantificado, al no existir benchmarks publicados.
- Posible degradacion de capacidades respecto al modelo base tras el proceso de "uncensoring": no verificable con los datos disponibles.
- Licencia no declarada: no se puede garantizar el uso comercial ni las condiciones de redistribucion; debe consultarse al autor antes de cualquier despliegue.
- 0 descargas registradas y publicacion muy reciente: no existe evidencia comunitaria de estabilidad, calidad ni soporte.
- Sin confirmacion de que existan cuantizaciones GGUF, presets de llama.cpp ni integraciones en vLLM/TGI.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Loyal-Puli-1.5-30B-uncensored-lucid2-v2
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion disponible.
