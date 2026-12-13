# a-hernandez/coilstellaration-net-lm

## Resumen

Coilstellaration-net-lm es un modelo compacto distribuido en formato ONNX por el autor a-hernandez, disenado especificamente para la tarea de diseno de bobinas magneticas del benchmark CoilStellaration. No se trata de un modelo de lenguaje generativo al uso, sino de una red neuronal que actua como generador de geometrias de bobinas: recibe un contorno de plasma, cuatro objetivos fisicos, el numero de periodos de campo y el numero de bobinas, y devuelve un conjunto de bobinas que cumple esos objetivos.

La innovacion principal reside en que el modelo integra, dentro del mismo grafo computacional, un optimizador de Levenberg-Marquardt que refina la propuesta inicial de la red contra los cuatro objetivos del benchmark. Esto significa que la salida del modelo no es una prediccion cruda, sino el resultado de un proceso de optimizacion embebido que se ejecuta en una sola pasada de inferencia ONNX.

El modelo es relevante en el contexto de la fisica de plasmas y el diseno de reactores de fusion, donde la generacion automatica de configuraciones de bobinas que satisfagan restricciones fisicas multiples es un problema costoso. Su licencia MIT y su empaquetado en un unico fichero ONNX de aproximadamente 0,3 GB lo hacen facilmente desplegable. No se dispone de informacion publica sobre arquitectura interna, parametros o datos de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal empaquetada en ONNX con optimizador Levenberg-Marquardt embebido) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de diseno fisico, no de texto) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero unico) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de la red neuronal. La model card indica unicamente que una red propone un conjunto de bobinas y que un optimizador de Levenberg-Marquardt integrado en el mismo grafo la refina contra cuatro objetivos. El modelo toma como entradas el contorno del plasma, cuatro objetivos, el numero de periodos de campo y el numero de bobinas, y produce un unico coilset como salida.

Respecto al entrenamiento, la unica informacion disponible es que el split de evaluacion del benchmark CoilStellaration no se utilizo en el entrenamiento, el ajuste ni la seleccion del modelo. No se documentan el numero de tokens o muestras, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (que, por otra parte, no resultarian aplicables a este tipo de tarea). La innovacion tecnica destacable es la integracion del optimizador dentro del grafo ONNX, lo que permite obtener una solucion refinada en una sola llamada de inferencia.

## Capacidades

- Generacion de conjuntos de bobinas magneticas a partir de un contorno de plasma y cuatro objetivos fisicos.
- Refinamiento automatico de la propuesta mediante un optimizador de Levenberg-Marquardt embebido en el grafo.
- Parametrizacion flexible: acepta el numero de periodos de campo y el numero de bobinas como entradas.
- Declara ambas pistas (tracks) del benchmark CoilStellaration.
- Ejecucion en un unico fichero ONNX, sin dependencias de framework adicionales para la inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingues, al no ser un modelo linguistico.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Diseno de bobinas para reactores de fusion: el modelo genera configuraciones de bobinas que satisfacen los cuatro objetivos del benchmark CoilStellaration a partir de un contorno de plasma dado, acelerando la exploracion de disenos frente a la optimizacion manual.
- Evaluacion comparativa de algoritmos de diseno de bobinas: al declarar ambas pistas del benchmark y no haber usado el split de evaluacion en el entrenamiento, sirve como referencia reproducible para comparar metodos de optimizacion de geometrias.
- Generacion rapida de candidatos iniciales: el optimizador Levenberg-Marquardt embebido produce una solucion refinada en una sola pasada ONNX, lo que permite generar muchos candidatos en poco tiempo para filtrarlos posteriormente con simulaciones fisicas de alta fidelidad.
- Integracion en pipelines de simulacion: al ser un unico fichero ONNX, puede insertarse en flujos de trabajo existentes que usen ONNX Runtime para preprocesar o inicializar busquedas de diseno.
- Exploracion parametrica de periodos de campo y numero de bobinas: las entradas permiten barrer configuraciones (distinto numero de periodos y bobinas) para estudiar el compromiso entre complejidad del coilset y cumplimiento de objetivos.
- Prototipado en entornos con recursos limitados: el tamano del repositorio (0,3 GB) y el formato ONNX facilitan el despliegue en estaciones de trabajo sin infraestructura de GPU especializada, aunque no se documentan los requisitos exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, lo que sugiere un modelo compacto que probablemente cabe en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado el tamano del fichero, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada otros modelos publicos comparables especificamente para el benchmark CoilStellaration.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un benchmark concreto, su comportamiento fuera de la distribucion de dicho benchmark es incierto.
- Riesgo de soluciones fisicamente invalidas: la salida es una propuesta de coilset refinada numericamente; no se garantiza que cumpla restricciones de fabricacion o estabilidad del plasma no incluidas en los cuatro objetivos.
- Ambito restringido: el modelo solo aborda la tarea de diseno de bobinas del benchmark CoilStellaration; no es un modelo de proposito general.
- Ausencia de documentacion: no se detallan arquitectura, datos de entrenamiento ni metricas, lo que dificulta evaluar su robustez y generalizacion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias explicitas sobre idoneidad para produccion.
- Sin datos de benchmarks publicados: no es posible verificar su rendimiento relativo frente a otros metodos.

## Enlaces

- Hugging Face: https://huggingface.co/a-hernandez/coilstellaration-net-lm
