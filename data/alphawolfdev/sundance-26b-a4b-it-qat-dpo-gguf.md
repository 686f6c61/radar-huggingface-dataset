# alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es una distribucion en formato GGUF del modelo Sundance-26B-A4B-it-qat-DPO, un ajuste fino orientado a escritura creativa y roleplay desarrollado por el usuario alphawolfdev. El modelo parte de una base derivada de la familia Gemma 4 (identificada en la model card como `gemma-26B-A4B-it-qat`), con arquitectura Mixture of Experts (MoE) de 25.233.142.046 parametros totales y aproximadamente 4B parametros activos segun la nomenclatura A4B, cuantizada inicialmente con QAT (quantization-aware training) a q4_0 y posteriormente desbloqueada ("uncensored") y ajustada mediante DPO.

El objetivo del modelo es la generacion narrativa con voz de epoca, especialmente ambientada en el siglo XIX y en escenarios fronterizos del oeste americano, con soporte bilingue ingles-espanol. Se entrena sobre tres colecciones de 4.000 muestras cada una: Timberline (literatura fronteriza del siglo XIX), Penny (Irish Penny Journal) y Nifty (literatura adulta), lo que le da un sesgo deliberado hacia temas maduros y contenido sin filtros.

Es relevante porque combina tres tecnicas poco frecuentes en un mismo artefacto: cuantizacion QAT, ajuste DPO y destilacion de estilo literario por conjuntos de datos tematicos, todo empaquetado en GGUF para ejecucion local en GPU de consumo. No obstante, el repositorio no publica licencia, pipeline ni resultados de benchmarks, y su uso comercial queda en una zona legal indeterminada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4 (segun nomenclatura `gemma-26B-A4B-it-qat`); detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (principal, ~14,4 GB) y Q4_0-Q8_0 mixta (~15,4 GB) en GGUF |
| Idiomas soportados | Ingles y espanol |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 29,7 GB) |
| Modelo base | `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2` |
| Metodo de ajuste | DPO sobre base cuantizada con QAT |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas de mezcla de expertos (MoE) heredado de la familia Gemma 4, con aproximadamente 25,2B parametros totales y alrededor de 4B activos por token. El modelo base fue cuantizado mediante QAT a Q4_0, despues desbloqueado ("uncensored") y finalmente ajustado con DPO (Direct Preference Optimization) para alinear el estilo narrativo y reducir rechazos en temas adultos.

El entrenamiento de estilo se realizo sobre tres colecciones de 4.000 muestras cada una (12.000 muestras en total): Timberline, con literatura fronteriza del siglo XIX en ingles y espanol; Penny, con textos del Irish Penny Journal del siglo XIX; y Nifty, con literatura adulta en ambos idiomas. La model card indica que el modelo conserva su cadena de pensamiento (etiquetas think) para planificar motivaciones de personaje y mantener consistencia narrativa antes de responder. No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del DPO.

## Capacidades

- Generacion de texto narrativo de ficcion, con enfasis en prosa de epoca y ambientacion del siglo XIX.
- Roleplay orientado a personajes, con voz consistente y dialogo caracterizado.
- Razonamiento paso a paso mediante cadena de pensamiento (etiquetas think), util para planificar escenas y motivaciones.
- Escritura bilingue ingles-espanol con dialogo y narracion naturales en ambos idiomas.
- Generacion de formatos de epoca: cartas, entradas de diario, descripciones de paisaje.
- Tematica adulta y conflicto explicito sin rechazos rigidos (contenido NSFW).
- Adaptacion a generos narrativos distintos del western: misterio, drama gotico, aventura, romance, ficcion contemporanea o especulativa.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni matematicas.

## Casos de uso

- Roleplay de mesa y narrativa interactiva: el modelo mantiene voz de personaje y coherencia de escena gracias a la cadena de pensamiento, adecuado para sesiones largas de juego de rol por turnos.
- Generacion de ficcion historica ambientada en el siglo XIX: produce prosa con registro de epoca (frontera, salones, campamentos mineros) entrenada sobre Timberline y Penny.
- Escritura de cartas y diarios de personaje: genera documentos diegeticos con estilo victoriano o fronterizo para videojuegos narrativos o proyectos transmedia.
- Contenido narrativo adulto para plataformas de ficcion interactiva: el ajuste DPO y el dataset Nifty reducen rechazos en escenas romanticas o violentas, util en editoriales de genero.
- Localizacion creativa ingles-espanol: al estar entrenado en ambos idiomas, sirve para adaptar dialogos y narraciones manteniendo tono y epoca.
- Prototipado de dialogos para videojuegos: con cuantizacion Q4_0 cabe en GPU de 16 GB, lo que permite iterar guiones de personajes en local sin infraestructura en la nube.
- Asistente de escritura para autores: brainstorming de tramas, descripciones de paisaje y voces de personaje con ajustes de sampling documentados (temp 1.0, top-p 0.95, min-p 0.05).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,4 GB con Q4_0 y ~15,4 GB con Q4_0-Q8_0 mixta, segun los tamanos de fichero publicados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) y GPUs de 16 GB en general; para servidores, A100 o H100 con holgura sobrada.
- Cabe en GPU de consumo de 16 GB: la model card indica anadir `--n-cpu-moe 3` o `4` en `llama-server`/`llama.cpp` para liberar ~1,2-1,6 GB de VRAM adicional y sostener contextos largos y conversaciones multi-turno con perdida minima de velocidad.
- Opciones de despliegue: llama.cpp y llama-server (recomendados por el autor), asi como cualquier runtime compatible con GGUF (Ollama, LM Studio, KoboldCpp). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 25B, pero no hay cifras publicadas.
- Ajustes de sampling recomendados: `--temp 1.0 --top-k 64 --top-p 0.95 --min-p 0.05 --repeat-penalty 1.05 --repeat-last-n 64`, con DRY desactivado (0) cuando la cadena de pensamiento esta activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF | ~25,2B totales / ~4B activos | No disponible | Ficcion y roleplay, bilingue EN/ES | No disponible | GGUF en Hugging Face |
| Modelo base `gemma-4-26B-A4B-it-qat` | ~25,2B / ~4B activos | No disponible | Generalista instruct | No disponible en esta ficha | Referenciado como base |
| Modelo base `...uncensored-heretic-v2` | ~25,2B / ~4B activos | No disponible | Base desbloqueada sin ajuste DPO | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria; la unica comparacion posible es estructural (mismo backbone MoE, distinto ajuste de estilo).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegar en produccion.
- Contenido para adultos: el modelo se entreno parcialmente con literatura adulta y esta marcado como `not-for-all-audiences`; no es apto para aplicaciones orientadas a menores ni para entornos sin moderacion.
- Riesgo de alucinacion: como todo modelo generativo de ficcion, puede inventar hechos historicos; no debe usarse como fuente factual sobre el siglo XIX.
- Sesgo de estilo: el ajuste hacia prosa de epoca y tematica fronteriza puede contaminar respuestas en dominios tecnicos o contemporaneos.
- Cobertura linguistica limitada a ingles y espanol; otros idiomas no estan soportados de forma fiable.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas que requieran ventanas muy largas sin medirla empiricamente.
- El ajuste se hizo sobre una base ya cuantizada (QAT q4_0), por lo que la perdida de calidad frente al modelo original no esta cuantificada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes independientes de calidad.
- La model card menciona enlaces a versiones con nombres ligeramente distintos (`...-DPO-DPO`, `...-DPO-DPO-DPO-GGUF`); conviene verificar que el artefacto descargado corresponde a la version deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Version completa (enlazada en la model card): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO
- Versiones GGUF compactas (enlazadas en la model card): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO-DPO-GGUF
