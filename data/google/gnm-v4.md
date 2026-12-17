# google/gnm-v4

## Resumen

GNM (Generative aNthropometric Model) v4.0 es un modelo 3D paramétrico y estadístico de la cabeza humana desarrollado por Google, aprendido a partir de un conjunto de escaneos 3D de alta resolución. No es un modelo de lenguaje: es un 3D Morphable Model (3DMM) que representa la geometría craneofacial y la anatomía interna de la cabeza (globos oculares, dientes, encías y lengua) mediante espacios de parámetros desacoplados y ortogonales.

La versión 4.0 amplía la representación con anatomía controlable (esclerótica, pupila, iris, córnea externa, dentición superior e inferior articuladas y lengua articulada), mapeos UV multi-topología (cuádruple y triangulada) con diseño UDIM recomendado, soporte nativo para NumPy, JAX, PyTorch y TensorFlow a través de una interfaz `GNM` unificada, y muestreo semántico de parámetros mediante los modelos preentrenados `IdentitySampler` y `ExpressionSampler`.

Es relevante porque sustituye a los 3DMM clásicos en pipelines de visión por computador, gráficos y IA generativa, y se publica bajo licencia Apache 2.0, lo que permite uso académico y comercial. El repositorio ocupa 0,1 GB y contiene los ficheros `gnm_head.npz` y `gnm_openxr_head.npz`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo 3D paramétrico estadístico (3DMM) de cabeza humana con espacios de parámetros desacoplados |
| Parametros totales | no disponible (no se publica el número de componentes del espacio latente ni de vértices) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica (pesos en `.npz`, sin cuantización documentada) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy); carga vía CDN HTTPS, Hugging Face Hub o Kaggle Models |
| Variantes | `gnm_head.npz` (Head 4.0) y `gnm_openxr_head.npz` (OpenXR Head 4.0) |
| Backends | NumPy, JAX, PyTorch, TensorFlow |
| Topologías UV | Cuádruple (`quad_uvs`, `[Q, 4, 2]`), triangulada (`triangle_uvs`, `[T, 3, 2]`) y UDIM (`1001`–`1007`) |
| Regiones UV | 6 regiones lógicas: piel, dientes/encías superiores, dientes/encías inferiores, lengua, interior del ojo, exterior del ojo |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

GNM es un 3DMM estadístico entrenado sobre un gran conjunto de escaneos 3D de alta resolución de cabezas humanas. La representación se organiza en espacios de parámetros ortogonales y desacoplados: identidad (proporciones faciales y anatómicas específicas del sujeto, incluyendo cabeza, globo ocular y dientes), expresión (blendshapes sobre ojos, parte inferior de la cara, lengua e iris), pose de cabeza y rotaciones articulares (rotación cinemática del cuello y mirada binocular de los globos oculares en formato eje-ángulo) y traslación (posicionamiento cartesiano 3D global).

La malla generada es densa e incluye piel craneal, facial y cervical, estructuras internas del globo ocular (esclerótica, pupila, iris y córnea externa), dentición superior e inferior articulada y superficie lingual articulada que soporta deformación interna de la boca y articulaciones del habla. El modelo se distribuye con mapeos UV estructurados para topologías cuádruple y triangulada, y con un diseño UDIM recomendado que asigna cada región a su propio tile (`1001`–`1007`) para evitar solapamientos en el espacio de textura; las coordenadas UDIM se calculan en tiempo de ejecución mediante la API de GNM a partir de los grupos de vértices almacenados y no se guardan en el `.npz`. No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de malla 3D densa de la cabeza humana con cobertura craneal, facial y cervical.
- Control desacoplado de identidad, expresión, pose de cabeza, rotaciones articulares (cuello y mirada binocular) y traslación global.
- Anatomía interna controlable: globos oculares (esclerótica, pupila, iris, córnea), dentición superior e inferior con encías, y lengua articulada.
- Blendshapes de expresión sobre ojos, parte inferior de la cara, lengua e iris.
- Mapeo UV multi-topología (cuádruple y triangulada) y diseño UDIM con seis regiones lógicas.
- Muestreo semántico de parámetros mediante `IdentitySampler` y `ExpressionSampler` a partir de etiquetas de alto nivel.
- Compatibilidad con OpenXR mediante la variante `gnm_openxr_head.npz`.
- Soporte multi-backend nativo: NumPy, JAX, PyTorch y TensorFlow con interfaz `GNM` unificada.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Animación facial en tiempo real para XR y realidad aumentada: la variante `gnm_openxr_head.npz` y el control de pose de cabeza y mirada binocular permiten integrar avatares de cabeza en aplicaciones OpenXR con seguimiento de cabeza y ojos.
- Reconstrucción y ajuste facial a partir de escaneos o imágenes: los espacios de identidad y expresión desacoplados permiten ajustar la malla a un sujeto concreto y transferir expresiones sin alterar la identidad.
- Generación de avatares digitales para producción audiovisual: la malla densa con anatomía interna (ojos, dientes, lengua) y mapeos UV UDIM facilita el texturizado por regiones a resoluciones independientes.
- Síntesis de habla visual y articulación lingual: la lengua articulada y los blendshapes de la parte inferior de la cara permiten animar articulaciones del habla en pipelines de doblaje o avatares conversacionales.
- Investigación en visión por computador y gráficos: como 3DMM de referencia bajo Apache 2.0, sirve de base para tareas de alineación facial, estimación de pose y benchmarks de reconstrucción 3D.
- Muestreo semántico de identidades y expresiones: los modelos `IdentitySampler` y `ExpressionSampler` permiten generar parámetros de identidad y expresión a partir de etiquetas de alto nivel para aumentar datasets sintéticos.
- Integración en pipelines de IA generativa: la malla y los parámetros pueden alimentar modelos generativos de imagen o vídeo que condicionen la geometría facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y los pesos son ficheros `.npz` de tamaño reducido, por lo que la inferencia cabe en CPU y en GPU de gama baja.
- GPU recomendadas: no se especifican; al no ser un modelo de lenguaje, no requiere A100, H100 ni RTX 4090. Cualquier GPU con soporte para JAX, PyTorch o TensorFlow es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, dado el tamaño del repositorio (0,1 GB); no se documentan requisitos mínimos concretos.
- Opciones de despliegue: paquete `google-gnm` instalable con `pip install -e .` y extras `[jax]`, `[pytorch]` o `[all]`; carga vía CDN HTTPS, Hugging Face Hub o Kaggle Models; variante OpenXR para integración en aplicaciones XR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada sobre otros 3DMM (por ejemplo, FLAME, DECA o SMPL-X) en cuanto a parámetros, contexto o rendimiento. La comparativa se limita a los datos del propio GNM v4.0.

| Modelo | Tipo | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|
| GNM v4.0 (Google) | 3DMM de cabeza con anatomía interna | Apache 2.0 | Hugging Face Hub, Kaggle Models, GitHub | Repo 0,1 GB; backends NumPy/JAX/PyTorch/TensorFlow |
| Alternativas 3DMM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con escaneos 3D, puede heredar sesgos de representación demográfica del dataset, pero no se detalla su composición.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo es de ajuste impreciso de la malla a sujetos fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de texto. Las etiquetas de los samplers semánticos no se documentan en cuanto a idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y académico; no se documentan restricciones adicionales.
- Caveats para producción: las coordenadas UDIM se calculan en tiempo de ejecución y no se almacenan en el `.npz`; `quad_uvs` y `triangle_uvs` se mantienen por compatibilidad hacia atrás y el autor recomienda preferir las UDIM. No se documentan requisitos mínimos de hardware ni latencias.

## Enlaces

- Hugging Face: https://huggingface.co/google/gnm-v4
- Kaggle Models: https://www.kaggle.com/models/google/gnm-v4
- GitHub: https://github.com/google/GNM
- Technical Report (arXiv): https://arxiv.org/abs/2607.23687
- Demo XR Blocks GNM Head: https://xrblocks.github.io/docs/samples/GNM-Head/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
