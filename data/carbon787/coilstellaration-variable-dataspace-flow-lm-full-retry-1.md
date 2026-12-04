# Carbon787/coilstellaration-variable-dataspace-flow-lm-full-retry-1

## Resumen

Coilstellaration-variable-dataspace-flow-lm-full-retry-1 es un modelo publicado por el usuario Carbon787 en Hugging Face, orientado a la generacion de configuraciones de bobinas (coilsets) para reactores de fusion de tipo stellarator. No es un modelo de lenguaje en el sentido convencional: se trata de un flujo condicional (conditional flow matching) que opera en el espacio de datos de coeficientes de Fourier y corrientes relativas, y que se distribuye empaquetado en formato ONNX junto con un bucle de refinamiento numerico basado en Levenberg-Marquardt.

El modelo resuelve un problema de diseno inverso: dado un contorno de plasma, un numero de periodos de campo, un numero de bobinas y cuatro objetivos de ingenieria, genera dos candidatos de coilset mediante muestreo gaussiano con un integrador Euler de 16 pasos congelado. El primer candidato se refina hasta con 240 actualizaciones de Levenberg-Marquardt; si su peor restriccion fisica normalizada supera la unidad, el grafo refina el segundo candidato con hasta 180 actualizaciones y devuelve el punto final con menor ratio.

Es relevante por su caracter especializado y porque hereda el solver y las comprobaciones fisicas de CoilStellaration Net-LM, ademas de restaurar los limites completos de los dos bucles del solver original respecto a su checkpoint padre. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos no estan efectivamente alojados o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo condicional (conditional flow matching) sobre espacio de datos, empaquetado como grafo ONNX con refinamiento Levenberg-Marquardt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje de contexto variable) |
| Tipos de cuantizacion | no disponible (el tag base_model:quantized sugiere cuantizacion del checkpoint padre, sin detalle) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura combina un flujo condicional en el espacio de datos que mapea ruido gaussiano a configuraciones de bobinas representadas en coeficientes de Fourier y corrientes relativas, con un integrador Euler congelado de 16 pasos. Sobre esa generacion se aplica un refinamiento determinista mediante Levenberg-Marquardt con dos trayectorias: la primera admite hasta 240 actualizaciones y la segunda hasta 180, cada una con una comprobacion terminal de factibilidad. El grafo ONNX declara ambas trayectorias como obligatorias para la evaluacion de formas variables.

El entrenamiento, la seleccion del checkpoint y los muestreos internos se heredan del release padre (Carbon787/coilstellaration-variable-dataspace-flow-lm-retry-1). La unica diferencia respecto a ese checkpoint es la restauracion de los limites completos de los dos bucles del solver original, que son los valores por defecto upstream y se fijaron antes de esta evaluacion. El solver especifico de topologia y las comprobaciones fisicas derivan de CoilStellaration Net-LM. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO, ya que no es un modelo linguistico.

## Capacidades

- Generacion de candidatos de coilset a partir de un contorno de plasma, numero de periodos de campo, numero de bobinas y cuatro objetivos de ingenieria.
- Muestreo condicional mediante flujo en espacio de datos (coeficientes de Fourier y corrientes relativas).
- Refinamiento numerico con Levenberg-Marquardt y comprobacion terminal de factibilidad fisica.
- Generacion de dos candidatos por invocacion y seleccion del endpoint con menor ratio de restriccion normalizada.
- Evaluacion con formas variables (variable-shape) declarada en el grafo ONNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso linguistico ni capacidades multilingues.

## Casos de uso

- Diseno inverso de bobinas en stellarators: dado un contorno de plasma y parametros de topologia, el modelo produce configuraciones candidatas que pueden evaluarse con codigos de fisica de plasma para explorar el espacio de diseno.
- Exploracion de objetivos de ingenieria: los cuatro objetivos de entrada permiten generar coilset alternativos que cumplan distintos compromisos de restriccion fisica, util para estudios de sensibilidad.
- Preoptimizacion en pipelines de diseno: el refinamiento Levenberg-Marquardt integrado reduce el coste de arrancar un optimizador externo desde cero, sirviendo como inicializacion para solvers de mayor fidelidad.
- Evaluacion comparativa de solvers: al heredar el solver de CoilStellaration Net-LM y restaurar los limites completos de los bucles, permite comparar el efecto de los presupuestos de iteracion sobre la factibilidad final.
- Integracion en entornos ONNX Runtime: al distribuirse como grafo ONNX, puede desplegarse en infraestructura de inferencia estandar sin dependencias de frameworks de deep learning especificos.
- Filtrado de candidatos en estudios de factibilidad: la comprobacion terminal y la seleccion por ratio de restriccion permiten descartar rapidamente configuraciones inviables antes de simulaciones costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0.0 GB, por lo que el peso real de los artefactos no puede confirmarse.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos proporcionados.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del coste de las hasta 240 + 180 actualizaciones de Levenberg-Marquardt y de la evaluacion de las comprobaciones fisicas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-variable-dataspace-flow-lm-full-retry-1 | Flujo condicional ONNX para coilsets | no disponible | no aplica | MIT | Hugging Face, 0 descargas |
| Carbon787/coilstellaration-variable-dataspace-flow-lm-retry-1 (padre) | Flujo condicional, limites de bucle reducidos | no disponible | no aplica | no disponible | Hugging Face |
| a-hernandez/coilstellaration-net-lm | Solver de referencia con comprobaciones fisicas | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un modelo de lenguaje y no debe emplearse para tareas de generacion de texto, codigo o razonamiento general.
- El repositorio reporta 0.0 GB y 0 descargas, lo que plantea dudas sobre la disponibilidad efectiva de los artefactos ONNX; conviene verificar antes de integrarlo.
- La model card no documenta sesgos, tasas de alucinacion ni errores de factibilidad fisica observados.
- El comportamiento depende criticamente de las comprobaciones fisicas heredadas de CoilStellaration Net-LM; cambios en esas comprobaciones alteran la seleccion de candidatos.
- Los limites de iteracion (240 y 180 actualizaciones) condicionan el coste computacional y la calidad del endpoint devuelto; no se documentan tiempos de ejecucion.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento (dataset proxima-fusion/coilstellaration).
- No hay informacion sobre idiomas ni sobre el tag base_model:quantized, por lo que se desconoce el esquema de cuantizacion aplicado al checkpoint padre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-variable-dataspace-flow-lm-full-retry-1
- Checkpoint padre (data-space flow): https://huggingface.co/Carbon787/coilstellaration-variable-dataspace-flow-lm-retry-1/tree/ecd75caf7e0a3500c7b17ab2f2bf8d2b57fd8d2c
- CoilStellaration Net-LM: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
