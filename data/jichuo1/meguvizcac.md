# jichuo1/MeguvizCAC

## Resumen

MeguvizCAC (Meguviz Comment AI Classifier) es un modelo ligero de clasificación de texto en chino, desarrollado por el usuario jichuo1, orientado a la detección dual de comentarios generados por IA y de spam comercial o promocional en contenido generado por usuarios (UGC). Está construido sobre el discriminador `hfl/chinese-electra-180g-small-discriminator` de ELECTRA y se distribuye como un paquete ONNX FP32 de 9,26 MiB (Opset 17), diseñado para inferencia en dispositivo (móvil, escritorio y CPU de servidor ligero) vía ONNX Runtime, sin dependencia de GPU ni de API en la nube.

El modelo resuelve un problema concreto de moderación de comunidades chinas: distinguir comentarios escritos por humanos de comentarios generados o reescritos por LLM (incluidos casos encubiertos y textos mixtos largos) y, en la misma pasada, identificar mensajes de captación comercial (publicidad encubierta, venta de cursos, derivación a canales privados). Su relevancia radica en que ofrece una huella pequeña (9,26 MiB), latencia de milisegundos en CPU (unos 3,4 ms para comentarios cortos y 9,3 ms de media para largos, con 1.372 MFLOPs a 64 tokens) y un preprocesado con normalización y anonimización independiente de la plataforma.

La versión documentada es `v3.2.0-AegisPrism-Zenith-Crown`, con licencia Apache 2.0 y soporte exclusivo para chino (`zh`). El autor declara resultados en sus propios conjuntos de evaluación (CACBench v2.0 y CACBench v1.0), no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador `hfl/chinese-electra-180g-small-discriminator`), exportado a ONNX Opset 17 |
| Parametros totales | no disponible (modelo base de la familia ELECTRA small; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se mencionan evaluaciones con comentarios cortos y textos de más de 300 caracteres; no se declara un límite formal) |
| Tipos de cuantizacion | FP32 (paquete ONNX de despliegue) y FP16 (pesos maestros PyTorch); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32, Opset 17) y PyTorch (FP16, pesos maestros) |

## Arquitectura y entrenamiento

El modelo parte del discriminador ELECTRA chino `hfl/chinese-electra-180g-small-discriminator` y se especializa mediante ajuste fino en una tarea dual de clasificación: detección de texto generado por IA y detección de contenido promocional. La inferencia se realiza en un único pase forward que produce ambas salidas, sin coste adicional de volumen ni de cómputo. El paquete de despliegue es un ONNX FP32 de Opset 17 con cero dependencias de operadores no convencionales, acompañado de un módulo de fusión de contexto de página completa denominado `Meta-V2.5` (11,0 KiB) que utiliza únicamente características estadísticas anonimizadas de la página.

El preprocesado es independiente de la plataforma: elimina prefijos de respuesta, menciones `@` e identificadores de contacto, y no depende de nivel de cuenta, número de likes ni campos privados de plataforma. La discriminación se basa en características de perplejidad a nivel de carácter, ritmo sintáctico, plantillas estructuradas y una tokenización con respaldo a nivel de byte sin `[UNK]`. El autor no publica el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Clasificación dual en una sola pasada: probabilidad de texto generado por IA y probabilidad de contenido promocional o de captación comercial.
- Detección de comentarios de IA encubiertos (categoría A1) y de textos largos con escritura mixta humano-máquina (categoría A3).
- Detección de publicidad encubierta, venta de cursos, derivación a canales privados y spam comercial.
- Robustez frente a perturbaciones adversarias: caracteres de ancho cero, sustituciones homófonas, cambios de puntuación y prefijos de respuesta (estabilidad declarada del 98,66% en 9 tipos de perturbación).
- Preprocesado con anonimización y normalización independiente de la plataforma.
- Fusión opcional de contexto de página completa mediante el módulo `Meta-V2.5`.
- Inferencia en dispositivo (móvil, escritorio, CPU de servidor) con ONNX Runtime, sin GPU ni API externa.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades de visión o audio.

## Casos de uso

- Moderación de comentarios en plataformas de vídeo chinas: el modelo clasifica cada comentario en milisegundos en CPU (unos 3,4 ms para comentarios cortos), lo que permite filtrar en tiempo real volúmenes elevados de comentarios sin coste de GPU.
- Detección de granjas de cuentas y comentarios generados por LLM: la categoría A1 (recall del 98,23% a 1% de FPR según el autor) permite marcar comentarios encubiertos de IA antes de que se publiquen o se amplifiquen.
- Revisión de reseñas y publicaciones largas: la categoría A3 (recall del 85,71% a 1% de FPR) cubre textos mixtos de más de 300 caracteres, útil en foros y secciones de opinión.
- Filtrado de spam comercial y captación: la salida de promoción (PromoBench v3 PR-AUC del 87,86%) permite bloquear mensajes de venta de cursos, publicidad encubierta y derivación a grupos privados.
- Integración en extensiones de navegador o clientes de escritorio: el paquete de 9,26 MiB y la inferencia local sin subida de texto permiten clasificar comentarios en el propio dispositivo, preservando la privacidad del usuario.
- Auditoría de calidad de comunidades: el módulo `Meta-V2.5` aporta contexto de página completa para detectar patrones de comentarios coordinados en una misma sección, manteniendo cero falsos positivos en zonas limpias según el autor.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y 1.372 MFLOPs a 64 tokens, es viable en servidores sin GPU o en dispositivos móviles para pipelines de moderación de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| CACScore v2.0 (ONNX FP32) | CACBench v2.0 (22.131 muestras disjuntas por vídeo) | 94,38 |
| Core AI ROC-AUC | CACBench v2.0 | 0,9957 |
| Core AI PR-AUC | CACBench v2.0 | 0,9952 |
| Core AI Recall@1%FPR | CACBench v2.0 | 0,9619 |
| Stealth AI A1 Recall@1%FPR | CACBench v2.0 | 0,9824 |
| Hybrid Long A3 Recall@1%FPR | CACBench v2.0 | 0,8571 |
| PromoBench v3 PR-AUC | PromoBench v3 | 0,8786 |
| Adversarial E1 Stability | CACBench v2.0 | 0,9866 |
| 10k Human FP Rate (B3) | CACBench v2.0 | 0,0001 |
| CACScore v1.0 (ONNX FP32) | CACBench v1.0 (regresión) | 92,43 |

El autor declara además 0 falsos positivos en 500 muestras humanas históricas previas a la era LLM y en 4.474 muestras de vídeos limpios.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecución en CPU. El paquete ONNX FP32 ocupa 9,26 MiB y los pesos maestros FP16 en PyTorch, 25,32 MiB.
- GPU recomendadas: no se requiere GPU. Cualquier GPU con soporte de ONNX Runtime podría ejecutarlo, pero el autor no documenta configuraciones de GPU.
- Cabe en GPU de consumo: sí, con un consumo de memoria mínimo, aunque el caso de uso declarado es CPU y dispositivo móvil.
- Opciones de despliegue: ONNX Runtime (runtime principal), paquete de arranque de 8 ficheros, integración con el plugin Bilibili Innocent Lab (BIL) mediante `bil_models.json`, y pesos PyTorch FP16 para investigación, ajuste fino o reexportación.
- Latencia y throughput estimados: unos 3,4 ms por comentario corto y 9,3 ms de media para comentarios largos en CPU; 1.372 MFLOPs a 64 tokens. No se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados por el autor frente a alternativas de la misma categoría. A continuación se indica lo que se conoce de cada opción, marcando como no disponible lo que no consta en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeguvizCAC v3.2.0 | no disponible (ELECTRA small) | no disponible | CACScore v2.0: 94,38; Core AI ROC-AUC: 0,9957 (declarado por el autor) | Apache 2.0 | Hugging Face y GitHub |
| `hfl/chinese-electra-180g-small-discriminator` (modelo base) | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| Alternativas de detección de texto chino generado por IA | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de moderación de spam chino | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta chino (`zh`); no está entrenado ni evaluado para otros idiomas.
- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay evaluación independiente publicada.
- La detección de textos largos mixtos (A3) tiene un recall del 85,71% a 1% de FPR, inferior al de comentarios cortos encubiertos (98,23%), por lo que puede dejar pasar textos largos reescritos por LLM.
- El módulo de fusión de contexto `Meta-V2.5` utiliza características estadísticas de la página; su comportamiento fuera de los entornos evaluados por el autor no está documentado.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni número de tokens, lo que dificulta evaluar la generalización a dominios distintos de los comentarios de vídeo y comunidades chinas.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en dominios alejados de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial con atribución, pero el autor no documenta restricciones adicionales ni garantías de producción.
- El modelo no es generativo: no debe esperarse de él generación de texto, razonamiento, tool calling ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/jichuo1/MeguvizCAC
- Repositorio GitHub: https://github.com/jichuo1/MeguvizCAC
- Release v3.2.0: https://github.com/jichuo1/MeguvizCAC/releases/tag/v3.2.0
- Bilibili Innocent Lab (BIL): https://github.com/jichuo1/Bilibili_Innocent_Lab
- Modelo base: https://huggingface.co/hfl/chinese-electra-180g-small-discriminator
- Paquete de arranque ONNX: `meguvizcac-v3.2.0-AegisPrism-Zenith-Crown-bootable-v12.zip` (disponible en el repositorio de Hugging Face y en el release de GitHub)
- Pesos maestros FP16: `pytorch/v3.2.0-AegisPrism-Zenith-Crown_fp16_master.pt` (disponible en el repositorio de Hugging Face)
