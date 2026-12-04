# JoKenPo/Qwen2.5-Coder-3B-Instruct-RKLLM-1.3.1

## Resumen

Este repositorio distribuye un artefacto preconvertido en formato RKLLM identificado por el proveedor como un derivado cuantizado de Qwen/Qwen2.5-Coder-3B-Instruct, el modelo de codigo de 3.000 millones de parametros desarrollado por Qwen (Alibaba Cloud). No se trata de un modelo nuevo ni de un entrenamiento adicional: es una redistribucion comunitaria del binario `Qwen2.5-Coder-3B-Instruct_w8a8_rk3588.rkllm`, empaquetado para ejecutarse sobre la NPU de los SoC Rockchip RK3588 mediante el runtime RKLLM 1.3.1.

La relevancia de esta ficha es acotada y muy especifica: permite ejecutar un modelo de generacion de codigo de 3B en hardware embebido de bajo consumo (placas tipo Orange Pi 5, Radxa Rock 5B o similares con RK3588) sin GPU dedicada. El interes practico esta en el despliegue en el borde, no en la calidad del modelo en si, que hereda las capacidades del Qwen2.5-Coder-3B-Instruct original.

Conviene subrayar que el autor de la conversion no documenta revision del checkpoint de origen, comando de conversion, dataset de calibracion ni parametros exactos de cuantizacion, y que no se ha realizado ninguna prueba de inferencia, benchmark de calidad ni medicion de memoria o throughput sobre hardware RK3588. El binario se redistribuye sin modificar sus bytes y solo se verifica su integridad mediante SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct; no verificada en el artefacto) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el limite compilado en el artefacto RKLLM no fue suministrado) |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits), segun el nombre del fichero |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (etiquetada como `other` / `qwen-research`) |
| Formato de pesos | RKLLM (`.rkllm`); no cargable como Transformers ni GGUF |
| Hardware objetivo | Rockchip RK3588 |
| Runtime requerido | RKLLM 1.3.1 |
| Tamano del repositorio | 3,8 GB |
| Fichero principal | `Qwen2.5-Coder-3B-Instruct_w8a8_rk3588.rkllm` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-Coder-3B-Instruct, es un transformer decoder-only de 3.000 millones de parametros desarrollado por Qwen (Alibaba Cloud) y entrenado principalmente sobre datos de codigo y texto tecnico, con un ajuste posterior de instrucciones. Esta ficha no puede confirmar los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) porque la model card del artefacto no los reproduce; deben consultarse en la model card oficial del modelo base.

La innovacion tecnica de este repositorio no esta en el modelo sino en el pipeline de despliegue: la conversion a RKLLM con cuantizacion W8A8 permite ejecutar la inferencia sobre la NPU del RK3588, un SoC orientado a dispositivos embebidos y de bajo consumo. El proceso de conversion emplea tipicamente el toolkit `rknn-llm` de Rockchip, que compila el grafo y fija en tiempo de compilacion parametros como la longitud maxima de contexto. El autor no documenta ni el comando de conversion, ni el dataset de calibracion, ni la revision exacta del checkpoint de origen, lo que impide reproducir el artefacto.

## Capacidades

- Generacion de texto y de codigo en multiples lenguajes de programacion, heredadas del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento sobre codigo: explicacion, refactorizacion y correccion de fragmentos.
- Respuesta a instrucciones conversacionales (variante Instruct).
- Generacion condicionada por plantilla de prompt de Qwen2.5-Coder-Instruct; la aplicacion consumidora debe aplicar la plantilla correcta.
- Soporte de tool calling y de agentes: no confirmado en este artefacto; depende de si la plantilla y el runtime lo habilitan.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo en dispositivo embebido: ejecutar el modelo en una placa RK3588 sin conexion a internet para autocompletar y explicar codigo en entornos aislados, aprovechando que el artefacto esta compilado para la NPU local.
- Autocompletado en IDE sobre hardware de bajo consumo: integrar el runtime RKLLM en un servicio local que sirva sugerencias de codigo a un editor, con latencia aceptable para un modelo de 3B cuantizado a W8A8.
- Generacion de tests unitarios en CI de borde: usar el modelo para proponer casos de prueba a partir de funciones, revisando siempre la salida antes de incorporarla al repositorio.
- Traduccion entre lenguajes de programacion en pipelines internos: convertir fragmentos de un lenguaje a otro como paso preliminar que un revisor humano valida despues.
- Documentacion automatica de codigo: generar docstrings y comentarios en un servidor de documentacion que corre sobre un cluster de placas RK3588.
- Prototipado y evaluacion de la NPU Rockchip: emplear este artefacto como banco de pruebas para medir viabilidad de LLM en el borde antes de invertir en hardware mayor.
- Educacion y laboratorios: desplegar un asistente de programacion en aulas con hardware de bajo coste y sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se ha realizado ninguna prueba de inferencia, benchmark de calidad, medicion de memoria ni medicion de throughput sobre hardware RK3588 para esta redistribucion.

## Requisitos de hardware

- Hardware objetivo declarado: SoC Rockchip RK3588 (NPU integrada); el artefacto no esta pensado para GPU de escritorio ni para CPU generica.
- Runtime obligatorio: RKLLM 1.3.1; debe seleccionarse la release del proyecto `rknn-llm` compatible con el artefacto, sin asumir que la ultima version funciona.
- VRAM: no aplica; el modelo se ejecuta sobre la NPU y la memoria del sistema del RK3588. No se ha medido el consumo real de memoria.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este artefacto; para esas plataformas debe usarse el modelo base en formato Transformers o GGUF.
- Despliegue: exclusivamente mediante el runtime RKLLM; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han realizado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este artefacto (Qwen2.5-Coder-3B-Instruct RKLLM W8A8) | 3B | no disponible | RKLLM | Qwen Research (no comercial) | Rockchip RK3588 |
| Qwen/Qwen2.5-Coder-3B-Instruct (original) | 3B | no disponible en esta ficha | safetensors | Qwen Research / Apache 2.0 segun variante | GPU/CPU generica |
| Alternativas GGUF de modelos de codigo de ~3B | ~3B | variable | GGUF | variable | CPU y GPU consumer |

La comparativa con otras alternativas de la misma categoria no esta disponible con datos verificables en la informacion proporcionada; las diferencias clave de este artefacto son el formato propietario RKLLM y la orientacion exclusiva a la NPU del RK3588.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement limita el uso a investigacion y evaluacion no comerciales; el uso comercial requiere licencia separada de Alibaba Cloud.
- Procedencia incompleta: no se documenta la revision exacta del checkpoint de origen, el comando de conversion, el dataset de calibracion ni los parametros de cuantizacion.
- Sin validacion funcional: no se ha probado la inferencia en RK3588, ni la calidad de las salidas, ni el consumo de memoria o el throughput.
- Integridad limitada: solo se verifica el tamano y el SHA-256 del binario descargado; no hay checksum independiente del proveedor.
- Contexto desconocido: el limite de contexto compilado no fue suministrado y debe comprobarse en el dispositivo antes de confiar en una longitud concreta.
- Compatibilidad de runtime fragil: requiere la version exacta de RKLLM 1.3.1; otras versiones pueden no cargar el artefacto.
- Portabilidad nula: no se puede cargar como Transformers ni GGUF, lo que impide reutilizarlo fuera de la NPU Rockchip.
- Riesgo de alucinacion y errores de codigo: inherente a un modelo de 3B; el codigo generado debe revisarse y probarse antes de usarse.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto fuera del ingles y del conjunto de lenguajes del modelo base.
- Sesgos: no documentados en esta redistribucion; deben evaluarse a partir del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JoKenPo/Qwen2.5-Coder-3B-Instruct-RKLLM-1.3.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Proyecto oficial Rockchip RKLLM: https://github.com/airockchip/rknn-llm
- Origen del binario (Google Drive): https://drive.google.com/file/d/1NoTNUYVaDCxVIY1mYL2Tfr2jO3CJIxgt/view
