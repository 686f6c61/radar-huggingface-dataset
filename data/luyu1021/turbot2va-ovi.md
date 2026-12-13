# luyu1021/turbot2va-ovi

## Resumen

TurboT2VA-Ovi es una colección de snapshots experimentales de destilación para generación conjunta de audio y vídeo a partir de texto, derivada del modelo base chetwinlow1/Ovi. Lo desarrolla el autor independiente luyu1021 y se publica bajo licencia Apache 2.0. No se trata de un modelo final validado ni de un pipeline oficial de Diffusers, sino de un archivo de investigación con cinco "estudiantes" destilados a cuatro pasos de muestreo, cada uno entrenado con un objetivo distinto (DCM, sCM corregido, DMD y rCM heredado).

El interés del artefacto es metodológico: documenta con detalle el proceso de destilación de un modelo de difusión audio-vídeo (DCM con anclaje de profesor condicional, sCM con corrección de warmup en el término JVP, referencias DMD y ablaciones rCM), incluyendo pesos en formato PyTorch DCP, métricas por prompt y manifiestos con hashes SHA-256. La relevancia actual radica en que la destilación a pocos pasos es la vía práctica para reducir el coste de inferencia de modelos de vídeo con audio, y este paquete expone el estado intermedio del proceso con trazabilidad.

El tamaño del repositorio es de 233,7 GB, distribuido en cinco estudiantes de aproximadamente 46,67 GB decimales cada uno (ocho shards DCP `.distcp` más `.metadata` y `meta.json`). Los idiomas declarados son inglés y chino. La arquitectura concreta, el número de parámetros y la longitud de contexto no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión audio-vídeo derivado de chetwinlow1/Ovi; detalles no especificados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/FP32 según la receta de entrenamiento; no se documentan GGUF ni cuantizaciones de inferencia) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch DCP (`.distcp` en ocho shards por estudiante, más `.metadata` y `meta.json`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es chetwinlow1/Ovi, un generador texto-a-vídeo con audio. Sobre él se aplican cuatro objetivos de destilación distintos, cada uno con su propio snapshot. DCM parte del checkpoint no anclado de paso 50 y añade un anclaje de profesor condicional de 0,25, con LR base 2e-6, warmup de 100 pasos, horizonte coseno 2000 con suelo 0,1, rejilla trigonométrica de 48, skip 1, CFG de profesor 4/3 y escala de pérdida 100. El sCM corregido inicia una etapa nueva desde DCM500 con AdamW fresco, LR 2e-6, warmup de 500 pasos tanto en LR como en ambos términos tangentes, JVP sin sharding compatible con FSDP, media p_g de 1,5, clip p99 tangente de 20 y escala de pérdida 100 (identificador de objetivo `rcm_tangent_warmup_v2_unsharded`). La versión antigua omitía el warmup en el término JVP; las ramas sCM de LR alto mostraban colapso del latente de audio entre prompts y no se incluyen.

El entrenamiento usó ocho GPU H20, 20.000 muestras pareadas auditadas y disjuntas, semilla 1234, AdamW con betas 0,9/0,999, weight decay 0,01, grad clip 1, forwards en BF16 con pesos de estudiante y reducciones de gradiente en FP32, y offload del optimizador a CPU. Los pesos de pérdida vídeo/audio son 0,85/0,15. El DMD de referencia usa entradas auditadas solo de texto, AdamW con beta1=0 y LR estudiante/crítico de 2,5e-6/5e-7. El rCM heredado usa entradas pareadas, beta1=0,9, LR 2e-6/2e-6, proporción exclusiva 1:4, pesos AV 0,60/0,40, el objetivo sCM antiguo y coeficiente DMD 0,002. El autor advierte explícitamente que estos objetivos y schedules no son intercambiables.

## Capacidades

- Generación de vídeo condicionada por texto con audio sincronizado, en cuatro pasos de muestreo para los estudiantes destilados.
- Destilación de pocos pasos: los snapshots DCM500 y sCM300 están diseñados para reducir el número de pasos de inferencia respecto al modelo profesor.
- Evaluación reproducible: se incluyen ocho MP4 por snapshot evaluado, latentes generados por el estudiante y métricas por fuente (latente y media).
- Soporte bilingüe de prompts: inglés y chino.
- Trazabilidad de artefactos: manifiesto de release con hashes SHA-256, recuentos de bytes, pasos de evaluación y procedencia por snapshot.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión, audio de entrada ni otras modalidades además de texto a vídeo con audio.

## Casos de uso

- Investigación en destilación de modelos de difusión: los snapshots DCM500 y sCM300 permiten reproducir y comparar objetivos de destilación (DCM frente a sCM corregido) sobre el mismo modelo base, con métricas por prompt incluidas en `evaluations/`.
- Estudio de estabilidad de entrenamiento: la corrección del warmup en el término JVP del sCM y el colapso observado en ramas de LR alto son material directo para analizar fallos de destilación en modelos audio-vídeo.
- Generación rápida de clips de prueba con audio: los estudiantes a cuatro pasos permiten producir vídeos cortos con pista de audio para prototipado, siempre que se disponga del código de inferencia del repositorio privado.
- Auditoría de artefactos de investigación: el manifiesto `release_manifest.json` con hashes SHA-256 y recuentos de bytes sirve para verificar la integridad de pesos descargados en entornos de laboratorio.
- Comparación de objetivos de destilación en ablaciones controladas: la inclusión de DMD de referencia y rCM heredado permite contrastar objetivos en condiciones documentadas, aunque el autor los marca como archivísticos.
- Docencia y revisión metodológica: la model card detalla hiperparámetros, semillas, composición de datos y procedencia, lo que la hace útil como ejemplo de documentación rigurosa de un experimento de destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones con ocho prompts fijos retenidos, semilla 103 y ruido inicial coincidente, con métricas por prompt incluidas en el repositorio, pero no presenta cifras comparativas de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de generación de vídeo) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Cada estudiante ocupa aproximadamente 46,67 GB decimales en pesos DCP; la VRAM necesaria depende del runtime y del modelo base, que no se documenta.
- GPU recomendadas: el entrenamiento se realizó en ocho GPU H20; para inferencia no se especifican modelos recomendados.
- Cabeza en GPU de consumo: no disponible. El tamaño de pesos por estudiante (unos 46,67 GB) supera la VRAM de las GPU de consumo habituales, pero no se confirma un requisito mínimo.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El autor indica explícitamente que no es un pipeline de Diffusers listo para usar y que el código de entrenamiento e inferencia está en un repositorio de GitHub privado, por lo que se requiere acceso al repositorio para ejecutar el modelo.
- Latencia y throughput: no disponibles. La propuesta de los estudiantes es de cuatro pasos de muestreo, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurboT2VA-Ovi (este) | no disponible | no disponible | sin benchmarks publicados; métricas por prompt en el repo | Apache 2.0 | pesos en HF, código en repo privado |
| chetwinlow1/Ovi (modelo base) | no disponible | no disponible | no disponible | no disponible en la información | público en HF |
| Alternativas de texto-a-vídeo con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un modelo rCM final validado, ni un lanzamiento oficial upstream, ni un pipeline de Diffusers listo para usar.
- Los snapshots se describen como archivos experimentales y no como pesos recomendados por calidad.
- El código de entrenamiento e inferencia está en un repositorio de GitHub privado; el paquete no es un bundle de inferencia autocontenido y requiere acceso al repositorio.
- El snapshot `scm-v2-step343` es una parada segura posterior sin benchmark en el mismo paso; el benchmark más cercano es el de 300.
- El snapshot `rcm-av3to2-step1663` es un safe stop heredado combinado 3:2 y no una continuación del sCM corregido; su evaluación incluida corresponde al paso 1650, no al 1663.
- No se incluyen estados de crítico ni archivos de optimizador para los experimentos DMD y rCM; la continuación exacta requeriría esos estados completos y compatibilidad de runtime validada.
- No se incluyen medios de entrenamiento en bruto, latentes de entrenamiento, embeddings de texto, CSV de entrenamiento, modelo profesor, vídeos del profesor, decodificadores ni tokens.
- El paquete opcional de reanudación sCM343 añade ocho shards AdamW de unos 93,29 GB; la continuación exacta del optimizador exige esa capa y entradas, runtime y ajustes coincidentes.
- Los pesos están en formato DCP: no se debe cargar un único shard ni renombrar DCP como safetensors.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Limitaciones de idioma: solo se declaran inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación desaconsejan su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luyu1021/turbot2va-ovi
- Modelo base: https://huggingface.co/chetwinlow1/Ovi
- Repositorio de código (privado): https://github.com/liuyuxiang1021/ovi-t2av-distillation
