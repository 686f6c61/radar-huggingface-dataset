# HilbertRaum/Qwen3.5-2B-UD-Q4_K_XL-GGUF

## Resumen

Qwen3.5-2B-UD-Q4_K_XL-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-2B, publicado por el usuario HilbertRaum como copia espejo del archivo original generado por Unsloth (repositorio `unsloth/Qwen3.5-2B-GGUF`, revision `f6d5376be1`). El modelo base es Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1.880 millones de parametros segun los pesos en safetensors del modelo original. Esta ficha describe la variante cuantizada Q4_K_XL, pensada para ejecucion local en CPU o GPU de gama baja mediante llama.cpp.

La relevancia de este repositorio es practica: ofrece un archivo ligero (1,3 GB) con cuantizacion de calidad Q4_K_XL generada con calibracion imatrix, lo que permite desplegar un modelo conversacional de 2B parametros en equipos con 8 GB de RAM o en tarjetas graficas con 4 GB de VRAM. El repositorio no aporta cambios sobre el archivo original; su funcion es servir como copia de respaldo verificable mediante SHA-256 dentro de la aplicacion de escritorio HilbertRaum.

No se dispone de informacion publica en esta ficha sobre la arquitectura interna del modelo base (tipo de atencion, composicion del dataset de entrenamiento o proceso de alineamiento), por lo que esos apartados se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles internos del modelo base no disponibles) |
| Parametros totales | 1.881.825.088 (modelo base en safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 8192` |
| Tipos de cuantizacion | Q4_K_XL (variante de la familia Q4_K de llama.cpp, calibrada con imatrix); el repositorio solo contiene ese archivo |
| Idiomas soportados | no disponible oficialmente; el benchmark interno evalua aleman e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-2B-UD-Q4_K_XL.gguf`, 1,3 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-2B mas alla de que se trata de un transformer de aproximadamente 1.880 millones de parametros. No se dispone de datos sobre numero de capas, dimensiones ocultas, mecanismo de atencion, ventana de contexto nativa ni vocabulario. Tampoco se documenta el proceso de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineamiento.

Lo unico verificable es el proceso de cuantizacion: Unsloth genero el archivo GGUF con cuantizacion Q4_K_XL, una variante de la familia Q4_K de llama.cpp que emplea calibracion imatrix (matriz de importancia) para preservar mejor los pesos relevantes durante la compresion. El resultado es un archivo de 1,3 GB que reduce el modelo original a aproximadamente un cuarto de su tamano en punto flotante de 16 bits, manteniendo un equilibrio entre fidelidad y requisitos de memoria.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la etiqueta `conversational` sugiere uso en dialogos multi-turno mediante plantilla de chat compatible con `--jinja` en llama.cpp.
- Razonamiento y respuesta a instrucciones: heredado del modelo base Qwen3.5-2B, aunque no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el benchmark interno del autor evalua aleman e ingles; no hay lista oficial de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local y offline: el modelo puede gestionar dialogos multi-turno en equipos de escritorio sin conexion a internet, gracias a su tamano reducido (1,3 GB) y a la integracion con llama.cpp mediante `llama-server -m ... --jinja -c 8192`. Es adecuado para aplicaciones de privacidad estricta donde los datos no deben salir del dispositivo.
- Prototipado rapido de aplicaciones de chat: con 8 GB de RAM minima y 4 GB de VRAM, permite iterar sobre prompts y plantillas de chat en portatiles convencionales sin necesidad de GPUs de datacenter.
- Generacion de texto asistida en entornos con recursos limitados: util para resumen, reescritura o clasificacion de textos cortos en maquinas de gama baja, donde modelos mayores no caben en memoria.
- Evaluacion comparativa de cuantizaciones: el archivo sirve como referencia para medir la perdida de calidad de Q4_K_XL frente al modelo base en tareas concretas, usando el benchmark propio de HilbertRaum (puntuacion de calidad 56,7 sobre 100).
- Despliegue en aplicaciones de escritorio empaquetadas: HilbertRaum lo distribuye como archivo verificado por SHA-256, lo que facilita integraciones con verificacion de integridad en instaladores de software.
- Educacion y experimentacion con LLM: su tamano permite ejecutar el modelo en aulas o talleres con hardware modesto, demostrando el flujo completo de cuantizacion, carga y generacion con llama.cpp.
- Filtrado o preprocesado de datos en pipelines locales: puede emplearse para tareas de etiquetado ligero o generacion de borradores antes de pasar a un modelo mayor en la nube.

## Benchmarks y rendimiento

El autor publica un benchmark interno propio (no estandar de la industria) con siete tareas en aleman e ingles, 5.700 peticiones por modelo y ejecucion local con llama.cpp:

| Metrica | Valor |
|---|---|
| Calidad global (0-100) | 56,7 |
| Aleman | 48,2 |
| Ingles | 62,8 |
| Posicion entre 29 archivos de modelo | 28 de 29 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para ejecucion completa en GPU con la configuracion de inicio de la app.
- RAM: 8 GB minimo, 16 GB recomendado para mayor comodidad.
- GPU recomendadas: cualquier tarjeta con al menos 4 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, gamas de entrada y media de NVIDIA y AMD).
- Opciones de despliegue: llama.cpp (`llama-server`), aplicacion HilbertRaum; compatibilidad con otros runners GGUF (Ollama, etc.) no confirmada en la informacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.5-2B (UD-Q4_K_XL, este repo) | ~1,88 B | no disponible | Apache 2.0 | GGUF |
| Modelos comparables de ~2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad limitada por el tamano: con 1,88 B parametros y cuantizacion Q4_K_XL, el benchmark interno lo situa en la posicion 28 de 29 archivos evaluados, con puntuacion global de 56,7 sobre 100 y 48,2 en aleman.
- Perdida por cuantizacion: Q4_K_XL introduce degradacion respecto al modelo base en punto flotante; no se documenta la magnitud exacta de esa perdida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones especificas de fidelidad factual.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto nativa no esta disponible; el ejemplo de uso fija 8192 tokens manualmente. El soporte multilingue solo esta respaldado por el benchmark en aleman e ingles.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen/Qwen3.5-2B y del archivo original de Unsloth.
- Repositorio espejo: el autor no ha modificado el archivo; cualquier incidencia debe reportarse contra el repositorio original de Unsloth.
- Sin datos de produccion: no hay informacion sobre latencia, throughput ni estabilidad en cargas concurrentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HilbertRaum/Qwen3.5-2B-UD-Q4_K_XL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio original GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Benchmark de HilbertRaum: https://hilbertraum.ai/en/benchmark/
- Aplicacion HilbertRaum: https://hilbertraum.ai
