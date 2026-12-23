# DAIRLab/phystwin_models

## Resumen

`DAIRLab/phystwin_models` es un repositorio de artefactos de investigación que contiene los ajustes (fits) de modelos de tipo PhysTwin producidos por el proyecto DAIRLab sobre sesiones de laboratorio grabadas en `DAIRLab/phystwin_dataset`. No es un modelo de lenguaje: se trata de modelos físicos de tipo sistema masa-muelle (spring-mass) ajustados mediante optimización numérica para reproducir la dinámica de objetos deformables observados en vídeo, siguiendo el método PhysTwin de Jianghanxiao.

El repositorio agrupa un directorio por sesión grabada y por ejecución de ajuste, e incluye todos los checkpoints guardados de cada ejecución, junto con registros de ejecución, metadatos y evidencias de puntuación. El tamaño del repositorio es de 329,6 GB, lo que refleja la acumulación de checkpoints de múltiples pasadas de optimización (CMA-ES y Adam fotométrico, con hasta 245.500 actualizaciones por etapa).

Su relevancia es acotada: es material de trazabilidad y reproducibilidad para investigación en reconstrucción física de objetos deformables a partir de vídeo, no un modelo desplegable para aplicaciones de IA generativa. La licencia MIT cubre los paquetes de ajuste producidos por el proyecto, pero no las grabaciones del dataset enlazado, que no declaran licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo físico de tipo PhysTwin (sistema masa-muelle ajustado por optimización), no una red neuronal transformer |
| Parámetros totales | No disponible (no se especifica el número de nodos, muelles ni parámetros del sistema) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantización | No disponible (los checkpoints son estados nativos de optimización, no pesos cuantizados) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT para los paquetes de ajuste producidos por el proyecto; las grabaciones de `DAIRLab/phystwin_dataset` no declaran licencia |
| Formato de pesos | Checkpoints nativos del proyecto (estado del modelo y del optimizador), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los artefactos corresponden a ajustes de modelos PhysTwin, un método que representa objetos deformables como sistemas masa-muelle y ajusta sus parámetros para que su simulación coincida con observaciones de vídeo. El ajuste se realiza en dos etapas principales: una etapa de búsqueda global con CMA-ES (evolución de estrategias con adaptación de la matriz de covarianza) y una etapa de refinamiento con Adam fotométrico (`photometric_adam`), que optimiza la apariencia y la dinámica contra las imágenes observadas.

Los presupuestos de cómputo registrados son explícitos: las ejecuciones completas alcanzan 500 recorridos (traversals) y 245.500 actualizaciones en la etapa de Adam, y entre 100 y 250 generaciones completadas en CMA-ES, con 800 a 2.750 preguntas emitidas según la ejecución. Cada ejecución registra la revisión de código empleada (hashes como `e80a85d1526e`, `2b53aa2040ed`, `0a0403f3a4d6`), el estado de finalización y la relación con su ejecución padre cuando existe continuación.

El repositorio documenta dos excepciones importantes de conservación. La primera, la excepción BEST-closure (FD-42), afecta a dieciséis ejecuciones que solo conservan los checkpoints listados y un historial reducido (thin history) alojado externamente en `preservation/c6_lab_fitting_20261029/thin_history`; para estas ejecuciones no aplican las descripciones de "todos los checkpoints" ni de estado de continuación, y el cargador no restaura historial. La segunda, la excepción de paquetes compactos (FSC c6), afecta a siete carpetas `fsc-<episode>-c6-final` y `fsc-<episode>-c6-pre`, que son paquetes de modelo final compactos y no ejecuciones de ajuste.

## Capacidades

- Ajuste y almacenamiento de modelos físicos masa-muelle para objetos deformables observados en vídeo.
- Reproducción de la dinámica simulada de cada sesión de laboratorio grabada en el dataset asociado.
- Trazabilidad completa de ejecuciones: registros de ejecución, diarios (journals), puntuaciones de optimización y evidencias de cada pasada.
- Continuación de ajustes desde checkpoints intermedios mediante el estado de continuación guardado (excepto en las ejecuciones afectadas por la excepción BEST-closure).
- Evaluación fotométrica de los ajustes frente a las observaciones de vídeo.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de investigación: cargar los checkpoints de una ejecución concreta (por ejemplo, `lab-a-faithful-photo`) para reproducir la dinámica simulada y las métricas fotométricas registradas en su `run.json` y su tarjeta de ejecución.
- Comparación de metodologías de ajuste: contrastar ejecuciones con distintas configuraciones (solo CMA-ES frente a CMA-ES más Adam fotométrico, o distintas semillas y presupuestos) usando los registros de puntuación de cada pasada.
- Reanudación de optimizaciones: partir del estado de continuación de una ejecución completa para lanzar refinamientos adicionales, siempre que la ejecución no esté sujeta a la excepción BEST-closure.
- Auditoría de trazabilidad: verificar qué revisión de código, qué presupuesto y qué estado de finalización produjo cada checkpoint, útil en revisiones de reproducibilidad de publicaciones.
- Desarrollo de métodos derivados: emplear los ajustes como línea base para nuevos algoritmos de reconstrucción física de objetos deformables a partir de vídeo.
- Gestión de preservación de datos: seguir el procedimiento documentado en `preservation/c6_lab_fitting_20261029/thin_history/README.md` para descargar y restaurar los historiales reducidos de las ejecuciones afectadas por FD-42.
- Docencia y formación: ilustrar el funcionamiento de la optimización CMA-ES y Adam fotométrico sobre un caso real de laboratorio con datos y registros completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye puntuaciones de optimización por pasada (score de las pasadas de optimización y puntuaciones de escaneo) dentro de los registros de cada ejecución, pero no se proporcionan tablas comparativas de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se especifica el tamaño de un modelo individual; el repositorio completo ocupa 329,6 GB, pero ese tamaño corresponde a la suma de checkpoints de muchas ejecuciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje. El consumo se realiza mediante el cargador del proyecto PhysTwin (Jianghanxiao/PhysTwin), que restaura checkpoints y, cuando procede, el estado de continuación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAIRLab/phystwin_models | Ajustes PhysTwin (masa-muelle) | No disponible | No aplica | MIT (paquetes de ajuste); dataset enlazado sin licencia | Hugging Face, 329,6 GB |
| Jianghanxiao/PhysTwin | Método y código de referencia PhysTwin | No disponible | No aplica | MIT | Repositorio de código |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas más allá de la referencia al método PhysTwin original.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo desplegable: no debe evaluarse con criterios de LLM (contexto, cuantización, benchmarks de texto).
- La licencia MIT solo cubre los paquetes de ajuste producidos por el proyecto; las grabaciones de `DAIRLab/phystwin_dataset` no declaran licencia, por lo que su reutilización comercial queda sin aclarar.
- Dieciséis ejecuciones sujetas a la excepción BEST-closure (FD-42) no conservan todos sus checkpoints ni su estado de continuación; su historial reducido está alojado externamente y el cargador no lo restaura automáticamente. El archivo bruto original ya no forma parte de la revisión actual.
- Siete carpetas `fsc-<episode>-c6-final` y `fsc-<episode>-c6-pre` son paquetes compactos de modelo final, no ejecuciones de ajuste, y no cumplen las descripciones generales de checkpoints y continuación.
- Algunas ejecuciones registran revisiones de código con estado "dirty reported" o sin estado limpio registrado para todas las etapas, lo que puede afectar a la reproducibilidad exacta.
- El tamaño de 329,6 GB y el número de descargas (0) y likes (1) indican un uso muy limitado y orientado a investigación interna del proyecto.
- No se proporcionan idiomas, benchmarks ni requisitos de hardware, por lo que cualquier planificación de despliegue debe basarse en la documentación del método PhysTwin original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DAIRLab/phystwin_models
- Dataset principal: https://huggingface.co/datasets/DAIRLab/phystwin_dataset
- Dataset de robot en laboratorio: https://huggingface.co/datasets/serialexperimentsleon/phystwin_dataset_inlab_robot
- Dataset secundario: https://huggingface.co/datasets/DAIRLab/phystwin_dataset_2
- Apariencias destiladas: https://huggingface.co/datasets/DAIRLab/phystwin_inlab_distilled_appearances
- Método PhysTwin (código de referencia): https://github.com/Jianghanxiao/PhysTwin
