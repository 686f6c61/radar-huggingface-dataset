# Eyesix/GLM-4.7-Flash-eoc-min-GGUF

## Resumen

Eyesix/GLM-4.7-Flash-eoc-min-GGUF es una cuantizacion GGUF de muy baja precision (2,520 bits por peso) del modelo zai-org/GLM-4.7-Flash, publicado por el usuario Eyesix dentro de su serie "EoC" (Eyesix on Consumer). El objetivo declarado de la serie es reducir drasticamente la huella de memoria de modelos abiertos con capacidad relevante para que puedan ejecutarse en hardware de consumo cotidiano, como un sistema con 16 GB de memoria unificada.

El artefacto principal es un unico fichero de 9,43 GB (`GLM-4.7-Flash-eoc-min.gguf`) generado a partir de los pesos oficiales Q8_0 distribuidos por ggml-org, mediante llama.cpp con asignacion de precision mixta y cuantizacion calibrada. El modelo base, de Z.ai, cuenta con 29.943.393.920 parametros segun los metadatos del Hub.

Su relevancia es практика: permite probar un modelo de ~30.000 millones de parametros en equipos sin GPU dedicada de gama alta, a costa de una perdida de calidad que el autor no cuantifica. El repositorio no incluye evaluaciones ni documentacion tecnica adicional sobre el proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base zai-org/GLM-4.7-Flash) |
| Parametros totales | 29.943.393.920 (~29,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con 2,520 bpw (precision mixta, un unico fichero `GLM-4.7-Flash-eoc-min.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9,43 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada: no se especifica si se trata de un transformer denso, un Mixture of Experts o un diseno hibrido, ni el tipo de atencion empleado. Los unicos datos estructurales son el recuento de parametros (~29,9 B) y el tamano del fichero cuantizado.

Respecto al proceso de cuantizacion, la model card indica que la build se genera a partir de los pesos Q8_0 oficiales de ggml-org/GLM-4.7-Flash, utilizando llama.cpp con asignacion personalizada de precision mixta y calibracion, hasta alcanzar 2,520 bits por peso, lo que supone una reduccion del 84,2 % frente a 16 bits. No se documenta el dataset de calibracion, la distribuicion de bits por capa ni las metricas de degradacion resultantes. Tampoco consta informacion sobre datos de entrenamiento, tokens vistos, o fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional: la tarjeta del Hub incluye las etiquetas `conversational` y `endpoints_compatible`.
- Integracion en llama.cpp y Ollama: el artefacto esta preparado para ambas herramientas, con comandos de ejemplo en la model card.
- Ejecucion acelerada por GPU en llama.cpp (`-ngl 99`) y atencion flash (`-fa on`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible; la ficha del Hub no lista idiomas.
- Modo de pensamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Pruebas locales en equipos de 16 GB de memoria unificada: el fichero de 9,43 GB cabe holgadamente, lo que permite evaluar un modelo de ~30.000 millones de parametros en portatiles Apple Silicon o mini PC sin GPU dedicada.
- Prototipado offline de chatbots: mediante `ollama run hf.co/Eyesix/GLM-4.7-Flash-eoc-min-GGUF` se puede levantar un endpoint conversacional sin conexion y sin infraestructura de servidor.
- Experimentacion academica con cuantizacion extrema: el artefacto sirve como caso de estudio de una compresion de 2,520 bpw y permite medir la degradacion real frente al modelo base en tareas propias del equipo investigador.
- Evaluacion comparativa de la serie EoC: combinado con el tier de mayor tamano `GLM-4.7-Flash-eoc-GGUF`, permite contrastar el compromiso entre huella de memoria y calidad.
- Despliegue en entornos con restricciones de memoria y red aislada: al ser un fichero unico bajo licencia MIT, se puede distribuir internamente sin dependencias de servicios en la nube.
- Generacion de texto de proposito general en pipelines CLI: el comando `llama-cli -m ... -ngl 99 -fa on -p ...` muestra un flujo directo para tareas de redaccion o resumen por lotes donde la precision exacta no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: por debajo de 9,43 GB para los pesos en si; en la practica se necesita margen para la cache KV, entre 1 y 2 GB adicionales segun el contexto configurado. El autor no publica cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Hardware objetivo declarado: sistemas de consumo con 16 GB de memoria unificada. Con ese presupuesto la carga es viable, aunque el margen depende de la longitud de contexto elegida.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-ngl 99` y `-fa on`) y Ollama (`ollama run hf.co/Eyesix/GLM-4.7-Flash-eoc-min-GGUF`). Otros servidores compatibles con GGUF, como TGI, no estan mencionados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Licencia | Evaluaciones |
|---|---|---|---|---|---|
| Eyesix/GLM-4.7-Flash-eoc-min-GGUF | ~29,9 B | 2,520 bpw (GGUF) | 9,43 GB | MIT | No publicadas |
| Eyesix/GLM-4.7-Flash-eoc-GGUF | ~29,9 B (heredado) | GGUF, tier mayor | no disponible | MIT (heredada de la base) | No publicadas |
| zai-org/GLM-4.7-Flash | ~29,9 B | Pesos nativos | no disponible | no disponible | No disponibles |
| ggml-org/GLM-4.7-Flash-GGUF | ~29,9 B | Q8_0 (8 bits) | no disponible | no disponible | No disponibles |

La comparativa se limita a los cuatro artefactos de la misma familia referenciados en la model card; no se ha proporcionado informacion sobre modelos de terceros equivalentes.

## Limitaciones y advertencias

- Riesgo de degradacion de calidad: con 2,520 bits por peso, la perdida frente al modelo base no esta cuantificada. El autor no publica ninguna evaluacion que respalde la afirmacion de "preservar la capacidad diaria".
- Sin datos de sesgo, toxicidad ni alineacion: no hay informacion sobre el entrenamiento del modelo base que permita evaluar sesgos.
- Riesgo de alucinacion: inherente a cualquier modelo de ~30.000 millones de parametros con cuantizacion extrema; la falta de benchmarks agrava la incertidumbre.
- Contexto e idiomas desconocidos: la longitud de contexto y los idiomas soportados no se declaran, por lo que no se puede garantizar el comportamiento en otros idiomas distintos del dominante en el modelo base.
- Licencia: MIT, favorable al uso comercial y a la redistribucion, pero la model card no aclara si existen condiciones adicionales derivadas del modelo base de Z.ai distintas de las heredadas.
- Repositorio de reciente creacion y sin traccion: 0 descargas y 1 like en el momento de la consulta, sin historial de mantenimiento ni verificacion por terceros.
- Fichero unico de 9,43 GB: la descarga y el almacenamiento consumen espacio considerable y la carga inicial en memoria puede ser lenta en discos convencionales.
- Sin soporte documentado para contextos largos, tool calling o agentes: no se debe asumir que esas capacidades esten presentes en el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Eyesix/GLM-4.7-Flash-eoc-min-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Pesos Q8_0 utilizados como origen: https://huggingface.co/ggml-org/GLM-4.7-Flash-GGUF
- Tier companion de la serie: https://huggingface.co/Eyesix/GLM-4.7-Flash-eoc-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Texto de la licencia MIT: https://opensource.org/licenses/MIT
