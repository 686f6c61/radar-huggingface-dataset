# Maximilian228/Geode-Ternary-Bonsai-2-4B

## Resumen

Geode-Ternary-Bonsai-2-4B es un paquete de pesos empaquetado por Maximilian228 para Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono, sin nube ni cuenta de usuario. El modelo subyacente es Ternary Bonsai 2 4B de PrismML, una derivación de Qwen/Qwen3.5-4B en la que todos los pesos lineales se han ternarizado (cada peso vale -1, 0 o +1 multiplicado por una escala compartida por grupo de 64), lo que comprime un modelo de 4B parámetros hasta unos 1,3 GB de pesos.

La arquitectura conserva el diseño híbrido de Qwen3.5, combinando capas Gated DeltaNet (atención lineal con estado recurrente) y capas de atención clásica, además de un codificador visual que permite entrada image-text-to-text. PrismML añade una capa MTP (multi-token prediction) que actúa como borrador especulativo del siguiente token, y Geode la aprovecha para acelerar la decodificación en el NPU Hexagon de Qualcomm.

El paquete es relevante porque demuestra inferencia ternaria real en hardware móvil de consumo: en un Snapdragon 8 Elite alcanza 244-321 tokens/s de prompt y 25-42 tokens/s de generación, con un consumo de memoria de unos 2,4 GB. No es un GGUF estándar ni carga en otros runtimes: usa el formato propio de Geode (`geode.json`), lo que limita su uso fuera de esa aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención, con codificador visual y capa MTP |
| Parametros totales | 4B (modelo base Qwen3.5-4B); el campo safetensors del repo indica 33.280, dato no representativo del modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ternarios (2 bits por peso, escala fp16 por grupo de 64); capa MTP en 8 bits; codificador visual en 8 bits (y variante GPTQ posterior) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de Geode (`geode.json` + tensores), no GGUF; el origen es un GGUF de prism-ml |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer híbrido que intercala capas Gated DeltaNet (atención lineal con decaimiento controlado por compuerta, coste lineal en longitud de secuencia) con capas de atención completa. PrismML ternariza los pesos lineales: cada valor se restringe a {-1, 0, +1} y se multiplica por una escala fp16 compartida por cada grupo de 64 pesos. Las entradas se rotan con una transformada de Hadamard antes de la multiplicación, técnica que reduce el error de cuantización extrema. El resultado ocupa 1,26 GiB para el modelo de lenguaje, más 0,34 GiB para el codificador visual.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO específicas para la versión ternaria. La model card indica que el codificador visual BF16 de PrismML es idéntico bit a bit al de Qwen3.5, y que en la requantización del 2 de diciembre de 2026 se cuantizó mediante GPTQ desde esos pesos BF16, reduciendo el error relativo de salida de 0,0458 a 0,0158 sobre 24 imágenes de validación. La capa MTP se conserva en 8 bits para generar borradores de tokens que luego se verifican.

## Capacidades

- Generación de texto y razonamiento en inglés y otros idiomas heredados de Qwen3.5 (no se enumeran oficialmente).
- Comprensión de imágenes mediante el codificador visual opcional (pipeline image-text-to-text).
- Decodificación especulativa con la capa MTP: genera borradores de varios tokens y los verifica, acelerando la respuesta.
- Ejecución íntegra en dispositivo (on-device) sin conexión de red.
- Inferencia híbrida NPU/CPU: el Hexagon lee el prompt y el procesador escribe la respuesta.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Análisis de fotos sin conexión: el codificador visual opcional permite describir o extraer información de imágenes capturadas con la cámara del teléfono, sin enviar datos a ningún servidor.
- Asistente personal privado: conversaciones multi-turno en el dispositivo para redactar textos, resumir notas o responder dudas, con la garantía de que ningún dato sale del terminal.
- Traducción y reescritura en movilidad: útil en viajes o entornos sin cobertura, donde la latencia de red no es una opción.
- Accesibilidad: descripción de imágenes para personas con discapacidad visual mediante el codificador visual, ejecutándose localmente.
- Procesamiento de documentos sensibles: resúmenes o extracción de información de capturas y fotos de documentos sin cumplimiento de terceros.
- Demostración e investigación en cuantización ternaria: permite medir el comportamiento real de pesos de 2 bits en hardware móvil y comparar con la versión GGUF en CPU.
- Prototipado de aplicaciones Android con IA local: integración mediante el formato Geode para validar experiencias de usuario antes de invertir en infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Divergencia KL vs. llama.cpp con GGUF de PrismML (código, texto inglés) | 0,00002 / 0,00016 |
| Coincidencia del token superior | 100 % |
| Prompt en Snapdragon 8 Elite (NPU), sin MTP | 244-321 tokens/s |
| Respuesta en Snapdragon 8 Elite, sin MTP | 25-32 tokens/s |
| Prompt con borradores MTP | 211-305 tokens/s |
| Respuesta con borradores MTP | 27-42 tokens/s |
| Memoria en ejecución | ~2,4 GB |
| Error relativo del codificador visual (GPTQ vs. BF16) | 0,0158 |

## Requisitos de hardware

- Teléfono Android 11 o superior con procesador ARM de 64 bits y instrucciones de producto escalar (ARMv8.2).
- Mínimo 6 GB de RAM recomendados para el paquete T2 completo (1,7 GB en disco).
- Memoria en ejecución: unos 2,4 GB, incluida la copia de pesos en el NPU.
- Aceleración: NPU Hexagon de Qualcomm (medido en Snapdragon 8 Elite); el resto del procesamiento recae en la CPU.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato es exclusivo de Geode.
- Latencia y throughput medidos solo en Snapdragon 8 Elite; el resto de teléfonos se consulta en la tabla pública de Geode, que aún no incluye este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-Ternary-Bonsai-2-4B | 4B | no disponible | Ternaria 2 bits + MTP 8 bits | Apache-2.0 | Solo app Geode (Android) |
| prism-ml/Ternary-Bonsai-2-4B-gguf | 4B | no disponible | Ternaria en GGUF | Apache-2.0 | GGUF, ejecutable en llama.cpp |
| Qwen/Qwen3.5-4B | 4B | no disponible | BF16/FP16 original | Apache-2.0 | Hugging Face, múltiples runtimes |
| Qwen3.5-2B (referencia en tabla de Geode) | 2B | no disponible | Diversas | Apache-2.0 | Múltiples runtimes |

La diferencia clave frente al GGUF de PrismML es el empaquetado para Geode y la capa MTP optimizada para NPU; frente a Qwen3.5-4B original, la ternarización reduce el tamaño a un tercio a costa de precisión, con divergencia KL mínima según el autor.

## Limitaciones y advertencias

- El formato es propietario de Geode: no se puede cargar en llama.cpp, vLLM, Ollama ni otros runtimes, lo que limita su portabilidad.
- Solo funciona en Android 11+ con ARMv8.2; no hay soporte para iOS, escritorio ni servidores.
- La cuantización ternaria introduce pérdida de precisión; aunque la divergencia KL reportada es baja, tareas de razonamiento complejo o código pueden degradarse frente al modelo BF16.
- No se documentan sesgos conocidos ni evaluación de alucinación; al ser una derivación de Qwen3.5, hereda los sesgos de ese modelo sin análisis específico.
- La lista de idiomas no está publicada; no se garantiza un rendimiento multilingüe más allá del inglés.
- El codificador visual es opcional y consume 0,34 GiB adicionales; desactivado no usa memoria, pero sin él se pierde la capacidad image-text-to-text.
- La licencia Apache-2.0 permite uso comercial, pero la atribución a PrismML y Qwen es obligatoria según la model card.
- El modelo tiene 64 descargas y 0 likes: es un paquete reciente y poco validado por la comunidad.
- Las respuestas pueden ser erróneas; la propia model card advierte de que provienen de un modelo de IA.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-Ternary-Bonsai-2-4B
- Modelo base ternario (PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicación Geode: https://geode.tifu.xyz
- Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Tabla pública de velocidades: https://geode.tifu.xyz/board
