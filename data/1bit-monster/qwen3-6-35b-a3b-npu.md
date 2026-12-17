# 1bit-MONSTER/Qwen3.6-35B-A3B-NPU

## Resumen

Qwen3.6-35B-A3B-NPU es una conversión del modelo Qwen3.6-35B-A3B de Alibaba (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según el sufijo "A3B") empaquetado en formato Q4NX, un formato de tiles de 4 bits diseñado para ejecutarse sobre la NPU AMD XDNA 2 presente en los procesadores Ryzen AI Max / Strix Halo. Lo publica el usuario 1bit-MONSTER, que mantiene la familia de conversiones "1bit engine" para distintos modelos y motores de inferencia.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de 35B en un SoC con NPU integrada (Ryzen AI Max+ 395) sin depender de una GPU dedicada, mediante el runtime `1bit serve` del proyecto 1bit engine. El autor reporta unos 16 tokens por segundo en decodificación y un tiempo de arranque de 30 segundos en Strix Halo, con los 40 capas del token MoE despachadas en un único submit de runlist.

El repositorio ocupa 23,2 GB y se distribuye bajo licencia Apache-2.0, heredada del modelo base. No se publican métricas de calidad (KLD ni same-top-1 frente al modelo en precisión completa): el autor indica explícitamente que no existe todavía instrumento de medida para el formato de contenedor NPU y que la evaluación está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5 MoE, etiqueta `qwen3_5_moe`), 40 capas |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4NX (tiles de 4 bits, formato propietario del 1bit engine) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.q4nx` (contenedor de tiles Q4NX); config, tokenizer y chat template en JSON/Jinja estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, distribuido en 40 capas. La model card de esta conversión no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esa información correspondería a la ficha del modelo base Qwen/Qwen3.6-35B-A3B, no incluida en la información disponible.

La innovación técnica de esta ficha no está en el modelo sino en el formato y el runtime: los pesos se empaquetan en Q4NX, un formato de tiles de 4 bits que el motor 1bit ejecuta con kernels abiertos propios compilados como ELF completos sobre la NPU XDNA 2. Según el autor, el token MoE completo de las 40 capas se despacha como un único submit de runlist, lo que reduce la sobrecarga de lanzamiento por capa. El empaquetado Q4NX proviene de FastFlowLM/Qwen3.6-35B-A3B-NPU2 y es byte-idéntico en el commit `0cad628`. El motor incluye una comprobación de la decodificación frente a una referencia en fp64.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con contenido separado: el autor reporta que la respuesta de razonamiento se devuelve en el campo `reasoning_content` (etiquetas think del modelo base).
- Soporte de plantilla de chat propia de Qwen (`chat_template.jinja` sin modificar).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es únicamente de texto.

## Casos de uso

- Inferencia local en portátiles y mini-PC con Ryzen AI Max / Strix Halo: el modelo se ejecuta sobre la NPU XDNA 2 con `1bit serve`, liberando la GPU integrada para otras tareas y evitando depender de una GPU dedicada. Es adecuado porque el formato Q4NX está pensado específicamente para ese acelerador.
- Asistentes conversacionales de escritorio sin conexión: con 16 tok/s de decodificación reportados, un asistente de chat local con razonamiento visible (`reasoning_content`) es viable en un equipo de consumo con NPU, sin enviar datos a la nube.
- Prototipado de aplicaciones MoE en hardware de bajo consumo: investigadores que quieran medir el comportamiento de un MoE 35B/3B activos sobre NPU pueden usar este contenedor como banco de pruebas, aunque sin métricas de calidad publicadas.
- Integración en Lemonade: el autor indica que el modelo aparece como `Qwen3.6-35B-A3B-NPU-1bit` en el catálogo de la receta `onebit` de su fork de Lemonade, lo que facilita desplegarlo en entornos de escritorio gestionados por esa herramienta.
- Servicio HTTP local: `1bit serve -m Qwen3.6-35B-A3B-NPU --port 8000` expone el modelo en el puerto 8000, apto para conectar clientes OpenAI-compatibles en una red local.
- Evaluación comparativa de formatos de cuantización: al ser byte-idéntico al empaquetado de FastFlowLM, sirve para comparar el rendimiento del runtime 1bit frente a otras implementaciones NPU del mismo modelo.
- Flujos de razonamiento con traza separada: aplicaciones que necesitan mostrar u ocultar el razonamiento del modelo pueden consumir `reasoning_content` de forma independiente de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no hay número de calidad para este contenedor porque no existe todavía un instrumento de puntuación para el formato NPU (comparación same-top-1 y KLD frente al modelo en precisión completa, como sí tienen sus tarjetas GGUF).

Las únicas medidas publicadas son de ejecución en Strix Halo (Ryzen AI Max+ 395, XDNA 2), a través de Lemonade y `1bit serve`:

| Metrica | Valor |
|---|---|
| Tiempo hasta estar listo | 30 s |
| Velocidad de decodificación | ~16 tok/s |
| Prueba cualitativa | "What is the capital of France? Answer in one word." → `Paris` (razonamiento en `reasoning_content`) |
| Verificación de decodificación | Comprobada contra referencia fp64 |

## Requisitos de hardware

- Acelerador obligatorio: NPU AMD XDNA 2 (Ryzen AI Max / Strix Halo). El contenedor Q4NX no está pensado para GPU CUDA ni para CPU genérica.
- Equipo de referencia del autor: Ryzen AI Max+ 395 con 40 capas MoE despachadas en un único submit de runlist.
- VRAM/RAM: el repositorio ocupa 23,2 GB; se necesita memoria unificada suficiente para cargar el contenedor completo en el SoC (no se especifica el mínimo exacto en la información disponible).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; este formato no está soportado por esos aceleradores.
- Opciones de despliegue: `1bit serve` del motor 1bit compilado con `-DONEBIT_NPU=ON -DONEBIT_NPU_LAX=ON`; descarga con `hf download 1bit-MONSTER/Qwen3.6-35B-A3B-NPU --local-dir Qwen3.6-35B-A3B-NPU`; integración en Lemonade (receta `onebit`, modelo de catálogo `Qwen3.6-35B-A3B-NPU-1bit`).
- Latencia y throughput: arranque en 30 s y ~16 tok/s de decodificación en Strix Halo según el autor.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato; los kernels son propios del motor 1bit (basados en OpenFlowLM-Next, MIT).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / acelerador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NPU (esta ficha) | 35B totales / 3B activos | no disponible | Q4NX / NPU XDNA 2 | Apache-2.0 | Hugging Face, 107 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | pesos originales (safetensors presumiblemente) / GPU o CPU | Apache-2.0 | Hugging Face (modelo oficial) |
| FastFlowLM/Qwen3.6-35B-A3B-NPU2 | 35B totales / 3B activos | no disponible | Q4NX / NPU XDNA 2 | no disponible en la información | Hugging Face (origen del empaquetado Q4NX) |

La diferencia principal entre las tres variantes es el runtime y el empaquetado, no los pesos: esta ficha y la de FastFlowLM comparten un `model.q4nx` byte-idéntico en el commit `0cad628`, mientras que el modelo base de Qwen es la referencia en precisión completa. No se dispone de datos de rendimiento comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Sin métricas de calidad: el autor no publica KLD ni same-top-1 frente al modelo en precisión completa; la evaluación está declarada como pendiente. No debe asumirse que la calidad sea equivalente a la del modelo base.
- Dependencia de hardware muy específica: solo funciona en NPU AMD XDNA 2 (Ryzen AI Max / Strix Halo) con el runtime 1bit engine; no es portable a CUDA, ROCm genérico ni CPU.
- Formato propietario: Q4NX no es un formato estándar (no es GGUF ni safetensors); requiere herramientas del proyecto 1bit y kernels compilados por separado, que no están incluidos en el repositorio.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de una cuantización de 4 bits sin validación publicada, el riesgo no puede acotarse.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe de esta conversión.
- Longitud de contexto: no disponible; no se especifica si la cuantización altera la ventana efectiva del modelo base.
- Tool calling y capacidades de agente: no documentadas para este contenedor.
- Licencia: Apache-2.0 permite uso comercial, pero las condiciones de los kernels de terceros (OpenFlowLM-Next, MIT; FastFlowLM) deben verificarse por separado si se redistribuye el runtime.
- Madurez: el repositorio tiene 107 descargas y 0 likes; es un contenedor reciente y de un único mantenedor, sin validación comunitaria amplia.
- La comprobación de decodificación frente a fp64 y la respuesta correcta a "capital de Francia" demuestran que el modelo funciona, no su fidelidad respecto al original, tal como advierte el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.6-35B-A3B-NPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Empaquetado Q4NX de origen: https://huggingface.co/FastFlowLM/Qwen3.6-35B-A3B-NPU2
- Motor 1bit: https://1bit.gg
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Kernels abiertos: https://github.com/bong-water-water-bong/OpenFlowLM-Next
- Familia de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada de la familia: https://huggingface.co/1bit-MONSTER#start-here
