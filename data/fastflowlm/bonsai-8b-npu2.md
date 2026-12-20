# FastFlowLM/Bonsai-8B-NPU2

## Resumen

Bonsai-8B-NPU2 es un paquete de pesos del modelo Bonsai-8B de Prism ML, preparado por FastFlowLM para ejecutarse en la NPU XDNA2 de los PC con AMD Ryzen AI mediante el runtime FastFlowLM (FLM). Bonsai-8B es la arquitectura Qwen3-8B con todos sus pesos cuantizados a 1 bit (embeddings, atencion, MLP y cabeza de salida), lo que reduce el paquete a 1,17 GB y el uso de memoria a unos 6 GB con el contexto por defecto.

El modelo resuelve el despliegue de un LLM de 8B en hardware de consumo sin GPU dedicada: aprovecha la NPU integrada en los Ryzen AI para ejecutar la inferencia de forma local. Es relevante porque demuestra que una cuantizacion extrema a 1 bit (formato Q1_0, 1,125 bits por peso) puede mantener la fidelidad de la distribucion de salida frente a los pesos BF16 sin desempaquetar (divergencia KL media de 0,00084 y coincidencia del token mas probable en el 99,06 % de las posiciones).

La ficha se centra en el paquete para NPU; los resultados de calidad propios del modelo deben consultarse en la model card de origen (prism-ml/Bonsai-8B-gguf) y en el whitepaper de Prism ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-8B (36 capas, hidden size 4096, GQA 32/8) |
| Parametros totales | 8B (arquitectura Qwen3-8B; el paquete pesa 1,17 GB en 1 bit) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16k tokens por defecto, hasta 64k |
| Tipos de cuantizacion | Q1_0 (1,125 bits por peso: 1 bit de signo por peso y 1 escala FP16 cada 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de FastFlowLM, convertido desde el GGUF Q1_0 de origen (prism-ml/Bonsai-8B-gguf) |

Otros datos del paquete: tamano del repo 1,2 GB, libreria `fastflowlm`, pipeline `text-generation`, requiere FastFlowLM v1.0.17 o superior y una NPU XDNA2. Valores de muestreo por defecto: temperatura 0,5, top-k 20, top-p 0,85.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 36 capas con hidden size 4096 y atencion de consultas agrupadas (GQA) con 32 cabezas de consulta y 8 de clave/valor. Sobre esa arquitectura, Prism ML aplica una cuantizacion end-to-end a 1 bit: todos los pesos (embeddings, atencion, MLP y cabeza de salida) se almacenan con un bit de signo y una escala FP16 cada 128 pesos. El paquete de FastFlowLM convierte esos pesos Q1_0 al formato de FLM sin modificarlos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en la informacion proporcionada. En cuanto a innovaciones, la cuantizacion a 1 bit mantiene la fidelidad frente a los pesos BF16 sin desempaquetar (prism-ml/Bonsai-8B-unpacked): sobre 51 prompts de prueba en 7 grupos (chat, razonamiento, codigo, uso de herramientas y contexto largo), la divergencia KL media de la distribucion del siguiente token es 0,00084 y el token mas probable coincide en el 99,06 % de las posiciones. El modo de razonamiento (thinking) esta desactivado: la plantilla de chat siempre lo apaga.

## Capacidades

- Generacion de texto y conversacion multi-turno en un contexto de 16k tokens ampliable a 64k.
- Razonamiento y codigo, heredados de la arquitectura Qwen3-8B.
- Soporte de tool calling / function calling.
- Modo de razonamiento (etiquetas think) desactivado de forma fija en la plantilla de chat de este paquete.
- Ejecucion en la NPU XDNA2 de Ryzen AI: los prompts de hasta 16k tokens se procesan integramente en la NPU; por encima de 16k, la atencion de los tokens adicionales se ejecuta en CPU en esta version.
- Servidor compatible con la API de OpenAI mediante `flm serve bonsai:8b`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente local en portatiles Ryzen AI: ejecutar un LLM de 8B en la NPU sin GPU dedicada, con unos 6 GB de memoria a contexto por defecto, ideal para entornos sin conexion o con requisitos de privacidad.
- Atencion al cliente automatizada: conversaciones multi-turno con hasta 16k tokens de contexto ejecutadas integramente en la NPU, con prefill de 988 a 1.613 tok/s segun el contexto.
- Generacion de codigo asistida en local: el soporte de tool calling permite integrar el modelo en flujos de edicion de codigo y llamadas a herramientas desde un servidor compatible con OpenAI (`flm serve`).
- Agentes y razonamiento multi-paso: el tool calling y la ventana de 16k-64k permiten cadenas de llamadas a funciones, aunque conviene limitar los prompts largos porque el decode cae a 16,3 tok/s a 16k tokens.
- Clasificacion y extraccion de informacion en documentos: prompts de hasta 16k tokens con prefill rapido (1.547 tok/s a 1k) y baja huella de memoria.
- Prototipado de aplicaciones de IA en el borde (edge): validar pipelines de generacion de texto en hardware de consumo antes de desplegar en servidores.
- Resumen de documentos largos: usando la extension hasta 64k tokens, teniendo en cuenta que la atencion por encima de 16k se ejecuta en CPU y aumenta el tiempo hasta el primer token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a la card de origen y al whitepaper de Prism ML para los resultados de calidad del modelo.

Si se publican datos de rendimiento del paquete en una NPU Strix Halo (portatil, Ubuntu 24.04, XRT, perfil de energia equilibrado) con `flm bench bonsai:8b -c 16384`:

| Contexto | Tiempo hasta el primer token | Prefill | Decode |
|---|---|---|---|
| 1k | 0,63 s | 1.547 tok/s | 33,5 tok/s |
| 2k | 1,21 s | 1.613 tok/s | 31,3 tok/s |
| 4k | 2,62 s | 1.482 tok/s | 27,8 tok/s |
| 8k | 6,08 s | 1.276 tok/s | 22,6 tok/s |
| 16k | 15,69 s | 988 tok/s | 16,3 tok/s |

Datos de fidelidad frente a BF16 sin desempaquetar: divergencia KL media de 0,00084 y coincidencia del token mas probable del 99,06 % en 51 prompts de prueba.

## Requisitos de hardware

- NPU XDNA2 integrada en PC con AMD Ryzen AI; el paquete no esta pensado para GPU dedicada.
- Memoria: aproximadamente 6 GB con el contexto por defecto (16k tokens).
- Tamano del paquete en disco: 1,17 GB (repo de 1,2 GB).
- Runtime: FastFlowLM v1.0.17 o superior.
- Despliegue: `flm run bonsai:8b` para uso interactivo y `flm serve bonsai:8b` para servidor compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks (33,5 tok/s de decode a 1k de contexto; 16,3 tok/s a 16k).
- Prompts de mas de 16k tokens: la atencion adicional se ejecuta en CPU, lo que penaliza el tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (mismo tamano o misma tarea) para construir una comparativa fiable. Como referencia estructural, el modelo base es Qwen3-8B (Apache 2.0) y el paquete deriva del GGUF Q1_0 de prism-ml/Bonsai-8B-gguf; no se han encontrado cifras de rendimiento de alternativas en la busqueda web.

## Limitaciones y advertencias

- Cuantizacion a 1 bit: aunque la fidelidad frente a BF16 es alta (KL 0,00084), existe una perdida residual frente a los pesos completos; los resultados de calidad del modelo deben validarse en la tarea concreta.
- Contexto largo lento: por encima de 16k tokens la atencion se ejecuta en CPU en esta version, con un aumento notable del tiempo hasta el primer token.
- Modo thinking desactivado de forma fija: la plantilla de chat siempre lo apaga, por lo que no se puede activar el razonamiento extendido.
- Dependencia de hardware: requiere una NPU XDNA2 y FastFlowLM v1.0.17 o superior; no es portable a otros runtimes ni a GPU sin conversion adicional.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este paquete.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE.txt` del repositorio y respetar la licencia de Qwen3-8B (Alibaba Cloud, Apache 2.0) de la que deriva.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/FastFlowLM/Bonsai-8B-NPU2
- Modelo de origen (GGUF): https://huggingface.co/prism-ml/Bonsai-8B-gguf
- Pesos BF16 sin desempaquetar: https://huggingface.co/prism-ml/Bonsai-8B-unpacked
- Web de Prism ML: https://prismml.com
- Whitepaper de 1-bit Bonsai 8B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/1-bit-bonsai-8b-whitepaper.pdf
- Web de FastFlowLM: https://fastflowlm.com/
- Documentacion de FastFlowLM: https://fastflowlm.com/docs/
- Repositorio GitHub de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Releases de FastFlowLM: https://github.com/ROCm/FastFlowLM/releases
- Licencia de Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Articulo de terceros sobre FastFlowLM: https://lecompute.fr/edge-ai/fastflowlm-amd-npu-ryzen-ai/
