# HydraLabs/MAGI-2-Abliterated-BF16

## Resumen

MAGI-2 Abliterated BF16 es una modificación de investigación, independiente y no comercial, del modelo de generación de vídeo MAGI-2 de Sand AI. HydraLabs (bajo la línea HYD2) ha editado el codificador de texto Qwen3.5-27B que MAGI-2 utiliza como condicionamiento, mientras que el transformador de vídeo y los códecs de vídeo y audio (VAE Wan2.2, decodificador Turbo y VAE de audio EAR) conservan los pesos originales.

La edición HYD2 modifica una proyección de salida de atención y una proyección down del MLP en cada una de las 46 capas de lenguaje del codificador, numeradas de la 16 a la 61; en total, 92 matrices editadas. El objetivo declarado es alterar la forma en que el modelo codifica texto, con el término "Abliterated" describiendo únicamente la edición de pesos, no un cambio verificado en el comportamiento de rechazo.

La relevancia de esta ficha es limitada y experimental: el repositorio pesa 965,1 GB (1.024,51 GB de archivos de modelo), requiere 8 GPUs de unos 240 GB cada una para la configuración BF16 y, según el propio autor, no se ha renderizado ningún vídeo completo en BF16 durante el estudio. Es un artefacto de investigación para quien quiera reproducir o auditar la intervención sobre el codificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión/transformador de vídeo (MAGI-2) con codificador de texto Qwen3.5-27B editado (HYD2) y códecs Wan2.2 VAE, Turbo decoder y EAR audio VAE |
| Parametros totales | No disponible (el codificador es Qwen3.5-27B; el total del pipeline de vídeo no se detalla) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en esta release; existe una release separada en INT4 (HydraLabs/MAGI-2-Abliterated) |
| Idiomas soportados | No disponible |
| Licencia | magi-model-community-license-v1 (licencia comunitaria con restricciones comerciales y de entrenamiento) |
| Formato de pesos | safetensors (41 shards de vídeo con índice y 11 shards del codificador Qwen3.5-27B) |

## Arquitectura y entrenamiento

El sistema es un pipeline de text-to-video compuesto por tres bloques: un codificador de texto Qwen3.5-27B en precisión BF16, un transformador de vídeo MAGI-2 y un conjunto de códecs (Wan2.2 video VAE, Turbo decoder, EAR audio VAE y estadísticas de audio). La intervención HYD2 afecta solo al codificador: edita una proyección de salida de atención y una proyección down del MLP en cada una de las 46 capas de lenguaje (16–61), sumando 92 matrices modificadas. No se modifica el transformador de vídeo ni los códecs, que mantienen los pesos upstream de MAGI-2.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF o DPO: esta release es una edición de pesos sobre modelos existentes, no un entrenamiento nuevo. La verificación reportada por el autor incluye: coincidencia de los hashes GPU de referencia en las 92 matrices editadas (9 de los 11 shards del codificador cambiaron), diferencias L2 relativas de entre 1,99 % y 6,11 % en las características de texto para cuatro prompts, y comprobaciones en CPU del adaptador de entrada y de los códecs. El autor declara explícitamente que no se ha renderizado ningún vídeo completo en BF16 en este estudio.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) mediante MAGI-2 con condicionamiento de Qwen3.5-27B.
- Generación con audio asociado: el pipeline incluye EAR audio VAE y estadísticas de audio.
- Codificación de texto multilingüe potencial a través de Qwen3.5-27B, aunque los idiomas soportados no están declarados en la información disponible.
- Decodificación de vídeo con Turbo decoder (variante de decodificación rápida).
- Reproducibilidad de la edición: manifiestos de revisión de componentes, manifiesto del codificador, bloqueo de commits del runtime y prompt de muestra de cinco segundos.
- No se documentan capacidades de tool calling, uso como agente, razonamiento multi-paso ni modo de pensamiento en esta release.

## Casos de uso

- Investigación sobre edición de pesos en codificadores de texto: el repositorio permite auditar la intervención HYD2 sobre las 92 matrices editadas y comparar características de texto antes y después mediante los checks incluidos.
- Reproducción de experimentos de ablación: con el kit de conversión y los manifiestos de revisión se puede reconstruir la configuración BF16 desde las fuentes upstream y verificar su integridad con los checksums.
- Estudio de sensibilidad del condicionamiento textual en text-to-video: las diferencias L2 relativas medidas (1,99 %–6,11 %) permiten analizar cómo afecta la edición del codificador a las características que consume el transformador de vídeo.
- Benchmarking de códecs de vídeo y audio: el pipeline incluye Wan2.2 VAE, Turbo decoder y EAR audio VAE, con pruebas en CPU documentadas, útil para validar componentes de decodificación de forma aislada.
- Evaluación comparativa BF16 frente a INT4: al existir dos releases con el mismo codificador HYD2, se pueden contrastar ambas configuraciones en condiciones equivalentes.
- Docencia y divulgación técnica sobre pipelines de generación de vídeo: la estructura de shards, manifiestos y runtime bloqueado sirve como ejemplo reproducible de empaquetado de un sistema multimodal.
- Validación de infraestructura de inferencia a gran escala: el requisito de 8 GPUs de ~240 GB lo convierte en un caso de prueba para orquestación multi-nodo, no para uso en producción general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos aportados por el autor son comprobaciones de integridad y de cambio de características: coincidencia de hashes en las 92 matrices editadas, diferencias L2 relativas de 1,99 % a 6,11 % en cuatro prompts y pruebas en CPU de adaptador y códecs. El autor indica que no se ha renderizado ningún vídeo completo en BF16.

## Requisitos de hardware

- VRAM estimada: la configuración BF16 requiere 8 GPUs de aproximadamente 240 GB cada una, según la tabla de hardware de referencia del autor.
- Tamaño de archivos de modelo: 1.024,51 GB; tamaño del repositorio: 965,1 GB.
- GPUs recomendadas: 8 aceleradores de ~240 GB (clase H100/H200 o equivalente); no se especifica modelo exacto.
- GPU de consumo: no cabe en GPUs consumer. No hay datos de requisitos para la variante INT4 en la información disponible.
- Opciones de despliegue: el autor remite a un runtime propio documentado en COOKBOOK.md y a un instalador con verificación de checksums; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Existe un kit de conversión para reconstruir el modelo desde upstream.
- Latencia y throughput: no disponibles. El uso de Turbo decoder sugiere decodificación acelerada, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MAGI-2 Abliterated BF16 (esta release) | Codificador Qwen3.5-27B; total no disponible | No disponible | magi-model-community-license-v1 | Hugging Face, 0 descargas, 0 likes | BF16, 1.024,51 GB de pesos, 8 GPUs de ~240 GB |
| MAGI-2 Abliterated INT4 | Mismo codificador HYD2; total no disponible | No disponible | magi-model-community-license-v1 | Hugging Face (HydraLabs/MAGI-2-Abliterated) | Misma edición en INT4, configuración y pesos de vídeo propios |
| MAGI-2 (sand-ai/MAGI-2) | No disponible | No disponible | Licencia comunitaria de Sand AI | Hugging Face | Modelo upstream sin edición HYD2 |
| Qwen/Qwen3.5-27B | 27B | No disponible | No disponible | Hugging Face | Codificador base sobre el que se aplica la edición |

No se dispone de datos de rendimiento comparado (benchmarks o métricas de calidad de vídeo) entre estas variantes.

## Limitaciones y advertencias

- La edición "Abliterated" describe únicamente la modificación de pesos; el autor afirma explícitamente que sus pruebas no demuestran cambios en el comportamiento de rechazo, en la calidad del vídeo ni en las políticas de servicios alojados.
- No se ha renderizado ningún vídeo completo en BF16; solo hay verificaciones de parser nativo, tokenizador y adaptador de entrada, además de comprobaciones en CPU de códecs.
- Requisitos de hardware extremos: 8 GPUs de ~240 GB hacen inviable la inferencia en entornos convencionales.
- Restricciones de licencia: la MAGI Model Community License incluye restricciones comerciales (sección III), restricciones de entrenamiento (sección V.2) y reglas de uso aceptable (anexo 1). Se prohíbe la generación y distribución de contenido pornográfico. Servir inferencia a terceros, incluso de forma gratuita, requiere permiso escrito separado.
- El modelo es una modificación independiente sin aval oficial de Sand AI; los derechos de autor del modelo base pertenecen a SANDAI PTE. LIMITED.
- Idiomas soportados no declarados, lo que impide garantizar cobertura multilingüe.
- Riesgo de alucinación y calidad de generación no evaluados en esta release.
- El proceso de conversión y verificación estaba en curso en el momento de la publicación; la portada del repositorio es arte independiente y no una salida del modelo.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia comunitaria de uso ni validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HydraLabs/MAGI-2-Abliterated-BF16
- Release INT4: https://huggingface.co/HydraLabs/MAGI-2-Abliterated
- Modelo base de vídeo: sand-ai/MAGI-2 (en Hugging Face)
- Modelo base del codificador: Qwen/Qwen3.5-27B (en Hugging Face)
- Cookbook y guía de uso: COOKBOOK.md (en el repositorio)
- Guía en turco: KULLANIM-TR.md (en el repositorio)
- Licencia: LICENSE (en el repositorio); condiciones de dirección: licenses/Direction-terms.txt
- Avisos: NOTICE (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
- Manifiestos de reproducibilidad: components.json, encoder-manifest.json, runtime-lock.json, samples.json
- Resultados de verificación: checks/weights.json, checks/conditioning.json, checks/adapter.json, checks/vae.json
