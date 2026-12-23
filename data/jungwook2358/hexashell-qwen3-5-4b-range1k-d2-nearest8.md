# jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Nearest8

## Resumen

HexaShell-Qwen3.5-4B-Range1K-D2-Nearest8 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. El modelo mantiene la arquitectura y el pipeline image-text-to-text del modelo base, pero ha sido especializado para tareas de robótica mediante el formato de observacion HexaShell, que combina entradas visuales y de texto para generar acciones.

El ajuste se realizo sobre el split de entrenamiento del dataset jungwook2358/hexashell-range1k-d2-qstudy, compuesto por 10.527 ejemplos, con 329 actualizaciones de optimizador, batch global de 32 y learning rate pico de 1e-5. Durante el entrenamiento se congelaron el codificador de vision y el merger, actualizando unicamente los pesos del modelo de lenguaje. El sufijo Nearest8 hace referencia a un criterio de seleccion de tokens alternativos que elimina los grupos empatados mas lejanos hasta que ningun token competidor supera al original en su prefijo.

Con 4.539.265.536 parametros y un repositorio de 9,1 GB en safetensors BF16, el modelo es relevante para quienes necesitan un checkpoint ligero y de licencia Apache 2.0 para prototipar politicas de control robotico multimodal, aunque su uso en produccion exige validacion previa en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Qwen/Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B multimodal, con un codificador de vision, un merger que proyecta las representaciones visuales al espacio del modelo de lenguaje y un backbone de lenguaje de aproximadamente 4,5 mil millones de parametros. Durante el ajuste fino supervisado, el codificador de vision y el merger permanecieron congelados, de modo que el entrenamiento se concentro en adaptar los pesos del modelo de lenguaje al formato de observacion HexaShell.

El entrenamiento utilizo 10.527 ejemplos del dataset jungwook2358/hexashell-range1k-d2-qstudy (revision 3ba50d9bbe790a84231801de87d660422789a9e3), con 329 actualizaciones de optimizador, batch global de 32 y learning rate pico de 1e-5. La model card no documenta el numero total de tokens procesados ni la composicion detallada del dataset. La innovacion tecnica declarada es el criterio Nearest8: parte de las ocho alternativas mas cercanas, incluidas las empatadas, y elimina los grupos empatados mas distantes hasta que ningun token competidor supera al original a lo largo de su prefijo. No se menciona el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Generacion de acciones en el formato de observacion HexaShell para tareas de robotica.
- Conversacion multi-turno (tag conversational en los metadatos del Hub).
- Capacidad de ajuste al formato de observacion especifico del autor; el resto de capacidades del modelo base Qwen3.5-4B no se detallan en la informacion disponible.
- Uso con el procesador multimodal y los pesos BF16 de la misma revision, segun indica la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de politicas de control robotico multimodal: el modelo procesa observaciones imagen-texto en formato HexaShell y genera acciones, lo que permite iterar sobre politicas de bajo nivel antes de llevarlas a hardware real.
- Validacion en simulacion de agentes roboticos: la model card recomienda validar las acciones generadas en simulacion antes de usarlas en hardware, por lo que encaja en pipelines de evaluacion offline con entornos simulados.
- Investigacion en ajuste fino multimodal: al ser un SFT documentado sobre Qwen3.5-4B con 10.527 ejemplos y 329 pasos, sirve como referencia reproducible para estudiar el efecto de congelar el codificador de vision.
- Experimentos con decodificacion restringida: el criterio Nearest8 puede emplearse como base para estudiar seleccion de tokens alternativos en tareas de generacion de acciones.
- Integracion en entornos de desarrollo con transformers: el modelo se carga con la libreria transformers y pesos safetensors BF16, lo que facilita su uso en cuadernos y scripts de investigacion.
- Generacion de datos sinteticos de observacion-accion: el modelo puede emplearse para producir pares adicionales en el formato HexaShell que sirvan de aumento de datos para otros entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 9,1 GB solo de pesos, mas el overhead de activaciones y del codificador de vision; se recomienda al menos 12-16 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con margen; en consumer, RTX 4090 (24 GB) es adecuada en BF16.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en BF16; con cuantizacion a 8 bits o 4 bits podria caber en GPUs de 8-12 GB, aunque no se publican checkpoints cuantizados.
- Opciones de despliegue: transformers (libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: usar los pesos BF16 y el procesador multimodal de la misma revision, y desactivar el modo de pensamiento (etiquetas think) segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Range1K-D2-Nearest8 | 4.539.265.536 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros ajustes finos de robotica sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta evaluacion de fiabilidad; al ser un SFT sobre 10.527 ejemplos, el modelo puede generalizar mal fuera de la distribucion del dataset.
- Uso en hardware real: la model card exige validar las acciones generadas en simulacion antes de usarlas en hardware; no debe desplegarse directamente en robots fisicos sin esa validacion.
- Modo de pensamiento: la model card indica desactivar el modo de pensamiento (etiquetas think) durante el uso.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto: no disponible; no se garantiza el manejo de contextos largos.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion proporcionada.
- Adopcion: 0 descargas y 0 likes en el Hub, sin evidencia de uso en produccion ni de mantenimiento continuado.
- Compatibilidad de despliegue: solo se declara transformers; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Nearest8
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-range1k-d2-qstudy/tree/3ba50d9bbe790a84231801de87d660422789a9e3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
