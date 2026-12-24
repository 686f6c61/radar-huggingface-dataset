# google/gnm-v4

## Resumen

GNM v4.0 (Generative aNthropometric Model, pronunciado "genome") es un modelo parametrico 3D estadistico de la cabeza humana desarrollado por Google y publicado bajo licencia Apache 2.0. A diferencia de los modelos de lenguaje, GNM genera mallas 3D densas de la cabeza (piel craneal y facial, ojos, dientes y encías, lengua) a partir de espacios de parametros desacoplados que controlan identidad, expresion, pose de cabeza y traslacion. El problema que resuelve es la representacion y animacion de geometria humana en 3D con control semantico fino, algo relevante en vision por computador, graficos y humanos digitales.

El modelo se entrena a partir de un gran conjunto de escaneos 3D de alta resolucion y se distribuye en tres variantes en formato `.npz`: `gnm_head.npz` (cabeza), `gnm_body.npz` (cuerpo, preview, con cuerpo, manos y cara en una sola malla) y `gnm_openxr_head.npz` (variante para OpenXR). La version 4.0 incluye topologias UV para cuadrilateros y triangulos, mapeo UDIM por regiones y soporte nativo para NumPy, JAX, PyTorch y TensorFlow a traves de una interfaz unificada.

Su relevancia actual radica en que es una alternativa abierta y permisiva a los 3DMM propietarios usados en industrias de captura facial, avatarizacion y XR, con pesos liberados y un informe tecnico publico en arXiv. El repositorio ocupa 0.2 GB y no requiere GPU para inferencia de parametros; es un modelo de geometria, no de generacion de imagenes ni de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo parametrico 3D estadistico (3DMM) sobre mallas densas con espacios desacoplados de identidad, expresion, rotaciones articulares y traslacion |
| Parametros totales | No disponible (el modelo se distribuye como bases de mallas y vector de parametros en `.npz`, no como pesos neuronales tabulares) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de secuencias) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de geometria, independiente de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (bases y parametros) |

## Arquitectura y entrenamiento

GNM es un 3DMM estatistico aprendido a partir de un gran dataset de escaneos 3D de alta resolucion. Representa la cabeza como una malla densa con regiones diferenciadas: piel craneal, facial y cervical; ojos con esclerotica, pupila, iris y cornea externa; denticion superior e inferior articulada; y lengua articulada. Los espacios de parametros son ortogonales: identidad (proporciones faciales y anatomicas), expresion (blendshapes de ojos, cara inferior, lengua e iris), rotaciones articulares (cuello y mirada bilateral en formato eje-angulo) y traslacion global en coordenadas cartesianas.

La arquitectura expone topologias duales: cuadrilateros (`quad_uvs`, forma `[Q, 4, 2]`) y triangulos (`triangle_uvs`, forma `[T, 3, 2]`), organizadas en seis regiones logicas. La version 4.0 recomienda el uso de coordenadas UDIM (`quad_uvs_udim` y `triangle_uvs_udim`), con una baldosa por region (`1001`–`1007`) para evitar solapamiento en el espacio de textura; estas coordenadas se calculan en tiempo de ejecucion mediante la API de GNM y no se almacenan en el `.npz`. La variante Body usa rotaciones alineadas a huesos y una base de identidad separada cuyos coeficientes no son intercambiables con los de Head. No se detallan en la informacion disponible el numero exacto de tokens de escaneo ni el uso de RLHF/DPO (no aplicable a esta familia de modelos).

## Capacidades

- Generacion de malla 3D densa de cabeza humana con regiones anatomicas separadas (piel, ojos, dientes, encías y lengua).
- Control desacoplado de identidad, expresion, rotaciones articulares de cuello y mirada bilateral, y traslacion.
- Articulacion interna: dientes y lengua controlables para deformacion del interior de la boca y articulacion del habla.
- Mapeo UV multiple: topologia de cuadrilateros y triangulos, con layout UDIM por regiones.
- Compatibilidad con frameworks: NumPy, JAX, PyTorch y TensorFlow via interfaz `GNM` y paquete `google-gnm`.
- Muestreo semantico de parametros mediante los modelos preentrenados `IdentitySampler` y `ExpressionSampler`.
- Variante `gnm_openxr_head.npz` para uso en entornos OpenXR.
- Variante Body (preview) con cuerpo, manos y cara en una sola malla.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni vision por imagen convencional; su ambito es la geometria 3D.

## Casos de uso

- Avatares faciales para aplicaciones de videojuego y metaverso: usar los coeficientes de identidad y los blendshapes de expresion para construir rostros animados con geometria consistente entre cuadros, sin reentrenamiento.
- Seguimiento de cabeza y ojos en XR: la variante OpenXR Head puede integrarse en pipelines de seguimiento con cuello y mirada bilateral para renderizado de avatar en gafas AR/VR mediante el demonio XR Blocks GNM Head.
- Reconstruccion facial desde capturas: ajustar los coeficientes de identidad y pose a partir de escaneos parciales para digitalizar sujetos en 3D con solo el vector de parametros.
- Animacion de habla con lengua y dientes articulados: controlar blendshapes de lengua y denticion para sincronizacion labial y articulacion fonetica en avatares conversacionales.
- Syntesis de cabezas para entrenamiento de modelos de vision: muestrear identidades y expresiones con `IdentitySampler` y `ExpressionSampler` para generar datasets sinteticos etiquetados.
- Intercambio de avatar entre aplicaciones: exportar e importar el vector de parametros y la malla con el layout UDIM para mantener texturas e identidad en distintos motores graficos.
- Integracion en pipelines graficos con PyTorch/JAX: cargar `gnm_head.npz` en el backend correspondiente para aplicar deformaciones y optimizacion de coeficientes en un entrenamiento diferenciable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia de parametros: no requiere GPU; el modelo se evalua con NumPy en CPU y el repositorio completo ocupa 0.2 GB.
- GPU para entrenamiento o ajuste de coeficientes diferenciable: compatible con JAX, PyTorch y TensorFlow; no se especifican GPU concretas en la informacion disponible.
- Memoria de GPU: no disponible; el cuello de botella es el tamano de malla y no el numero de parametros.
- Encaje en GPU de consumo: si, funciona en CPU y en cualquier GPU de consumo para las operaciones basicas de la API.
- Opciones de despliegue: el paquete `google-gnm` (instalacion via `pip install -e ".[jax]"`, `".[pytorch]"` o `".[all]"`); despliegue en OpenXR para la variante `gnm_openxr_head.npz`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se incluyen en las fuentes modelos 3DMM comparables como FLAME, SMPL-X u otros parametricos de Google, por lo que no se puede presentar una tabla con datos verificables.

## Limitaciones y advertencias

- La variante Body se distribuye como preview; sus coeficientes de identidad no son intercambiables con los de Head, lo que exige un tratamiento diferenciado en produccion.
- Las coordenadas UDIM no estan almacenadas en el `.npz` y se calculan en tiempo de ejecucion; los campos `quad_uvs` y `triangle_uvs` se mantienen solo por compatibilidad hacia atras.
- Es un modelo de geometria 3D: no genera texto, imagen ni codigo, y no tiene capacidades de razonamiento o tool calling.
- No se especifican en la informacion disponible sesgos conocidos, tasas de alucinacion ni limitaciones por idioma.
- No se detallan restricciones de uso comercial mas alla de la licencia Apache 2.0, que permite uso academico y comercial.
- No se documentan requisitos de atribucion concretos ni limitaciones de redistribucion mas alla de las condiciones estandar de Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/google/gnm-v4
- Kaggle Models: https://www.kaggle.com/models/google/gnm-v4
- Repositorio GitHub: https://github.com/google/GNM
- Informe tecnico (arXiv 2607.23687): https://arxiv.org/abs/2607.23687
- Demo XR Blocks GNM Head: https://xrblocks.github.io/docs/samples/GNM-Head/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
