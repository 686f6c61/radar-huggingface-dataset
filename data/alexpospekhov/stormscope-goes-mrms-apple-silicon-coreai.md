# alexpospekhov/StormScope-GOES-MRMS-Apple-Silicon-CoreAI

## Resumen

StormScope-GOES-MRMS en Apple Silicon (Core AI) es una conversion nativa al runtime Core AI de Apple del backbone FlashDiT del modelo nvidia/stormscope-goes-mrms, desarrollado por el equipo Earth-2 de NVIDIA para nowcasting de tormentas a partir de imagenes de satelite GOES y radar MRMS. El modelo original es un Diffusion Transformer de 180,77 millones de parametros, 16 capas, con RoPE axial 2D y QK-Norm, orientado a prediccion a corto plazo de fenomenos convectivos a escala de kilometro.

Esta version, publicada por alexpospekhov, recompila los tres troncos expertos (sigma alto, medio y bajo) en paquetes FP16 calibrados para la GPU Metal de Apple Silicon, eliminando la dependencia de las extensiones NATTEN exclusivas de CUDA y sustituyendolas por atencion de producto escalar escalado exacta. El resultado son tres bundles de 347,1 MB cada uno (1.041,3 MB en total) que se ejecutan en un Apple M3 Max con 48 GB de memoria unificada, con una latencia media de 852,9 ms por paso de 5 NFE (+10 minutos) y 5,12 s para una prediccion autoregresiva de 60 minutos.

Su relevancia radica en que permite ejecutar nowcasting meteorologico generativo de alta resolucion completamente en local sobre hardware de consumo Apple, sin GPU NVIDIA ni acceso a la nube, manteniendo una fidelidad numerica practicamente exacta respecto a la implementacion PyTorch FP32 de referencia (coseno de 1,000000 en el paso 1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (FlashDiT), 16 capas, RoPE axial 2D, QK-Norm |
| Parametros totales | 180,77 M (modelo base); tres troncos expertos empaquetados por separado |
| Parametros activos | No aplica (no es MoE; cascada de 3 expertos por nivel de sigma) |
| Longitud de contexto | No disponible (modelo de difusion sobre rejilla espacial, no de texto) |
| Tipos de cuantizacion | FP16 calibrado (unico formato distribuido en este repo) |
| Idiomas soportados | Ingles (etiqueta de la model card; el modelo no es linguistico) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Bundles Core AI `.h15c.aimodelc` (compilados AOT para Metal GPU) |

## Arquitectura y entrenamiento

El backbone es un Diffusion Transformer (FlashDiT) de 16 capas y 180,77 millones de parametros, con RoPE axial 2D aplicado por pares adyacentes, orden de embedding temporal con seno primero, activacion GELU aproximada por tanh y capas QK-Norm, replicando fielmente la implementacion de PhysicsNeMo FlashDiT. La inferencia opera sobre teselas espaciales de 196x196 (rejilla de parches de 49x49) y utiliza una cascada de tres expertos calibrados (sigma alto, medio y bajo) que cubren el rango de niveles de ruido del proceso de difusion.

Durante el portado se sustituyeron las extensiones NATTEN (solo CUDA) por atencion de producto escalar escalado exacta, sin error de aproximacion, y se exportaron los tres troncos en FP16 usando tensores de calibracion reales para evitar desbordamientos no calibrados. La compilacion se realizo con coreai-build 3610.5.4 para macOS 27.3 y GPU Metal. Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; se trata de un modelo generativo de difusion para datos meteorologicos, no de un modelo de lenguaje.

## Capacidades

- Nowcasting generativo de tormentas a partir de observaciones GOES (satelite geoestacionario) y MRMS (radar de superficie).
- Prediccion autoregresiva a intervalos de 10 minutos mediante pasos de 5 NFE; 6 pasos encadenados producen un pronostico de 60 minutos.
- Generacion de campos fisicos en unidades Kelvin con fidelidad numerica verificada frente a la implementacion PyTorch FP32 (SNR de 78,38 dB en unidades fisicas en el paso 1).
- Inferencia completamente local en Apple Silicon mediante el runtime Core AI sobre GPU Metal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo de difusion para imagenes meteorologicas.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de las observaciones GOES/MRMS.

## Casos de uso

- Nowcasting de huracanes en local: el modelo reproduce la evolucion del ojo del huracan Milton a 60 minutos con correlacion de Pearson de 0,9236 frente a la verdad NOAA, lo que permite a meteorologos y equipos de emergencia generar pronosticos a corto plazo sin depender de infraestructura en la nube.
- Investigacion atmosferica en portatiles Apple: investigadores con un MacBook o Mac Studio pueden ejecutar experimentos de difusion meteorologica sin GPU NVIDIA, gracias a los bundles FP16 compilados para Metal.
- Sistemas de alerta temprana en campo: al ejecutarse en hardware de consumo con 48 GB de memoria unificada, el modelo puede desplegarse en estaciones remotas o vehiculos para monitorizar conveccion severa con latencia de aproximadamente 850 ms por paso de 10 minutos.
- Validacion de pipelines meteorologicos: la coincidencia de coseno 1,000000 con PyTorch FP32 convierte esta version en una referencia para verificar implementaciones alternativas del modelo original en otros backends.
- Docencia y formacion: permite ilustrar el funcionamiento de un Diffusion Transformer aplicado a datos geoespaciales reales sobre hardware asequible, con ejemplos reproducibles basados en escenas GOES-16 reales.
- Prototipado de productos de prediccion a escala de kilometro: los tres troncos expertos permiten explorar variantes de la cascada de sigma (alto, medio, bajo) para ajustar el equilibrio entre coste computacional y calidad del pronostico.
- Integracion en aplicaciones macOS nativas: el formato `.aimodelc` con API asincrona (`AIModel.load`, `load_function`) facilita incrustar el modelo en apps Swift/Python que usen Core AI 1.0.0 en macOS 27.3 o superior.

## Benchmarks y rendimiento

Resultados medidos de forma sincrona en un Apple M3 Max (GPU de 40 nucleos, 48 GB de memoria unificada, macOS 27.3 RC) sobre escaneos reales GOES-16 a 3 km del ojo del huracan Milton (9 de octubre de 2024, 18:01 a 19:01 UTC):

| Metrica | Valor medido | Referencia |
|---|---:|---|
| Paso de 5 NFE con 3 expertos (+10 min) | 852,9 ms de media | 6,01x mas rapido que 5.123,6 ms en CPU |
| 6 pasos autoregresivos (+60 min) | 5,12 s totales | Ojo de Milton de 18:01 a 19:01 UTC |
| Paso 1 Core AI frente a PyTorch FP32 | Coseno 1,000000 | SNR de 78,38 dB en unidades fisicas (53,46 dB en norma) |
| +10 min frente a NOAA GOES-16 real | Pearson r 0,9900 | RMSE de 3,13 K frente a 5,32 K de persistencia |
| +60 min frente a NOAA GOES-16 real | Pearson r 0,9236 | RMSE de 8,81 K frente a 11,82 K de persistencia |
| Paso 1 (detalle) | 833,4 ms | 6,15x mas rapido que PyTorch en CPU |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria: los tres bundles FP16 suman 1.041,3 MB; el repo completo ocupa 1,0 GB. Se recomienda al menos 16 GB de memoria unificada para cargar el runtime y los tensores de entrada (1x61x196x196 en FP16), aunque la configuracion medida usa 48 GB.
- GPU recomendadas: Apple Silicon con GPU Metal; el benchmark de referencia se realizo en un M3 Max de 40 nucleos. No se han publicado mediciones en M1, M2, M3 base, M4 ni en GPUs NVIDIA.
- Cabe en GPU de consumo: si, en chips Apple Silicon; no se distribuye version para CUDA.
- Opciones de despliegue: runtime Core AI (`coreai-core` 1.0.0) con `USE_OS_COREAI=1` en macOS 27.3 o superior; runners independientes y benchmarks en el repositorio earth2-apple-silicon. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 852,9 ms por paso de 5 NFE (+10 min) y 5,12 s para 6 pasos (+60 min) en M3 Max; el paso 1 tarda 833,4 ms.
- Advertencia de hardware: la compilacion para Apple Neural Engine produce un bundle de 351,2 MB pero `AIModel.load` falla con SIGSEGV (codigo -11) sobre la matriz de atencion de 2.401x2.401; deben usarse los bundles FP16 para GPU Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StormScope-GOES-MRMS Apple Silicon (este) | 180,77 M (3 troncos expertos) | Teselas 196x196 (49x49 parches) | 852,9 ms por paso de 10 min en M3 Max; r 0,9900 a +10 min | NVIDIA Open Model License | Hugging Face, formato Core AI `.aimodelc` |
| nvidia/stormscope-goes-mrms (base) | 180,77 M | Teselas 196x196 | Referencia PyTorch FP32; incluye cabeza lineal y estadisticas de normalizacion | NVIDIA Open Model License | Hugging Face, pesos PyTorch |
| Otros modelos de nowcasting meteorologico | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; la unica comparacion documentada es con el modelo base de NVIDIA y con la ejecucion en CPU (6,01x mas lenta).

## Limitaciones y advertencias

- La forma estatica esta fijada a teselas de 196x196 (49x49 parches); las mosaicos CONUS mas grandes requieren inferencia por teselas solapadas en el host.
- Solo se distribuyen los tres troncos expertos compilados que producen caracteristicas `[1, 2401, 768]`; la cabeza lineal de intervalo Flash (`head_weight`, `head_bias`) y las estadisticas de normalizacion GOES permanecen en el repositorio upstream nvidia/stormscope-goes-mrms, por lo que este repo no es autocontenido para generar imagenes finales.
- La compilacion para Apple Neural Engine falla con SIGSEGV en la matriz de atencion de 2.401x2.401; no es una opcion viable.
- Requiere macOS 27.3 o superior y `coreai-core` 1.0.0; no hay soporte para versiones anteriores ni para plataformas distintas de Apple Silicon.
- Riesgo de alucinacion: como modelo generativo de difusion, puede producir estructuras convectivas plausibles pero no observadas; el RMSE de 8,81 K a +60 min frente a 11,82 K de persistencia indica que la ventaja sobre la persistencia se reduce con el horizonte.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento se limita a datos GOES/MRMS de Estados Unidos y el modelo esta etiquetado solo para ingles.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Solo se ha validado en un caso real (huracan Milton, M3 Max); no hay evidencia publicada de generalizacion a otras regiones, estaciones o arquitecturas Apple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/StormScope-GOES-MRMS-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/nvidia/stormscope-goes-mrms
- Repositorio GitHub: https://github.com/alexpospekhov/earth2-apple-silicon
- Coleccion NVIDIA Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- DOI: 10.57967/hf/12394
