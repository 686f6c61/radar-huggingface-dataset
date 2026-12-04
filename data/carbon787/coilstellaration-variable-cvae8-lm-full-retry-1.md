# Carbon787/coilstellaration-variable-cvae8-lm-full-retry-1

## Resumen

Coilstellaration-variable-cvae8-lm-full-retry-1 es un modelo generativo condicional especializado en el diseno de bobinas (coils) para reactores de fusion de tipo stellarator. Lo desarrolla el usuario Carbon787 y parte del modelo base a-hernandez/coilstellaration-net-lm. Dado un contorno de plasma, cuatro requisitos de ingenieria, la periodicidad de campo y el numero de bobinas solicitado, un decodificador VAE condicional de 8 dimensiones latentes predice coeficientes de Fourier cartesianos y corrientes relativas de las bobinas.

El modelo no es un LLM de proposito general: es un componente de un pipeline numerico de optimizacion de geometria magnetica. Combina un decodificador VAE condicional con un solver Levenberg-Marquardt (LM) heredado del modelo base para refinar las propuestas y verificar restricciones. Se distribuye como grafo ONNX con un bucle externo que gestiona hasta dos propuestas del VAE con presupuestos de actualizaciones distintos.

Su relevancia es acotada pero tecnica: representa un ejemplo de modelo neuronal integrado en un bucle de optimizacion fisica con restricciones duras, empaquetado para despliegue via ONNX. El checkpoint corresponde a la actualizacion 47.000 de un entrenamiento VAE desde cero con regularizacion KL reforzada y mayor peso en los modos de Fourier principales y la corriente relativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE condicional (8 dimensiones latentes) + solver Levenberg-Marquardt, exportado como grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje secuencial) |
| Tipos de cuantizacion | no disponible (el repo se distribuye en ONNX; el modelo base figura como quantized) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un VAE condicional con espacio latente de 8 dimensiones. El decodificador recibe como condicionamiento el contorno del plasma, cuatro requisitos de ingenieria, la periodicidad de campo y el numero de bobinas, y produce coeficientes de Fourier cartesianos y corrientes relativas. El muestreo del prior se realiza con dos extracciones gaussianas estandar fijadas con NumPy PCG64 semilla 87032 antes de la evaluacion.

El entrenamiento se hizo desde cero con regularizacion KL mas fuerte y pesos mayores en los modos de Fourier principales y la corriente relativa. El checkpoint final es la actualizacion 47.000, seleccionado sobre validacion con contornos del lado de entrenamiento. La inferencia integra un solver Levenberg-Marquardt: la primera propuesta del VAE recibe hasta 240 actualizaciones; si el peor ratio de restriccion normalizado supera uno en la comprobacion basada en contorno, la segunda propuesta recibe hasta 180 actualizaciones, conservando el punto final de menor ratio (gana el primero en empates). El bucle externo ONNX fija los limites en 241 y 181 actualizaciones porque cada solver incluye una comprobacion terminal.

## Capacidades

- Generacion de geometrias de bobinas (coeficientes de Fourier cartesianos) condicionadas a un contorno de plasma.
- Prediccion de corrientes relativas de las bobinas.
- Condicionamiento explicito sobre cuatro requisitos de ingenieria, periodicidad de campo y numero de bobinas.
- Refinamiento numerico mediante solver Levenberg-Marquardt con verificacion de restricciones.
- Mecanismo de reintento con dos propuestas del VAE y seleccion por menor ratio de restriccion.
- Evaluacion sobre formas fijas y variables (benchmark variable-shape).
- No soporta tool calling, agentes, razonamiento multi-paso linguistico ni capacidades multilingues.

## Casos de uso

- Optimizacion de bobinas en diseno de stellarators: dado un contorno de plasma objetivo, el modelo propone geometrias y corrientes que el solver LM refina hasta cumplir las restricciones de ingenieria, acelerando la exploracion inicial del espacio de diseno.
- Generacion condicionada por requisitos de ingenieria: permite fijar cuatro requisitos y obtener propuestas coherentes con ellos, util para barridos parametricos sobre limites de tension, curvatura o fuerza magnetica.
- Reintento controlado en pipelines de validacion: el bucle de dos propuestas con seleccion por ratio de restriccion encaja en flujos donde se necesita una segunda oportunidad sin intervencion manual.
- Integracion en herramientas de diseno asistido: al exportarse como ONNX, puede embeberse en aplicaciones de escritorio o servicios backend que ya usan ONNX Runtime.
- Investigacion en modelos generativos para fisica de plasmas: sirve como referencia reproducible (semillas y presupuestos de solver fijados) para comparar VAE condicionales frente a otros generadores de geometria.
- Evaluacion comparativa de solvers: el grafo separa propuesta neuronal y refinamiento LM, lo que permite medir la contribucion del VAE frente al solver en benchmarks de formas fijas y variables.
- Prototipado de surrogates para stellarators: puede usarse como generador inicial en bucles de optimizacion mas amplios, reduciendo el numero de evaluaciones costosas de simulacion magnetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 0.0 GB y no se detalla el numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no determinable con los datos disponibles; un grafo ONNX de VAE de 8 dimensiones latentes sugiere requisitos modestos, pero no se confirma.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); otras opciones no confirmadas.
- Latencia y throughput: no disponibles. El coste dominante probablemente sea el solver Levenberg-Marquardt (hasta 241 y 181 actualizaciones), no la pasada del decodificador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-variable-cvae8-lm-full-retry-1 | VAE condicional + LM, ONNX | no disponible | no aplica | MIT | Este modelo |
| a-hernandez/coilstellaration-net-lm | Modelo base (solver LM + red) | no disponible | no aplica | MIT | Origen del solver y comprobaciones de restricciones |
| Otros generadores de coils para stellarators | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas documentadas en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo altamente especializado: no es un LLM ni un modelo de proposito general; solo genera geometrias de bobinas bajo el condicionamiento descrito.
- Sin datos de benchmarks publicados en la informacion disponible; el rendimiento real no puede verificarse.
- El checkpoint se selecciono sobre validacion del lado de entrenamiento, lo que puede introducir sesgo de seleccion respecto a distribuciones de contornos no vistas.
- El exito depende del solver LM y de la comprobacion de restricciones heredados del modelo base; errores en esa comprobacion afectan directamente a la calidad de las propuestas.
- Los presupuestos de actualizaciones (240/180) y las semillas estan fijados; cambiar estos hiperparametros altera el comportamiento y la reproducibilidad del benchmark.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda citar el modelo base y el dataset CoilStellaration de Proxima Fusion.
- No hay informacion sobre sesgos, alucinacion en sentido linguistico ni cobertura idiomatica porque el modelo no opera sobre texto.
- El repo figura con 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que el modelo es muy reciente; conviene verificar la integridad de los ficheros antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-variable-cvae8-lm-full-retry-1
- Modelo base: https://huggingface.co/a-hernandez/coilstellaration-net-lm
- Revision concreta del modelo base citada: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
