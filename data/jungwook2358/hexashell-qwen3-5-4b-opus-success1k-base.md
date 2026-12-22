# jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Base

## Resumen

HexaShell-Qwen3.5-4B-Opus-Success1K-Base es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario jungwook2358. Su proposito es generar codigo a partir de observaciones del entorno HexaShell, un marco de robotica, entrenado con 1.000 demostraciones exitosas de Opus procedentes de LIBERO-PRO (250 por cada suite de tareas). El checkpoint esta pensado para tareas de manipulacion robotica donde el modelo recibe imagenes de observacion y produce codigo de control.

El modelo conserva la arquitectura y el procesador multimodal del Qwen3.5-4B original (pipeline image-text-to-text) y se distribuye en formato safetensors con pesos BF16. El entrenamiento se hizo con el codificador visual y el merger congelados, ajustando unicamente el modelo de lenguaje completo sobre 7.688 ejemplos y 5.426 imagenes de observacion. La licencia es Apache 2.0 y el repo ocupa 9,1 GB.

Su relevancia actual radica en que ejemplifica el uso de modelos vision-lenguaje de ~4.500 millones de parametros como generadores de codigo para agentes roboticos, un nicho donde la ventana de contexto multimodal y el soporte de tool calling del modelo base resultan criticos. Existe un checkpoint hermano, Range-D2, entrenado de forma independiente desde los mismos pesos y con los mismos ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, vision encoder + merger + LLM) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con procesador multimodal incluido |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un modelo vision-lenguaje con codificador visual, modulo merger y un modelo de lenguaje transformer. Durante el ajuste fino se congelaron el codificador visual y el merger, y se entreno el modelo de lenguaje completo con entropia cruzada ordinaria sobre los tokens de codigo del profesor original, ignorando las distribuciones candidatas de D2. El entrenamiento se realizo con Transformers 5.4.0 y el modo de pensamiento desactivado.

Los datos de entrenamiento consisten en 7.688 ejemplos, 751.588 tokens objetivo originales y 5.426 imagenes de observacion, extraidos de 1.000 demostraciones exitosas de Opus en LIBERO-PRO (250 por suite de tareas), excluyendo las semillas de evaluacion 25 y 26. Se ejecuto una epoca con 241 pasos de optimizador, batch global de 32, semilla 42, AdamW con tasa de aprendizaje pico de 1e-5, 5 % de warmup y decaimiento coseno, sobre cuatro GPU A100 de 80 GB con PyTorch FSDP2 y precision mixta BF16.

## Capacidades

- Generacion de codigo a partir de observaciones visuales del entorno HexaShell.
- Razonamiento multimodal imagen-texto (pipeline image-text-to-text).
- Ajuste especifico para tareas de robotica y manipulacion (LIBERO-PRO).
- Hereda las capacidades del Qwen3.5-4B base: generacion de texto, razonamiento y codigo, aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y function calling: no documentado en la model card (depende del modelo base).
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): el entrenamiento se realizo con el modo desactivado.

## Casos de uso

- Generacion de codigo de control roboticos: el modelo recibe imagenes de observacion del entorno HexaShell y produce el codigo de accion correspondiente, adecuado para pipelines de simulacion donde se necesita traducir percepcion visual en comandos ejecutables.
- Investigacion en imitacion de politicas: sirve como punto de partida para experimentos de SFT sobre demostraciones exitosas en LIBERO-PRO, permitiendo comparar el checkpoint Base frente al Range-D2 con los mismos datos.
- Evaluacion de modelos vision-lenguaje en robotica: util como baseline para medir la capacidad de un LLM multimodal de ~4.500 millones de parametros en generacion de codigo guiado por imagen.
- Prototipado de agentes de manipulacion en simulacion: el modelo puede integrarse en bucles de simulacion para validar codigo generado antes de transferirlo a hardware real.
- Fine-tuning adicional con datos propios: al estar bajo Apache 2.0 y en formato transformers/safetensors, se puede reentrenar con nuevas demostraciones o dominios de robotica.
- Docencia y experimentacion con SFT multimodal: el checkpoint documenta de forma detallada hiperparametros, composicion del dataset y configuracion de FSDP2, lo que lo convierte en una referencia practica para reproducir ajustes finos de modelos vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB para los pesos (4.539 millones de parametros a 2 bytes) mas el overhead del procesador multimodal y las activaciones.
- En cuantizacion de 8 bits: aproximadamente 5 GB; en 4 bits: aproximadamente 3 GB (estimaciones teoricas a partir del numero de parametros, no documentadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para entrenamiento (el autor uso cuatro A100 80 GB); para inferencia, cualquier GPU con 12-16 GB o mas, como RTX 4090 o RTX 3090.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y modelos con 12 GB o mas en BF16; en GPUs de 8 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (documentado por el autor con AutoProcessor y Qwen3_5ForConditionalGeneration); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus-Success1K-Base | 4.539 millones | no disponible | Apache 2.0 | SFT multimodal para robotica (LIBERO-PRO) |
| HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2 | no disponible | no disponible | Apache 2.0 | Checkpoint hermano, mismos datos, iniciado independientemente |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | Modelo base multimodal sin ajuste de robotica |

## Limitaciones y advertencias

- Los datos de entrenamiento contienen unicamente demostraciones exitosas, por lo que el modelo puede no generalizar bien a escenarios de fallo o recuperacion de errores.
- El rendimiento en tareas no vistas (held-out) no se ha establecido todavia.
- Es obligatorio validar el codigo generado en simulacion antes de usarlo para controlar hardware real.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al generar codigo de control puede producir comandos invalidos o inseguros.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del autor.
- El checkpoint se entreno con el modo de pensamiento desactivado; el comportamiento con las etiquetas think activadas no esta documentado.
- El repo tiene solo 21 descargas y 0 likes, por lo que no hay evidencia comunitaria de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Base
- Checkpoint hermano Range-D2: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-opus-success1k-range-d2
