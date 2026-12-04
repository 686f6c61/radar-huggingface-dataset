# junmo-k/elephant-1-ane

## Resumen

Elephant-1-ane es un paquete de conversion del modelo de decision Elephant-1, desarrollado originalmente por Base Labs en Baseten a partir de Qwen3.5-9B. La conversion, realizada por el usuario junmo-k, transforma el checkpoint en grafos fuente portables de Core AI junto con tokenizer, pesos y datos de lectura para su ejecucion en ANERun, el runtime que permite desplegar modelos sobre la Apple Neural Engine. El modelo acepta texto, estado estructurado y, opcionalmente, una imagen, y devuelve respuestas y probabilidades para un conjunto de opciones solicitadas, lo que lo situa en la categoria de modelos de decision mas que en la de generacion abierta de texto.

La relevancia de este paquete es practica: demuestra que un modelo de 9B puede ejecutarse sobre la Neural Engine de Apple con una fidelidad numerica alta respecto al original. Segun el autor, la mayor diferencia absoluta observada en una probabilidad de candidato fue de 0,000982 (0,0982 puntos porcentuales) sobre cuatro entradas fijas de prueba. El paquete esta publicado bajo licencia MIT y su repo ocupa 18,8 GB, con 1.020.821.504 parametros segun los safetensors.

Conviene subrayar que este repositorio no contiene el modelo en su forma original, sino una representacion convertida y especializada para hardware Apple. La model card original del modelo base es la referencia para evaluaciones de tarea mas amplias; este paquete documenta principalmente la fidelidad de la conversion y el rendimiento de inferencia en el dispositivo cualificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con cabecera de decision multimodal (texto, estado estructurado e imagen opcional) y salida de probabilidades por candidato |
| Parametros totales | 1.020.821.504 (segun safetensors); la model card describe el modelo base como un modelo de decision de 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en el paquete convertido; no se documentan otras precisiones |
| Idiomas soportados | no disponible de forma oficial; las pruebas de conversion cubren enrutamiento en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors, junto con grafos fuente Core AI, tokenizer y datos de lectura para ANERun |

## Arquitectura y entrenamiento

El modelo base Elephant-1 fue post-entrenado por Base Labs en Baseten a partir de Qwen3.5-9B, es decir, parte de un transformer preentrenado y se especializa mediante post-entrenamiento para tareas de decision. En lugar de generar texto libre, el modelo recibe una consulta compuesta por texto, estado estructurado y opcionalmente una imagen, y devuelve una respuesta junto con probabilidades para cada una de las opciones solicitadas. Esta formulacion lo orienta a enrutamiento, clasificacion y seleccion entre alternativas.

La conversion a ANERun no reentrena el modelo: cambia la representacion del grafo, anade funciones de busqueda de dispositivo, funciones numericas y funciones de lectura, y compila el grafo para la Neural Engine del equipo local. El paquete incluye los terminos MIT, la atribucion upstream y la licencia base de Qwen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original dentro de la informacion proporcionada.

## Capacidades

- Decision entre opciones con salida de probabilidades por candidato, en lugar de generacion de texto libre.
- Procesamiento de texto y de estado estructurado como entradas combinadas.
- Entrada de imagen opcional para decisiones multimodales.
- Enrutamiento multilingue, con pruebas documentadas en ingles y coreano.
- Ejecucion sobre Apple Neural Engine mediante ANERun, con verificacion de colocacion en la ANE.
- Servicio local mediante CLI y servidor HTTP (`anerun serve`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de consultas en aplicaciones locales: el modelo puede decidir a que categoria o flujo pertenece una entrada de texto, devolviendo probabilidades que permiten aplicar umbrales de confianza antes de derivar la peticion.
- Clasificacion con estado estructurado: en un asistente o backend local, se le puede pasar el estado de la sesion junto con la consulta para que seleccione la accion adecuada entre un conjunto cerrado de opciones.
- Decision multimodal ligera: con la entrada de imagen opcional, puede elegir entre alternativas a partir de una captura o imagen junto con texto, por ejemplo para validar o clasificar contenido visual en un flujo local.
- Procesamiento en el dispositivo sin nube: al ejecutarse sobre la Neural Engine de un Mac Studio, permite mantener datos sensibles en local, util en entornos con requisitos de privacidad.
- Enrutamiento multilingue: las pruebas de conversion cubren ingles y coreano, por lo que puede emplearse para dirigir peticiones en esos idiomas a los servicios correspondientes.
- Servicio HTTP local para integracion: mediante `anerun serve`, se puede exponer el modelo como endpoint local y consumirlo desde otras aplicaciones del mismo equipo, con latencias en caliente de 0,43 a 1,02 segundos.
- Evaluacion de alternativas con puntuaciones: en lugar de una unica etiqueta, la salida de probabilidades permite ordenar candidatos y registrar la incertidumbre del modelo en sistemas de decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta mediciones de fidelidad de la conversion y de latencia en el dispositivo cualificado:

| Metrica | Resultado |
|---|---|
| Diferencia absoluta maxima en probabilidad de candidato (4 entradas fijas) | 0,000982 (0,0982 puntos porcentuales) |
| Reproduccion de elecciones del modelo original | 4 invocaciones CLI y 12 peticiones HTTP |
| Latencia de primera peticion HTTP por entrada | 1,06–1,61 s |
| Latencia en caliente | 0,43–1,02 s (caso con imagen en el extremo superior) |
| Dispositivo cualificado | Mac Studio `h17d` (M5 Ultra), macOS 27, Xcode 27.1 |

## Requisitos de hardware

- Arquitecturas soportadas: solo `h16g` (M4 base) y `h17d` (M5 Ultra). No estan soportados M4 Pro, M4 Max, M5, M5 Pro, M5 Max ni la familia M1 a M3.
- Espacio en disco: la instalacion descarga aproximadamente 18,84 GB y requiere espacio adicional para compilacion y cache nativa.
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta sobre la Neural Engine y la memoria unificada del equipo Apple.
- GPU recomendadas: no aplica; el paquete esta especializado para ANE, no para GPU discretas.
- Despliegue: ANERun 0.3.6 o superior, con `anerun models install --model elephant-1` y `anerun serve --model elephant-1`.
- Requisitos de software: macOS 27, Xcode 27.1 y el Metal Toolchain opcional.
- Latencia: 1,06–1,61 s en frio y 0,43–1,02 s en caliente segun las mediciones del autor; la compilacion y especializacion iniciales anaden tiempo adicional.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elephant-1-ane (este paquete) | 1.020.821.504 segun safetensors (base descrito como 9B) | no disponible | Decision multimodal sobre ANE | MIT | Hugging Face, requiere ANERun y hardware Apple especifico |
| baselabs/elephant-1 (original) | 9B (descrito en la model card) | no disponible | Decision multimodal | MIT | Hugging Face |
| Qwen3.5-9B (modelo base upstream) | 9B | no disponible | Generacion de texto | Licencia Qwen incluida en el repo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad de hardware muy restringida: solo M4 base y M5 Ultra; el resto de chips Apple no estan soportados todavia.
- El paquete es una conversion, no el modelo original; para evaluaciones de tarea debe consultarse la model card del modelo base.
- La fidelidad reportada se limita a cuatro entradas fijas y doce peticiones HTTP; no constituye una validacion exhaustiva.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- El modelo devuelve probabilidades sobre opciones solicitadas; un uso inadecuado de umbrales puede producir decisiones erroneas con alta confianza aparente.
- La licencia MIT del paquete convive con la licencia base de Qwen incluida en el repositorio; conviene revisar ambas antes de un uso comercial.
- El rendimiento depende de la compilacion local y de la especializacion del grafo; la primera ejecucion es mas lenta.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio del paquete: https://huggingface.co/junmo-k/elephant-1-ane
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Checkpoint upstream fijado: https://huggingface.co/baselabs/elephant-1/tree/b3f8a93462fb1051a9de031e94a7ff380e254072
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
