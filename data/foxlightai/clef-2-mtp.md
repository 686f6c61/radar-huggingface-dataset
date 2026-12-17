# FoxlightAI/clef-2-mtp

## Resumen

FoxlightAI/clef-2-mtp es un artefacto auxiliar de decodificacion especulativa (denominado "MTP sidecar") derivado del modelo base Cloudflare/clef-2. No es un modelo autonomo: contiene unicamente las cabezas de multi-token prediction (MTP) que utiliza el framework Skulk para acelerar la inferencia del modelo objetivo mediante decodificacion especulativa. El repositorio, de 1,7 GB, fue generado con la herramienta skulk-weights-publisher 0.1.0 a partir de la revision 0fe0dd34811ce7402715d7f37ea48ae3147394df de Cloudflare/clef-2.

Su relevancia radica en que las cabezas se distribuyen en precision completa (bf16, sin cuantizar), ya que actuan como drafter especulativo y la precision determina la tasa de aceptacion de los tokens propuestos. Al ser un sidecar, existe uno por modelo base y sirve para todas las cuantizaciones del modelo objetivo, lo que simplifica el despliegue de decodificacion especulativa en produccion. La licencia es Apache 2.0, heredada sin cambios del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de multi-token prediction (MTP) para decodificacion especulativa; no es un modelo completo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo Cloudflare/clef-2) |
| Tipos de cuantizacion | bf16 sin cuantizar (unica precision distribuida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo mtp.safetensors) |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo ni un modelo MoE, sino un conjunto de cabezas de prediccion multi-token extraidas del modelo Cloudflare/clef-2. Estas cabezas se cargan junto al modelo objetivo en el runtime Skulk para proponer varios tokens candidatos por paso de decodificacion, que luego se verifican en paralelo contra el modelo principal. El mecanismo es el estandar de decodificacion especulativa: el drafter propone y el modelo objetivo valida, aceptando la secuencia mas larga coincidente.

No se dispone de informacion sobre el entrenamiento de las cabezas MTP (datos, numero de tokens, si fueron entrenadas conjuntamente con el modelo base o extraidas a posteriori). La model card indica que fueron extraidas mediante skulk-weights-publisher 0.1.0 desde la revision concreta del modelo fuente, pero no detalla el proceso de entrenamiento ni hiperparametros. Se distribuyen en bf16 porque la precision del drafter afecta directamente a la tasa de aceptacion especulativa.

## Capacidades

- Decodificacion especulativa multi-token para el modelo objetivo Cloudflare/clef-2.
- Generacion de borradores de varios tokens por paso de inferencia, verificados por el modelo principal.
- Compatibilidad con todas las cuantizaciones del modelo objetivo (un sidecar sirve para todas).
- No soporta generacion de texto de forma autonoma: requiere el modelo base.
- No dispone de tool calling, capacidades de agente, vision ni audio por si mismo.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Aceleracion de inferencia en produccion: cargar el sidecar junto a Cloudflare/clef-2 en Skulk para reducir la latencia por token mediante decodificacion especulativa, aprovechando que las cabezas bf16 mantienen una tasa de aceptacion alta.
- Servicio de chat de baja latencia: desplegar el modelo objetivo con MTP para mejorar el tiempo hasta el primer token y el throughput en escenarios interactivos donde la latencia percibida es critica.
- Despliegue con cuantizacion agresiva: usar el mismo sidecar bf16 con versiones cuantizadas (por ejemplo, 4 u 8 bits) del modelo objetivo, ya que el artefacto es independiente de la cuantizacion del modelo principal.
- Evaluacion de decodificacion especulativa: comparar throughput y tasa de aceptacion con y sin el sidecar en pipelines de benchmarking de inferencia.
- Integracion en el catalogo de Skulk: el sidecar se referencia desde el Skulk Weights Publisher y se descarga automaticamente mediante el shard downloader, lo que facilita su inclusion en despliegues gestionados.
- Reproducibilidad de experimentos: al fijar la revision exacta del modelo fuente (0fe0dd34811ce7402715d7f37ea48ae3147394df), permite reproducir configuraciones de inferencia especulativa de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,7 GB en bf16, por lo que el sidecar anade aproximadamente esa cantidad de memoria al modelo objetivo.
- GPU recomendadas: no disponible; depende del modelo base Cloudflare/clef-2 y de su cuantizacion.
- Cabe en GPU consumer: no disponible; el sidecar por si solo es ligero (1,7 GB), pero el requisito total viene determinado por el modelo objetivo.
- Opciones de despliegue: Skulk (runtime que carga el sidecar mtp.safetensors junto al modelo objetivo). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el beneficio esperado es la reduccion de latencia por token propia de la decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxlightAI/clef-2-mtp | Sidecar MTP (drafter) | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Cloudflare/clef-2 | Modelo base objetivo | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros sidecars MTP de Skulk | Sidecar MTP | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto sin el modelo objetivo Cloudflare/clef-2 cargado en Skulk.
- Solo es compatible con la revision concreta del modelo fuente indicada; cambios en el modelo base pueden invalidar el sidecar.
- Se distribuye unicamente en bf16; no hay versiones cuantizadas del propio sidecar.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma propias; estos dependen del modelo objetivo.
- Licencia Apache 2.0 heredada del modelo fuente; conviene revisar la model card de Cloudflare/clef-2 para terminos completos.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere poca validacion comunitaria.
- No se documentan requisitos de hardware ni rendimiento medido para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/FoxlightAI/clef-2-mtp
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio Skulk: https://github.com/Foxlight-Foundation/Skulk
