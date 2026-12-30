# kweiza/cohere-transcribe-2.0-encoder-w8-sm8850

## Resumen

kweiza/cohere-transcribe-2.0-encoder-w8-sm8850 es una conversion no oficial del encoder del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0, compilada como binarios de contexto Qualcomm QNN para la NPU Hexagon (HTP v81) del Snapdragon 8 Elite Gen 5 (SM8850) en Android. El paquete contiene unicamente el encoder: el decoder debe ejecutarse en otro sitio, por ejemplo en la CPU, por lo que no transcribe por si solo.

El encoder se ha dividido en 8 particiones de 6 bloques cada una, y los pesos de las operaciones MatMul se cuantizaron a 8 bits simetricos en grupos de 32, manteniendo el calculo en FP16 y sin cuantizar las activaciones. La ventana de entrada es fija de 35 segundos. El bundle ocupa 2.347.277.385 bytes (aproximadamente 2,3 GB) y se distribuye como un unico fichero .bin con un manifest.json que indica nombre, offset, tamano y SHA-256 de cada uno de los 16 ficheros internos (8 pares partN_ctx.onnx y partN_ctx_qnn.bin).

Es relevante porque permite ejecutar el encoder de un modelo ASR de Cohere sobre hardware movil Qualcomm sin GPU dedicada, algo interesante para desarrolladores que quieran desplegar transcripcion en dispositivos Snapdragon. No obstante, el autor advierte de que no se ha medido en ningun telefono SM8850 real, por lo que velocidad, memoria, temperatura y precision de transcripcion son desconocidas. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer compilado a QNN context binaries (HTP v81, Hexagon NPU); decoder excluido |
| Parametros totales | no disponible (el bundle pesa 2,3 GB, pero no se indica el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada fija de 35 segundos de audio |
| Tipos de cuantizacion | pesos MatMul en 8 bits simetricos por grupos de 32; computo en FP16; activaciones sin cuantizar |
| Idiomas soportados | ko (coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | bundle .bin con 16 ficheros ONNX + binarios QNN (EPContext), mas manifest.json |

## Arquitectura y entrenamiento

Se trata de una conversion del encoder de CohereLabs/cohere-transcribe-2.0 (revision base `e7a14c47621a0b2f905fe22e42f601ac0e218201`). El encoder original se ha particionado en 8 segmentos de 6 bloques, y sus pesos de MatMul se han cuantizado a enteros simetricos de 8 bits en grupos de 32 para reducir el tamano y adaptarse a la NPU Hexagon. El calculo permanece en FP16 y las activaciones no se cuantizan. Los binarios se compilaron con QNN SDK 2.53.0 y no se incluye ninguna libreria de Qualcomm en el repositorio.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni si el modelo base utilizo RLHF o DPO. El autor tampoco publica detalles sobre innovaciones tecnicas adicionales del encoder. La unica innovacion atribuible a esta conversion es el particionado y la cuantizacion para ejecucion en NPU movil.

## Capacidades

- Procesa audio en formato de ventana fija de 35 segundos como encoder de un sistema ASR.
- No transcribe de forma autonoma: requiere un decoder externo (por ejemplo, en CPU) para generar texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Uso monilingue: coreano (ko), segun la model card.
- Sin modo thinking, sin vision, sin audio embebido ni otras capacidades especiales declaradas.
- Requiere ejecucion en NPU SM8850 (HTP v81) mediante ONNX Runtime con QNN Execution Provider.

## Casos de uso

- Transcripcion en dispositivo Android de audio coreano: el encoder se ejecuta en la NPU Hexagon del Snapdragon 8 Elite Gen 5 y el decoder en CPU, permitiendo ASR local sin conexion en segmentos de 35 segundos.
- Integracion en aplicaciones moviles de notas de voz: se usaria como primera etapa del pipeline ASR para procesar grabaciones segmentadas y reducir el consumo energetico respecto a ejecucion en CPU.
- Investigacion sobre cuantizacion de encoders ASR: sirve como referencia practica de cuantizacion w8 por grupos de 32 con calculo FP16 para NPU Qualcomm.
- Evaluacion de interoperabilidad ONNX Runtime + QNN EP: permite probar la carga de modelos EPContext y su particionado en multiples binarios en cadenas de despliegue.
- Prototipado de asistentes de voz en coreano: puede combinarse con un decoder ligeros para pruebas de concepto en hardware Qualcomm.
- Benchmarking de despliegue movil: permite comprobar si el encoder cabe y funciona en el chip objetivo antes de optimizar una aplicacion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta velocidad, memoria, temperatura ni precision de transcripcion en dispositivo SM8850 real. En el simulador HTP x86 de QNN SDK 2.53.0 se comparo una entrada sintetica de 3 segundos y dio salida byte a byte identica al build de SM8650, pero se advierte de que el simulador no informa sobre velocidad y puede no reproducir el redondeo del chip real.

## Requisitos de hardware

- NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850). Los binarios de contexto estan ligados al chip para el que se compilaron.
- No se ha medido en ningun telefono SM8850; VRAM/RAM exacta, latencia y throughput son desconocidos.
- Bundle de 2,3 GB de espacio de almacenamiento para los 16 ficheros internos.
- Ejecucion via ONNX Runtime con QNN Execution Provider; el decoder debe ejecutarse en CPU o en otro dispositivo.
- No cabe en GPU de consumo estandar como RTX 4090 porque esta compilado exclusivamente para la NPU SM8850; no se ofrece una version PPU segun el repositorio.
- No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; solo ONNX Runtime con QNN EP.

## Comparativa con modelos similares

| Modelo | Enfoque | Hardware | Contexto | Licencia |
|---|---|---|---|---|
| kweiza/cohere-transcribe-2.0-encoder-w8-sm8850 | Encoder ASR cuantizado w8 para NPU SM8850 | Snapdragon 8 Elite Gen 5 | 35 s fijos | Apache-2.0 |
| kweiza/cohere-transcribe-2.0-encoder-w8-sm8650 | Encoder ASR cuantizado w8 para NPU SM8650 | Snapdragon 8 Gen 3 (Galaxy S24 Ultra) | no disponible | Apache-2.0 |
| CohereLabs/cohere-transcribe-2.0 | Modelo ASR completo base | GPU/CPU general | no disponible | Apache-2.0 |

No se han proporcionado datos de rendimiento comparativos entre estos modelos, por lo que la comparativa se limita a plataforma y disponibilidad.

## Limitaciones y advertencias

- Solo contiene el encoder; la transcripcion completa no es posible sin un decoder externo.
- Los binarios QNN context estan atados al chip SM8850; no se ejecutaran en otros SoC, aunque sean Snapdragon.
- No se ha validado en un dispositivo SM8850 real; precision y rendimiento en produccion son desconocidos.
- La cuantizacion w8 puede introducir degradacion de precision frente al modelo base en FP16.
- No se incluyen librerias de Qualcomm; el usuario debe proporcionar el entorno QNN adecuado.
- El modelo solo declara soporte para coreano (no se detallan sesgos conocidos ni riesgo de alucinacion en la model card).
- Es una conversion no oficial, no avalada por Cohere ni Qualcomm.
- La licencia es Apache-2.0, por lo que el uso comercial esta permitido bajo los terminos de dicha licencia, aunque el comportamiento en produccion no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kweiza/cohere-transcribe-2.0-encoder-w8-sm8850
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Build para SM8650: https://huggingface.co/kweiza/cohere-transcribe-2.0-encoder-w8-sm8650
- QNN SDK de Qualcomm: no disponible en la informacion proporcionada
- Repositorio de ONNX Runtime (QNN EP): no disponible en la informacion proporcionada
