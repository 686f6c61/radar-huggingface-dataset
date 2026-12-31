# datacrunch/NeuronWorkshop-Surgery

## Resumen

NeuronWorkshop-Surgery (distribuido como Neuron Workshop 210.1, edicion Surgery) es una herramienta de investigacion para edicion de modelos a nivel de pesos, interpretabilidad y evaluacion comparativa de decisiones. La publica el usuario de Hugging Face datacrunch y el autor original es Hohasha. No se trata de un modelo de lenguaje preentrenado, sino de un entorno de escritorio que permite probar cambios de pesos y observar que respuestas corrige y cuales rompe, manteniendo cada edicion en una revision separada.

La propuesta central es el flujo que la model card denomina Live Surgery: se aplica un cambio de pesos reversible, se sigue el rastro de una decision a traves de checkpoints (Chain Trace) y se comparan reparaciones candidatas en un laboratorio de investigacion antes de exportar el modelo resultado. La edicion empareja el laboratorio de investigacion 210.1 con el nucleo Workshop 208.

Es relevante ahora porque la edicion de modelos y la interpretabilidad mecanicista estan ganando peso como alternativa y complemento al ajuste fino clasico: permite auditar y corregir comportamientos concretos sin reentrenar y con trazabilidad de cada revision. El paquete incluye un ejemplo generado localmente y no incluye pesos preentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta de edicion de modelos, no un modelo de lenguaje publicado) |
| Parametros totales | no disponible (el repositorio pesa 0.6 GB y contiene paquetes y codigo, no pesos preentrenados) |
| Parametros activos | no disponible (no es MoE; no es un LLM) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz es en ingles; no se declaran idiomas del modelo) |
| Licencia | no disponible (la model card indica avisos de terceros incluidos en los paquetes, sin licencia explicita) |
| Formato de pesos | no disponible (exporta modelos editados; no se especifica formato en la informacion disponible) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado con un dataset, sino de una aplicacion de escritorio con interfaz web local que opera sobre modelos generados o cargados por el usuario. La arquitectura de la herramienta se articula en dos capas: el nucleo Workshop 208, que gestiona checkpoints, ediciones reversibles y exportaciones, y el laboratorio de investigacion 210.1, que permite comparar decisiones antes y despues de una edicion.

El control de calidad publicado por el autor reporta que las 17 autopruebas del laboratorio de investigacion y las 79 comprobaciones de regresion pasaron; el verificador de Windows comprobo 36.184 archivos tras la extraccion. En el ejemplo generado de 96 casos, la edicion corrigio cinco decisiones y no perdio ninguna. El paquete de Windows x64 para CPU incluye Python y las dependencias de ejecucion, y el ejemplo se ejecuta en local sin servicio en la nube. Se puede ejecutar desde codigo fuente con Python 3.10 o superior.

## Capacidades

- Edicion de pesos con cambios reversibles, mantenidos en una revision separada de la version original.
- Evaluacion comparativa de una edicion: identifica que respuestas se corrigen y cuales se rompen.
- Chain Trace: seguimiento de una decision concreta a lo largo de distintos checkpoints.
- Laboratorio de investigacion para comparar reparaciones candidatas antes de exportar un modelo.
- Generacion de un modelo de ejemplo local para practicar el flujo completo sin pesos preentrenados.
- Exportacion de modelos resultantes con sus revisiones y trazabilidad.
- Interfaz de navegador local lanzada desde scripts de Windows (Verify Workshop.cmd y Open Workshop.cmd).
- Verificacion de integridad de los paquetes mediante ficheros de sumas SHA-256.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni soporte multilingue para el modelo, ya que la distribucion no contiene un modelo de lenguaje preentrenado.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar Chain Trace para seguir como una decision concreta se mantiene o cambia entre checkpoints y documentar el efecto de una intervencion a nivel de neuronas.
- Correccion de comportamientos concretos sin reentrenar: aplicar una edicion de pesos sobre una tarea acotada y medir con el laboratorio cuantas decisiones se ganan y cuantas se pierden antes de desplegar.
- Auditoria de regresiones en ediciones de modelos: mantener cada cambio en su propia revision y comparar la salida original con la editada sobre conjuntos de prueba independientes.
- Docencia y demostracion experimental: el ejemplo de 96 casos y la generacion de un modelo pequeno en local permiten mostrar en clase como una edicion de pesos afecta al comportamiento sin infraestructura en la nube.
- Prototipado de historiales de versiones de modelos: usar el nucleo Workshop 208 para gestionar checkpoints y exportaciones, con revisibilidad de cada cambio aplicado.
- Reproduccion local offline: el paquete Windows x64 CPU trae Python y dependencias, apropiado para entornos aislados en los que no se puede llamar a servicios externos.
- Validacion previa a liberar un modelo: aplicar el protocolo recomendado por el autor de probar las exportaciones en ejemplos independientes antes de su uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el recurso no es un modelo de lenguaje con evaluacion de capacidades. Los unicos datos numericos publicados son las comprobaciones del autor:

| Comprobacion | Resultado |
|---|---|
| Autopruebas del laboratorio de investigacion | 17 aprobadas |
| Comprobaciones de regresion | 79 aprobadas |
| Verificacion de archivos tras extraccion en Windows | 36.184 archivos |
| Ejemplo generado de 96 casos | 5 decisiones corregidas, 0 perdidas |

## Requisitos de hardware

- VRAM: no se requiere GPU en el flujo documentado; el paquete de demostracion es Windows x64 para CPU.
- El ejemplo local genera un modelo pequeno, por lo que la huella de memoria es baja, aunque no hay cifras publicadas.
- No se publican GPU recomendadas ni requisitos minimos de RAM o CPU.
- Despliegue: aplicacion de escritorio con interfaz web local, lanzada con scripts .cmd en Windows x64 (con Python y dependencias incluidas) o desde codigo fuente con Python 3.10 o superior.
- No hay soporte publicado para vLLM, llama.cpp, Ollama o TGI, dado que no se distribuyen pesos en formato de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es un modelo de lenguaje, por lo que no hay comparacion en terminos de parametros o contexto. Las alternativas de la misma categoria (herramientas de edicion de modelos e interpretabilidad) no estan documentadas en la informacion proporcionada.

| Criterio | NeuronWorkshop-Surgery | Alternativas de la categoria |
|---|---|---|
| Tipo | Herramienta de edicion e interpretabilidad | no disponible |
| Parametros | no aplica | no disponible |
| Contexto | no aplica | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | Paquetes ZIP en Hugging Face y codigo en GitHub | no disponible |

## Limitaciones y advertencias

- No contiene pesos preentrenados: el ejemplo es un modelo generado localmente y no sirve para evaluar capacidades de lenguaje reales.
- La licencia no se declara de forma explicita en la informacion disponible; antes de uso comercial conviene revisar los avisos de terceros incluidos en los paquetes.
- El autor recomienda probar las exportaciones en ejemplos independientes antes de usarlas; el resultado publicado de cinco aciertos y ningun fallo corresponde a un ejemplo de 96 casos, no garantiza generalizacion.
- La distribucion precompilada documentada es solo para Windows x64; en otros sistemas hay que ejecutar desde codigo fuente con Python 3.10 o superior.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica porque el recurso no es un modelo generativo publico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El contenido de la model card incluye enlaces de descarga y scripts; conviene verificar las sumas SHA-256 antes de ejecutar nada.

## Enlaces

- Hugging Face: https://huggingface.co/datacrunch/NeuronWorkshop-Surgery
- Paquete Windows x64 CPU (Windows-Windows-Windows-Windows-Windows-Windows-Windows-Windows-Windows-Windows-Windows-Windows-Windows-Windows-x86) descarga del autor: https://huggingface.co/datacrunch/NeuronWorkshop-Surgery/resolve/v210.1/NeuronWorkshop-210.1-Surgery-Windows-x64-CPU.zip?download=true
- Codigo fuente (ZIP): https://huggingface.co/datacrunch/NeuronWorkshop-Surgery/resolve/v210.1/NeuronWorkshop-210.1-Surgery-Source.zip?download=true
- Sumas SHA-256: https://huggingface.co/datacrunch/NeuronWorkshop-Surgery/resolve/v210.1/SHA256SUMS.txt?download=true
- Repositorio GitHub (rama v210.1): https://github.com/smartduck1/NeuronWorkshop-Surgery/tree/v210.1
- Guia de Live Surgery: https://github.com/smartduck1/NeuronWorkshop-Surgery/blob/v210.1/NeuronWorkshop/WORKBENCH.md
- Release en GitHub: https://github.com/smartduck1/NeuronWorkshop-Surgery/releases/tag/v210.1
