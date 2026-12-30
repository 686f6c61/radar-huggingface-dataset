# ciruai/M5-Ultra-CVQ-Ling-3.3-Flash-DSpark

## Resumen

M5-Ultra-CVQ-Ling-3.3-Flash-DSpark es un modelo borrador (drafter) especulativo compacto cuantizado en CVQ v4.0 (2,50 bits por peso) que acompaña al modelo principal Ling-3.3-flash-dspark de inclusionAI. Lo publica el usuario ciruai bajo el paraguas "Ciru RCS for Mac" y esta pensado para acelerar la inferencia de Ling-3.3-flash en equipos Apple Silicon (concretamente los Apple M5) mediante decodificacion especulativa verificada de forma exacta por el modelo objetivo.

El repo ocupa 2,7 GB y reduce el tamano de descarga frente a los 12,9 GB del modelo BF16 equivalente a unos 2,5 GiB, con una latencia de borrador de aproximadamente 2,6 ms y una huella activa de shortlist de unos 85 MiB. Es un ejemplo de cuantizacion agresiva orientada a memoria unificada en Mac: no sustituye al modelo principal, sino que se instala junto a cualquier edicion de Ling-3.3-flash (FP8, Fast 4-bit MoE, CVQ 256 GB o CVQ 512 GB) en Ciru RCS for Mac.

Su relevancia actual reside en que la decodificacion especulativa permite aumentar el throughput de generacion sin sacrificar exactitud, ya que cada token propuesto por el borrador se verifica de forma exacta contra el modelo objetivo. La ficha siguiente se limita a los datos disponibles en la informacion proporcionada; el resto se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (segun tag del repositorio); CVQ para cuantizacion y comportamiento de borrador especulativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CVQ v4.0 a 2,50 bits por peso; el modelo base soporta FP8 y cuantizaciones 4-bit MoE segun la model card |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (tag del repo) con custom_code; modelo base cuantizado en fp8 |

## Arquitectura y entrenamiento

El repositorio se etiqueta con la arquitectura bailing_moe_v3_vl, lo que indica que el modelo base Ling-3.3-flash-dspark es un transformer de tipo Mixture of Experts orientado a texto (y con componente vision-language segun la nomenclatura "vl"). Este repositorio no contiene el modelo completo, sino un borrador especulativo de la familia DSpark derivado de Ling-3.3-flash, cuantizado mediante CVQ v4.0 a 2,50 bits por peso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas como RLHF, DPO o SFT en la informacion proporcionada. El rasgo tecnico destacable documentado es el mecanismo de decodificacion especulativa: el borrador propone tokens con ~2,6 ms de latencia y una huella activa de shortlist de ~85 MiB, y el modelo objetivo los verifica exactamente. El objetivo es mantener la fidelidad del modelo principal mientras se reduce el coste por token generado.

## Capacidades

- Generacion de texto (pipeline_tag text-generation) en el marco de decodificacion especulativa que ejerce como drafter del modelo principal.
- Aceleracion del throughput de generacion mediante propuesta de tokens candidatos verificados exactamente por Ling-3.3-flash.
- Soporte multilingues limitado a ingles y chino (en, zh) segun los metadatos del repositorio.
- Cuantizacion extrema (2,50 bits por peso) pensada para memoria unificada de Apple Silicon (tag apple-silicon).
- Integracion con el ecosistema Ciru RCS for Mac como companion de las distintas ediciones de Ling-3.3-flash.
- Tool calling, function calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Mac Apple M5: instalar el borrador junto a Ling-3.3-flash en Ciru RCS for Mac y lograr mayor throughput con verificacion exacta de cada token propuesto, sin degradar la calidad respecto al modelo objetivo.
- Despliegue con restricciones de memoria en Apple Silicon: aprovechar los ~2,5 GiB del borrador frente a los 12,9 GB en BF16 para liberar memoria unificada al modelo principal.
- Prototipado rapido de asistentes multilingues en ingles y chino: usar Ling-3.3-flash con el borrador en una estacion M5 para reducir latencia percibida en tareas de generacion conversacional.
- Integracion en flujos de desarrollo para Mac: incorporar la decodificacion especulativa a asistentes de codigo o generacion de documentacion ejecutados en local, reduciendo el tiempo de respuesta por token.
- Evaluacion comparativa de borradores especulativos: servir como referencia de borrador CVQ en estudios de rendimiento de decodificacion especulativa sobre memoria unificada.
- Reproduccion de configuraciones de cuantizacion mixta: combinar el borrador CVQ con ediciones FP8 o Fast 4-bit MoE de Ling-3.3-flash segun la model card para ajustar memoria y latencia a cada Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada en la model card es operativa: ~2,6 ms de latencia de borrador y ~85 MiB de huella activa de shortlist; el rendimiento de extremo a extremo depende del modelo objetivo.

## Requisitos de hardware

- Entorno objetivo: Apple M5 (tag apple-silicon) con memoria unificada.
- Tamanos: repositorio de 2,7 GB; el borrador ocupa ~2,5 GiB frente a 12,9 GB del BF16 equivalente.
- Huella activa estimada del borrador: ~85 MiB de shortlist segun la model card.
- VRAM o memoria unificada total recomendada: no disponible de forma explicita; depende de la edicion de Ling-3.3-flash instalada junto al borrador.
- GPUs de datacenter (A100, H100) o consumer (RTX 4090): no disponible en la informacion proporcionada; el proyecto esta enfocado a Apple Silicon.
- Opciones de despliegue: Ciru RCS for Mac (entorno documentado); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia de borrador: ~2,6 ms; throughput extremo a extremo: no disponible.

## Comparativa con modelos similares

No hay alternativas comparables documentadas en la informacion proporcionada. Se usa como comparacion indirecta el modelo base y sus ediciones:

| Modelo | Tamano | Cuantizacion | Licencia | Proposito |
|---|---|---|---|---|
| M5-Ultra-CVQ-Ling-3.3-Flash-DSpark | 2,7 GB (~2,5 GiB) | CVQ v4.0, 2,50 bpp | MIT | Borrador especulativo para Apple Silicon |
| Ling-3.3-flash BF16 | 12,9 GB | BF16 | no disponible | Modelo objetivo completo |
| Ling-3.3-flash FP8 | no disponible | FP8 | no disponible | Edicion del modelo objetivo |
| Ling-3.3-flash Fast 4-bit MoE | no disponible | 4-bit MoE | no disponible | Edicion del modelo objetivo |
| Ling-3.3-flash CVQ 256 GB / 512 GB | no disponible | CVQ | no disponible | Ediciones cuantizadas del modelo objetivo |

## Limitaciones y advertencias

- Es un borrador especulativo, no un modelo autonomo: genera tokens que deben ser verificados exactamente por Ling-3.3-flash; su utilidad depende del modelo principal.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Licencia MIT del repositorio, aunque las condiciones de uso del modelo base deben consultarse por separado (no disponibles en la informacion proporcionada).
- Riesgo de alucinacion: al tratarse de un borrador, el contenido final proviene del modelo objetivo; conviene verificar configuraciones y versiones de Ciru RCS antes de produccion.
- Enfoque muy especifico a Apple Silicon (M5) y al entorno Ciru RCS for Mac; no hay documentacion de portabilidad a GPUs NVIDIA ni a servidores.
- Repositorio recien creado (0 descargas, 0 likes a la fecha de consulta) y con custom_code: menor madurez y mayor riesgo de problemas de compatibilidad o mantenimiento.
- No hay benchmarks publicados ni informacion sobre contexto maximo, sesgos o requisitos exactos de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/M5-Ultra-CVQ-Ling-3.3-Flash-DSpark
- Modelo base: inclusionAI/Ling-3.3-flash-dspark (referenciado en los metadatos; no se proporciona URL directa en la busqueda)
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
