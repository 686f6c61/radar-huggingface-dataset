# alexpospekhov/StormScope-GOES-MRMS-Apple-Silicon-CoreAI

## Resumen

StormScope GOES-MRMS Apple Silicon Core AI es una conversión nativa del backbone Flash DiT del modelo nvidia/stormscope-goes-mrms, desarrollado por NVIDIA Earth-2 para nowcasting de tormentas a escala kilométrica a partir de imágenes del satélite GOES y del radar MRMS. La conversión, publicada por el usuario alexpospekhov, reempaqueta los tres troncos expertos del modelo original (high, middle y low sigma) como bundles compilados ahead-of-time para la GPU Metal de Apple Silicon mediante Core AI, eliminando por completo las dependencias de CUDA y NATTEN en tiempo de ejecución.

El modelo base es un Diffusion Transformer (DiT) de 180,77 millones de parámetros, 16 capas, con RoPE axial 2D y QK-Norm, diseñado para generar predicciones de radar y satélite a intervalos de 10 minutos mediante un esquema autorregresivo. Esta versión concreta no es un modelo de lenguaje: no genera texto ni código, sino campos espaciales de reflectividad y temperatura de brillo. Su relevancia radica en que permite ejecutar nowcasting meteorológico generativo en hardware de consumo Apple (M3 Max), algo imposible con el stack CUDA original.

La ficha describe, por tanto, un artefacto de inferencia especializado: tres bundles FP16 calibrados de 347,1 MB cada uno (1.041,3 MB en total) que reproducen con altísima fidelidad numérica el comportamiento del modelo original, con una latencia de 852,9 ms por paso de 10 minutos en una GPU M3 Max de 40 núcleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 16 capas con RoPE axial 2D y QK-Norm (FlashDiT de PhysicsNeMo) |
| Parametros totales | 180,77 M (por experto del backbone) |
| Parametros activos | no disponible (no es MoE; son 3 expertos en cascada por rango de sigma) |
| Longitud de contexto | no aplica; entrada fija de tensor [1, 61, 196, 196] (tile espacial 196x196, 49x49 parches) |
| Tipos de cuantizacion | FP16 calibrado (unico formato publicado) |
| Idiomas soportados | en (metadatos del modelo; el modelo no procesa lenguaje) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Bundles Core AI `.h15c.aimodelc` compilados ahead-of-time (sin ficheros pickle) |

## Arquitectura y entrenamiento

El backbone es un Diffusion Transformer de 16 capas y 180,77 M de parámetros por tronco, con atención de producto escalar escalado, RoPE axial 2D preservando el orden exacto de pares adyacentes, embedding temporal con orden sine-first, GELU aproximada por tanh y capas QK-Norm, replicando fielmente la implementación FlashDiT de PhysicsNeMo. El modelo opera como un modelo de difusión con 5 pasos NFE (number of function evaluations) por intervalo de predicción y un esquema autorregresivo para extender el horizonte hasta 60 minutos en 6 pasos.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de difusión meteorológica). La innovación técnica principal de esta conversión es la sustitución de NATTEN (dependiente de CUDA) por atención escalada exacta, la exportación de los tres troncos con tensores de calibración reales para evitar desbordamientos FP16, y la compilación ahead-of-time con coreai-build 3610.5.4 para macOS 27.3 y GPU Metal.

## Capacidades

- Nowcasting generativo de tormentas: predice campos de satélite GOES y radar MRMS a +10, +20, +30, +40, +50 y +60 minutos.
- Generación de campos espaciales de reflectividad radar y temperatura de brillo infrarroja sobre tiles de 196x196 píxeles (49x49 parches).
- Cascada de tres expertos por rango de intensidad (high, middle, low sigma) para cubrir regímenes convectivos débiles y severos.
- Inferencia autorregresiva multi-paso con 5 NFE por intervalo.
- Ejecución on-device en Apple Silicon (GPU Metal) sin CUDA ni NATTEN.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Nowcasting de convección severa en estaciones de trabajo Apple: un meteorólogo con un MacBook Pro M3 Max puede generar predicciones a 60 minutos de la evolución de células tormentosas a partir de observaciones GOES-16, con latencia de 5,12 s por secuencia completa de 6 pasos.
- Investigación y prototipado académico: grupos sin acceso a clústeres CUDA pueden reproducir experimentos de difusión aplicada a teledetección usando únicamente hardware Apple, gracias a la paridad numérica de 1,000000 de coseno frente a PyTorch FP32.
- Validación de pipelines de asimilación de datos: la fidelidad de 78,38 dB de SNR en unidades físicas permite usar el modelo como referencia de verdad en tests de calibración de sensores o de algoritmos de corrección radiativa.
- Demostraciones interactivas y docencia: la inferencia on-device sin dependencias externas facilita desplegar demos de nowcasting generativo en portátiles durante clases o talleres.
- Desarrollo de aplicaciones de alerta temprana locales: integración en herramientas de escritorio que consumen tiles GOES y generan pronósticos a corto plazo con actualización cada 10 minutos, aprovechando el rendimiento de 852,9 ms por paso.
- Benchmarking de ports a Apple Silicon: sirve como referencia de latencia y paridad numérica para otros modelos Earth-2 portados al ecosistema Core AI, dentro de la colección del mismo autor.
- Análisis post-evento de estructuras convectivas: reconstrucción de la evolución del ojo de huracanes (por ejemplo, Milton, 9 de octubre de 2024) comparando nowcast con verdad NOAA.

## Benchmarks y rendimiento

| Metrica | Valor medido | Referencia |
|---|---|---|
| Paso de 5 NFE (+10 min), 3 expertos | 852,9 ms de media | 6,01x mas rapido que 5.123,6 ms en CPU |
| Autorregresivo de 6 pasos (+60 min) | 5,12 s totales | Secuencia Milton 18:01-19:01 UTC |
| Paso 1 Core AI vs PyTorch FP32 | coseno 1,000000 | 78,38 dB SNR en unidades fisicas (53,46 dB norm) |
| +10 min vs GOES-16 real | Pearson r 0,9900 | RMSE 3,13 K frente a 5,32 K de persistencia |
| +60 min vs GOES-16 real | Pearson r 0,9236 | RMSE 8,81 K frente a 11,82 K de persistencia |
| Paso 1 en Metal GPU | 833,4 ms | 6,15x mas rapido que PyTorch CPU |

Mediciones realizadas de forma síncrona en un Apple M3 Max (GPU de 40 núcleos, 48 GB de memoria unificada, macOS 27.3 RC) sobre escaneos reales de NOAA GOES-16 a 3 km del ojo del huracán Milton.

## Requisitos de hardware

- VRAM/memoria unificada: los tres bundles suman 1.041,3 MB; se recomienda al menos 16 GB de memoria unificada para margen operativo con el resto del sistema.
- GPU recomendadas: Apple M3 Max (40 núcleos) es la plataforma de referencia medida; se espera funcionamiento en M2 Max, M3 Pro y M4 Pro/Max, aunque no hay cifras publicadas para esas variantes.
- Cabe en GPU de consumo: sí, en Apple Silicon con GPU Metal; no es compatible con GPUs NVIDIA o AMD en esta distribución.
- Opciones de despliegue: runtime Core AI (`coreai-core` 1.0.0) con `USE_OS_COREAI=1`, macOS 27.3 o superior y bundles `.h15c.aimodelc`. No soporta vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 833,4-852,9 ms por paso de 10 minutos; 5,12 s por secuencia autorregresiva de 60 minutos en M3 Max.
- Apple Neural Engine: descartado; la compilación produce un bundle de 351,2 MB que provoca SIGSEGV al cargar la matriz de atención de 2.401x2.401.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StormScope GOES-MRMS Apple Silicon Core AI (esta ficha) | 180,77 M por experto | DiT, 3 expertos, FP16 Core AI | Tile fijo 196x196 | NVIDIA Open Model License | Hugging Face, solo Apple Silicon |
| nvidia/stormscope-goes-mrms (base) | 180,77 M por experto | DiT, 3 expertos, pesos originales | Tile 196x196 | NVIDIA Open Model License | Hugging Face, stack CUDA/PyTorch |
| Otros ports Earth-2 del mismo autor | no disponible | Distintas arquitecturas | no disponible | NVIDIA Open Model License | Colección HF earth2-apple-silicon |
| Alternativas de nowcasting generativo de NVIDIA Earth-2 | no disponible | no disponible | no disponible | NVIDIA Open Model License | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de nowcasting en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales; cualquier uso en ese sentido es un error de categoría.
- Solo se distribuyen los tres troncos FlashDiT que producen características [1, 2401, 768]; la cabeza lineal de intervalo Flash (`head_weight`, `head_bias`) y las estadísticas de normalización GOES permanecen en el modelo base nvidia/stormscope-goes-mrms, por lo que se requiere el repositorio upstream para obtener predicciones finales.
- Forma estática fijada a tiles de 196x196 (49x49 parches); mosaicos CONUS mayores exigen inferencia por tiles solapados en el host.
- Apple Neural Engine no funcional: SIGSEGV (código -11) al cargar la matriz de atención de 2.401x2.401.
- Solo FP16 calibrado; no hay versiones GGUF, INT8 ni INT4 publicadas.
- Riesgo de alucinación en sentido meteorológico: como modelo generativo de difusión, puede producir estructuras convectivas plausibles pero inexistentes, especialmente en horizontes largos (Pearson r baja de 0,9900 a +10 min a 0,9236 a +60 min).
- Sesgos de dominio: entrenado con datos GOES y MRMS de Estados Unidos; su generalización a otras regiones o satélites no está documentada.
- Licencia NVIDIA Open Model License: permite uso comercial con condiciones; es necesario revisar los términos completos antes de desplegar en producción.
- Dependencia estricta de macOS 27.3 o superior, runtime `coreai-core` 1.0.0 y hardware Apple Silicon; no hay soporte para Linux, Windows ni GPUs discretas.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/StormScope-GOES-MRMS-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/nvidia/stormscope-goes-mrms
- Repositorio de código y scripts: https://github.com/alexpospekhov/earth2-apple-silicon
- Colección Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
