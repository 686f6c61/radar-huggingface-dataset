# google/gnm-v3

## Resumen

GNM (Generative aNthropometric Model) v3.0 es un modelo 3D paramétrico estadístico de la cabeza humana desarrollado por Google, aprendido a partir de un gran conjunto de escaneos 3D de alta resolución. No es un modelo de lenguaje: es un 3D Morphable Model (3DMM) que representa la geometría craneofacial mediante un espacio de parámetros desacoplado que controla identidad, expresión, pose de cabeza y traslación. Su relevancia radica en que sustituye a los 3DMM clásicos con una malla densa que incluye anatomía interna controlable (globos oculares, dientes, encías y lengua), algo poco habitual en modelos abiertos de esta categoría.

La versión 3.0 añade soporte multi-backend nativo (NumPy, JAX, PyTorch y TensorFlow), mapeos UV multi-topología con diseño UDIM recomendado y muestreo semántico de parámetros mediante modelos `IdentitySampler` y `ExpressionSampler`. Se distribuye bajo licencia Apache 2.0, lo que permite uso académico y comercial, y el repositorio ocupa 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo 3D paramétrico estadístico (3DMM) con malla densa y espacios de parámetros ortogonales |
| Parámetros totales | No disponible (modelo estadístico, no red neuronal con recuento de parámetros estándar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (pesos en `.npz`, sin cuantización documentada) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy); variantes `gnm_head.npz` y `gnm_openxr_head.npz` |

## Arquitectura y entrenamiento

GNM es un 3DMM aprendido de forma estadística a partir de un conjunto de escaneos 3D de alta resolución. La malla generada cubre piel craneal, facial y del cuello, globos oculares con estructuras internas (esclerótica, pupila, iris) y córnea externa, dentición superior e inferior articulada, encías y lengua articulada. El espacio de parámetros está desacoplado en cuatro bloques ortogonales: identidad (proporciones faciales y anatómicas específicas del sujeto), expresión (blendshapes sobre ojos, parte inferior de la cara, lengua e iris), pose de cabeza y rotaciones articulares (cuello y mirada binocular en formato eje-ángulo) y traslación 3D global.

El modelo proporciona mapeos UV estructurados para topologías de quad (`quad_uvs`, forma `[Q, 4, 2]`) y triangulada (`triangle_uvs`, forma `[T, 3, 2]`) en seis regiones lógicas: piel, dientes/encías superiores, dientes/encías inferiores, lengua, interior del ojo y exterior del ojo. Se recomienda el diseño UDIM (`quad_uvs_udim`, `triangle_uvs_udim`), que asigna cada región a un tile propio (`1001`–`1007`) para evitar solapamientos en el espacio de textura; estas coordenadas se calculan en tiempo de ejecución mediante la API de GNM a partir de los grupos de vértices, no se almacenan en el `.npz`. No se han publicado en la información disponible detalles sobre el número de tokens, composición del dataset de entrenamiento ni uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Generación de mallas 3D densas de la cabeza humana con geometría craneofacial detallada.
- Control desacoplado de identidad, expresión, pose de cabeza, rotaciones articulares (cuello y mirada binocular) y traslación global.
- Anatomía interna controlable: globos oculares (esclerótica, pupila, iris, córnea), dentición superior e inferior articulada, encías y lengua articulada con deformación intraoral y articulaciones del habla.
- Conjunto rico de blendshapes de expresión sobre ojos, parte inferior de la cara, lengua e iris.
- Mapeos UV multi-topología (quad y triangulada) en seis regiones lógicas, con diseño UDIM recomendado.
- Soporte multi-backend nativo: NumPy, JAX, PyTorch y TensorFlow mediante una interfaz `GNM` unificada.
- Muestreo semántico de parámetros mediante `IdentitySampler` y `ExpressionSampler` preentrenados, que generan parámetros de identidad y expresión a partir de etiquetas de alto nivel.
- Variante OpenXR (`gnm_openxr_head.npz`) orientada a integración en entornos XR.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión por imagen ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Digital humans y avatares en tiempo real: GNM genera una malla de cabeza controlable con blendshapes de expresión y mirada binocular, adecuada para avatares animados en aplicaciones de comunicación y entretenimiento.
- Integración en XR y realidad aumentada: la variante `gnm_openxr_head.npz` y la demo XR Blocks permiten renderizar cabezas paramétricas en entornos OpenXR con seguimiento de cabeza y mirada.
- Animación facial y captura de movimiento: los blendshapes de ojos, parte inferior de la cara, lengua e iris permiten transferir expresiones capturadas a la malla paramétrica para animación de personajes.
- Reconstrucción 3D a partir de escaneos: el espacio de identidad permite ajustar la malla a escaneos 3D de sujetos reales para obtener una representación compacta y editable.
- Síntesis de habla visual y articulación: la lengua y la dentición articuladas soportan articulaciones del habla, útiles en animación de labios y síntesis de voz con movimiento oral coherente.
- Investigación en visión por computador y gráficos: como 3DMM de referencia con licencia permisiva, sirve de base para benchmarks de reconstrucción facial, estimación de pose y análisis de forma.
- Producción de contenido y texturizado: los mapeos UV multi-topología y el diseño UDIM permiten aplicar texturas por región a distinta resolución en pipelines de renderizado.
- Prototipado rápido con muestreo semántico: los samplers de identidad y expresión permiten generar variaciones de sujetos y expresiones a partir de etiquetas sin ajuste manual de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 0,2 GB (dos ficheros `.npz`: `gnm_head.npz` y `gnm_openxr_head.npz`), por lo que cabe holgadamente en memoria RAM de cualquier equipo convencional.
- No requiere GPU para la carga del modelo; el cómputo de mallas y parámetros puede ejecutarse en CPU con el backend NumPy.
- Para entrenamiento o inferencia de los samplers (`IdentitySampler`, `ExpressionSampler`) y para backends acelerados (JAX, PyTorch, TensorFlow), se recomienda GPU con soporte CUDA, aunque no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: paquete `google-gnm` instalable con `pip install -e .` y extras `.[jax]`, `.[pytorch]`, `.[all]`; carga remota vía CDN HTTPS con caché local o vía Hugging Face Hub (`GNMRemoteSource.HUGGING_FACE`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los 3DMM clásicos de la literatura (por ejemplo, familias tipo FLAME o DECA) no aparecen referenciados en la información disponible, por lo que no se ofrece comparativa numérica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al aprenderse de escaneos 3D, es esperable que la cobertura demográfica dependa de la composición del dataset, que no se detalla.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la malla generada puede no representar con fidelidad anatomías fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje); no se documentan idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y académico; deben respetarse las condiciones de atribución y aviso de licencia.
- Caveats para producción: las coordenadas UDIM se calculan en tiempo de ejecución y no están en el `.npz`; los mapeos `quad_uvs` y `triangle_uvs` se mantienen por compatibilidad hacia atrás y se recomienda migrar a UDIM. La información sobre entrenamiento, dataset y métricas de evaluación no está disponible, lo que dificulta validar el rendimiento en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/google/gnm-v3
- Kaggle Models: https://www.kaggle.com/models/google/gnm-v3
- Repositorio GitHub: https://github.com/google/GNM
- Informe técnico (arXiv): https://arxiv.org/abs/2607.23687
- Demo XR Blocks GNM Head: https://xrblocks.github.io/docs/samples/GNM-Head/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
