# CaiYuanhao/X-Gaussian

## Resumen

X-Gaussian es un modelo de reconstrucción 3D y síntesis de vistas novedosas (novel view synthesis) para imágenes de rayos X y tomografía computarizada (CT), presentado en ECCV 2024 por Cai Yuanhao. Se basa en 3D Gaussian Splatting adaptado al dominio de rayos X mediante un módulo de "radiative Gaussian splatting" que modela la atenuación de rayos X en lugar de la emisión de luz visible.

El repositorio de Hugging Face (CaiYuanhao/X-Gaussian, 0.6 GB) incluye pesos entrenados para 5 escenas CT y 3 escaneos reales, orientados tanto a la síntesis de vistas X-ray desde ángulos nuevos como a la reconstrucción 3D directa de volúmenes CT. Es relevante porque propone una alternativa basada en splatting explícito a los métodos volumétricos implícitos (NeRF, NeuS) para imagen médica, con tiempos de optimización e inferencia sensiblemente menores.

No es un modelo de lenguaje: no procesa texto ni tiene parámetros en el sentido de un LLM. Las filas de la tabla de especificaciones que no aplican se marcan como "no disponible" o "no aplica".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting adaptado a rayos X (radiative Gaussian splatting) |
| Parametros totales | no disponible (representación por gaussianas por escena, no pesos fijos de red) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (.pth, librería pytorch) |

## Arquitectura y entrenamiento

X-Gaussian adapta el paradigma de 3D Gaussian Splatting al dominio de rayos X. En lugar de modelar la radiación emitida (como en splatting para luz visible), representa cada gaussiana con atributos de atenuación y densidad, y proyecta las gaussianas sobre el detector simulando la física de absorción de rayos X. La optimización es por escena: se ajustan las posiciones, covarianzas y coeficientes de atenuación de las gaussianas para minimizar el error de reproyección frente a las proyecciones X-ray de entrada.

El entrenamiento se realiza por escena sobre conjuntos de proyecciones X-ray (5 escenas CT y 3 escaneos reales según la model card). No se dispone de información sobre número de tokens, composición del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje. La innovación principal es el módulo de splatting radiativo que permite síntesis de vistas X-ray y reconstrucción CT 3D directa con un coste computacional menor que los enfoques volumétricos implícitos.

## Capacidades

- Síntesis de vistas novedosas (novel view synthesis) en rayos X desde ángulos no observados.
- Reconstrucción 3D directa de volúmenes CT a partir de proyecciones X-ray.
- Renderizado de escenas 3D representadas como gaussianas con atributos de atenuación.
- Optimización por escena sobre proyecciones de entrada (no es un modelo generativo de propósito general).
- Aplicable a escenas médicas (tórax, pie, cabeza, abdomen, páncreas) y objetos (piña, concha marina) según los ejemplos de la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reconstrucción CT 3D en imagen médica: a partir de un conjunto de proyecciones X-ray de un paciente, optimizar las gaussianas para obtener un volumen 3D utilizable en planificación quirúrgica o radioterapia, con menor coste que reconstrucciones iterativas clásicas.
- Síntesis de vistas X-ray para aumento de datos: generar proyecciones desde ángulos nuevos para entrenar o validar detectores de patologías sin adquirir más radiación.
- Inspección industrial no destructiva: reconstruir piezas (p. ej. objetos metálicos o compuestos) a partir de radiografías y renderizar vistas internas para detectar defectos.
- Docencia y visualización médica: renderizar volúmenes CT interactivos a partir de proyecciones para formación de radiólogos.
- Investigación en tomografía de baja dosis: evaluar la calidad de reconstrucción con menos proyecciones de las habituales, comparando frente a métodos volumétricos implícitos.
- Prototipado de pipelines de visión 3D: integrar el checkpoint en un flujo PyTorch para experimentar con splatting radiativo en nuevos dominios (materiales, seguridad, arqueología).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0.6 GB en disco, pero el consumo en GPU depende del número de gaussianas por escena y de la resolución de renderizado.
- GPU recomendadas: no disponibles en la información proporcionada; al ser un modelo PyTorch de splatting 3D, se espera compatibilidad con GPU NVIDIA con CUDA, pero no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: PyTorch (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Existe una demo en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| X-Gaussian | Splatting 3D para rayos X | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face + GitHub |
| NeRF / NeuS (genéricos) | Volumétrico implícito | no disponible | no aplica | no disponible | variable | múltiples repos |
| 3D Gaussian Splatting original | Splatting 3D para luz visible | no disponible | no aplica | no disponible | no comercial (según versión) | GitHub |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a categoría y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de LLM ni usarse para tareas de texto.
- Requiere optimización por escena; no generaliza a escenas nuevas sin reentrenamiento.
- Los datos de entrenamiento son escenas concretas (5 CT + 3 escaneos reales); el rendimiento en otras anatomías u objetos no está garantizado.
- Riesgo de artefactos de reconstrucción en proyecciones escasas o con ruido; no se documentan métricas de robustez.
- Uso médico: no se indica validación clínica ni certificación; no debe usarse en diagnóstico sin supervisión profesional.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las dependencias del código (p. ej. librerías de splatting) por posibles restricciones adicionales.
- No se especifican sesgos ni limitaciones idiomáticas por no ser modelo de texto.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/CaiYuanhao/X-Gaussian
- Hugging Face (dataset): https://huggingface.co/datasets/CaiYuanhao/X-Gaussian
- Hugging Face (demo): https://huggingface.co/spaces/CaiYuanhao/X-Gaussian
- Paper (arXiv): https://arxiv.org/abs/2403.04116
- Página del proyecto: https://caiyuanhao1998.github.io/project/X-Gaussian/
- Código (GitHub): https://github.com/caiyuanhao1998/X-Gaussian
- Artículo en Zhihu: https://zhuanlan.zhihu.com/p/717744222
