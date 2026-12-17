# bitZhou/QuantWAMs

## Resumen

QuantWAMs es un conjunto de checkpoints cuantizados preentrenados para modelos de accion-mundo (world-action models) orientados a robotica, publicado por bitZhou (Jiacheng Zhou y colaboradores) junto al articulo arXiv:2607.28405, "QuantWAMs: Calibrating at the Right Granularity for World Action Models". El repositorio no contiene un modelo base nuevo, sino artefactos de cuantizacion post-entrenamiento (PTQ) en precision mixta W8/W4 con activaciones de 4 bits (esquema w4a4) para dos familias de modelos: FastWAM y LingBot-VA.

La propuesta tecnica es calibrar la cuantizacion a la granularidad adecuada: se selecciona el 20% superior de los canales o modulos (Top-20%) para mantenerlos en 8 bits y el 80% restante se cuantiza a 4 bits, con un atomo de base compartida en la atencion (Shared-Basis Atom) y kernels Triton para la ejecucion real. Se publican dos variantes por configuracion: Real-Quant (`packed_v4`, pesos empaquetados para inferencia real) y Fake-Quant (`packed_v2`, simulacion de cuantizacion para evaluacion).

El interes practico es la reduccion de huella: los checkpoints Real-Quant ocupan entre 3,2 GB y 4,6 GB frente a los 9,7-12 GB de las variantes Fake-Quant, lo que facilita desplegar politicas de robotica en GPUs de gama media. El repositorio completo pesa 67,3 GB e incluye checkpoints para los benchmarks RoboTwin 2.0 y LIBERO (incluido LIBERO-Long y el paquete de 4 suites).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de accion-mundo (world-action models) FastWAM y LingBot-VA; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PTQ en precision mixta: Top-20% de canales/modulos en W8 y 80% restante en W4; activaciones de 4 bits (w4a4); variantes Real-Quant (`packed_v4`) y Fake-Quant (`packed_v2`) |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints `.pt` (PyTorch) empaquetados: `packed_v4` para inferencia real con kernels Triton y `packed_v2` para simulacion de cuantizacion |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los modelos base FastWAM y LingBot-VA (numero de capas, dimensiones, mecanismo de atencion o si son transformers o hibridos). Lo que si se detalla es el procedimiento de cuantizacion aplicado sobre checkpoints ya entrenados: cuantizacion post-entrenamiento con granularidad mixta, donde una fraccion Top-20% se mantiene en 8 bits y el resto pasa a 4 bits, con un esquema de atomo de base compartida (Shared-Basis Atom) en las capas de atencion y una programacion de atencion (`ATTN_SCHED=1`).

Las configuraciones concretas varian por modelo y benchmark. Para FastWAM sobre RoboTwin 2.0 y LIBERO 4-Suite se usa seleccion `SUM Top-20%` (120 de 600 modulos en W8, 480 de 600 en W4), con `rot=0` en RoboTwin y `rot=360` en LIBERO, y 480 modulos de atencion con atomo de base compartida al 2%. Para LingBot-VA sobre LIBERO-Long y RoboTwin 2.0 se usa `MEAN Top-20%` (60 de 300 en W8, 240 de 300 en W4), Plan C con `rot=300`, 240 modulos de atencion con atomo de base compartida al 2% y empaquetado N-major. No se especifican datos de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones y planificacion motora para tareas de manipulacion robotica en entornos simulados (RoboTwin 2.0, LIBERO, LIBERO-Long).
- Modelado de mundo accion-condicionado: el modelo predice la evolucion del entorno a partir de observaciones y acciones.
- Inferencia cuantizada de 4 bits en pesos y activaciones (w4a4) con kernels Triton propios.
- Ejecucion en dos modos: Real-Quant con pesos empaquetados para despliegue real y Fake-Quant para reproducir numericamente la cuantizacion durante evaluacion.
- Soporte de evaluacion en dos familias de modelos (FastWAM y LingBot-VA) y dos benchmarks de robotica.
- No se documentan capacidades de lenguaje natural, vision general, tool calling, agentes conversacionales ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de politicas en LIBERO 4-Suite: usar los checkpoints `fastwam/realquant/libero_w8_20_v4.pt` para medir la tasa de exito de la politica cuantizada en las cuatro suites del benchmark y comparar con la version Fake-Quant.
- Despliegue en robotica de laboratorio con GPUs de gama media: los checkpoints Real-Quant de LingBot-VA ocupan 3,2-3,5 GB, lo que permite cargar la politica completa en tarjetas de 8-12 GB de VRAM sin sacrificar el esquema w4a4.
- Reproduccion de resultados del articulo: descargar las variantes Fake-Quant (`packed_v2`, 9,7-12 GB) para replicar las cifras publicadas en arXiv:2607.28405 sin necesidad de los kernels Triton.
- Integracion en pipelines de simulacion RoboTwin 2.0: emplear `fastwam/realquant/robotwin_w8_20_v4.pt` para cerrar el bucle percepcion-accion en tareas de manipulacion bimanual del benchmark.
- Investigacion en cuantizacion de modelos de accion: servir como linea base reproducible de PTQ con granularidad mixta Top-20% y atomo de base compartida para comparar con otros esquemas w4a4.
- Prototipado de control de robots de bajo coste: la reduccion de 12 GB a 4,5 GB en FastWAM facilita ejecutar la politica en estaciones de trabajo con una sola GPU consumer, aunque el rendimiento real no esta documentado en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enumera los benchmarks evaluados (RoboTwin 2.0, LIBERO 4-Suite, LIBERO-Long) y las configuraciones de cuantizacion, pero no incluye tablas de tasas de exito ni comparaciones numericas con los modelos sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del checkpoint mas el overhead de activaciones y buffers de los kernels Triton. Los Real-Quant de FastWAM ocupan 4,5-4,6 GB y los de LingBot-VA 3,2-3,5 GB; con overhead cabe previsiblemente en GPUs de 8-12 GB, aunque no se documenta el pico real de memoria.
- Las variantes Fake-Quant (`packed_v2`) ocupan 9,7-12 GB, por lo que requieren GPUs de 16 GB o superiores para evaluacion comoda.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encajan en RTX 4090, RTX 3090, A10, L4 o A100/H100; no hay datos de latencia ni throughput por GPU.
- Opciones de despliegue: el codigo oficial esta en https://github.com/Bit1Zhou/QuantWAMs e incluye kernels Triton e instrucciones de inferencia y evaluacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de checkpoints.
- Descarga: mediante `huggingface-cli download bitZhou/QuantWAMs <ruta>` con las rutas indicadas en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del checkpoint | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantWAMs FastWAM (Real-Quant) | World-action model cuantizado w4a4 | 4,5-4,6 GB | No disponible | Apache-2.0 | Hugging Face (bitZhou/QuantWAMs) |
| QuantWAMs LingBot-VA (Real-Quant) | World-action model cuantizado w4a4 | 3,2-3,5 GB | No disponible | Apache-2.0 | Hugging Face (bitZhou/QuantWAMs) |
| QuantWAMs FastWAM (Fake-Quant) | World-action model con cuantizacion simulada | 12 GB | No disponible | Apache-2.0 | Hugging Face (bitZhou/QuantWAMs) |
| QuantWAMs LingBot-VA (Fake-Quant) | World-action model con cuantizacion simulada | 9,7 GB | No disponible | Apache-2.0 | Hugging Face (bitZhou/QuantWAMs) |

No se dispone de datos de modelos comparables externos (otros world-action models cuantizados) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene checkpoints cuantizados de modelos de robotica, no un modelo de lenguaje: no debe evaluarse con metricas de NLP ni usarse para generacion de texto.
- No se documentan datos de entrenamiento, composicion del dataset ni sesgos conocidos; el riesgo de alucinacion en el sentido de predicciones erroneas de trayectoria o estado no esta cuantificado en la informacion disponible.
- Los checkpoints estan especializados por benchmark (RoboTwin 2.0, LIBERO 4-Suite, LIBERO-Long); usar una configuracion fuera de su dominio de evaluacion puede degradar el rendimiento sin aviso.
- Las variantes Real-Quant dependen de kernels Triton y del codigo de inferencia del repositorio GitHub; no son checkpoints estandar de PyTorch cargables sin ese codigo.
- El repositorio pesa 67,3 GB en total; la descarga completa es costosa y conviene bajar solo las rutas necesarias.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los modelos base FastWAM y LingBot-VA subyacentes; conviene revisar sus licencias originales antes de produccion.
- No hay informacion sobre el comportamiento en robots reales: toda la evaluacion mencionada es en simulacion.

## Enlaces

- Hugging Face: https://huggingface.co/bitZhou/QuantWAMs
- Pagina del proyecto: https://quantwams.github.io/
- Articulo arXiv: https://arxiv.org/abs/2607.28405
- Codigo en GitHub: https://github.com/Bit1Zhou/QuantWAMs
