# DeCoDELab/StepCAD

## Resumen

StepCAD es un modelo especializado en la generacion de codigo CAD (CadQuery) a partir de nubes de puntos y mallas 3D, desarrollado por DeCoDELab. El modelo resuelve el problema de la reconstruccion inversa de geometria CAD paramétrica: dado un objeto 3D representado como malla o nube de puntos, genera el codigo Python (CadQuery) que reproduce dicho objeto de forma editable y programatica. Se presenta junto al articulo "StepCAD: Mesh-to-CAD Code Generation via LLM Policy and Geometry-Guided Search" (arXiv:2610.03799).

El repositorio distribuye dos componentes: un codificador de nubes de puntos con su proyector (`encoders.pt`) y una politica basada en un modelo de lenguaje en formato Hugging Face (`llm/`), pensada para cargarse con vLLM. La generacion se apoya en una busqueda guiada por geometria que combina la politica del LLM con senales geometricas para seleccionar y refinar el codigo generado.

La relevancia actual del modelo radica en su enfoque de mesh-to-CAD: convierte activos 3D no editables en representaciones CAD paramétricas, lo que tiene aplicaciones directas en ingenieria inversa, diseno asistido por computador y pipelines de fabricacion digital. La licencia es Apache 2.0 y el repositorio ocupa 3.3 GB. No se dispone de informacion sobre el tamano del modelo de lenguaje, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos con proyector + politica LLM (formato Hugging Face, cargada con vLLM); busqueda guiada por geometria |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (encoders.pt y directorio llm/ en formato Hugging Face) |

## Arquitectura y entrenamiento

StepCAD combina dos modulos: un codificador de nubes de puntos que proyecta la geometria 3D a un espacio de representacion, y una politica basada en un modelo de lenguaje que genera codigo CadQuery condicionado a esa representacion. El proceso de inferencia se complementa con una busqueda guiada por geometria ("Geometry-Guided Search"), que evalua y refina las propuestas del LLM usando senales geometricas del objeto de entrada.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna del LLM (transformer denso o MoE) ni innovaciones como decodificacion especulativa. El unico detalle tecnico explicito es el uso de vLLM para servir la politica del modelo de lenguaje.

## Capacidades

- Generacion de codigo CadQuery a partir de mallas 3D (STL) y nubes de puntos.
- Reconstruccion inversa de geometria CAD paramétrica (mesh-to-CAD).
- Procesamiento de representaciones 3D mediante codificador de nubes de puntos.
- Generacion de codigo Python programatico y editable como salida.
- Busqueda guiada por geometria para refinar y seleccionar el codigo generado.
- Integracion con vLLM para el servicio del componente LLM.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Ingenieria inversa de piezas: dado un escaneo 3D o malla STL de una pieza fisica, StepCAD genera el codigo CadQuery que la reproduce, permitiendo editarla y fabricarla de nuevo.
- Digitalizacion de activos 3D legacy: convertir mallas no editables en modelos CAD paramétricos para su uso en herramientas de diseno.
- Pipelines de fabricacion digital: generar codigo CAD reproducible a partir de nubes de puntos capturadas por escaneres, integrable en flujos de impresion 3D o mecanizado.
- Automatizacion de diseno parametrico: producir scripts CadQuery versionables en lugar de archivos binarios, facilitando el control de cambios.
- Investigacion en generacion de codigo condicionada por geometria: servir como base para experimentos de mesh-to-CAD con busqueda guiada por geometria.
- Prototipado rapido en CAD: obtener un punto de partida de codigo editable a partir de una malla aproximada, que el ingeniero refina manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 3.3 GB, lo que da una cota inferior aproximada del peso de los pesos, pero se desconoce el reparto entre codificador y LLM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos disponibles; el tamano del repositorio (3.3 GB) sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no se confirma.
- Opciones de despliegue: vLLM para el componente LLM; el flujo de inferencia se ejecuta con `python infer.py` del repositorio de codigo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (mesh-to-CAD o generacion de codigo CAD).

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo.
- Riesgo de alucinacion: al ser un modelo generativo de codigo, puede producir scripts CadQuery sintacticamente validos pero geometricamente incorrectos; la busqueda guiada por geometria mitiga pero no elimina este riesgo.
- No se especifican limitaciones de contexto ni de idioma; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de las dependencias (CadQuery, vLLM) y de los datos de entrenamiento, no detallados.
- El modelo esta especializado exclusivamente en mesh-to-CAD; no es un modelo de proposito general.
- El repositorio tiene 0 descargas y 1 like, lo que indica escasa validacion por parte de la comunidad hasta la fecha.
- No se documentan procesos de evaluacion de calidad ni metricas de exito en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/DeCoDELab/StepCAD
- Paper: https://arxiv.org/pdf/2610.03799
- Codigo: https://github.com/ghadinehme/StepCAD
