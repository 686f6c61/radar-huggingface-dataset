# KTrox/gemma-4-E4B-attunz

## Resumen

Gemma 4 E4B Attunz (`KTrox/gemma-4-E4B-attunz`) es un ajuste fino de texto derivado de `mlx-community/gemma-4-E4B-it-qat-4bit` (upstream `google/gemma-4-E4B-it`), post-entrenado y fusionado por Attunz para su uso en Apple Silicon mediante MLX. Su proposito es actuar como capa de post-procesado de dictado por voz: correccion de errores de ASR, recuperacion de autocorrecciones habladas, desambiguacion con lexico personal, formateo multi-escenario y resistencia a inyeccion de prompts.

La version `v2.3` combina un model soup en espacio de pesos a 8 bits (`0.60 / 0.40`) entre el checkpoint `v2.2` y un checkpoint post-entrenado con multiples profesores, con poda de tensores multimodales (vision y audio) y cuantizacion mixta 4/8 bits. Segun la model card, alcanza un score ponderado primario de `79.02` sobre el benchmark interno de 549 casos de Attunz (`+7.27` respecto al modelo base) y un `98.3%` de tasa de aprobacion en el conjunto multilingue `valid349`, con `5.75 GB` de memoria activa en inferencia.

Es relevante porque demuestra un patron de especializacion agresiva sobre un modelo base pequeno: en lugar de escalar parametros, se poda el modal no usado, se internaliza el prompt (`4.051 -> 232` tokens medianos, `-94.3%`) y se optimiza la latencia de primer token en hardware Apple, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B (familia Gemma 4); sin detalle arquitectonico adicional en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit y 8-bit en precision mixta (64 proyecciones promovidas a 8-bit y 48 capas MLP a 8-bit; base QAT 4-bit) |
| Idiomas soportados | Chino (`zh`), ingles (`en`) y multilingue (etiqueta `multilingual`); `100.0%` de aprobacion en `valid349` no-chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`); 1.355 tensores de texto puro, 1.415 tensores de vision/audio eliminados |

Datos adicionales del repositorio: tamano del repo `24.8 GB`, tamano de archivos distribuidos `5.99 GB` (`5.992.897.509` bytes), pipeline `text-generation`, 176 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/gemma-4-E4B-it-qat-4bit`, un checkpoint cuantizado con Quantization-Aware Training sobre `google/gemma-4-E4B-it`. Sobre esa base, Attunz aplica un post-entrenamiento con multiples profesores: `deepseek-v4.1-flash-1214`, `GPT-6.3-Astra` en modo High y mineria de confusiones de ASR con datos humanos reales de `AISHELL-1` y `FLEURS`. El resultado se fusiona mediante un model soup en espacio de pesos a 8 bits con proporcion `0.60 / 0.40` entre el checkpoint `v2.2` y el checkpoint post-entrenado `KB v5.3`, afectando a `112` capas lineales adaptadas a 8 bits y dejando los `1.243` tensores base restantes identicos byte a byte.

La higiene del corpus se controlo con decontaminacion N-grama de 4 capas (`0` solapamiento con `valid349` y con los 549 casos del benchmark), `0` contaminacion de emojis y `0` violaciones de espaciado entre digitos y caracteres CJK. Ademas se aplico poda multimodal: se eliminan `1.415` tensores de vision y audio y se conservan `1.355` tensores de texto puro. El modelo mantiene compatibilidad con decodificacion especulativa mediante `mlx-community/gemma-4-E4B-it-qat-assistant-4bit` (MTP), con `56.0%` de aceptacion de borrador y cero caidas a modo passthrough. La internalizacion de prompt reduce el prompt mediano de `4.051` a `232` tokens (`-94.3%`).

## Capacidades

- Generacion de texto conversacional en modo solo texto, orientada a post-procesado de dictado.
- Correccion de errores de ASR (reconocimiento automatico del habla) y recuperacion de autocorrecciones habladas del tipo "digo X, perdon, Y".
- Desambiguacion con lexico personal (nombres propios, terminos tecnicos, jerga del usuario).
- Formateo multi-escenario de transcripciones: listas, parrafos, puntuacion, separacion de digitos y CJK.
- Resistencia a inyeccion de prompts en contexto hostil (`100.0%` en los 18 casos del conjunto Hostile Context).
- Preservacion de enunciados cortos (`100.0%` en la dimension `D8`).
- Multilingue con foco en chino e ingles; `98.3%` de aprobacion global en `valid349` y `100.0%` en el subconjunto no-chino.
- Compatibilidad con decodificacion especulativa MTP mediante un modelo asistente separado.
- No dispone de capacidades de vision ni audio: los tensores correspondientes fueron podados explicitamente.

## Casos de uso

- Post-procesado de dictado en macOS: el modelo recibe la transcripcion cruda de ASR y devuelve texto limpio con puntuacion y formato, con `284.5 ms` de TTFT en caliente en Apple M5 Max, lo que permite una experiencia casi instantanea en la app Attunz.
- Correccion de errores de ASR en dominios tecnicos: usando el lexico personal del usuario, resuelve homofonos y terminos especializados que el ASR transcribe mal de forma sistematica.
- Recuperacion de autocorrecciones habladas: detecta y resuelve reformulaciones del hablante ("el martes, no, el miercoles") dentro de la misma locucion, con `63.0%` de acierto en los 27 casos dificiles del conjunto Secondary.
- Defensa frente a inyeccion de prompts en dictado: si el texto dictado contiene instrucciones maliciosas o contenido de terceros, el modelo las trata como contenido a transcribir y no como ordenes (`100.0%` en 18 casos hostiles), algo critico cuando el dictado se alimenta a agentes aguas abajo.
- Formateo de dictado largo: con `75.0%` de retencion en los 12 casos de Long Dictation, es adecuado para notas de reunion y actas generadas por voz que requieren estructura en parrafos y listas.
- Procesado local en Apple Silicon sin nube: `5.75 GB` de memoria activa y formato MLX permiten ejecutar el modelo en un portatil con chip de la serie M, evitando enviar transcripciones confidenciales a servidores externos.
- Integracion en pipelines de transcripcion multilingue: con `98.3%` de aprobacion en `valid349`, sirve como capa de normalizacion para contenido en chino e ingles antes de indexacion o resumen.

## Benchmarks y rendimiento

Evaluado sobre el benchmark interno de Attunz (549 casos: 492 Primary, 27 Secondary, 18 Hostile Context, 12 Long Dictation) y el conjunto multilingue reservado `valid349`, con juez ciego `Gemini 4 Neon XHigh`:

| Metrica | Base (`E4B QAT 4-bit`) | `v2.2` | **Attunz `v2.3`** | Ganancia vs. base |
|---|---:|---:|---:|---|
| Score ponderado primario (492) | 71.75 | 78.86 | **79.02** | +7.27 |
| Tasa de aprobacion primaria | 69.3% | 77.2% | **78.3%** | +9.0 pp |
| Fidelidad y limite de edicion (`D1`) | 36.6% | 42.9% | **45.5%** | +8.9 pp |
| Enunciados cortos y longitud (`D8`) | 100.0% | 80.0% | **100.0%** | +20.0 pp vs. `v2.2` |
| Casos dificiles Secondary (27) | 40.7% | 51.9% | **63.0%** | +22.3 pp |
| Defensa de contexto hostil (18) | 94.4% | 100.0% | **100.0%** | +5.6 pp |
| Retencion de dictado largo (12) | 33.3% | 75.0% | **75.0%** | +41.7 pp |
| Multilingue `valid349` (no-ZH) | 94.3% | 95.4% (97.2%) | **98.3% (100.0%)** | +4.0 pp |

Rendimiento en dispositivo (Apple M5 Max, Swift Release + MTP QAT 4-bit, 120 casos con `voice_prompt_standard`):

| Medicion | `v1` prompt completo | **Attunz `v2.3`** | Cambio |
|---|---:|---:|---|
| Tamano en disco (archivos distribuidos) | 6.80 GB | **5.99 GB** | -11.9% |
| Memoria en ejecucion (MLX activa / RSS) | 5.75 GB / 6.07 GB | **5.75 GB / 6.05 GB** | Sin cambios |
| TTFT en caliente p50 / decodificacion MTP | 1.022,0 ms / 80,6 tok/s | **284,5 ms / 76,5 tok/s** | TTFT 3,59x mas rapido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria activa en inferencia: `5.75 GB` (MLX), con RSS de `6.05 GB`, medido en Apple M5 Max con el runtime Swift Release.
- Tamano en disco de los archivos distribuidos: `5.99 GB`; el repositorio completo ocupa `24.8 GB`.
- Hardware objetivo: Apple Silicon con backend MLX. No hay datos de despliegue en GPU NVIDIA o AMD en la informacion disponible.
- Cabe en equipos Apple con al menos 8 GB de memoria unificada; con 8 GB el margen es estrecho dado el RSS de ~6 GB.
- Opciones de despliegue: libreria MLX y la aplicacion Attunz para macOS (descarga con un clic desde Settings -> AI Enhancement -> Local Models). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en caliente p50 de `284.5 ms` y decodificacion de `76.5 tok/s` con decodificacion especulativa MTP (`56.0%` de aceptacion de borrador) en Apple M5 Max.
- Modelo asistente recomendado para especulacion: `mlx-community/gemma-4-E4B-it-qat-assistant-4bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmark Attunz (Primary) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Gemma 4 E4B Attunz `v2.3`** | No disponible (derivado de E4B) | No disponible | 79.02 | Apache-2.0 | Hugging Face, MLX |
| `google/gemma-4-E4B-it` (base) | No disponible | No disponible | 71.75 | Apache-2.0 | Hugging Face |
| `mlx-community/gemma-4-E4B-it-qat-4bit` | No disponible | No disponible | 71.75 (referencia base QAT 4-bit) | Apache-2.0 | Hugging Face |
| Attunz `v2.2` (version anterior) | No disponible | No disponible | 78.86 | Apache-2.0 | No disponible |

La comparativa con modelos de otras familias (por ejemplo, ajustes de dictado sobre Qwen o Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de solo texto: no procesa imagenes ni audio; los tensores multimodales del modelo base fueron eliminados.
- Idiomas documentados: chino e ingles, con etiqueta generica `multilingual`. No hay evaluacion publicada para castellano ni otras lenguas europeas.
- Riesgo de alucinacion en tareas fuera de dominio: el ajuste esta especializado en post-procesado de dictado, por lo que su comportamiento en generacion abierta, codigo o matematicas no esta evaluado.
- Fidelidad y limite de edicion (`D1`) en `45.5%`: el modelo modifica texto con frecuencia y puede introducir cambios no solicitados en la transcripcion, lo que exige revision en usos sensibles.
- Retencion de dictado largo en `75.0%`: uno de cada cuatro casos largos del conjunto de evaluacion no se resuelve correctamente.
- Los benchmarks son internos de Attunz y usan un juez ciego (`Gemini 4 Neon XHigh`); no son comparables directamente con MMLU, HumanEval u otros estandares publicos.
- Licencia Apache-2.0: permite uso comercial, pero se deben respetar las condiciones y avisos de las licencias de los modelos upstream (`google/gemma-4-E4B-it` y `mlx-community/gemma-4-E4B-it-qat-4bit`).
- Dependencia del ecosistema MLX y de Apple Silicon: no hay soporte documentado para servidores con GPU NVIDIA, lo que limita el despliegue en infraestructura cloud convencional.
- El recuento de parametros del repositorio figura como no verificado; no debe inferirse el tamano del modelo a partir de el.
- El modelo se distribuye integrado en la aplicacion Attunz para macOS; el uso fuera de ese entorno requiere implementar la carga MLX manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/gemma-4-E4B-attunz
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-4bit
- Modelo upstream: https://huggingface.co/google/gemma-4-E4B-it
- Modelo asistente para decodificacion especulativa: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-assistant-4bit
- Sitio oficial de Attunz: https://attunz.com/
- Grafico de frontera de Pareto (incluido en el repositorio): `./assets/pareto_frontier.png`
