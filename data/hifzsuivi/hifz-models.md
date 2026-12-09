# HifzSuivi/hifz-models

## Resumen

Hifz-models es un repositorio de modelos ONNX publicado por el desarrollador HifzSuivi que agrupa los artefactos de inferencia utilizados por la aplicacion Hifz para la recitacion del Coran a traves del microfono. No se trata de un modelo unico entrenado por el autor, sino de una distribucion de pesos de terceros empaquetados para su ejecucion en el navegador mediante ONNX Runtime Web. El repositorio incluye dos modelos funcionales (reconocimiento de recitacion y evaluacion de tajweed) y el propio runtime de Microsoft.

El primer componente, `tilawa-v2`, deriva del modelo ligero Tilawa de yazinsai, entrenado con grabaciones del corpus tlog de Tarteel y con texto de referencia de Tanzil, bajo licencia CC BY 4.0. El segundo, `tajweed-v2`, procede de HisnLabs Tajweed v2, recompresado a int8 en las multiplicaciones de matrices para reducir el coste computacional en el cliente, y se distribuye bajo Apache 2.0. La licencia global del repositorio es mixta ("mixed"), lo que obliga a respetar las condiciones de cada subcarpeta por separado.

La relevancia de este repositorio es acotada pero clara: demuestra un patron de despliegue de inferencia totalmente local en el navegador para una tarea especializada (verificacion de recitacion coranica), sin enviar audio a servidores externos. El tamano total del repo es de aproximadamente 0,1 GB, coherente con modelos cuantizados orientados a ejecucion en dispositivos de gama media. No se dispone de informacion sobre arquitectura interna, numero de parametros ni longitud de contexto en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos ONNX; se desconoce la topologia interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en multiplicaciones de matrices para `tajweed-v2`; `tilawa-v2` sin detallar |
| Idiomas soportados | arabe (recitacion coranica); no se documentan otros |
| Licencia | mixta: CC BY 4.0 (`tilawa-v2`), Apache 2.0 (`tajweed-v2`), MIT (ONNX Runtime Web) |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime Web) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de los modelos subyacentes. Se sabe que `tilawa-v2` proviene del proyecto Tilawa de yazinsai, descrito como un modelo ligero entrenado con grabaciones tlog de Tarteel y con texto de referencia de Tanzil; por el contexto de uso (reconocimiento de recitacion desde microfono) cabe inferir un modelo de reconocimiento de voz especializado, pero no se confirma en la documentacion disponible. `tajweed-v2` procede de HisnLabs Tajweed v2 y se ha recompresado a int8 unicamente en las operaciones de multiplicacion de matrices, con el objetivo de que quepa y ejecute en el navegador; las pronunciaciones esperadas se calcularon con quran-transcript (MIT) y el texto Warsh de quran-api (dominio publico).

No se documentan volumenes de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado. La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado: los pesos se sirven como ficheros ONNX cargados directamente por el navegador, de modo que toda la inferencia ocurre en el dispositivo del usuario y ningun audio se envia a un servidor. El repositorio incluye ademas una copia de ONNX Runtime Web 1.31.0-dev (MIT) para garantizar la compatibilidad del runtime.

## Capacidades

- Reconocimiento de recitacion coranica a traves del microfono, comparando la recitacion del usuario con el texto de referencia.
- Evaluacion de reglas de tajweed: el modelo `tajweed-v2` verifica pronunciaciones esperadas calculadas a partir del texto coranico.
- Ejecucion local en el navegador sin transmision de audio a servidores externos.
- Soporte del texto Warsh, ademas de la referencia estandar de Tanzil.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla del arabe coranico.
- No se documentan modos de pensamiento, vision ni audio generativo.

## Casos de uso

- Aplicacion de memorizacion del Coran (hifz): el modelo reconoce la recitacion del estudiante en tiempo real y permite contrastarla con el texto de referencia, sin salir del navegador.
- Correccion de tajweed en autoaprendizaje: `tajweed-v2` evalua las pronunciaciones esperadas y senala desviaciones en las reglas de recitacion.
- Herramientas educativas offline: al ejecutarse integramente en el cliente, el sistema funciona en entornos con conectividad limitada o en los que no se permite enviar audio a terceros.
- Aplicaciones de bajo consumo de recursos: el repo completo ocupa unos 0,1 GB y usa int8 en las operaciones criticas, lo que facilita su carga en dispositivos modestos.
- Verificacion de recitacion en contextos de privacidad estricta: al no salir el audio del dispositivo, encaja en escenarios con requisitos de proteccion de datos.
- Integracion en plataformas web de contenido religioso: el runtime ONNX Web permite incorporar la funcionalidad a una pagina existente sin infraestructura de servidor dedicada.
- Distribucion de texto Warsh: util para comunidades que recitan con esa variante, ya que las pronunciaciones esperadas se calcularon con el texto Warsh de quran-api.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en navegador mediante ONNX Runtime Web, el consumo depende del backend (WebGPU, WebAssembly) y del dispositivo.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en el cliente, no a servidores con A100 o H100.
- Compatibilidad con GPU de consumo: probable en equipos con WebGPU, pero no se documenta una lista de modelos soportados.
- Opciones de despliegue: ONNX Runtime Web (incluido en el repo, version 1.31.0-dev); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hifz-models (este repo) | ONNX para navegador, recitacion coranica | no disponible | no disponible | mixta | Hugging Face |
| Tilawa (yazinsai) | Modelo ligero de recitacion | no disponible | no disponible | CC BY 4.0 | GitHub |
| HisnLabs Tajweed v2 | Evaluacion de tajweed | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es mixta: cada subcarpeta tiene condiciones distintas (CC BY 4.0, Apache 2.0 y MIT), por lo que el uso comercial exige revisar cada licencia por separado y cumplir la atribucion correspondiente.
- El repositorio no incluye una model card tecnica con arquitectura, parametros ni metricas; evaluar su calidad requiere acudir a los proyectos originales (Tilawa y HisnLabs).
- El ambito es muy especifico (recitacion coranica en arabe); no es un modelo de proposito general y no debe emplearse fuera de ese dominio.
- No se documentan sesgos, tasas de alucinacion ni comportamiento ante recitaciones con acento o dialecto distintos de los del entrenamiento.
- Al ejecutarse en el navegador, el rendimiento dependera del dispositivo del usuario y del soporte de WebGPU o WebAssembly.
- `tajweed-v2` ha sido recompresado a int8, lo que puede introducir perdida de precision frente al modelo original de HisnLabs; no se documenta el impacto.
- El repositorio incluye una version de desarrollo de ONNX Runtime (1.31.0-dev), no una version estable, lo que puede afectar a la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HifzSuivi/hifz-models
- Proyecto Tilawa: https://github.com/yazinsai/tilawa
- HisnLabs Tajweed v2: https://huggingface.co/Hisnlabs/tajweed-v2
- ONNX Runtime (Microsoft): https://github.com/microsoft/onnxruntime
