# audnai/penclaw-Ergo-unrestricted

## Resumen

`audnai/penclaw-Ergo-unrestricted` es una variante cuantizada y sin restricciones de contenido ("uncensored") del modelo base `Amazon-FMR/Ergo`, publicada por el usuario `audnai` en Hugging Face. Se distribuye en formato safetensors con cuantización de 8 bits en formato MXFP4, y esta etiquetada como un modelo MoE (Mixture of Experts) orientado a generacion de texto conversacional. El autor no ha publicado informacion tecnica adicional en los metadatos disponibles: no consta arquitectura detallada, numero de parametros, longitud de contexto ni idiomas soportados.

La relevancia de esta ficha es limitada y debe leerse con cautela: se trata de un derivado de terceros con muy poca traccion (76 descargas, 4 likes en el momento de la consulta), sin model card tecnica, con acceso restringido (gated) y bajo una licencia personalizada (`amazon-ergo-open-weight-license`) cuyos terminos no se detallan en la informacion proporcionada. El repositorio ocupa 626 GB, lo que sugiere pesos de gran tamano, pero el propio Hugging Face advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun tags; detalle no disponible) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos indican que el modelo es un MoE (Mixture of Experts) derivado de `Amazon-FMR/Ergo`, con cuantizacion de 8 bits en formato MXFP4. No se dispone de informacion sobre el numero de expertos, la dimension del modelo, el mecanismo de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento del modelo base.

Tampoco consta si el ajuste "unrestricted" se realizo mediante fine-tuning, ablacion de capas de rechazo, DPO u otra tecnica, ni que volumen de datos se empleo. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation).
- Etiquetado como "uncensored", lo que implica que el autor declara haber reducido o eliminado filtros de rechazo, aunque no se documenta el metodo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado de chat conversacional sin filtros: el modelo puede emplearse en entornos de investigacion controlados para estudiar el comportamiento de modelos sin capas de rechazo, siempre que se cumplan los terminos de la licencia y las politicas de acceso restringido.
- Evaluacion comparativa de cuantizacion MXFP4: al ser una variante cuantizada de un modelo base, permite medir el impacto de la cuantizacion de 8 bits en calidad de generacion frente al modelo original.
- Experimentos de seguridad y red-teaming: util para investigadores que necesitan un modelo que no rechace peticiones sensibles con el fin de estudiar riesgos, sesgos y vectores de abuso en entornos aislados.
- Generacion de texto creativo en dominios con restricciones editoriales estrictas: el caracter "unrestricted" puede resultar util en ficcion o guiones donde los filtros estandar bloquean contenido legitimo, sujeto a revision humana.
- Investigacion sobre alineacion y comportamiento de modelos derivados: permite comparar respuestas del modelo base frente a la variante sin restricciones para analizar el efecto de las tecnicas de ajuste.
- Despliegue interno en infraestructura con GPU de gran memoria: dado el tamano del repositorio (626 GB), solo es viable en entornos con hardware de datacenter y acceso autorizado, por lo que su uso practico queda acotado a laboratorios y equipos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 626 GB, pero Hugging Face advierte explicitamente que no debe inferirse VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible; por el tamano del repositorio, es previsible que requiera hardware de datacenter (A100/H100 con memoria agregada), pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible; improbable dado el tamano del repositorio.
- Opciones de despliegue: no disponible. El formato safetensors con cuantizacion MXFP4 sugiere compatibilidad con stacks que soporten ese formato, pero no se documenta ningun runtime concreto (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| audnai/penclaw-Ergo-unrestricted | no disponible | no disponible | amazon-ergo-open-weight-license | Restringido (gated) | Derivado cuantizado MXFP4 de Amazon-FMR/Ergo |
| Amazon-FMR/Ergo (modelo base) | no disponible | no disponible | amazon-ergo-open-weight-license | no disponible | Modelo original del que deriva esta variante |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay datos verificables de arquitectura, parametros, contexto ni entrenamiento.
- El etiquetado "uncensored" implica un mayor riesgo de generar contenido danino, sesgado o ilegal; requiere filtros y supervision en cualquier uso real.
- Riesgo de alucinacion: no evaluado ni documentado.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Licencia `amazon-ergo-open-weight-license`: es una licencia personalizada de terceros cuyos terminos no se detallan en la informacion proporcionada; es imprescindible revisarla antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su distribucion y reproducibilidad.
- Recuento de parametros sin verificar: Hugging Face advierte de no inferir tamano de pesos ni VRAM a partir de el.
- Traccion muy baja (76 descargas, 4 likes): no hay evidencia de validacion por parte de la comunidad.
- Tamano del repositorio (626 GB): coste de almacenamiento y despliegue muy elevado.

## Enlaces

- Hugging Face: https://huggingface.co/audnai/penclaw-Ergo-unrestricted
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo (referenciado en los metadatos; no verificado)
