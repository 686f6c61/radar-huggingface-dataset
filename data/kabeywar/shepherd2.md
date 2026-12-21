# kabeywar/shepherd2

## Resumen

ShEPhERD-2 es un modelo generativo de moléculas en 3D condicionado por un perfil de interacción que combina forma, electrostática y farmacóforos. Lo desarrolla el grupo Coley (MIT) y se publica como pesos abiertos bajo licencia MIT en Hugging Face, con código y tutoriales en el repositorio `coleygroup/shepherd2`. Resuelve un problema central del diseño molecular generativo: generar ligandos que no solo sean válidos químicamente, sino compatibles con un perfil de interacción definido por la diana.

El modelo se basa en difusión sobre representaciones 3D y se distribuye en dos variantes: ShEPhERD-2 (6,3 M de parámetros, entrenado sobre MOSES-aq neutro) y ShEPhERD-2 Max (67,9 M de parámetros, entrenado sobre 101,2 M de protómeros de ZINC20 y con condicionamiento por carga neta). Es relevante porque propone el perfil de interacción como "lenguaje universal" para el diseño generativo de fármacos, con pesos pequeños que caben en GPU de consumo y una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo por difusion sobre moleculas 3D (detalles de la red no disponibles) |
| Parametros totales | 6,3 M (ShEPhERD-2) / 67,9 M (ShEPhERD-2 Max) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo generativo 3D, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de quimica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`): `*-inference.ckpt` (solo pesos) y `*-resume.ckpt` (estado completo con optimizador) |

Detalles adicionales de las dos variantes:

| | ShEPhERD-2 | ShEPhERD-2 Max |
|---|---|---|
| Carpeta | `shepherd2/` | `shepherd2-max/` |
| `model_type` | `mosesaq` (por defecto) | `max` |
| Datos de entrenamiento | MOSES-aq (neutro) | ZINC20 (101,2 M protomeros) |
| Elementos | H, C, N, O, F, Cl, Br, S, I, P, Si | H, C, N, O, F, Cl, Br, S |
| `lmax` / `mmax` | 1 / 1 | 2 / 2 |
| Condicionamiento por carga neta | No | Si |

## Arquitectura y entrenamiento

ShEPhERD-2 es un modelo de difusión para generación de moléculas en 3D condicionado por un perfil de interacción (forma, electrostática y farmacóforos). La model card no detalla la arquitectura interna de la red ni el número de tokens o pasos de difusión; únicamente indica los parámetros de representación esférica armónica `lmax`/`mmax` (1/1 en la variante base, 2/2 en Max), que controlan la resolución angular de las características geométricas.

El entrenamiento se realizó sobre dos conjuntos: MOSES-aq (moléculas neutras) para la variante base y ZINC20 con 101,2 M de protómeros para la variante Max. La variante Max añade condicionamiento por carga neta y amplía el conjunto de elementos soportados (la base incluye I, P y Si; Max se limita a H, C, N, O, F, Cl, Br y S). No se especifica en la información disponible si hubo etapas de ajuste fino con RLHF/DPO ni detalles del dataset más allá de los nombres y tamaños.

## Capacidades

- Generación de moléculas 3D condicionadas por un perfil de interacción de forma, electrostática y farmacóforos.
- Generación de moléculas neutras (variante base) o con carga neta objetivo configurable mediante `--charge` (variante Max).
- Soporte de un conjunto amplio de elementos químicos: H, C, N, O, F, Cl, Br, S, I, P y Si en la base; H, C, N, O, F, Cl, Br y S en Max.
- Dos tamaños de modelo seleccionables mediante `model_type` (`mosesaq` por defecto o `max`).
- Carga de checkpoints de solo inferencia o de reanudación/ajuste fino (`inference_only=False`).
- Interfaz de Python (`from shepherd import load_model`) y CLI (`generate.py` con `--model max` y `--charge`).
- No tiene capacidades de texto, visión, tool calling, agentes ni multilingüismo: es un modelo específico de química.

## Casos de uso

- Diseño de ligandos guiado por farmacóforos: generar moléculas 3D que satisfagan un perfil de interacción definido por la diana, útil en fases tempranas de descubrimiento de fármacos para proponer candidatos compatibles con el sitio de unión.
- Exploración de quimioespacio con carga controlada: usar la variante Max con `--charge` para generar moléculas con una carga neta objetivo, relevante en formulaciones y estudios de solubilidad.
- Ajuste fino sobre datos propietarios: cargar el checkpoint `*-resume.ckpt` con `inference_only=False` para reentrenar sobre una serie química interna de una empresa farmacéutica.
- Generación de librerías virtuales: producir lotes de moléculas 3D válidas para cribado virtual o docking, aprovechando que el modelo es pequeño (6,3 M y 67,9 M de parámetros) y puede ejecutarse en GPU de consumo.
- Investigación en métodos generativos: usar ShEPhERD-2 como línea base reproducible (licencia MIT, pesos abiertos) para comparar enfoques de difusión 3D condicionada.
- Prototipado en entornos con recursos limitados: la variante base de 6,3 M de parámetros permite experimentar en una única GPU de gama media sin infraestructura de clúster.
- Integración en pipelines de quimioinformática: invocar `generate.py` desde scripts para alimentar flujos de evaluación de propiedades y filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de validación, novedad, sintetizabilidad ni comparaciones cuantitativas con otros modelos generativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,3 M y 67,9 M de parámetros, los pesos ocupan del orden de decenas de MB a unos cientos de MB en precisión completa, por lo que la VRAM vendrá dominada por los tensores intermedios de la difusión y el tamaño de lote.
- GPU recomendadas: no disponible; por el tamaño de los pesos, cualquier GPU con suficiente memoria para el lote de generación debería ser viable, incluidas RTX de gama media.
- Cabe en GPU de consumo: sí, previsiblemente, dado el reducido número de parámetros de ambas variantes.
- Opciones de despliegue: paquete Python `shepherd` (`load_model`) y script de línea de comandos `generate.py` del repositorio `coleygroup/shepherd2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones en la información proporcionada. Como referencia estructural, el propio autor distingue dos variantes del mismo modelo:

| Modelo | Parametros | Datos de entrenamiento | Condicionamiento por carga | Licencia |
|---|---|---|---|---|
| ShEPhERD-2 | 6,3 M | MOSES-aq (neutro) | No | MIT |
| ShEPhERD-2 Max | 67,9 M | ZINC20 (101,2 M protomeros) | Si | MIT |

No se identifican en la información disponible otros modelos comparables de generación molecular 3D condicionada por perfil de interacción.

## Limitaciones y advertencias

- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible evaluar su calidad generativa frente a alternativas.
- La variante base no soporta condicionamiento por carga neta; solo la variante Max lo hace.
- La variante Max reduce el conjunto de elementos soportados (excluye I, P y Si respecto a la base).
- La model card no detalla sesgos, tasas de alucinación química (moléculas inválidas o no sintetizables) ni limitaciones de dominio.
- Los pesos están en formato de checkpoints PyTorch propietario del paquete `shepherd`; no se ofrecen formatos estándar como safetensors o GGUF.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de las bibliotecas y datos de entrenamiento subyacentes (MOSES-aq y ZINC20) para su caso concreto.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.
- El modelo está orientado exclusivamente a química computacional; no debe emplearse como modelo de lenguaje ni para tareas fuera de su dominio.

## Enlaces

- Hugging Face: https://huggingface.co/kabeywar/shepherd2
- Repositorio GitHub: https://github.com/coleygroup/shepherd2
- Sitio web del proyecto: https://kentoabeywardane.github.io/shepherd2.html
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.09.10.750648v2
- DOI de la cita: 10.64898/2026.09.10.750648
