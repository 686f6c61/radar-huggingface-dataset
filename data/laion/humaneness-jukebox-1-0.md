# laion/Humaneness-Jukebox-1.0

## Resumen

Humaneness Jukebox 1.0 es un modelo de generacion de musica texto-a-audio publicado por LAION el 27 de diciembre de 2026, bajo la licencia propia MITNC-1.1 (MIT con clausula de "no captura"). Se trata de un destilado sobre ACE-Step 1.5 y sobre la version previa Humaneness Jukebox 0.9, orientado a generar canciones completas (voz e instrumental) a partir de prompts cortos de una sola linea, sin necesidad de prompts de estudio extensos ni de configurar negative CFG.

La propuesta tecnica central es la destilacion directa en el modelo de las practicas de prompting "clean-studio" y de la tecnica Dual Negative CFG (`lm_neg` + `dit_neg`) empleadas en versiones anteriores, de modo que el usuario obtenga resultados equivalentes con entradas simples. El modelo cubre 19 idiomas y se distribuye en un repositorio de 17,4 GB con pesos en safetensors y adaptadores LoRA/DoRA entrenados con flow-DPO.

Su relevancia practica radica en la combinacion de licencia abierta, soporte multilingue amplio y una evaluacion comparativa publicada contra 17 sistemas (incluidos APIs comerciales) sobre 480 pistas y 24 generos, lo que permite situarlo frente a alternativas propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (basada en ACE-Step 1.5; adaptadores LoRA/DoRA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio con pesos safetensors; se mencionan GGUF Q8_0 para sistemas comparados, no para este modelo) |
| Idiomas soportados | 19: en, de, fr, es, nl, ru, uk, vi, ja, zh, ko, pt, it, pl, ro, cs, el, th, id |
| Licencia | MITNC-1.1 (MIT + No Capture License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre ACE-Music/Ace-Step1.5 y la version previa laion/Humaneness-Jukebox-0.9. Los tags del repositorio indican el uso de destilacion, flow-DPO, DoRA y LoRA sobre el modelo base, con el objetivo de integrar en el comportamiento del modelo las estrategias de prompting de estudio y la Dual Negative CFG (`lm_neg` + `dit_neg`) que en 0.9 debian aplicarse manualmente en inferencia.

La model card describe un proceso reproducible documentado en `TRAINING_HOWTO.md`, con iteraciones v0.7, v0.8, v0.9 y v1.0. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de entrenamiento en la informacion proporcionada. Si se indica que el modelo genera canciones completas con voz e instrumental en 19 idiomas y que v1.0 funciona con prompts simples y sin negative CFG.

## Capacidades

- Generacion de musica completa (voz e instrumental) a partir de prompts de texto de una linea.
- Soporte multilingue en 19 idiomas, incluido castellano.
- Generacion sin negative CFG, lo que simplifica la inferencia frente a 0.9.
- Prompting simple: no requiere prompts de ingenieria de estudio extensos.
- Cobertura de 24 macro-generos y 497 subgeneros documentados en `GENRES_497.md`.
- Integracion con un modelo companero de evaluacion y recompensa (`laion/humaneness-music-ears`) para puntuar pistas generadas.
- Compatible con flujos de ajuste mediante adaptadores LoRA/DoRA segun los tags del repositorio.

## Casos de uso

- Composicion rapida de canciones completas: un desarrollador puede generar una pista vocal e instrumental a partir de una sola frase descriptiva, sin disenar prompts largos, gracias a la destilacion del prompting de estudio.
- Prototipado musical multilingue: con 19 idiomas soportados se pueden generar maquetas con letra o estilo en distintos idiomas para validar ideas antes de una produccion real.
- Generacion de bandas sonoras para videojuegos y contenido audiovisual: el modelo permite iterar sobre 497 subgeneros documentados para encontrar una ambientacion adecuada a una escena concreta.
- Evaluacion automatica de calidad musical: combinado con `humaneness-music-ears`, que segun la model card procesa una cancion en aproximadamente 121 ms en extremo a extremo (~25 ms en GPU), se puede montar un pipeline de puntuacion y filtrado de candidatos generados.
- Investigacion en generacion de audio: el repositorio incluye manual de entrenamiento y recetas, lo que permite reproducir y extender el proceso de destilacion con flow-DPO y adaptadores DoRA/LoRA.
- Demostraciones y aplicaciones interactivas de texto a musica: los Spaces publicados (cookbook de 24 generos, showcase de 19 idiomas) sirven como base para integrar generacion de canciones en aplicaciones web.
- Benchmarking reproducible: la infraestructura de evaluacion publicada (480 pistas, 17 sistemas) permite comparar nuevas variantes o ajustes del modelo bajo una metodologia comun.

## Benchmarks y rendimiento

No se han publicado resultados en el formato habitual de benchmarks de texto (MMLU, HumanEval, GSM8K). La model card si incluye una evaluacion auditiva ciega especifica de generacion musical sobre 24 generos. Los datos relevantes para Humaneness Jukebox 1.0 (prompt simple, 0 Neg-CFG) frente a sistemas destacados:

| Sistema | Blind Ov ↑ | Clean ↑ | Genre ↑ | 0-Hiss% ↑ | #1 / Top-5 | Flamingo 24G (Aes/Mat) ↑ | `R_v13.2` ↑ | `Music EARS` ↑ | Nemo Span / Full WER% ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ACE Music V1 Flash (GGUF Q8_0) | 8,27 | 7,98 | 8,64 | 60% | 2 / 7 | 4,00 / 4,00 | 68,6 | 76,3 | 10,9% / 31,7% |
| Humaneness Jukebox 0.9 (Cookbook + Dual Neg-CFG) | 7,93 | 8,28 | 7,92 | 80% | 0 / 7 | 4,00 / 3,83 | 58,4 | 73,1 | 2,0% / 22,4% |
| **Humaneness Jukebox 1.0 (Simple, 0 Neg-CFG)** | **7,89** | **7,78** | **8,40** | **70%** | **2 / 6** | **4,00 / 3,79** | **60,2** | **73,4** | **0,9% / 19,8%** |
| Google Lyria 4 API (2026-12) | 7,67 | 7,76 | 7,85 | 60% | 2 / 3 | 4,04 / 4,00 | 72,0 | 79,8 | 3,2% / 9,8% |
| Google Lyria 3.5 API | 7,62 | 7,32 | 8,08 | 30% | 0 / 5 | 4,08 / 4,04 | 69,6 | 77,4 | 15,0% / 17,4% |
| Humaneness Jukebox 1.0 (Cookbook + Dual Neg-CFG) | 7,08 | 7,64 | 6,90 | 50% | 1 / 3 | 4,00 / 3,83 | 59,4 | 73,0 | 2,6% / 23,4% |
| YuE2-RS FTW 4.6B (GGUF Q8_0) | 6,54 | 7,52 | 6,78 | 80% | 0 / 3 | 3,96 / 3,92 | 58,2 | 76,4 | 9,8% / 60,0% |
| Suno v4.5+ (2025 Corpus Twins) | 6,38 | 8,04 | 5,67 | 80% | 0 / 3 | 3,79 / 3,17 | 65,6 | 73,4 | no disponible |

Segun la model card, la variante 1.0 con prompt simple obtiene el mejor `Nemo Span WER%` (0,9%) de la comparativa. La evaluacion se realizo sobre 24 generos (20 pistas vocales en EN/IT/JA/PT y 4 instrumentales), con audicion ciega de las 170 pistas principales y puntuacion automatica por `Music Flamingo 16B`, metrica academica y `humaneness-music-ears`.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 17,4 GB, por lo que el espacio de descarga necesario es al menos esa cifra.
- GPU recomendadas: no disponible de forma explicita en la informacion proporcionada.
- Inferencia en GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: no se detallan en la informacion disponible; el pipeline declarado es text-to-audio y los pesos estan en safetensors.
- Latencia y throughput: no disponible para el modelo generativo. Si se indica que el evaluador companero `humaneness-music-ears` tarda aproximadamente 25 ms en GPU y 121 ms de extremo a extremo por cancion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Contexto | Rendimiento (Blind Ov) | Disponibilidad |
|---|---|---|---|---|---|---|
| Humaneness Jukebox 1.0 | Texto a musica, abierto | No disponible | MITNC-1.1 | No disponible | 7,89 | Pesos abiertos en Hugging Face |
| ACE Music V1 Flash | Texto a musica, abierto | No disponible | No disponible | No disponible | 8,27 | Pesos abiertos (se cita GGUF Q8_0) |
| YuE2-RS FTW 4.6B | Texto a musica, abierto | 4,6B | No disponible | No disponible | 6,54 | Pesos abiertos (GGUF Q8_0) |
| Google Lyria 4 API | Texto a musica, comercial | No disponible | Propietaria | No disponible | 7,67 | API comercial |

Notas de la comparativa: ACE Music V1 Flash lidera en las metricas globales de audicion ciega y genero, mientras que Humaneness Jukebox 1.0 destaca en reconocimiento de voz (WER) y compite con las APIs de Google Lyria en Blind Ov con una licencia abierta. Los datos de licencia y parametros de los sistemas comparados no aparecen completos en la informacion disponible.

## Limitaciones y advertencias

- La licencia MITNC-1.1 incorpora una clausula de "no captura" adicional al MIT; conviene revisar el archivo `LICENSE` antes de uso comercial o de reentrenamiento.
- No se dispone de detalle sobre sesgos en letras, voces o representacion de generos; la model card no documenta un analisis de sesgo.
- Riesgo de alucinacion y artefactos musicales: la metrica Nemo Full WER% de 19,8% indica que persisten errores en la transcripcion completa de las letras generadas.
- La puntuacion de limpieza (Clean 7,78) es inferior a la de Humaneness Jukebox 0.9 con Cookbook + Dual Neg-CFG (8,28), lo que sugiere que la simplificacion del prompt puede costar algo de calidad en ese eje.
- Rendimiento inferior a Google Lyria 4 en la mayoria de metricas automaticas (Flamingo, `R_v13.2`, Music EARS) y peor WER completo (19,8% frente a 9,8%).
- La informacion sobre requisitos de hardware y opciones de despliegue es escasa, lo que dificulta planificar inferencia en produccion.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que refleja un lanzamiento muy reciente y sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Jukebox-1.0
- Release blogpost y showcase en 19 idiomas: https://huggingface.co/spaces/laion/humaneness-jukebox-blog
- Cookbook interactivo de 24 generos y A/B de 72 pistas: https://huggingface.co/spaces/laion/humaneness-jukebox-1.0-cookbook
- Directorio de 497 subgeneros: https://huggingface.co/laion/Humaneness-Jukebox-1.0/blob/main/GENRES_497.md
- Benchmark 24 generos x 17 sistemas: https://huggingface.co/spaces/laion/humaneness-jukebox#benchmark-24g
- Modelo de recompensa y evaluacion: https://huggingface.co/laion/humaneness-music-ears
- Showcase interactivo: https://huggingface.co/spaces/laion/humaneness-jukebox#jukebox-13-distillation
- Prompting cookbook: https://huggingface.co/laion/Humaneness-Jukebox-1.0/blob/main/PROMPTING_COOKBOOK.md
- Recetas de prompts: https://huggingface.co/laion/Humaneness-Jukebox-1.0/blob/main/recipes_24g_v10.jsonl
- Cookbook evolucionado: https://huggingface.co/laion/Humaneness-Jukebox-1.0/blob/main/cookbook_24g_v10_evolved.json
- Manual de entrenamiento y destilacion: https://huggingface.co/laion/Humaneness-Jukebox-1.0/blob/main/TRAINING_HOWTO.md
- Licencia: https://huggingface.co/laion/Humaneness-Jukebox-1.0/blob/main/LICENSE
- Version previa 0.9: https://huggingface.co/laion/Humaneness-Jukebox-0.9
- Version previa 0.7: https://huggingface.co/laion/Humaneness-Jukebox-0.7
- Modelo base: https://huggingface.co/ACE-Music/Ace-Step1.5
