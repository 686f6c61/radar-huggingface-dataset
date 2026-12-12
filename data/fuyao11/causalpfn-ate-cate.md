# fuyao11/CausalPFN-ATE-CATE

## Resumen

CausalPFN-ATE-CATE es un paquete de evaluación y checkpoints para la estimación de efectos causales (ATE y CATE) sobre datos tabulares, publicado por el usuario fuyao11 en Hugging Face. No se trata de un modelo generativo de lenguaje, sino de un Transformer preentrenado para inferencia causal mediante aprendizaje en contexto (in-context learning): recibe covariables, tratamientos y resultados observados, y predice el resultado medio condicional bajo cada estado de tratamiento. El CATE se obtiene por diferencia en un punto de consulta y el ATE promediando el CATE sobre las covariables observadas.

El repositorio incluye tres variantes evaluadas: el checkpoint oficial de CausalPFN (procedente de vdblm/causalpfn), una combinación de backbone congelado con una cabeza de proceso neuronal condicional (CNP) y un modelo CausalPFN reentrenado sobre tareas causales sintéticas (DGP-trained). La evaluación se realiza sobre 2.000 datasets sintéticos generados a partir de 13 familias de DGP, con 500 observaciones cada uno, agregando resultados con el mismo peso por familia.

Su relevancia radica en que estandariza la comparación entre estimadores causales clásicos (random forest, modelos lineales regularizados, CatBoost-TD, XGBoost-TD con AIPW y bootstrap) y aproximaciones basadas en Transformers con intervalos de confianza nativos. El paquete pesa 1,1 GB, se distribuye bajo una licencia propia (causalpfn-license) y está etiquetado para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer preentrenado para inferencia causal en contexto (CausalPFN); variante con cabeza CNP y variante DGP-trained |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada tabular de n=500 observaciones por dataset en la evaluación) |
| Tipos de cuantizacion | no disponible; el runner standalone usa FP32 |
| Idiomas soportados | en, zh |
| Licencia | causalpfn-license (license: other) |
| Formato de pesos | checkpoints PyTorch (librería pytorch); entrada/salida en NPZ |
| Tamano del repositorio | 1,1 GB |
| Tarea | Estimacion de ATE y CATE sobre datos tabulares |
| Entrada | X: (n,d), T: (n,) binario 0/1, Y: (n,); query: (1,d) para CATE |
| Salida | Estimacion puntual, intervalo de confianza al 95%, definicion del target, hashes de checkpoint y metadatos de ejecucion |

## Arquitectura y entrenamiento

El núcleo es un Transformer preentrenado que realiza inferencia causal en contexto: a partir de un conjunto de observaciones (covariables, tratamiento binario y resultado) predice la media condicional del resultado bajo cada estado de tratamiento, sin reentrenamiento por dataset. La variante CausalPFN + CNP congela ese backbone y añade una cabeza de proceso neuronal condicional que agrega las representaciones de los individuos consultados y predice directamente una distribución gaussiana para el efecto medio, aportando estimación puntual e intervalo. La variante DGP-trained parte del checkpoint oficial de etapa predictiva y se entrena sobre 20.000 datasets sintéticos de entrenamiento y 1.552 de desarrollo, generados a partir de diez familias de DGP independientes de las de test, actualizando todos los parámetros con el objetivo CEPO.

La evaluación compara estos modelos con estimadores clásicos: random forest, modelos lineales/logísticos regularizados y configuraciones TD de CatBoost y XGBoost. Para ATE, los clásicos usan AIPW con validación cruzada de cinco folds; para CATE, promedian contrastes de modelos de resultado entre cinco ajustes complementarios. Los intervalos de confianza se construyen con 50 remuestras bootstrap de filas completas, reajustando el estimador completo en cada remuestra. Los resultados de CNP promedian tres checkpoints de cabeza publicados y los de DGP-trained promedian tres semillas de entrenamiento independientes; son medias de métricas, no ensembles de predicciones.

## Capacidades

- Estimación del efecto medio del tratamiento (ATE) sobre datos observacionales tabulares.
- Estimación del efecto condicional del tratamiento (CATE) en un punto de consulta especificado.
- Construcción nativa de intervalos de confianza al 95% junto a la estimación puntual.
- Inferencia en contexto sin reentrenamiento por dataset: el modelo recibe la tabla observada y produce la estimación directamente.
- Soporte de ejecución en CPU (FP32) y GPU (`--device cuda:0`).
- Verificación de integridad de pesos mediante SHA-256 y revisiones fijadas de los checkpoints descargados.
- Selección de semilla para la cabeza CNP (por defecto 0) y para el modelo DGP-trained (por defecto 42).
- Entrada y salida en formato NPZ, con preservación de las unidades originales de resultados y efectos.
- No incluye generación de texto, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Evaluación comparativa de estimadores causales: el paquete permite reproducir el benchmark de 2.000 datasets y 13 familias de DGP para contrastar CausalPFN frente a random forest, CatBoost-TD o XGBoost-TD bajo las mismas tablas y targets.
- Análisis de experimentos A/B con datos observacionales: dado un dataset con tratamiento binario y covariables, se obtiene el ATE con intervalo al 95% sin especificar un modelo de resultado manualmente.
- Estudios de heterogeneidad del efecto: el CATE en un punto de consulta concreto permite analizar cómo varía el efecto del tratamiento según el perfil del individuo.
- Investigación metodológica en inferencia causal: la variante DGP-trained y la cabeza CNP sirven para estudiar el comportamiento de aproximaciones basadas en Transformers frente a estimadores clásicos con AIPW y bootstrap.
- Docencia y validación de pipelines causales: el generador de ejemplo independiente, con ATE poblacional conocido de 1 y CATE de 1,25 en x*=(0,5, 0, 0), permite verificar la corrección de una integración antes de usarla con datos reales.
- Integración en flujos de análisis tabular: el runner standalone acepta tablas NPZ propias (`--input table.npz`) y devuelve metadatos de ejecución y hashes, lo que facilita la trazabilidad en entornos de producción o auditoría.
- Prototipado rápido en CPU: al usar FP32 en CPU por defecto, permite obtener estimaciones e intervalos en máquinas sin GPU para conjuntos de 500 observaciones.

## Benchmarks y rendimiento

La model card no presenta una tabla agregada de métricas del benchmark completo (2.000 datasets), sino un ejemplo trabajado con semilla de datos 1729 y semilla de inferencia 2026, ejecutado en CPU FP32. El ATE poblacional verdadero es 1, el CATE verdadero en x*=(0,5, 0, 0) es 1,25 y el efecto medio verdadero sobre las X observadas de esa tabla es 0,994042.

| Modelo | Target | Punto | Intervalo 95% |
|---|---|---:|---:|
| CausalPFN (checkpoint oficial) | Efecto medio sobre X observadas | 0,838101 | [0,690957, 0,983403] |
| CausalPFN + CNP (semilla de cabeza 0) | Efecto medio sobre X observadas | 0,794926 | [0,605312, 0,984540] |
| CausalPFN (checkpoint oficial) | CATE en x* | 0,935381 | [-2,347895, 4,471294] |
| CausalPFN (DGP-trained, semilla 42) | CATE en x* | 1,135958 | [0,834711, 1,434118] |

El propio autor advierte que este ejemplo demuestra la interfaz y no mide cobertura; la cobertura debe evaluarse con las 2.000 tablas de test. No se han publicado en la información disponible resultados agregados de benchmarks del conjunto completo.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio pesa 1,1 GB y el runner standalone opera en FP32, por lo que la inferencia en GPU requiere al menos unos pocos GB de memoria para los pesos y el dataset de ejemplo (n=500).
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte CUDA y memoria suficiente para FP32 debería servir. Se indica `--device cuda:0` como opción de ejecución.
- CPU: soportada de forma nativa y por defecto (`python inference/predict.py ...` sin flag de dispositivo).
- Cabe en GPU de consumo: probablemente sí para el ejemplo de n=500 en FP32, aunque el autor no publica cifras de memoria ni de latencia.
- Opciones de despliegue: runner standalone incluido en `inference/` con `predict.py`; requiere PyTorch y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Intervalos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CausalPFN (checkpoint oficial) | Transformer con in-context learning | no disponible | no disponible | Nativos | causalpfn-license | Hugging Face (vdblm/causalpfn) |
| CausalPFN + CNP | Backbone congelado + cabeza CNP | no disponible | no disponible | Gaussianos | causalpfn-license | Este repositorio |
| CausalPFN (DGP-trained) | Transformer reentrenado con objetivo CEPO | no disponible | no disponible | Nativos | causalpfn-license | Este repositorio |
| CatBoost-TD / XGBoost-TD | Gradient boosting con TD learning y AIPW | no aplica | no aplica | Bootstrap (50 remuestras) | según librería | Público |
| Random forest / modelos lineales | Estimadores clásicos con AIPW | no aplica | no aplica | Bootstrap (50 remuestras) | según librería | Público |

La comparación de rendimiento entre estas alternativas se realiza en el benchmark del repositorio (2.000 datasets, 13 familias de DGP), pero los resultados agregados no se detallan en la información disponible.

## Limitaciones y advertencias

- El ejemplo trabajado no mide cobertura de los intervalos; el autor lo indica explícitamente. La cobertura solo puede evaluarse con las 2.000 tablas de test.
- El entrenamiento DGP-trained se basa en datos sintéticos de diez familias de DGP; el comportamiento sobre datos reales con mecanismos distintos no está caracterizado en la información disponible.
- La evaluación asume tratamiento binario (0/1) y covariables numéricas; no se documenta soporte para tratamientos multivaluados, continuos ni variables categóricas sin codificar.
- Los resultados se agregan con el mismo peso por familia de DGP, lo que puede no reflejar la distribución de escenarios de un caso real.
- Los intervalos del checkpoint oficial en el ejemplo son amplios (por ejemplo, [-2,347895, 4,471294] para un CATE verdadero de 1,25), lo que sugiere alta incertidumbre en algunos escenarios.
- Licencia causalpfn-license (license: other): es necesario revisar el archivo de licencia antes de cualquier uso comercial; no se garantiza compatibilidad con uso propietario.
- Idiomas declarados en, zh, aunque la tarea es numérica y tabular; no hay capacidades de lenguaje natural.
- No es un modelo de propósito general: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fuyao11/CausalPFN-ATE-CATE
- Checkpoint oficial de CausalPFN: https://huggingface.co/vdblm/causalpfn
- Licencia: https://huggingface.co/fuyao11/CausalPFN-ATE-CATE/blob/main/licenses/CausalPFN_LICENSE
- Instrucciones de inferencia: inference/README.md (dentro del repositorio)
- Documentación de evaluación: EVALUATION.md (dentro del repositorio)
- Generador de ejemplo: inference/example/generate.py
- Datos observados del ejemplo: inference/example/observed.npz
- Verdad del ejemplo: inference/example/truth.json
- Salidas guardadas: https://huggingface.co/fuyao11/CausalPFN-ATE-CATE/tree/main/inference/example
- Validación del ejemplo: inference/example/validation.json
- Paper CNP (Schulman, Bynum y Wald, 2026): https://arxiv.org/abs/2610.22770
- Paper adicional referenciado: https://arxiv.org/abs/2506.07918
