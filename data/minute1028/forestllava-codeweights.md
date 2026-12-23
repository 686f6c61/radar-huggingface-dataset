# minute1028/forestllava-codeweights

## Resumen

Forest-LLaVA es un sistema multimodal de código abierto orientado a la teledetección forestal y al reconocimiento de especies arbóreas, desarrollado por el usuario minute1028. El repositorio publicado contiene los pesos de un pipeline de cuatro etapas (codificadores unimodales, fusión, alineamiento semántico y adaptación al modelo de lenguaje) entrenados sobre el benchmark US-50, que cubre 50 especies de árboles a partir del subconjunto estadounidense de GlobalGeoTree.

El sistema combina tres modalidades de observación de la Tierra (óptica, MSI y SAR) mediante una arquitectura de tipo ForestCLIP/ForestFusion que después se conecta a un modelo de lenguaje a través de un conector y un adaptador LoRA, siguiendo el patrón de LLaVA. El objetivo es resolver tareas de clasificación y recuperación de especies arbóreas con datos multiespectrales y de radar, donde la información óptica sola resulta insuficiente.

Es relevante ahora porque publica de forma reproducible los checkpoints por etapa, el manifiesto con hashes y las recetas de entrenamiento, algo poco habitual en proyectos de teledetección multimodal. No obstante, el repositorio no redistribuye los backbones preentrenados (DINOv3, GGTClip), por lo que su uso exige descargar activos externos y ejecutar el código de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal en cuatro etapas: codificadores unimodales (óptico, MSI, SAR) + fusión ForestFusion + alineamiento semántico SemAlign + conector y LoRA sobre un LLM |
| Parametros totales | no disponible (los checkpoints publicados suman aproximadamente 7,5 GiB en disco, sin contar los backbones upstream) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | other (licencia personalizada; consultar el repositorio) |
| Formato de pesos | PyTorch `.pth` para las etapas 1-3 y el conector; `adapter_model.safetensors` y `adapter_config.json` para el adaptador LoRA de la etapa 4 |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas encadenadas. La etapa 1 entrena tres codificadores independientes (óptico, MSI y SAR) con tamaños de checkpoint de 1.306,8 MiB, 165,4 MiB y 48,1 MiB respectivamente. La etapa 2 aplica ForestFusion para clasificación multimodal sobre las tres modalidades (OMS) con un checkpoint de 1.392,1 MiB. La etapa 3 realiza alineamiento semántico (SemAlign) por modalidad y de forma fusionada, además de una calibración geográfica de 4,2 MiB que incorpora información de localización. La etapa 4 adapta un modelo de lenguaje mediante un conector de 36,1 MiB y un adaptador LoRA de 513,0 MiB en formato safetensors.

El entrenamiento se realizó con semilla 42 sobre el protocolo US-50 (4.551 muestras de test) y los pesos publicados corresponden a la configuración principal. El repositorio no incluye los backbones preentrenados: la etapa óptica depende de DINOv3 ViT-L/16 SAT493M de Meta (vía timm) y el componente semántico de GGTClip / GlobalGeoTree (`GGT_6M.pth`). Tampoco se distribuyen los cachés de características semánticas ni los de geolocalización de la etapa 3, que deben regenerarse con los comandos del repositorio de código (`build_semalign_geo_cache`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de especies arbóreas (50 clases del benchmark US-50) a partir de imágenes ópticas, multiespectrales (MSI) y de radar (SAR).
- Recuperación multimodal (retrieval) de especies mediante alineamiento semántico entre modalidades.
- Fusión multimodal de las tres fuentes de observación (óptico + MSI + SAR) en una única representación.
- Calibración geográfica: incorpora información de localización para mejorar la recuperación de especies.
- Procesamiento de lenguaje natural en inglés y chino a través del componente LLaVA (conector + LoRA sobre un LLM).
- Adaptación eficiente mediante LoRA, lo que permite ajustar el componente de lenguaje sin reentrenar el modelo completo.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento explícito.

## Casos de uso

- Inventario forestal automatizado: clasificar especies arbóreas en parcelas a partir de imágenes satelitales ópticas y multiespectrales, usando la etapa 1 y la fusión de la etapa 2 para obtener predicciones top-1 y top-5 por especie.
- Monitorización en regiones con cobertura nubosa: emplear el codificador SAR (etapa 1) y la fusión OMS para identificar especies cuando la imagen óptica no está disponible, aprovechando la menor dependencia de la iluminación y la nubosidad del radar.
- Recuperación de especies por similitud: usar SemAlign (etapa 3) para recuperar las especies más probables a partir de una consulta multimodal, útil en sistemas de búsqueda sobre catálogos forestales.
- Refinamiento con geolocalización: aplicar la calibración geográfica (etapa 3, SemAlign + Geo) para mejorar la precisión de recuperación cuando se conoce la ubicación aproximada de la parcela, pasando de R@1 de 24,21 a 26,63 en los resultados publicados.
- Asistente conversacional especializado en bosques: integrar el conector y el adaptador LoRA (etapa 4) sobre un LLM para responder preguntas en inglés o chino sobre las especies identificadas en una imagen.
- Investigación reproducible en teledetección: reproducir el benchmark US-50 con los checkpoints de semilla 42, el manifiesto con hashes SHA-256 y las recetas de entrenamiento del repositorio de código.
- Evaluación comparativa de modalidades: medir el impacto de cada sensor (óptico, MSI, SAR) en la clasificación y la recuperación usando los checkpoints unimodales publicados.

## Benchmarks y rendimiento

Resultados de test con semilla 42 sobre el protocolo US-50 (4.551 muestras). Las filas de clasificación reportan Acc@1/Acc@5 y las de recuperación R@1/R@5.

| Checkpoint | Tarea / metrica | Top-1 / Top-5 (%) |
|---|---|---|
| Etapa 1 Optical | Clasificación, Acc@1 / Acc@5 | 23,72 / 56,14 |
| Etapa 1 MSI | Clasificación, Acc@1 / Acc@5 | 14,79 / 42,30 |
| Etapa 1 SAR | Clasificación, Acc@1 / Acc@5 | 7,52 / 26,11 |
| Etapa 2 ForestFusion OMS | Clasificación, Acc@1 / Acc@5 | 24,63 / 58,27 |
| Etapa 3 SemAlign Optical | Recuperación, R@1 / R@5 | 23,58 / 57,15 |
| Etapa 3 SemAlign MSI | Recuperación, R@1 / R@5 | 13,47 / 39,73 |
| Etapa 3 SemAlign SAR | Recuperación, R@1 / R@5 | 6,13 / 21,20 |
| Etapa 3 fused SemAlign OMS (sin Geo) | Recuperación, R@1 / R@5 | 24,21 / 57,81 |
| Etapa 3 SemAlign + Geo OMS | Recuperación, R@1 / R@5 | 26,63 / 61,92 |

No se han publicado en la información disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones con modelos externos. El manuscrito asociado reporta medias de tres semillas para la comparación principal US-50, pero este repositorio solo publica los pesos de la semilla 42.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los checkpoints publicados ocupan aproximadamente 7,5 GiB en disco (sumando todas las etapas), a lo que hay que añadir los backbones upstream (DINOv3 ViT-L/16 y GGTClip), por lo que la inferencia completa requiere bastante más memoria que el tamaño de los pesos.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los codificadores (ViT-L/16 y checkpoints de más de 1 GiB), se espera que requiera GPU con al menos 16-24 GB de VRAM para las etapas ópticas y de fusión, aunque el autor no publica requisitos oficiales.
- Cabe en GPU de consumo: no confirmado; el adaptador LoRA (513 MiB) y el conector (36,1 MiB) son ligeros, pero el pipeline completo con los backbones no está cuantificado.
- Opciones de despliegue: el repositorio está pensado para ejecutarse con el código de entrenamiento en PyTorch (`minute1028/forestllava-code`), copiando `artifacts/checkpoints/` en el checkout local. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos externos en la información proporcionada. Como referencia interna, el propio proyecto compara sus etapas: la fusión OMS (Acc@1 24,63 %) supera a la modalidad óptica sola (23,72 %), y la calibración geográfica eleva la recuperación R@1 de 24,21 % a 26,63 %. No se han identificado en la información disponible alternativas comparables de reconocimiento de especies arbóreas multimodal con las que establecer una tabla comparativa.

## Limitaciones y advertencias

- Precisión absoluta moderada: el mejor resultado de clasificación es 24,63 % en Acc@1 y 58,27 % en Acc@5, y la recuperación con geolocalización alcanza 26,63 % en R@1. Son cifras bajas para uso crítico sin supervisión humana.
- Dependencia de activos externos no redistribuidos: DINOv3 ViT-L/16 SAT493M y GGTClip (`GGT_6M.pth`) deben descargarse de sus proveedores originales, lo que puede implicar licencias adicionales y restricciones de uso.
- Cachés no incluidas: las características semánticas de la etapa 3 y los cachés de geolocalización deben regenerarse, lo que añade coste computacional y pasos manuales.
- Cobertura limitada: el benchmark US-50 cubre 50 especies del subconjunto estadounidense de GlobalGeoTree; el rendimiento fuera de ese dominio geográfico y taxonómico no está validado.
- Idiomas: solo inglés y chino; no hay soporte documentado para castellano.
- Licencia "other": las condiciones exactas no están detalladas en la información disponible, por lo que el uso comercial requiere revisar el repositorio antes de adoptarlo.
- Riesgo de alucinación en la etapa de lenguaje: el componente LLaVA puede generar descripciones incorrectas de especies si se usa de forma generativa sin anclaje a las predicciones del clasificador.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face, lo que indica un proyecto de investigación reciente y sin validación comunitaria.
- No se documentan mecanismos de cuantización ni despliegue optimizado, lo que limita su uso en producción a gran escala.

## Enlaces

- Repositorio de pesos en Hugging Face: https://huggingface.co/minute1028/forestllava-codeweights
- Código de entrenamiento: https://github.com/minute1028/forestllava-code
- Dataset: https://github.com/minute1028/forestllava-dataset
- Documentación en chino: README.zh-CN.md (dentro del repositorio de Hugging Face)
- Manifiesto con hashes y metadatos: manifest.json (dentro del repositorio de Hugging Face)
- DINOv3 (Meta): https://github.com/facebookresearch/dinov3
