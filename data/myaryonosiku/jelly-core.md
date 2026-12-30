# myaRyonosiku/Jelly-Core

## Resumen

Jelly-Core es un repositorio publicado en Hugging Face por el usuario myaRyonosiku que, pese a su nombre y a su empaquetado como modelo, no contiene pesos de un modelo de lenguaje. Segun su model card, se trata de un kit de herramientas de investigacion en Python para razonamiento logico, verificacion de demostraciones y entrenamiento de modelos, distribuido como un archivo ZIP (Jelly-Core.zip) junto a un config.json con el nombre del archivo y su digest SHA-256 para verificacion de integridad.

El repositorio incluye codigo para parsear logica de primer orden, traducirla a Lean 4 y comprobar demostraciones (folio/b_prover.py), seleccionar rutas de razonamiento y explorar alternativas (folio/d_controller.py, turn_rl.py, common_reasoning.py), conectar dialogo con el motor de pruebas (conversation_flow.py, daily_proof.py) y ejecutar entrenamiento y evaluacion (joint16_train.py, public_benchmark16.py). La release es solo de codigo fuente: excluye interfaz de usuario, datasets, ajustes personales, registros de experimentos y modelos entrenados.

Su relevancia es limitada y de caracter experimental: el repo ocupa 0.0 GB, no declara licencia, idiomas ni pipeline, y cuenta con 17 descargas y 0 likes en el momento de la consulta. No debe tratarse como un modelo listo para inferencia, sino como un conjunto de scripts de investigacion que requiere aportar datos, modelos, configuracion y entorno GPU propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de modelo; es un toolkit en Python con verificacion via Lean 4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (distribucion como ZIP con codigo fuente; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal descrita en la informacion disponible. El contenido del repositorio es un conjunto de modulos Python: un demostrador (b_prover.py) que parsea logica de primer orden, la traduce a Lean 4 y comprueba pruebas, dejando abierta la cuestion si no se puede demostrar ni la afirmacion ni su negacion; un controlador de razonamiento (d_controller.py) junto con turn_rl.py y common_reasoning.py para seleccionar y explorar rutas de razonamiento; y modulos de integracion de dialogo con el motor de pruebas (conversation_flow.py, daily_proof.py, folio_local_api.py).

En cuanto a entrenamiento, joint16_train.py gestiona el entrenamiento, joint16_protocol.py define el formato de prueba y public_benchmark16.py ejecuta evaluaciones de benchmark. El model card indica que la release incluye codigo para generar problemas sinteticos, pero excluye datasets, modelos entrenados y registros de experimentos; para reproducir experimentos hay que aportar datos, modelos, configuracion y entorno GPU propios. Algunos scripts referencian rutas y hashes del entorno de desarrollo original. No se especifican numero de tokens, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de problemas sinteticos de logica de primer orden mediante los scripts incluidos.
- Parseo de formulas de logica de primer orden y traduccion a Lean 4.
- Verificacion de demostraciones con Lean 4 (y Mathlib para pruebas matematicas).
- Comprobacion simultanea de una afirmacion y su negacion con las mismas premisas, dejando el resultado abierto si ninguna es demostrable.
- Seleccion y exploracion de rutas de razonamiento (controlador y estrategias compartidas).
- Integracion de conversacion multi-turno con el motor de pruebas mediante funciones de backend.
- Entrenamiento de modelos y evaluacion en benchmarks a traves de los scripts joint16_train.py y public_benchmark16.py.
- No se documentan capacidades de generacion de texto libre, codigo, vision, audio, tool calling ni agentes propiamente dichas.

## Casos de uso

- Prototipado de un demostrador logico: usar folio/b_prover.py para traducir formulas de primer orden a Lean 4 y comprobar si una conclusion se sigue de las premisas, aprovechando que el sistema deja abierta la cuestion cuando no hay prueba ni refutacion.
- Investigacion en razonamiento neurosimbolico: emplear d_controller.py y common_reasoning.py para experimentar con seleccion de rutas de razonamiento y comparar estrategias sobre problemas generados sinteticamente.
- Generacion de datasets sinteticos de logica: los scripts incluidos permiten crear problemas etiquetados para entrenar o evaluar otros modelos, aunque el usuario debe aportar su propio almacenamiento y configuracion.
- Asistentes conversacionales con verificacion formal: conectar conversation_flow.py y daily_proof.py para que un dialogo derive en una obligacion de prueba verificada por Lean 4, usando folio_local_api.py como backend.
- Evaluacion reproducible de pipelines de prueba: usar public_benchmark16.py y joint16_protocol.py para estandarizar el formato de pruebas y medir el rendimiento de un modelo propio entrenado con joint16_train.py.
- Formacion y docencia en verificacion formal: el ejemplo de quick start (dos teoremas Lean sobre "Mia es un animal" y su negacion) sirve como ejercicio introductorio de logica de primer orden y Lean 4.
- Integracion en entornos de investigacion con GPU: los flujos de entrenamiento usan PyTorch, Transformers, PEFT y bitsandbytes, por lo que pueden ejecutarse en infraestructura propia una vez aportados datos y modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no incluye pesos de modelo que puedan ejecutarse).
- GPU recomendadas: no disponible; el model card solo indica que las cargas de trabajo GPU usan PyTorch, Transformers, PEFT y bitsandbytes, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como modelo; el codigo se ejecuta con Python 3.11 o superior, requiere Lean 4 y, para pruebas matematicas, una version compatible de Mathlib.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables, dado que el repositorio no contiene un modelo de lenguaje sino un toolkit de investigacion en Python.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: no es posible la inferencia directa ni el uso como LLM.
- La release es solo de codigo fuente y excluye interfaz de usuario, datasets, ajustes personales, registros de experimentos y modelos entrenados.
- Para entrenar o reproducir experimentos es necesario aportar datos, modelos, configuracion y entorno GPU propios.
- Algunos scripts referencian rutas y hashes del entorno de desarrollo original, por lo que pueden fallar sin adaptacion.
- La licencia no esta declarada, lo que impide conocer las condiciones de uso comercial o redistribucion.
- El procedimiento de descarga propuesto en el model card ejecuta codigo remoto (descarga de config.json y de un ZIP) y debe revisarse antes de ejecutarlo en entornos de produccion.
- El propio model card advierte de que las estadisticas de descargas de Hugging Face pueden incluir peticiones que no completan la descarga, por lo que el contador de 17 descargas no debe interpretarse como uso real del codigo.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni evaluaciones de calidad; el proyecto esta en fase experimental y sin validacion publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/myaRyonosiku/Jelly-Core
- Configuracion de la release: https://huggingface.co/myaRyonosiku/Jelly-Core/resolve/main/config.json
- Archivo de la release: https://huggingface.co/myaRyonosiku/Jelly-Core/resolve/main/Jelly-Core.zip
