# activefluidcontrol/art-of-piv-pde-models

## Resumen

ART of PIV (Agentic Real-Time Particle Image Velocimetry) es un conjunto de modelos y configuraciones de estimación de flujo óptico desarrollado por el grupo activefluidcontrol (Antonio Terpin, Francesco Banelli, Alan Bonomi y Raffaello D'Andrea) para control activo de flujo en tiempo real mediante velocimetría de imágenes de partículas (PIV). El repositorio no contiene un modelo de lenguaje, sino una colección de estimadores de flujo óptico basados en JAX y en la librería `flowgym`, entrenados para un experimento concreto de canal de fluido conductor de 20 cm × 20 cm y 2 mm de profundidad, con 20 actuadores y un controlador PI compartido que sigue consignas de 15 mm/s y 1 mm/s.

El sistema compara tres procedimientos de ajuste de estimadores: reajuste iterativo de un DIS (Dense Inverse Search) fijo, selección greedy de una librería de estimadores y el procedimiento propuesto "ART of PIV". Cada actualización añade una grabación al conjunto de entrenamiento, retiene todos los datos previos y solo acepta el cambio si mejora el error relativo AEPE de validación. El repositorio publica 60 propuestas de actualización (cinco repeticiones, seis índices de actualización, dos procedimientos), de las cuales 25 corresponden a agentes de selección con pesos neuronales entrenados.

Su relevancia radica en que documenta un pipeline completo y reproducible de estimación de flujo óptico para control en lazo cerrado, con imágenes de 2048 × 2048 píxeles, 0,04 partículas por píxel, episodios de 60 s a 20 actualizaciones de control por segundo, y un índice `deployments.json` que resuelve qué modelo se usó realmente en cada paso de retroalimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimadores de flujo óptico (DIS, Dense Inverse Search) y agentes de selección neuronales sobre `flowgym` en JAX; no es un transformer de lenguaje |
| Parametros totales | No disponible (el repositorio ocupa 0,0 GB; no se publican recuentos de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada por par de imágenes de 2048 × 2048 píxeles en escala de grises float32 (rango 0-255) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (documentación y etiquetas); el modelo no procesa texto |
| Licencia | other |
| Formato de pesos | Checkpoints JAX (carpeta `checkpoint/` con `training.json`) y ficheros YAML/JSON de configuración (`estimator.yaml`, `estimators.yaml`, `selection.json`, `deployments.json`) |

## Arquitectura y entrenamiento

El sistema no es una red neuronal única, sino un marco de selección y ajuste de estimadores de flujo óptico. El grupo congelado de candidatos contiene 50 configuraciones de DIS y las librerías resultantes tienen como máximo 10 estimadores. Cada procedimiento añade una grabación por actualización, conserva todos los datos de entrenamiento anteriores y acepta la actualización solo si mejora el AEPE relativo de validación. El objetivo de estimación declarado usa `error_normalization: target_displacement`, de modo que los valores son AEPE relativo normalizado por el desplazamiento central solicitado en cada par de imágenes, no costes de control.

El entrenamiento se estructura en cinco repeticiones y seis índices de actualización (incluida la inicialización) para dos procedimientos (`art` y `fixed`), lo que da 60 propuestas. De ellas, 25 corresponden a agentes de selección con pesos neuronales entrenados; los estimadores iniciales singleton y las configuraciones DIS fijas no tienen checkpoint neuronal. Además, se ajusta un DIS fijo complementario sobre cinco grabaciones de los agentes finales de ART of PIV y se evalúa en cinco episodios adicionales, documentado en `fixed-on-art.yaml` y `fixed-on-art-selection.json`. El repositorio raíz incluye parámetros físicos y de entrenamiento, el grupo de 50 candidatos, registros temporales y sumas de verificación.

## Capacidades

- Estimación de flujo óptico denso por par de imágenes: devuelve un campo de flujo de forma `(2048, 2048, 2)` en unidades de desplazamiento en píxeles de imagen.
- Selección de estimador por agente neuronal: la API `make_pair_estimator(..., return_choice=True)` devuelve el flujo y el índice del estimador elegido dentro de la librería ordenada del modelo desplegado.
- Resolución de modelo desplegado: `deployments.json` identifica el modelo realmente usado tras cada actualización, por método y repetición; una actualización rechazada apunta a un modelo anterior.
- Soporte de configuración fija: un estimador fijo devuelve índice 0.
- Integración con JAX: entrada de arrays JAX float32 en escala de grises, rango 0-255.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes multi-paso ni capacidades multilingües; es un componente de visión por computador para control de flujo.

## Casos de uso

- Control en lazo cerrado de flujo en canal: el estimador proporciona el campo de velocidad instantáneo a 20 actualizaciones por segundo, lo que permite al controlador PI seguir consignas de 15 mm/s y 1 mm/s con transición muestreada entre 25 y 35 s en episodios de 60 s.
- Evaluación reproducible de métodos de ajuste de estimadores: el repositorio permite comparar reajuste iterativo de DIS fijo, selección greedy de librería y ART of PIV bajo el mismo protocolo de validación por AEPE relativo.
- Selección automática de estimador en producción experimental: el agente neuronal elige entre hasta 10 configuraciones DIS según el par de imágenes, evitando reajustes manuales cuando cambian las condiciones de flujo.
- Benchmark de PIV sintético o experimental: las imágenes de 2048 × 2048 con 0,04 partículas por píxel y los registros de validación sirven como referencia para comparar nuevos estimadores de flujo óptico.
- Reproducción de experimentos de control activo: los parámetros físicos, el grupo de 50 candidatos, los registros temporales y las sumas de verificación permiten reconstruir el montaje de 20 cm × 20 cm con 20 actuadores.
- Auditoría de despliegues: `deployments.json` y `selection.json` permiten rastrear qué modelo se usó en cada actualización y por qué se aceptó o rechazó un cambio, útil en entornos experimentales con trazabilidad exigida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de comparación (cinco repeticiones, cinco grabaciones de ajuste y cinco episodios de evaluación para el DIS fijo complementario) y remite a las tablas de evaluación del dataset `art-of-piv-pde-data` y al repositorio del paper, pero no incluye cifras numéricas de AEPE ni de coste de control en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y no se publican recuentos de parámetros; los checkpoints JAX de los agentes de selección son presumiblemente pequeños, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible. El código usa JAX, por lo que es compatible con GPU NVIDIA (CUDA) y TPU, pero la model card no especifica modelos concretos.
- Cabe en GPU de consumo: no confirmado; al no haber recuento de parámetros ni tamaño de checkpoint, no puede afirmarse.
- Opciones de despliegue: clonar FlowGames en la revisión `36b4c8e2` (PR #411), instalar sus dependencias fijadas, descargar el repositorio con `snapshot_download` y usar la API `make_pair_estimator` de `flowgames.vision.estimators`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El experimento opera a 20 actualizaciones de control por segundo sobre imágenes de 2048 × 2048, lo que da una cota inferior de rendimiento necesaria, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La model card no compara con otros modelos publicados de estimación de flujo óptico (como RAFT, PWC-Net o FlowNet) ni con otros sistemas de PIV; la comparación interna se limita a los tres procedimientos de ajuste (DIS fijo iterativo, selección greedy y ART of PIV) y al DIS fijo complementario ajustado sobre los agentes finales.

## Limitaciones y advertencias

- Dominio muy restringido: los estimadores están ajustados a un montaje concreto (canal de 20 cm × 20 cm, 2 mm de profundidad, fluido conductor, 20 actuadores, consignas de 15 mm/s y 1 mm/s); no hay evidencia de generalización a otras geometrías o fluidos.
- Licencia "other": no se detallan los términos en la información disponible, por lo que el uso comercial requiere revisar el fichero de licencia del repositorio antes de adoptarlo.
- Resolución de modelo obligatoria: es necesario consultar `deployments.json` antes de cargar un modelo para evaluación; cargar una propuesta rechazada daría resultados incorrectos.
- Nomenclatura heredada: los campos JSON con `epe` en `selection.json` se refieren a AEPE relativo normalizado por el desplazamiento central solicitado, no a costes de control; interpretarlos como costes de control es un error.
- Dependencia de una revisión concreta: el código requiere FlowGames en la revisión `36b4c8e2` (PR #411) y sus dependencias fijadas; otras revisiones pueden romper la API.
- Sin checkpoint neuronal para estimadores singleton ni para configuraciones DIS fijas: solo 25 de las 60 propuestas tienen pesos entrenados.
- Sesgo de alucinación y sesgos sociales: no aplican en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de estimaciones de flujo erróneas en pares de imágenes fuera de la distribución de entrenamiento, sin métricas publicadas de robustez.
- Idiomas: solo inglés en documentación; el modelo no procesa texto.
- Sin datos de benchmarks ni de requisitos de hardware publicados, la evaluación previa a producción debe realizarse por cuenta del usuario con el protocolo descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/activefluidcontrol/art-of-piv-pde-models
- Dataset y tablas de evaluación: https://huggingface.co/datasets/activefluidcontrol/art-of-piv-pde-data
- Repositorio del paper: https://github.com/antonioterpin/paper-art-of-piv
- Código FlowGames (revisión 36b4c8e2): https://github.com/antonioterpin/flowgames/tree/36b4c8e2
