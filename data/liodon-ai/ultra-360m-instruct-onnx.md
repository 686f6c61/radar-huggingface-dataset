# liodon-ai/Ultra-360M-Instruct-ONNX

## Resumen

Ultra-360M-Instruct-ONNX es la exportación a formato ONNX del modelo ultra-labs/Ultra-360M-Instruct, un modelo de lenguaje de tipo instructivo con aproximadamente 360 millones de parámetros. La conversión la ha realizado Liodon AI mediante la herramienta optimum de Hugging Face, con la tarea `text-generation-with-past`, lo que significa que el grafo ONNX expone entradas y salidas de past-key-value para permitir decodificación autorregresiva con caché KV. El resultado es un paquete listo para ejecutarse con onnxruntime sin necesidad de PyTorch en producción.

El modelo base es un transformer decoder-only de pequeño tamaño (360M), orientado a generación de texto y conversación. Al estar cuantizado y exportado a ONNX, su principal atractivo es el despliegue ligero: el fichero INT8 dinámico ocupa solo 0,41 GB, lo que permite ejecutarlo en CPU y en hardware de gama baja. Esto lo hace relevante para escenarios de inferencia en el borde, prototipos rápidos y entornos donde no hay GPU disponible.

La ficha se centra en la versión ONNX publicada por Liodon AI, que incluye tres variantes de pesos (FP32, FP16 e INT8 dinámico) y un total de 2,9 GB en el repositorio. No se dispone de información publicada sobre el dataset de entrenamiento, los idiomas soportados ni los resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun el tag `llama`) |
| Parametros totales | Aproximadamente 360M (deducido del nombre; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (1,64 GB), FP16 (0,88 GB), INT8 dinamico weight-only sin calibracion (0,41 GB) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base; consultar terminos) |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama, segun el tag `llama` del repositorio. La exportacion ONNX se ha realizado con optimum (`optimum.exporters.onnx.main_export`) usando la tarea `text-generation-with-past`, de modo que el grafo incluye entradas y salidas de past-key-value para la decodificacion autorregresiva con cache KV. Esto permite reutilizar el estado de atencion entre pasos y reduce el coste computacional por token generado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning en el modelo base. La model card de la exportacion no detalla estos aspectos y solo referencia el modelo original ultra-labs/Ultra-360M-Instruct. La innovacion tecnica destacable de esta version es la propia exportacion ONNX con soporte de cache KV y la cuantizacion dinamica INT8 sin calibracion, que reduce el peso a 0,41 GB manteniendo la compatibilidad con onnxruntime.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation` y tag `conversational`).
- Ejecucion en onnxruntime con proveedores de CPU y GPU (FP16 para execution providers de GPU).
- Decodificacion autorregresiva con cache KV gracias a la tarea `text-generation-with-past`.
- Cuantizacion INT8 dinamica para inferencia en CPU con menor huella de memoria.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en el borde y dispositivos sin GPU: el fichero INT8 de 0,41 GB puede ejecutarse con onnxruntime en CPU, lo que permite desplegar generacion de texto en portatiles, mini-PC o entornos embebidos con recursos limitados.
- Prototipado rapido de asistentes conversacionales: al cargarse con `ORTModelForCausalLM` de optimum, se integra en pocas lineas en un pipeline de transformers para validar ideas de chatbot antes de escalar a modelos mayores.
- Servicios de generacion de texto de bajo coste: la variante FP16 de 0,88 GB permite ejecutar en GPU de gama media con execution providers de onnxruntime, reduciendo el coste por token frente a modelos de mayor tamano.
- Despliegue en entornos con restricciones de dependencias: al ser ONNX puro, se evita la dependencia de PyTorch en produccion, lo que simplifica la imagen de contenedor y reduce el tamano del runtime.
- Generacion de texto offline en aplicaciones de escritorio: la cuantizacion INT8 y el bajo peso permiten empaquetar el modelo dentro de una aplicacion local para tareas de autocompletado o redaccion asistida sin conexion.
- Pruebas de integracion en pipelines de CI/CD: el modelo pequeno y el formato ONNX facilitan tests automatizados de inferencia con tiempos de ejecucion cortos y sin necesidad de hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para la variante INT8, 1 GB para FP16 y 1,8 GB para FP32, sin contar el overhead del runtime y la cache KV.
- GPU recomendadas: cualquier GPU con soporte de onnxruntime (CUDA o TensorRT); para FP16 se recomienda al menos una GPU con 2 GB de VRAM. No se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo moderna (GTX 1050 en adelante) e incluso en CPU para la variante INT8.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider, CUDAExecutionProvider, TensorRTExecutionProvider), optimum con `ORTModelForCausalLM`, y transformers con `AutoTokenizer` para el tokenizador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultra-360M-Instruct-ONNX (este) | ~360M | No disponible | ONNX (FP32/FP16/INT8) | other | Hugging Face |
| ultra-labs/Ultra-360M-Instruct | ~360M | No disponible | safetensors (presumible) | other | Hugging Face |
| Modelos Llama de ~360M de la misma familia | ~360M | No disponible | safetensors, GGUF | variable | Hugging Face |

No se dispone de datos de rendimiento comparado con alternativas en la informacion proporcionada. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El modelo base tiene solo ~360M de parametros, por lo que su capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es limitada en comparacion con modelos de mayor tamano.
- Riesgo elevado de alucinacion en tareas que requieren conocimiento factual preciso.
- No se documentan los sesgos del modelo base ni la composicion de su dataset de entrenamiento.
- La licencia es "other": es imprescindible revisar los terminos del modelo base ultra-labs/Ultra-360M-Instruct antes de cualquier uso comercial.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles (si el modelo base esta centrado en ingles) puede ser deficiente.
- La cuantizacion INT8 dinamica sin calibracion puede degradar la calidad de las respuestas frente a FP16 o FP32; conviene validar la variante elegida en el caso de uso concreto.
- La exportacion ONNX requiere gestionar manualmente las entradas de past-key-value si no se usa el wrapper de optimum; un uso incorrecto del cache KV puede producir resultados erroneos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Ultra-360M-Instruct-ONNX
- Modelo base: https://huggingface.co/ultra-labs/Ultra-360M-Instruct
- Perfil del autor: https://huggingface.co/liodon-ai
- Herramienta de exportacion optimum: https://github.com/huggingface/optimum
