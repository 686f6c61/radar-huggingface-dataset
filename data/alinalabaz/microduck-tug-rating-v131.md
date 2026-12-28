# alinalabaz/microduck-tug-rating-v131

## Resumen

`microduck-tug-rating-v131` es una política de control entrenada para el entorno de simulación Tug of War de la Microduck Arena, un espacio de competición gestionado por Pollen Robotics en Hugging Face. Lo publica el usuario `alinalabaz` el 28 de diciembre de 2026 como una entrada más de una cadena de remezclas y ajustes por aprendizaje por refuerzo sobre políticas anteriores del mismo ecosistema (`jrubiosainz`, `DenRakEiw`, `rumezhak`). El modelo no es un modelo de lenguaje: es una red neuronal de política exportada en ONNX que produce acciones de control dentro del simulador.

El problema que resuelve es concreto: maximizar la distancia de arrastre en combates de Tug of War dentro de la arena, manteniendo además un rendimiento competitivo en los combates de tipo «cup» de la liga. Esta versión obtiene una puntuación declarada de 169,475038 cm en la clasificación de la arena, ligeramente por encima de las versiones inmediatamente anteriores (169,337643 cm de `tug-rating-v130` y 169,475005 cm de la política líder `tug-r815 search remix` de `jrubiosainz`).

Es relevante ahora por dos motivos: muestra el estado del arte de una competición abierta de robótica simulada con políticas pequeñas optimizadas por RL y búsqueda local, y documenta la técnica de «rating refresh» basada en remezclar los combates semilla de una clasificación ya existente sin tocar la red subyacente. El tamaño del repositorio es de 0,0 GB y la información pública sobre parámetros, contexto y datos de entrenamiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (política de control para simulación robótica); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe una red neuronal de política cuyo núcleo corresponde, respuesta por respuesta, a la red de `tug-rating-v130`. Sobre esa base se aplica un ajuste por aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de la «cup» de la arena, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es un ajuste de la última capa de `DenRakEiw/microduck-songkran-duck-tug14`. Además, los cinco combates de clasificación («rating bouts») del seed 3 parten de las cintas publicadas de `jrubiosainz` (`tug-r815 search remix`), refinadas por búsqueda local del autor y de `DenRakEiw`, con ganancias declaradas de entre 0,00000 y 0,0003 cm sobre la fuente original.

El detalle técnico explícito es la estrategia de «rating refresh»: se conserva la red existente y se sustituyen las trayectorias de combate usadas para calcular la puntuación, de modo que el modelo cambia su posición en la tabla sin alterar su comportamiento efectivo en los combates de cup. La card incluye numerosos metadatos `base_model` y `base_model_relation: merge` que trazan la ascendencia de la política a lo largo de decenas de versiones y colaboradores. No se especifican arquitectura de capas, número de parámetros, hiperparámetros de RL, algoritmo concreto (PPO, SAC, etc.) ni volumen de datos de entrenamiento.

## Capacidades

- Control de política para el simulador Microduck Tug of War: genera acciones de tracción a partir del estado del entorno simulado.
- Participación en combates de clasificación («rating bouts») y en combates de liga tipo «cup».
- Optimización de distancia de arrastre en centímetros como métrica principal (169,475038 cm declarados).
- Exportación en ONNX, lo que permite ejecución en tiempo real dentro de entornos de simulación y en hardware modesto.
- Compatibilidad con el flujo de trabajo de la Microduck Arena (subida como entrada y emparejamiento automático contra otras políticas).
- No dispone de generación de texto, razonamiento lingüístico, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Competición en la Microduck Arena: subir el modelo como entrada en el espacio de Pollen Robotics para que compita automáticamente contra el resto de políticas y actualice la clasificación.
- Investigación en RL para robótica simulada: usar la política como línea base o como punto de partida para experimentos de ajuste fino por refuerzo en tareas de tracción y control continuo.
- Evaluación de técnicas de remezcla de datos de combate («rating refresh»): comparar cómo cambia la puntuación al sustituir las trayectorias semilla sin reentrenar la red.
- Benchmarking de búsqueda local sobre cintas publicadas: reproducir el protocolo de mejora de 0,0000 a 0,0003 cm por bout descrito por el autor para estudiar optimización de bajo presupuesto.
- Pruebas de integración ONNX en pipelines de simulación: validar carga, inferencia y latencia de un modelo ONNX dentro de un bucle de simulación física.
- Estudio de linajes de políticas colaborativas: analizar la cadena de dependencias `base_model` para entender cómo evolucionan políticas derivadas mediante merges y RL en un ecosistema abierto.
- Docencia sobre sistemas multiagente y entornos competitivos: ilustrar cómo se comportan políticas entrenadas contra campos de oponentes («cup field») y cómo se mide su progreso con una métrica física única.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia de comparacion |
|---|---|---|
| Rating Tug of War (cm) | 169,475038 | `tug-rating-v130`: 169,337643 cm |
| Rating Tug of War (cm) | 169,475038 | `jrubiosainz/tug-r815 search remix` (lider al construir): 169,475005 cm |
| Ganancia de búsqueda local por bout | 0,00000 a 0,0003 cm | sobre la cinta de origen de cada bout |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo) en la información disponible. La card indica que, en combates de cup, el comportamiento es idéntico al de `tug-rating-v130`.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB en el Hub y los pesos están en ONNX, lo que sugiere un modelo muy pequeño o con artefactos no contabilizados.
- GPU recomendadas: no disponibles; al ser una política ONNX, la inferencia puede ejecutarse en CPU, GPU integrada o cualquier GPU CUDA/ROCm compatible con ONNX Runtime.
- Ejecución en GPU de consumo: previsiblemente sí, dado el formato y el tamaño declarado, aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (preferente, dado el formato); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Red subyacente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v131` | Politica RL, ONNX | 169,475038 | Politica de `tug-rating-v130` + búsqueda sobre cintas de `jrubiosainz` | no disponible | Hugging Face (0 descargas) |
| `alinalabaz/microduck-tug-rating-v130` | Politica RL | 169,337643 | Propia | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r815 search remix` | Politica RL | 169,475005 | Propia | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica RL | no disponible | Ajuste de `DenRakEiw/songkran-duck-tug14` | no disponible | Hugging Face |

Todos los comparables pertenecen al mismo ecosistema Microduck y comparten la misma categoría (políticas de jugador de la arena). No se conocen modelos de referencia equivalentes fuera de esta liga.

## Limitaciones y advertencias

- Solo simulación: la propia model card advierte de que el modelo no es un controlador válido para un robot real; usarlo en hardware físico puede provocar daños o comportamientos inseguros.
- Sin licencia declarada: la ausencia de licencia impide conocer si se permite el uso comercial, la redistribución o la modificación; hay que tratar el modelo como «todos los derechos reservados» salvo confirmación del autor.
- Idiomas y contexto no aplicables: es una política de control y no un modelo generativo; no debe evaluarse con métricas de lenguaje.
- Alucinación: no aplica en el sentido lingüístico, pero el modelo puede generalizar mal fuera de la distribución de combates de la arena (oponentes, física o parámetros distintos a los de entrenamiento).
- Sesgos de competición: la política está sobreoptimizada frente al «cup field» concreto de la arena; su rendimiento puede degradarse frente a oponentes no representados en ese campo.
- Artefactos no verificables: el repositorio muestra 0 GB y 0 descargas; la principal evidencia de rendimiento son las cifras declaradas por el autor en la card, sin verificación independiente.
- Linaje complejo: la cadena de `base_model` reúne decenas de antecesores y merges, lo que dificulta la trazabilidad y la reproducción exacta del entrenamiento.
- Falta de documentación técnica: no se publican arquitectura de red, número de parámetros, hiperparámetros de RL ni datos de entrenamiento, lo que limita su reproducibilidad en investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v131
- Espacio Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-r815 search remix`: https://huggingface.co/jrubiosainz/microduck-tug-r815-60482dd6
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Version anterior `alinalabaz/microduck-tug-rating-v130`: https://huggingface.co/alinalabaz/microduck-tug-rating-v130
