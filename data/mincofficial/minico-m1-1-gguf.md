# Mincofficial/Minico-M1.1-GGUF

## Resumen

Minico M1.1 GGUF es la version cuantizada en formato GGUF de Minico M1.1, un modelo de 350 millones de parametros con interruptor de razonamiento (thinking) activable o desactivable. Lo publica el usuario Mincofficial como derivado de LiquidAI/LFM2.5-350M, pasando por una version intermedia denominada Minico M1 1105. El modelo resuelve la necesidad de ejecutar inferencia de texto con modo razonamiento en hardware muy modesto, incluido en dispositivo (on-device) y en equipos de consumo sin GPU dedicada.

La relevancia de esta publicacion reside en que ofrece cinco builds GGUF (Q4_K_M, Q6_K, Q8_0, F16 y BF16) con tamanos entre 229 MB y 711 MB, pensados para llama.cpp y LM Studio, con soporte de plantilla de chat Jinja y separacion del contenido de razonamiento en el campo `reasoning_content`. El modelo base declara 350M de parametros y la licencia LFM Open License v1.0, con uso comercial permitido bajo un umbral de ingresos definido en la propia licencia.

Esta ficha describe la publicacion GGUF; los datos de arquitectura interna, entrenamiento y benchmarks no se detallan en la informacion disponible y remiten al repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de LiquidAI/LFM2.5-350M; etiquetado como lfm2) |
| Parametros totales | 350M |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, F16, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (safetensors no disponible en esta publicacion) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento de Minico M1.1. La unica informacion disponible es que se trata de una version modificada de LiquidAI/LFM2.5-350M, realizada a traves de Minico M1 1105, y que el modelo base tiene 350M de parametros. Las etiquetas del repositorio incluyen `lfm2`, `reasoning` y `thinking`, lo que indica que hereda la familia arquitectonica LFM2 de Liquid AI y que incorpora un modo de razonamiento conmutable.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas especificas. Tampoco se detalla el metodo de cuantizacion mas alla de que Q4_K_M y Q6_K se generaron con una matriz de importancia (`imatrix.gguf` incluida en el repositorio). El interruptor de thinking se controla mediante el parametro `enable_thinking` en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento conmutable: thinking activado o desactivado mediante `enable_thinking` en la plantilla de chat.
- Separacion entre razonamiento y respuesta: con llama.cpp b11976, el pensamiento se entrega en `reasoning_content` y la respuesta final en `content`.
- Ejecucion on-device y en hardware de baja capacidad, gracias a builds GGUF desde 229 MB.
- Integracion con llama.cpp y LM Studio mediante plantilla de chat Jinja (`--jinja`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes locales en portatiles sin GPU: el build Q4_K_M de 229 MB permite ejecutar generacion de texto con llama.cpp o LM Studio en CPU, con un consumo de memoria muy reducido.
- Clasificacion y resumen de texto en ingles en dispositivos de borde: el modelo cabe en dispositivos con poca RAM y puede procesar lotes de documentos cortos sin conexion a la nube.
- Prototipado rapido de aplicaciones conversacionales: el modo thinking desactivable permite alternar entre respuestas directas y respuestas razonadas sin cambiar de modelo.
- Pipelines de generacion de texto en CI o entornos de pruebas: al ser GGUF con soporte de llama.cpp, puede levantarse un servidor local (`llama-server`) para validar prompts y plantillas.
- Educacion y experimentacion con modelos pequenos: sirve para estudiar el comportamiento de un modelo de 350M con razonamiento conmutable en un entorno controlado.
- Generacion de texto en entornos con restricciones de conectividad: al ejecutarse localmente, no requiere acceso a APIs externas ni envio de datos a terceros.
- Uso comercial bajo umbral de ingresos: la LFM Open License v1.0 permite uso comercial a organizaciones por debajo del umbral que fija la licencia, lo que habilita productos pequenos basados en el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de benchmarks del repositorio principal se midieron con los pesos a precision completa, no con estos builds GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el tamano de los ficheros GGUF permite estimar el uso de memoria (229 MB para Q4_K_M, 293 MB para Q6_K, 379 MB para Q8_0, 711 MB para F16 y BF16), sin contar el contexto y el overhead de la runtime.
- GPU recomendadas: no disponible. Por el tamano del modelo, cualquier GPU consumer con unos pocos GB de VRAM es suficiente en la practica, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: si, con margen amplio, segun el tamano de los ficheros; no se indica una lista de GPUs validadas.
- Opciones de despliegue: llama.cpp (probado con b11976, usando `llama-server -hf Mincofficial/Minico-M1.1-GGUF:Q8_0 --jinja`) y LM Studio (buscando "Mincofficial/Minico-M1.1-GGUF").
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Minico M1.1 GGUF | 350M | No disponible | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM2.5-350M | 350M | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |
| Minico M1 1105 | No disponible | No disponible | No disponible en esta informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- La longitud de contexto no esta documentada, lo que impide planificar conversaciones largas con garantias.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Si el bloque de pensamiento no se cierra, el campo `content` queda vacio; la model card recomienda desactivar thinking si solo se quiere la respuesta.
- Los benchmarks del repositorio principal se midieron con pesos a precision completa, no con estos builds GGUF, por lo que el rendimiento puede diferir.
- La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos que fija la licencia; es necesario leerla antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y se creo el 25 de diciembre de 2026; es una publicacion muy reciente y sin validacion comunitaria.
- El recuento de parametros no esta verificado segun la propia plataforma, y el tamano del repo (2.3 GB) es mayor que el de los ficheros individuales listados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mincofficial/Minico-M1.1-GGUF
- Modelo base: https://huggingface.co/Mincofficial/Minico-M1.1
- Modelo origen: https://huggingface.co/LiquidAI/LFM2.5-350M
- Version intermedia: https://huggingface.co/Mincofficial/Minico-M1-1105
- Licencia: archivo `LICENSE` en el repositorio
- Modificaciones: archivo `MODIFICATIONS.md` en el repositorio
