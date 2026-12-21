# DKAI-Tech/DKAI-SonoPlane-V1-RC1

## Resumen

DKAI-SonoPlane-V1-RC1 es un modelo de clasificación de imágenes desarrollado por DKAI-Tech, especializado en la identificación automática de planos anatómicos en ecografías fetales. El modelo se distribuye como release candidate (RC1) en Hugging Face, con acceso restringido que requiere aceptar condiciones de uso, y está orientado a un pipeline de `image-classification` con pesos en formato PyTorch.

El problema que resuelve es la clasificación de planos fetales en ecografía obstétrica, una tarea clave para el control de calidad en exploraciones prenatales y la estandarización de protocolos. Se ha entrenado y evaluado sobre el dataset FETAL_PLANES_DB, con una precisión declarada del 94,82 % en el conjunto de test oficial, y se ha validado también sobre el conjunto externo MFUSPAC, donde la precisión cae al 69,78 %, lo que evidencia una brecha de generalización relevante entre dominios.

Es relevante ahora porque los modelos de clasificación de planos ecográficos permiten automatizar el triaje y la verificación de protocolos en entornos clínicos, aunque la caída de rendimiento en datos externos subraya la necesidad de validación local antes de cualquier despliegue asistencial. El repositorio ocupa aproximadamente 0,1 GB y la información publicada no detalla arquitectura, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos en PyTorch; no se especifica backbone) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `en` en el repositorio) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | PyTorch (tamaño del repo: ~0,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de backbone, número de capas, mecanismo de atención ni parámetros totales). El repositorio indica únicamente que se trata de un modelo de clasificación de imágenes en PyTorch, etiquetado con la familia `sonoplane_rc1`, y que el pipeline asociado es `image-classification`.

El entrenamiento se asocia al dataset `fetal-planes-db` (FETAL_PLANES_DB), orientado a la clasificación de planos fetales en ecografía. No se detallan el número de imágenes de entrenamiento, la composición del dataset, el uso de aumentación de datos, ni si hubo técnicas de ajuste fino, regularización o entrenamiento adversarial. Tampoco se especifica si el modelo incorpora mecanismos de decodificación especulativa, atención lineal u otras innovaciones técnicas; la información disponible no permite confirmarlo.

## Capacidades

- Clasificación de imágenes de ecografía fetal en categorías de planos anatómicos (el modelo declara métricas específicas para los planos Abdomen y Femur).
- Clasificación multiclase de imagen médica en un pipeline estándar de `image-classification`.
- Evaluación sobre conjuntos de test oficiales (FETAL_PLANES_DB) y externos (MFUSPAC).
- Integración con endpoints compatibles (`endpoints_compatible` en los tags del repositorio).
- Soporte de inferencia con PyTorch.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo. El modelo es exclusivamente de clasificación de imágenes.

## Casos de uso

- Control de calidad en ecografía obstétrica: el modelo puede clasificar cada captura en un plano anatómico concreto y marcar automáticamente las imágenes que no corresponden al plano esperado, reduciendo la revisión manual en estudios prenatales.
- Triaje y organización de estudios: en un PACS o sistema de gestión de imagen, el modelo puede etiquetar automáticamente las ecografías fetales por plano para facilitar la búsqueda, la recuperación y la generación de informes estructurados.
- Verificación de protocolos de exploración: durante una ecografía, el sistema puede comprobar en tiempo real si se han adquirido los planos requeridos (por ejemplo, abdomen y fémur) y avisar al operador de los planos ausentes.
- Investigación clínica y epidemiología: el modelo permite clasificar grandes volúmenes retrospectivos de ecografías fetales para estudios poblacionales, siempre que se valide su rendimiento en el dominio local.
- Formación de profesionales: en simuladores o visores de ecografía, el modelo puede etiquetar planos en tiempo real para ayudar a residentes a reconocer anatomía fetal.
- Selección de datos para entrenamiento: el modelo puede usarse como filtro previo para curar datasets de ecografía fetal, separando imágenes por plano antes de entrenar modelos más específicos.
- Integración en pipelines de investigación con endpoints: al ser compatible con endpoints, puede desplegarse como servicio REST para que otros sistemas consulten la clasificación de una imagen.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el model-index de la model card:

| Dataset | Metrica | Valor |
|---|---|---|
| FETAL_PLANES_DB official test | Accuracy | 0,9482 |
| FETAL_PLANES_DB official test | Abdomen recall | 0,925 |
| FETAL_PLANES_DB official test | Femur recall | 0,926 |
| MFUSPAC external | Accuracy | 0,6978 |
| MFUSPAC external | Abdomen recall | 0,472 |
| MFUSPAC external | Femur recall | 0,568 |

La diferencia entre el test oficial (94,82 % de accuracy) y el conjunto externo MFUSPAC (69,78 %) indica una caída de más de 25 puntos porcentuales en generalización, especialmente acusada en el recall de Abdomen (0,925 frente a 0,472) y de Femur (0,926 frente a 0,568). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repositorio de ~0,1 GB, el modelo es compatible con GPU de gama media, aunque no se especifica el backbone ni el tamaño de entrada.
- GPU recomendadas: no se indican GPU concretas en la información proporcionada. Por el tamaño del repositorio, cabe esperar que funcione en GPUs consumer (RTX 3060/4060 o superiores) y en GPUs de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del repositorio; no se confirma con datos oficiales.
- Opciones de despliegue: PyTorch nativo y endpoints compatibles con Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (no se han incluido alternativas de clasificación de planos fetales ni sus métricas). Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga; no es de uso libre inmediato.
- Licencia "other": no se detallan los términos exactos de uso comercial, por lo que es imprescindible revisar las condiciones aceptadas antes de cualquier despliegue en producción.
- Brecha de generalización: la caída de accuracy de 0,9482 en el test oficial a 0,6978 en MFUSPAC, y de los recalls de Abdomen (0,925 a 0,472) y Femur (0,926 a 0,568), indica que el modelo puede degradarse notablemente en datos de otros centros, equipos o protocolos de adquisición.
- Resultados no verificados: todas las métricas del model-index tienen `verified: false`; no han sido reproducidas de forma independiente.
- Sesgos conocidos: no se documentan sesgos demográficos, de equipo ecográfico ni de población en la información disponible.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en planos ambiguos o de baja calidad, con impacto clínico si se usa sin supervisión.
- Limitaciones de contexto e idioma: el modelo está etiquetado como inglés y no se documentan capacidades multilingües; al ser un clasificador de imágenes, la noción de contexto no aplica.
- Caveat para producción: no se recomienda su uso clínico directo sin validación local y sin supervisión humana, dado el estado de release candidate (RC1) y la ausencia de documentación sobre arquitectura y datos de entrenamiento.
- No se especifican requisitos de preprocesado (tamaño de imagen, normalización, resolución de entrada), lo que dificulta la reproducibilidad de la inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DKAI-Tech/DKAI-SonoPlane-V1-RC1
- Dataset asociado (referenciado en los tags): `fetal-planes-db` (no se proporciona URL directa en la información disponible)
- Conjunto externo de evaluación: MFUSPAC (no se proporciona URL directa en la información disponible)
