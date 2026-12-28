# jrubiosainz/microduck-tug-r928-fda77bd1

## Resumen

`jrubiosainz/microduck-tug-r928-fda77bd1` es una política neuronal entrenada para la competición **Tug of War** de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena), un entorno de simulación de robótica basado en MuJoCo y publicado por Pollen Robotics. No es un modelo de lenguaje ni un controlador de robot real: su función es generar secuencias de acciones discretas para un agente simulado que debe ganar un pulso (tirar de la cuerda) frente a otros agentes en el arena.

El modelo es un *remix* de búsqueda: parte de las mejores políticas publicadas para cada semilla de combate ("rating bout") —principalmente de `alinalabaz`, `jrubiosainz` y otros colaboradores— y aplica un ajuste local sobre las últimas acciones de cada episodio, validando cada cambio mediante repetición en el código oficial de la Arena. La media declarada de las cinco *bouts* de rating es de **169,641492 cm**, con un máximo de 170,30491 cm en la semilla 4.

El interés actual del modelo reside en que ejemplifica un flujo de trabajo de optimización de políticas para robótica simulada sobre formatos ONNX compactos, con verificación reproducible (SHA-256 del policy y recibos de repetición en x86_64). Es relevante como referencia de *search-based refinement* de políticas y como entrada de competición, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal serializada en ONNX, librería `microduck`; no se detalla en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones del entorno simulado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible (el autor indica que las fuentes declaran ausencia de licencia salvo `alexhegit`, con Apache-2.0) |
| Formato de pesos | ONNX (se mencionan ONNX Runtime 1.24.4 y MuJoCo 3.10.0 en los recibos de repetición) |

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red (capas, atención, tamaño de estado oculto). Sí especifica el **método de construcción**: los cinco combates de rating arrancan de la mejor *bout* publicada para cada semilla, y se aplica una búsqueda local que modifica un número pequeño de acciones cerca del final de cada episodio. Cada modificación se valida re-ejecutando el episodio en el código propio de la Arena y solo se conserva si mejora la puntuación. Las primeras 26 acciones de todos los episodios permanecen intactas.

Los combates *cup* (todos los demás) se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez es un *fine-tuning* de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste menor del autor. Se trata, por tanto, de un modelo de **fusión/mezcla** (`base_model_relation: merge`) sobre 20 modelos base listados en los metadatos.

## Capacidades

- Generación de secuencias de acciones discretas para el agente simulado de Tug of War en la Microduck Arena.
- Comportamiento de extracción / tracción evaluado por distancia en centímetros contra rivales en combate simulado.
- Ejecución determinista verificable: el mismo *policy* produce los mismos cinco resultados y la misma traza en dos procesos independientes.
- Reproducibilidad con recibos: `x86-replay-receipt.json`, SHA-256 del policy (`fda77bd1…67cbb7`).
- No soporta tool calling, agentes conversacionales, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No soporta visión, audio ni modalidades distintas a la observación del entorno simulado.

## Casos de uso

- **Entrada en la Microduck Arena (categoría Tug of War)**: registro del policy ONNX para competir en los combates de rating con semillas 1 a 5 y en los combates *cup*, donde el resultado se mide en centímetros de tracción.
- **Investigación en refinamiento de políticas por búsqueda local**: permite reproducir la estrategia de modificar las últimas acciones de un episodio y aceptar solo las mejoras, como metodología para otras políticas pequeñas en entornos de simulación.
- **Pruebas de reproducibilidad de inferencia**: el recibo de repetición entre dos procesos independientes con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 sirve como caso de estudio para validar pipelines deterministas de evaluación.
- **Benchmarking de políticas comunitarias**: la puntuación media de 169,641492 cm ofrece una referencia cuantitativa frente a otras entradas publicadas en la Arena.
- **Formación y divulgación sobre robótica simulada**: como ejemplo didáctico de cómo se compone una política a partir de varios *checkpoints* previos y se valida en un simulador físico.
- **Generación de trazas de comportamiento para análisis**: la traza producida por la repetición reproducible permite analizar las secuencias de acción del agente y su efecto sobre la cuerda.

## Benchmarks y rendimiento

| Evaluacion | Semilla | Puntuacion (cm) | Origen del punto de partida | Aportacion del remix |
|---|---|---|---|---|
| Rating bout 1 | 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912 cm) | +0.000197 cm |
| Rating bout 2 | 2 | 169.23400 | `alinalabaz/tug-rating-v66` (169.13251 cm) | +0.101489 cm |
| Rating bout 3 | 3 | 169.62749 | `alinalabaz/tug-rating-v139` (169.62747 cm) | +0.000024 cm |
| Rating bout 4 | 4 | 170.30491 | `jrubiosainz/tug-r906-2803c556` (170.30491 cm) | Sin cambios |
| Rating bout 5 | 5 | 169.32175 | `alinalabaz/tug-rating-v142` (169.32175 cm) | Misma puntuación; 47 valores de acción ajustados |
| **Media** | — | **169.641492** | — | — |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM**: no disponible. El tamaño del repo de Hugging Face es de 0,0 GB, lo que sugiere un policía ONNX muy pequeño.
- **GPU recomendadas**: no disponible. La evaluación se ha realizado en Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0, sin requisito de GPU declarado.
- **Consumer GPU**: no disponible; por la naturaleza del formato (ONNX) y el tamaño del repositorio, es plausible ejecutarlo en CPU, aunque la model card no lo afirma.
- **Opciones de despliegue**: ONNX Runtime 1.24.4 con MuJoCo 3.10.0, tal como indica el recibo de repetición; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion / referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r928-fda77bd1` | Política Tug of War (ONNX) | Media 169.641492 cm | No disponible en el propio repo | Repo de 0.0 GB en Hugging Face |
| `alinalabaz/microduck-tug-r123` | Política Tug of War | 169.71912 cm (semilla 1) | No declarada | Usado como base |
| `alinalabaz/microduck-tug-v66` | Política Tug of War | 169.13251 cm (semilla 2) | No declarada | Usado como base |
| `jrubiosainz/microduck-tug-r906-2803c556` | Política Tug of War | 170.30491 cm (semilla 4) | No declarada | Mejor puntuación individual entre las citadas |
| `alexhegit/microduck-tug-rocm` | Política Tug of War | No disponible | Apache-2.0 | Usado como base |

Las demás políticas base listadas (DenRakEiw, rumezhak, GinDuck) aparecen en la model card como fuentes de los árboles de mezcla, pero sin puntuaciones explícitas.

## Limitaciones y advertencias

- **Solo simulación**: el autor advierte explícitamente "Not a controller for a real robot"; no debe usarse como controlador físico.
- **Alcance restringido a la Arena**: la puntuación está indexada a la semilla y a las condiciones del entorno de la competición; no expresa capacidades generales de robótica.
- **Sobreajuste a las cinco *bouts***: las puntuaciones se obtienen ajustando unas pocas acciones finales de episodios concretos; la mejora media moderada indica un refinamiento local, no una política generalizada.
- **Riesgo de sesgo de benchmark**: las métricas se limitan a una competición y cinco semillas, por lo que no hay medidas de transferencia entre entornos.
- **Licencias heterogéneas y no declaradas**: según la model card, la mayoría de fuentes no declara licencia y no se han relicenciado; solo el trabajo de `alexhegit` es Apache-2.0. El uso comercial queda sin garantías legales claras, y el autor pide que se abra una discusión en caso de objeción.
- **Idioma y contexto**: no aplican, pero el modelo no tiene capacidades lingüísticas ni de conversación.
- **Integridad verificable**: la ficha proporciona el SHA-256 del policy y un recibo de repetición en `x86-replay-receipt.json`; conviene verificar ambos antes de reproducir resultados.
- **Trazabilidad**: al tratarse de una fusión de 20 modelos base con autoría repartida, la atribución correcta depende del fichero `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r928-fda77bd1
- Microduck Arena (Spaces): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de mejor puntuación individual: https://huggingface.co/jrubiosainz/microduck-tug-r906-2803c556
- Repositorio base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Otros modelos base citados: https://huggingface.co/alinalabaz/microduck-tug-rating-v123 · https://huggingface.co/alinalabaz/microduck-tug-rating-v66 · https://huggingface.co/alinalabaz/microduck-tug-rating-v139 · https://huggingface.co/alinalabaz/microduck-tug-rating-v142 · https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own · https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
