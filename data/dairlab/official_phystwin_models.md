# DAIRLab/official_phystwin_models

## Resumen

`DAIRLab/official_phystwin_models` es un repositorio de paquetes de ajuste (fitted models) generados por el proyecto PhysTwin, no un modelo de lenguaje. Contiene refinamientos fotometricos de los modelos supervisados que los autores originales de PhysTwin publicaron, organizados en una carpeta por grupo de origen, caso y ejecucion, con todos los checkpoints guardados y las versiones retenidas. El autor del repositorio es DAIRLab y el metodo subyacente es PhysTwin, desarrollado por Hanxiao Jiang.

El repositorio ocupa 182,7 GB y agrupa ejecuciones completas de dos etapas de optimizacion (CMA fotometrica y Adam fotometrico) sobre casos de simulacion de telas (fold y lift de camisetas, pantalones, faldas y prendas de distintos colores). Cada ejecucion parte del checkpoint "BEST" supervisado de los autores, alojado en el dataset `Jianghanxiao/PhysTwin` en la revision `05665bcd0edad8f069c7def9cbb58d2eb75d68d0`. No se trata de un modelo generativo de texto ni de un modelo de vision-lenguaje, por lo que las secciones habituales de esta ficha (contexto, cuantizacion, tool calling, benchmarks de LLM) no aplican y se marcan como no disponibles.

Su relevancia es acotada: sirve como artefacto reproducible de investigacion para reconstruccion fisica y fotometrica de telas deformables, con trazabilidad de revisiones de codigo y presupuestos de optimizacion completados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (metodo PhysTwin de reconstruccion fisica y fotometrica de telas; no es un transformer) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (paquetes de ajuste producidos por el proyecto); las entradas de los autores se referencian bajo sus propios terminos |
| Formato de pesos | Checkpoints `.pth` (PyTorch) |
| Tamano del repositorio | 182,7 GB |
| Dataset asociado | `Jianghanxiao/PhysTwin` (revision `05665bcd0edad8f069c7def9cbb58d2eb75d68d0`) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia en la model card: describe paquetes de ajuste producidos con el metodo PhysTwin, cuya implementacion de referencia esta en el repositorio de GitHub de Hanxiao Jiang (licencia MIT, Copyright 2025). Cada paquete corresponde a una ejecucion de refinamiento fotometrico sobre un checkpoint supervisado "BEST" de los autores, identificado por miembro de archivo concreto dentro de `additional_data.zip`.

El proceso de ajuste consta de dos etapas documentadas: `photometric_cma`, con 100 generaciones y 800 evaluaciones configuradas y completadas, y `photometric_adam`, con 500 recorridos (traversals) y un numero variable de actualizaciones segun el caso (por ejemplo, 57.500/57.500 en `cloth_blue_fold`, 48.500/48.500 en `cloth_pant_fold`, 40.500/40.500 en `cloth_red_fold`, 30.000/30.000 en `cloth_red_lift`, 47.500/47.500 en `cloth_shirt_fold`, 12.500/12.500 en `cloth_shirt_lift`, 38.000/38.000 en `cloth_skirt_1_fold` y 26.000/26.000 en `cloth_skirt_1_lift`). Se registran revisiones de codigo (`d917d092df1b`, `019f3dc1821a`, `a50886049911`) y se indica que el estado limpio no se registro para todas las etapas. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconstruccion y ajuste fotometrico de simulaciones fisicas de telas deformables (casos fold y lift sobre prendas de distintos colores y tipos).
- Reproducibilidad de ejecuciones: cada carpeta contiene registros de ejecucion, checkpoints y metadatos generados.
- Trazabilidad de presupuestos de optimizacion (generaciones, evaluaciones, recorridos y actualizaciones completados frente a configurados).
- Referencia a checkpoints supervisados de partida mediante identificadores de revision y miembro de archivo.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni multilingues.

## Casos de uso

- Reproduccion de experimentos de investigacion en fisica de telas: permite recuperar el checkpoint exacto y la revision de codigo de cada ejecucion para repetir el ajuste fotometrico con los mismos presupuestos.
- Comparacion de metodos de optimizacion: al separar las etapas CMA y Adam con contadores de evaluaciones y actualizaciones, se pueden contrastar estrategias de refinamiento fotometrico sobre los mismos casos base.
- Auditoria de resultados: los registros de ejecucion y metadatos permiten verificar que cada caso (por ejemplo, `cloth_blue_fold` o `cloth_skirt_1_lift`) alcanzo el estado "complete" y con que numero de actualizaciones.
- Integracion en pipelines de simulacion grafica: los checkpoints `.pth` pueden cargarse en el codigo de PhysTwin para generar simulaciones de telas con apariencia refinada fotometricamente.
- Trazabilidad de licencias y atribucion: el repositorio separa explicitamente los paquetes producidos por el proyecto (MIT) de las entradas de los autores, facilitando el cumplimiento en redistribuciones.
- Base para extensiones del metodo: los casos disponibles (fold y lift en varias prendas) sirven como punto de partida para ajustar nuevos casos o variantes del metodo PhysTwin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el estado de finalizacion de las ejecuciones y los presupuestos de optimizacion completados, sin metricas cuantitativas de error fotometrico o fisico.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 182,7 GB, por lo que se requiere espacio en disco equivalente o superior para clonarlo completo.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (los artefactos son checkpoints PyTorch `.pth` del metodo PhysTwin; no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (reconstruccion fisica y fotometrica de telas deformables) ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no debe evaluarse con criterios de LLM (contexto, cuantizacion, benchmarks tipo MMLU o HumanEval).
- Los checkpoints incluidos son refinamientos fotometricos de modelos supervisados de los autores; las entradas originales no se replican en el repositorio y se obtienen desde `Jianghanxiao/PhysTwin` en una revision fijada, lo que introduce una dependencia externa.
- La model card advierte de que el estado limpio del codigo no se registro para todas las etapas, lo que puede afectar a la reproducibilidad exacta.
- La licencia MIT cubre los paquetes producidos por el proyecto (checkpoints nativos, registros de ejecucion y metadatos); las entradas de los autores se rigen por sus propios terminos y el aviso de copyright de PhysTwin debe conservarse donde se redistribuya su codigo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque no aplican a este tipo de artefacto; no obstante, no hay informacion sobre generalizacion fuera de los casos incluidos (prendas y movimientos fold/lift).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DAIRLab/official_phystwin_models
- Dataset de entrada de los autores: https://huggingface.co/datasets/Jianghanxiao/PhysTwin
- Codigo de PhysTwin en GitHub: https://github.com/Jianghanxiao/PhysTwin
- Licencia del codigo de PhysTwin: https://github.com/Jianghanxiao/PhysTwin/blob/81c718790a37e5e0102eb77af2c6edd34a9db25f/LICENSE
