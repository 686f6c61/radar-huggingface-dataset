# jrubiosainz/microduck-tug-r179-645fe756

## Resumen

`jrubiosainz/microduck-tug-r179-645fe756` es una política neuronal para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, diseñada específicamente para la competición Tug of War de Microduck Arena. No es un modelo de lenguaje ni un controlador para robots reales: es un policy exportado en formato ONNX que genera acciones de control para un agente simulado en MuJoCo, evaluado en cinco semillas de "rating bouts" del entorno.

El modelo es un remix construido sobre el trabajo de varios autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit) mediante merges y búsqueda local de acciones. Su aportación propia consiste en ajustar unos pocos valores de acción cerca del final de cada bout y conservar el cambio solo cuando la puntuación en el código oficial de la Arena mejora. La media reportada es de 169,009753 cm en los cinco bouts de rating.

Resulta relevante en el contexto de la investigación en políticas robóticas ligeras y competiciones abiertas de simulación, donde el modelo demuestra cómo la optimización de trayectorias de acción sobre políticas existentes puede exprimir décimas de centímetro sin reentrenar la red. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB (lo que sugiere pesos muy pequeños o no publicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control de acciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes de terceros no declaran licencia; se incluye el texto Apache-2.0 de alexhegit) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal (número de capas, dimensión de embeddings ni tipo de capas). Se sabe que la política se distribuye en formato ONNX y se ejecuta con ONNX Runtime, y que las pruebas de reproducibilidad se hicieron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64.

El entrenamiento no se describe como tal: el autor explica que el modelo es un **merge** de políticas publicadas por otros autores y que su aportación es una **búsqueda local de acciones** post-hoc. Cada bout de rating parte del mejor bout publicado para esa semilla; el search modifica unos pocos valores de acción cerca del final del bout, lo reejecuta sobre el código de la Arena y conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan. No se menciona RLHF, DPO ni entrenamiento con datos textuales.

## Capacidades

- Generación de acciones de control para el agente simulado en la competición Tug of War de Microduck Arena.
- Ejecución de bouts de rating en cinco semillas (Seed 1 a Seed 5) con medias documentadas.
- Ejecución de bouts de copa mediante la red de `microduck-tug-cup8-a66-g66-centre` (fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido sobre `songkran-duck-tug14` de DenRakEiw, con ajuste propio).
- Exportación a ONNX para inferencia con ONNX Runtime.
- Reproducibilidad verificada con dos procesos Linux x86_64 independientes en el runner 5 de la Arena, con traza idéntica.
- No soporta tool calling, function calling, agentes, razonamiento multilingüe ni capacidades multimodales (es una política de control, no un LLM).

## Casos de uso

- **Competición en Microduck Arena (Tug of War)**: el modelo se presenta concretamente como entrada para la categoría Tug of War de la Arena de pollen-robotics; se usaría cargando el ONNX y ejecutando los bouts de rating y de copa bajo el código oficial de la Arena.
- **Investigación en optimización de políticas existentes**: el enfoque de búsqueda local de acciones al final del bout es replicable para estudiar cuánto margen ofrece el ajuste fino post-hoc frente a reentrenar la red, dado que el autor reporta mejoras de entre 0,000006 y 0,000495 cm sobre las fuentes.
- **Reproducción de resultados experimentales**: el repositorio incluye un recibo de replay (`x86-replay-receipt.json`) y un SHA-256 de política (`645fe75600787d327624b05e97c72d3bea4725c04e82be7dbe65e89fb5504e03`), lo que permite a otros grupos validar exactamente los cinco resultados reportados.
- **Benchmark de pipelines de inferencia ONNX en robótica simulada**: al ejecutarse con ONNX Runtime y MuJoCo, sirve como caso de prueba ligero para medir latencia y reproducibilidad de despliegues ONNX en Linux x86_64.
- **Punto de partida para merges de políticas**: al declarar explícitamente 20 modelos base con relación `merge`, el modelo se puede usar como fuente para futuras combinaciones de políticas en la misma familia `microduck`.
- **Estudio de trazabilidad de créditos en modelos derivados**: el repositorio documenta con precisión las fuentes y revisiones exactas (`NOTICE`), lo que resulta útil como ejemplo de gestión de atribución en modelos derivados de terceros sin licencia declarada.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de los cinco bouts de rating en la tarea Tug of War (medida en centímetros):

| Bout | Puntuación (cm) | Fuente de partida | Mejora aportada por este search |
|---|---|---|---|
| Seed 1 | 169,07068 | `DenRakEiw/git-pull-force-v17zk-169009` (169,07048 cm) | +0,000203 cm |
| Seed 2 | 169,12692 | `DenRakEiw/git-pull-force-v17zj-169009` (169,12692 cm) | +0,000006 cm |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,46934 | `alinalabaz/tug-rating-v50` (169,46933 cm) | +0,000012 cm |
| Seed 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm) | mismo score, 12 valores de acción ajustados |
| **Media** | **169,009753** | — | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje: no aplican a este tipo de modelo.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el repositorio ocupa 0,0 GB y la política es una red pequeña en ONNX, por lo que previsiblemente cabe en CPU.
- **GPU recomendadas**: no disponibles en la información proporcionada; el autor reporta ejecuciones en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar GPU.
- **Consumer GPU**: no se documenta; por el tamaño del artefacto (0,0 GB) es esperable que funcione en CPU y en cualquier GPU consumer, pero no hay confirmación oficial.
- **Opciones de despliegue**: ONNX Runtime 1.24.4 (verificado por el autor), junto con numpy 2.4.1 y MuJoCo 3.10.0 para el entorno de simulación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tarea | Puntuación Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r179-645fe756` (este) | Política ONNX | Tug of War en Microduck Arena | Media 169,009753 cm en 5 seeds | no disponible | Hugging Face (0 descargas) |
| `alinalabaz/microduck-tug-rating-v50` | Política | Tug of War (Seed 4) | 169,46933 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Política | Tug of War (Seed 5) | 168,55801 cm | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zk-169009` | Política | Tug of War (Seed 1) | 169,07048 cm | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política | Tug of War (entorno ROCm) | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a políticas de la misma familia `microduck`, ya que no se han localizado alternativas de otras organizaciones para esta tarea concreta.

## Limitaciones y advertencias

- **Solo simulación**: el autor lo advierte de forma explícita: "Simulation only" y "Not a controller for a real robot". No debe emplearse en robots físicos.
- **Licencia no declarada**: el repositorio no declara licencia propia y las fuentes de terceros tampoco la declaran, salvo alexhegit (Apache-2.0). El autor no ha relicenciado el trabajo de los demás y no consultó a esos autores antes de publicar, lo que introduce riesgo legal para uso comercial o redistribución.
- **Mejoras marginales**: las ganancias sobre las fuentes son del orden de centésimas de milímetro (0,000006 a 0,000495 cm), por lo que la aportación propia es muy pequeña frente a los modelos base.
- **Cobertura limitada**: el ajuste de acciones solo se aplica a los cinco bouts de rating y en las primeras 26 acciones no hay cambios; el comportamiento fuera de esos escenarios no está garantizado.
- **Dependencia del entorno**: los resultados se han verificado con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión podrían alterar la reproducibilidad.
- **Sin documentación de sesgos, alucinación ni idioma**: al no ser un modelo de lenguaje, estos riesgos no aplican en el sentido habitual, pero tampoco hay análisis de robustez más allá de los cinco bouts reportados.
- **Bajo respaldo comunitario**: 0 descargas y 0 likes en el momento de la consulta; no hay señal de adopción ni comunidad que haya validado los resultados de forma independiente.
- **Repositorio vacío en apariencia**: el tamaño es de 0,0 GB, por lo que los pesos ONNX podrían no estar materializados en la página o ser muy pequeños; conviene verificar en la descarga real.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r179-645fe756
- Microduck Arena (Space de pollen-robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-rating-v50`: https://huggingface.co/alinalabaz/microduck-tug-rating-v50
- Modelo base `alinalabaz/microduck-tug-rating-v49`: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Modelo base `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base `DenRakEiw/microduck-git-pull-force-v17zk-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zk-169009
- Modelo base `DenRakEiw/microduck-git-pull-force-v17zj-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
