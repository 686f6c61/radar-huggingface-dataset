# gatilin/gigachat3-5-omni-vision-encoder

## Resumen

GigaChat 3.5 Omni vision encoder es un paquete de pesos extraidos del modelo multimodal GigaChat3.5-Omni-432B-A28B, desarrollado originalmente por el equipo ai-sage (Sber). No se trata de un modelo entrenado de forma independiente, sino de una extraccion quirurgica del componente visual: la torre de vision (`vision_tower.*`) y el proyector (`vision_projector.*`) del checkpoint original, publicada por el usuario gatilin bajo licencia MIT.

El paquete contiene exclusivamente 340 tensores de la torre visual y 6 del proyector, con nombres de origen y valores BF16 preservados. La torre tiene 24 capas, anchura 1024 y 16 cabezas de atencion, sumando 384.775.168 parametros en total. El resto del sistema multimodal (encoder de audio, modelo de lenguaje de 432B, reduccion de tokens de video y el pipeline de serving completo) no esta incluido.

Su relevancia es acotada pero concreta: permite a investigadores y desarrolladores reutilizar el frontend visual de un modelo de frontera sin cargar el checkpoint completo de 432B de parametros, algo inviable en la mayoria de entornos. Es un artefacto de investigacion y prototipado, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (24 capas, anchura 1024, 16 cabezas) + proyector lineal, extraido de GigaChat3.5-Omni-432B-A28B |
| Parametros totales | 384.775.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (componente visual, sin contexto de texto) |
| Tipos de cuantizacion | BF16 (pesos originales); el codigo de carga convierte a FP32 por defecto |
| Idiomas soportados | no disponible (componente visual, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente es la torre de vision de un modelo multimodal tipo InternVL-U, con 24 capas transformer, dimension oculta de 1024 y 16 cabezas de atencion, seguida de un proyector de dos capas lineales que alinea las representaciones visuales con el espacio del modelo de lenguaje. Los pesos se han extraido del checkpoint oficial en la revision `1baee77b66864fe8eab909708ad217aba491c338`, conservando nombres y valores BF16 originales.

No hay entrenamiento propio en este paquete: hereda los pesos del modelo base. La extraccion se realizo a partir de rangos de bytes de los dos shards grandes del checkpoint original, verificados tras la escritura y relectura, aunque los shards completos no se descargaron ni se hashearon de forma independiente. El autor advierte que no se ha comparado directamente con la implementacion oficial de forward en SGLang.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes, mediante la torre de vision de 24 capas.
- Proyeccion de embeddings visuales al espacio del modelo de lenguaje (tensores del proyector incluidos, aunque `load_vision` no los aplica).
- Carga estricta en una implementacion de referencia InternVL-U con arquitectura y claves coincidentes.
- Validacion de forwards en CPU FP32 con dos imagenes COCO redimensionadas a 224x224 y normalizadas a [-1, 1].
- Concordancia verificada entre atencion explicita y SDPA en las capas 0, 12 y 23.
- No incluye generacion de texto, tool calling, agentes, audio ni video.

## Casos de uso

- Investigacion de representaciones visuales: cargar la torre en la implementacion de referencia InternVL-U y extraer embeddings de imagenes para analisis de similitud, clustering o probing de capas intermedias.
- Prototipado de pipelines multimodales: usar el encoder como frontend visual en experimentos academicos donde no es viable cargar el modelo de 432B completo.
- Destilacion y adaptacion: congelar la torre extraida y entrenar cabezas o proyectores propios sobre ella para tareas visuales especificas.
- Auditoria y estudio de modelos de frontera: inspeccionar los pesos visuales de GigaChat 3.5 Omni sin necesidad de infraestructura de 432B.
- Pruebas de reproducibilidad: validar implementaciones alternativas de atencion (explicita frente a SDPA) contra los pesos de referencia en capas concretas.
- Educacion y docencia: material didactico para explicar la estructura de un vision tower multimodal real con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es cualitativa: dos imagenes COCO procesadas en CPU FP32 con forwards correctos y concordancia entre atencion explicita y SDPA en las capas 0, 12 y 23. No se realizo ninguna prueba de rendimiento oficial ni downstream.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB en BF16 (384,8 M de parametros); en FP32, alrededor de 1,5 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de prueba.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM para BF16/FP32; no requiere A100 ni H100.
- Despliegue: carga mediante `component.load_vision(snapshot_path)` en la implementacion de referencia InternVL-U incluida en `third_party/InternVL-U/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un componente aislado.
- Latencia y throughput: no disponibles. La validacion se hizo en CPU FP32 con dos imagenes, sin mediciones de rendimiento.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (encoders visuales extraidos de modelos multimodales) en la informacion disponible.

## Limitaciones y advertencias

- El paquete no es un modelo funcional completo: carece de modelo de lenguaje, encoder de audio, reduccion de tokens de video y sistema de serving multimodal.
- El proyector esta incluido como tensores, pero `load_vision` no lo aplica; los dos lineales se probaron por separado con entradas sinteticas, no como proyector completo.
- La validacion usa imagenes a 224x224, mientras el modelo original emplea recortes de 448x448 y preprocesamiento adicional; los resultados no son directamente extrapolables.
- No se ha comparado con la implementacion oficial de forward en SGLang.
- Los shards originales no se descargaron ni hashearon de forma independiente; la integridad se verifico por rangos de bytes y relectura.
- Riesgo de sesgos y alucinaciones: no evaluado en este componente; cualquier sesgo del modelo base puede persistir en las representaciones visuales.
- Licencia MIT permisiva, incluida la licencia original del modelo fuente; se preserva la licencia del codigo de terceros (InternVL-U) por separado.
- No apto para produccion sin validacion adicional contra el modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/gigachat3-5-omni-vision-encoder
- Modelo base: https://huggingface.co/ai-sage/GigaChat3.5-Omni-432B-A28B
- Revision del checkpoint fuente: `1baee77b66864fe8eab909708ad217aba491c338`
- Archivos de referencia incluidos en el repo: `tensor_mapping.json`, `extraction.json`, `validation.json`
- Codigo de referencia: `third_party/InternVL-U/` (licencia MIT propia)
