# Bil8754321/BRANQEL

## Resumen

BRANQEL (Counterfactual Branch Residuals and Certified Shortlist Calibration for Latent World Models) es un framework de control predictivo visual basado en modelos del mundo latentes (world models). Lo desarrolla el usuario Bil8754321 y se distribuye como un repositorio combinado que incluye implementación en PyTorch, backbones congelados, adaptadores entrenados, particiones de benchmark y resultados de evaluación archivados. No es un modelo de lenguaje: es un sistema de planificación y control para robótica y control continuo.

El sistema adapta un modelo del mundo latente congelado (JEPA compacto o DINO-WM) para control predictivo visual. Sobre esa base, un residual aprendido estima cómo las acciones candidatas modifican la trayectoria predicha, un modelo de utilidad por pares ordena los planes preseleccionados y una regla calibrada decide cuándo sustituir el plan vigente. Incorpora predicción conformal para certificar la calibración de la lista corta.

Es relevante para investigadores en robótica y control porque combina model-predictive control con modelos del mundo latentes y garantías de calibración estadística, y porque publica artefactos completos (15 bundles de adaptadores y calibradores, 15 backbones congelados, 98 ficheros de evaluación por condición) para los entornos Push-T, OGBench-Cube y Reacher. El repositorio ocupa 1,5 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente congelado (JEPA compacto o DINO-WM) + residual de rama contrafactual + modelo de utilidad por pares + calibrador conformal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre trayectorias de planificación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints de PyTorch (backbones congelados y bundles de adaptadores con READY.json); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

BRANQEL no entrena el modelo del mundo desde cero: parte de un backbone latente congelado (configuraciones de JEPA compacto y DINO-WM incluidas en `configs/`). Sobre él añade tres componentes entrenables: un residual que modela el efecto de acciones candidatas sobre la trayectoria latente predicha, un modelo de utilidad por pares que ordena la lista corta de planes, y un calibrador que decide cuándo reemplazar el plan en curso. La predicción conformal proporciona la "certificación" de la lista corta, es decir, garantías de cobertura sobre la selección de planes.

El repositorio incluye 15 bundles de adaptadores y calibradores y 15 checkpoints de backbone congelado con sus configuraciones y métricas, además de particiones de episodios con comprobaciones de fuga de datos (leakage checks) y ramas en caché para los modelos compactos. No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se empleó RLHF o DPO (conceptos, por otra parte, propios de modelos de lenguaje y no de este tipo de sistema). Los scripts de entrenamiento y evaluación están en `scripts/train.py` y `scripts/evaluate.py`.

## Capacidades

- Control predictivo visual (visual model-predictive control) sobre entornos de manipulación y control continuo.
- Planificación con modelos del mundo latentes congelados y adaptación mediante residuales.
- Ranking de planes candidatos mediante modelo de utilidad por pares.
- Certificación de calibración de la lista corta mediante predicción conformal.
- Decisión calibrada de reemplazo del plan vigente (evita cambios de plan no justificados).
- Evaluación reproducible con particiones de benchmark y cachés de ramas para Push-T, OGBench-Cube y Reacher.
- No soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Manipulación robótica tipo Push-T: el sistema planifica acciones de empuje sobre un objeto en un entorno 2D visual, usando el residual para estimar el efecto de cada acción candidata y el calibrador para decidir cuándo cambiar de plan.
- Manipulación de cubo en OGBench-Cube: planificación visual de agarre y colocación con lista corta de planes rankeados por el modelo de utilidad por pares.
- Control de brazo robótico en Reacher: seguimiento de objetivos en control continuo, con la advertencia del autor de que el backend de renderizado afecta a los resultados en este entorno.
- Investigación en model-predictive control: banco de pruebas reproducible para comparar variantes de planificación con y sin certificación conformal, gracias a las particiones y cachés incluidas.
- Estudio de calibración en sistemas de decisión: el calibrador conformal sirve para analizar cuándo una política debe sustituir su plan vigente, un problema transferible a otros dominios de decisión secuencial.
- Reproducción de resultados: los 98 ficheros de evaluación por condición y el manifiesto de activos (`download_manifest.json`) permiten replicar las tablas y figuras del trabajo original con `scripts/evaluate.py`.
- Desarrollo de adaptadores propios: el repositorio incluye guía de instalación y un smoke test de dos episodios para entrenar nuevos adaptadores sobre los backbones congelados liberados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene un resumen de métricas original (`results/`) y 98 ficheros de evaluación por condición, pero los valores concretos no se incluyen en la información proporcionada. El autor advierte que, para medir rendimiento en un sistema nuevo, deben coincidir listas de tareas, semillas, presupuestos de planificación y backends de renderizado entre la línea base y BRANQEL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,5 GB e incluye backbones congelados (JEPA compacto y DINO-WM) más adaptadores, por lo que el peso en memoria es moderado, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: probablemente sí para los modelos compactos, dado el tamaño del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: PyTorch con los scripts del repositorio (`scripts/evaluate.py`, `scripts/train.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Enfoque | Backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRANQEL | MPC visual con residuales contrafactuales y calibración conformal | JEPA compacto / DINO-WM congelado | no aplica | MIT | Hugging Face y GitHub |
| DINO-WM | Modelo del mundo latente para control visual | DINOv2 | no aplica | no disponible en esta ficha | usado como backbone en BRANQEL |
| JEPA (variantes) | Modelos predictivos de representaciones latentes | propia | no aplica | variable según variante | múltiples releases públicos |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni aplica a tareas de NLP.
- Los resultados dependen del backend de renderizado, especialmente en Reacher; comparaciones sin control de este factor no son fiables.
- Los ficheros de `results/` provienen de la release original; el autor recomienda reevaluar en el sistema propio antes de sacar conclusiones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- El proyecto combina código original y una release upstream; conviene revisar `THIRD_PARTY_NOTICES.md` para obligaciones de terceros.
- No se documentan sesgos ni tasas de alucinación (no aplica el concepto de alucinación de modelos de lenguaje), pero la calidad de la planificación depende de la fidelidad del modelo del mundo congelado.
- Aunque la licencia es MIT, el uso comercial requiere verificar las licencias de los backbones subyacentes (DINOv2, JEPA), que no se detallan en la información disponible.
- Idiomas y cobertura multilingüe: no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/Bil8754321/BRANQEL
- Repositorio original en GitHub: https://github.com/tinnel123666888/BRANQEL
- Release upstream del modelo: https://huggingface.co/tinnel123/BRANQEL/tree/6cf0a21f204006ca44f175b814d40a48f2b26b35
- Guía de instalación y evaluación: https://huggingface.co/Bil8754321/BRANQEL/blob/main/CODE.md
- Manifiesto de activos: https://huggingface.co/Bil8754321/BRANQEL/blob/main/download_manifest.json
- Licencia MIT: https://huggingface.co/Bil8754321/BRANQEL/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/Bil8754321/BRANQEL/blob/main/THIRD_PARTY_NOTICES.md
