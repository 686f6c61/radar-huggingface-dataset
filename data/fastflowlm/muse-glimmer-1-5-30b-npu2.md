# FastFlowLM/Muse-Glimmer-1.5-30B-NPU2

## Resumen

Muse-Glimmer-1.5-30B-NPU2 es un paquete de pesos cuantizados del modelo multimodal Muse Glimmer 1.5 de Meta, adaptado por FastFlowLM para ejecutarse sobre la NPU AMD Ryzen AI (arquitectura XDNA 2) mediante el runtime FastFlowLM (`flm`). El modelo base es un vision-language model denso de 30.000 millones de parametros con 52 capas de decodificador, atencion por ventana deslizante (ventana de 2.048 tokens, tres capas deslizantes por cada capa de atencion completa) y un codificador de vision de 50 capas para imagenes y video.

La relevancia de esta publicacion es de despliegue: Meta entreno el modelo con quantization-aware training para pesos de 4 bits y FastFlowLM reempaqueta esos pesos Q4_K en su formato propietario `q4nx` sin recuantizar, de modo que el modelo corre en inferencia local sobre hardware de consumo AMD Ryzen AI MAX+ PRO 395 con 128 GB de DRAM. El contexto por defecto es de 32.768 tokens, el modelo razona siempre antes de responder (con nivel de esfuerzo seleccionable) y soporta tool calling.

Los ficheros solo son cargables por FastFlowLM (version >= v1.0.17) y no por otros runtimes como llama.cpp, vLLM u Ollama, lo que limita su portabilidad pero habilita inferencia multimodal privada en un SoC sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decodificador de 52 capas con atencion hibrida: ventana deslizante de 2.048 tokens y atencion completa; codificador de vision de 50 capas) |
| Parametros totales | 30.000 millones (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (por defecto) |
| Tipos de cuantizacion | Q4_K (pesos del decodificador, embedding y cabeza de salida), F32 en normalizaciones, BF16 en codificador de vision y proyector |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta, `USAGE_POLICY.md`) |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM); no cargable por otros runtimes |

Datos adicionales de arquitectura: hidden size 6.656, 32 cabezas de query y 2 cabezas key-value, vocabulario de 202.048 tokens. Tamano del repositorio: 21,9 GB (`model.q4nx` de 18,0 GB y `vision_weight.q4nx` de 3,8 GB).

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30.000 millones de parametros con un decodificador de 52 capas que alterna atencion completa con atencion de ventana deslizante (ventana de 2.048 tokens, tres capas deslizantes por cada capa completa), una configuracion orientada a reducir el coste de atencion en contextos largos manteniendo capacidad de recuperacion global. Incorpora un codificador de vision de 50 capas y un proyector que mapea las representaciones visuales al espacio del decodificador, lo que permite entrada de texto, imagenes y video con salida de texto.

Meta entreno el modelo con quantization-aware training especificamente para pesos de 4 bits y publico los pesos como Q4_K. FastFlowLM reempaqueta esos pesos para la NPU sin recuantizar, por lo que no se aplica importance matrix en el proceso de conversion. El modelo base esta disponible en formato GGUF (`meta-models/Muse-Glimmer-1.5-30B-GGUF`, revision `916bf4e6`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento obligatorio previo a la respuesta y nivel de esfuerzo configurable (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh).
- Entrada multimodal: texto, imagenes y video; salida exclusivamente de texto.
- Tool calling / function calling.
- Razonamiento multi-paso y uso en flujos de agente, segun la model card.
- Comprension de imagenes y video: una imagen de 1.024 tokens anade unos 3,9 s al tiempo hasta el primer token; un video de 20 fotogramas (1.080 tokens) unos 10,2 s.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local multimodal en un portatil o mini-PC con Ryzen AI: el modelo procesa texto, imagenes y video sin salida a la nube, lo que resulta adecuado para entornos con requisitos de privacidad y para hardware sin GPU dedicada.
- Analisis de documentos escaneados y capturas: con 32.768 tokens de contexto y codificador de vision, puede extraer informacion de facturas, formularios o pantallazos en un flujo conversacional multi-turno.
- Revision de video corto: el soporte de video con 20 fotogramas por consulta permite tareas de descripcion, resumen o deteccion de eventos en clips breves, con un coste de prefill de unos 10,2 s.
- Agentes con tool calling en local: el modelo puede invocar funciones y encadenar razonamiento multi-paso, util para automatizacion de escritorio o asistentes que consultan APIs locales.
- Generacion y revision de codigo asistida: el nivel de razonamiento configurable y el soporte de tool calling permiten integrarlo en editores o scripts que ejecutan pruebas y leen resultados.
- Atencion al cliente con contexto largo: la ventana de 32.768 tokens admite historiales extensos y documentos de referencia adjuntos en una misma conversacion.
- Prototipado de investigacion en IA multimodal sobre NPU: el paquete ofrece una referencia de cuantizacion Q4_K con metricas de fidelidad frente a BF16 (KL 0,0238, top-1 95,1 %) para estudiar el impacto de la cuantizacion en hardware XDNA 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Familia de tarea | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 512 | 0,0482 | 92,8 % |
| chat | 325 | 0,0189 | 94,8 % |
| reason | 1.612 | 0,0150 | 96,1 % |
| code | 384 | 0,0218 | 96,4 % |
| tools | 87 | 0,0179 | 95,4 % |
| long | 192 | 0,0359 | 93,2 % |
| vision | 320 | 0,0350 | 95,3 % |
| multi | 220 | 0,0179 | 92,7 % |
| **Total** | **3.652** | **0,0238** | **95,1 %** |

Los pesos Q4_K originales de Meta en CPU alcanzan KL 0,0218 y top-1 95,3 % frente a BF16, por lo que la NPU anade 0,0020 de KL.

Rendimiento medido en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB de DRAM), Ubuntu 24.04, FLM v1.0.17, modo Performance, media de 3 ejecuciones:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 303 | 347 | 419 | 398 | 382 | 351 |
| Decode (tokens/s) | 3,6 | 3,5 | 3,5 | 3,5 | 3,4 | 3,3 |

## Requisitos de hardware

- VRAM/DRAM estimada: los pesos ocupan 21,9 GB en disco (18,0 GB del decodificador y 3,8 GB del codificador de vision); se recomienda al menos 32 GB de memoria unificada, y la referencia medida usa 128 GB de DRAM.
- Hardware objetivo: NPU AMD Ryzen AI con arquitectura XDNA 2, en concreto Ryzen AI MAX+ PRO 395 (Strix Halo).
- No cabe en GPU consumer NVIDIA ni en GPUs dedicadas: los ficheros `q4nx` solo se ejecutan en la NPU mediante FastFlowLM.
- Opciones de despliegue: exclusivamente FastFlowLM (FLM) version >= v1.0.17, con los comandos `flm run muse-glimmer1.5:30b` o `flm serve muse-glimmer1.5:30b`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 3,3 a 3,6 tokens/s y prefill de 303 a 419 tokens/s segun contexto; una imagen de 1.024 tokens anade unos 3,9 s al tiempo hasta el primer token y un video de 20 fotogramas unos 10,2 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. La unica alternativa directamente comparable es el modelo base sin empaquetar para NPU, `meta-models/Muse-Glimmer-1.5-30B-GGUF`, del que este paquete deriva:

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NPU2 | 30B denso | 32.768 | `q4nx` | FastFlowLM (NPU AMD) | Apache 2.0 |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso | No disponible | GGUF | Runtimes GGUF | Apache 2.0 |

## Limitaciones y advertencias

- Portabilidad nula: los ficheros `q4nx` no son cargables por otros runtimes; el modelo queda atado a FastFlowLM y a hardware AMD Ryzen AI XDNA 2.
- Requiere FLM >= v1.0.17; versiones anteriores no soportan el modelo.
- El modelo razona siempre antes de responder, lo que incrementa la latencia y el consumo de tokens de salida; el nivel por defecto es xhigh.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera del ingles.
- La licencia Apache 2.0 se acompania de la politica de uso de Meta (`USAGE_POLICY.md`), que enumera usos prohibidos; aunque no fija limites de ingresos ni de usuarios, conviene revisarla antes de uso comercial.
- No se detallan sesgos conocidos ni datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- El throughput de decodificacion (3,3-3,6 tokens/s) es bajo para aplicaciones interactivas exigentes.
- La fidelidad de la cuantizacion es menor en las familias `sweep` (KL 0,0482) y `long` (KL 0,0359), por lo que las tareas de contexto largo y barrido son las mas sensibles a la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Muse-Glimmer-1.5-30B-NPU2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Releases de FastFlowLM: https://github.com/ROCm/FastFlowLM/releases
- Web de FastFlowLM: https://fastflowlm.com/
- Documentacion de FastFlowLM: https://fastflowlm.com/docs/
- Guia del modelo: https://fastflowlm.com/docs/models/muse-glimmer1.5/
- Benchmarks del modelo: https://fastflowlm.com/docs/benchmarks/muse-glimmer1.5_results/
- Articulo externo sobre FastFlowLM: https://lecompute.fr/edge-ai/fastflowlm-amd-npu-ryzen-ai/
