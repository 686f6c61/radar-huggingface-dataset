# mradermacher/LFM3-Omni-Reasoning-Uncensored-i1-GGUF

## Resumen

LFM3-Omni-Reasoning-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix de mradermacher, del modelo mrzenin/LFM3-Omni-Reasoning-Uncensored, una variante sin censura de la familia Liquid Foundation Model 3 (LFM3) en su version "Omni". El modelo combina capacidades de audio, vision y speech-to-speech sobre una arquitectura de tipo Liquid con codigo personalizado (custom_code), pensada para ejecucion en el borde (edge) y conversaciones multimodales.

El modelo base cuenta con aproximadamente 1.728 millones de parametros (1,73 B) segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos aptos para GPU de consumo. Soporta 22 idiomas, entre ellos espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso, polaco, danes, griego, finlandes, hebreo, neerlandes, sueco y turco.

Su relevancia actual radica en que ofrece un modelo multimodal (texto, audio y vision) con razonamiento, cuantizado en un rango de 0,6 GB a 1,3 GB segun el nivel de cuantizacion, lo que permite desplegarlo en hardware modesto y en escenarios de inferencia local o en el borde. La variante "Uncensored" elimina total o parcialmente los filtros de seguridad del modelo original, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3 Omni), con codigo personalizado (`custom_code`); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S y superiores; tambien versiones estaticas en el repo `LFM3-Omni-Reasoning-Uncensored-GGUF` |
| Idiomas soportados | 22: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr |
| Licencia | lfm1.0 (`license: other`, enlace a LICENSE) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM3 (Liquid Foundation Model 3) de Liquid AI, en su variante Omni, que anade modalidades de audio y vision al modelo de lenguaje. La model card etiqueta el modelo como `liquid`, `lfm3`, `lfm3-omni`, `omni`, `audio`, `vision`, `speech-to-speech`, `edge` y `conversational`, y requiere `custom_code` para cargarse con transformers, lo que indica que la arquitectura no es un transformer estandar y depende de implementacion propia del autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "Uncensored" sugiere un ajuste fino que elimina o relaja las capas de rechazo del modelo base, pero no se documentan los datos ni el procedimiento empleado. Esta cuantizacion concreta es una conversion a GGUF con imatrix (metodo i1) realizada por mradermacher a partir del modelo mrzenin/LFM3-Omni-Reasoning-Uncensored; el archivo imatrix se incluye en el repositorio para generar cuantizaciones propias.

## Capacidades

- Generacion de texto y razonamiento, segun indica el nombre "Reasoning" del modelo base.
- Procesamiento de audio y speech-to-speech (conversacion por voz).
- Capacidades de vision (etiquetado como modelo de vision; los archivos mmproj, si existen, estan en el repositorio estatico).
- Conversacion multimodal en el borde (edge) y en entornos con recursos limitados.
- Soporte multilingue en 22 idiomas.
- Capacidad de razonamiento con posibles etiquetas think en el modelo base (no confirmado en la documentacion disponible).
- No se documenta explicitamente soporte de tool calling / function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de voz local en el borde: el modelo permite speech-to-speech en dispositivos con poca memoria, gracias a cuantizaciones de 0,6 a 1,3 GB, adecuado para asistentes sin conexion.
- Transcripcion y respuesta hablada en atencion al cliente: puede gestionar conversaciones de voz multi-turno en 22 idiomas, incluido el espanol, desplegado en hardware modesto.
- Analisis de imagenes en movil o dispositivos embebidos: la capacidad de vision permite clasificar o describir imagenes en local con latencia baja al usar cuantizaciones Q4 o inferiores.
- Prototipado de aplicaciones multimodales sin GPU de datacenter: investigadores pueden probar pipelines de audio y vision en una RTX 4090 o incluso en CPU con llama.cpp.
- Evaluacion de modelos "uncensored" para investigacion: util para estudiar el comportamiento de modelos sin filtros de rechazo en tareas de red teaming o analisis de sesgos.
- Generacion de codigo o texto en entornos air-gapped: al ser un GGUF de 1,2 GB, puede ejecutarse en portatiles sin conexion para tareas de texto basicas.
- Conversacion multilingue en kioscos o terminales de bajo coste: el soporte de 22 idiomas y el tamano reducido permiten desplegar en hardware tipo Raspberry Pi o mini-PC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,3 GB para el archivo de pesos segun cuantizacion (IQ1_S a Q4_K_M y superiores), mas overhead de contexto y del proyector multimodal (mmproj) si se usa vision/audio, no documentado.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en GPU de datacenter (A100, H100) el modelo quedaria infrautilizado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 2-4 GB de VRAM, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; el modelo base usa transformers con `custom_code`. Los archivos mmproj para vision/audio estan en el repositorio estatico `LFM3-Omni-Reasoning-Uncensored-GGUF`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-Reasoning-Uncensored-i1-GGUF | ~1,73 B | no disponible | texto, audio, vision | lfm1.0 | GGUF en HF (este repo) |
| LFM3-Omni-Reasoning-Uncensored (base) | ~1,73 B | no disponible | texto, audio, vision | lfm1.0 | HF (mrzenin) |
| LFM3-Omni-Reasoning-Uncensored-GGUF (estatico) | ~1,73 B | no disponible | texto, audio, vision | lfm1.0 | HF (mradermacher) |
| Otros modelos omni de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser una variante "Uncensored", el modelo puede generar contenido sensible, ofensivo o inseguro que el modelo original rechazaria; no es apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de ~1,7 B; la calidad de razonamiento sera inferior a la de modelos de mayor tamano.
- Las cuantizaciones IQ1 e IQ2 (0,6-0,8 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La licencia lfm1.0 es de tipo "other" con enlace a LICENSE; es necesario revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones.
- El modelo requiere `custom_code` en transformers y puede no ser compatible con todos los motores de inferencia; para GGUF es necesario verificar el soporte de la arquitectura Liquid en la version de llama.cpp.
- No se documenta la longitud de contexto, lo que dificulta planificar casos de uso con ventanas largas.
- Los archivos mmproj (vision/audio) no estan en este repositorio, sino en el estatico; hay que descargarlos por separado para usar las capacidades multimodales.
- El modelo no tiene likes ni pipeline declarado en el Hub, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-Omni-Reasoning-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/mrzenin/LFM3-Omni-Reasoning-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/LFM3-Omni-Reasoning-Uncensored-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#LFM3-Omni-Reasoning-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
