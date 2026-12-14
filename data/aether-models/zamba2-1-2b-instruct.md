# aether-models/zamba2-1.2b-instruct

## Resumen

`aether-models/zamba2-1.2b-instruct` es un paquete de despliegue del modelo `Zyphra/Zamba2-1.2B-Instruct-v2`, convertido al formato Core AI (`.aimodel`) por la herramienta Aether forge y publicado por el colectivo aether-models. No se trata de un modelo entrenado desde cero, sino de una distribución lista para ejecutarse en el SDK Aether sobre iOS y macOS 27+, con pesos cuantizados a int8 (8 bits) y tokenizer heredado del modelo original.

El modelo subyacente, Zamba2-1.2B-Instruct-v2, es un transformer híbrido de Zyphra que combina capas de atención con capas de espacio de estados (SSM) Mamba2, con aproximadamente 1.200 millones de parámetros. La relevancia de este paquete reside en que permite ejecutar un modelo de ese tamaño en hardware Apple (iPhone y Mac) mediante un formato compilado y especializado en el primer arranque, con verificación reproducible de fidelidad frente al export sin cuantizar.

La licencia es Apache-2.0 y el repositorio ocupa 1,3 GB, correspondiente a un artefacto de 1,29 GB por variante. El modelo está orientado a generación de texto conversacional y tareas de instrucción básicas, no a razonamiento avanzado ni a contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas SSM Mamba2 y atención (Zamba2) |
| Parametros totales | Aproximadamente 1.200 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8-linear-perblock32 (pesos de 8 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Core AI (`.aimodel`), derivado de PyTorch; no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Zamba2-1.2B-Instruct-v2 emplea una arquitectura híbrida que intercala bloques de atención con bloques Mamba2 (SSM), un diseño pensado para reducir el coste computacional y de memoria en inferencia respecto a un transformer denso equivalente. El paquete de aether-models no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo original de Zyphra, no incluida en la información disponible.

La innovación técnica de esta distribución es el proceso de conversión: Aether forge transforma los pesos PyTorch a Core AI con cuantización int8 por bloque de 32 elementos, y el artefacto resultante se especializa en el primer arranque para la GPU concreta del dispositivo. El repositorio incluye registros de verificación por digest de bundle, con pruebas de fidelidad de copia (`copy-fidelity-v1`, 80,0 % frente a referencia 80,0 % en 50 ítems) y de GSM8K (`gsm8k-test-500`, 40,4 % frente a referencia 40,4 % en 500 ítems) en macOS, lo que indica que la cuantización no degrada mediblemente el comportamiento en esas pruebas.

## Capacidades

- Generación de texto conversacional multi-turno con formato de instrucciones.
- Razonamiento aritmético básico (verificado en GSM8K, 40,4 % en la prueba de 500 ítems).
- Fidelidad de copia y seguimiento de instrucciones simples (prueba `copy-fidelity-v1`).
- Ejecución local en iOS y macOS mediante el SDK Aether, con API en Swift.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales embebidos en apps iOS: el modelo se integra vía `aether.chat("zamba2-1.2b-instruct")` y responde en el dispositivo, lo que evita enviar datos del usuario a servidores externos y permite funcionar sin conectividad.
- Autocompletado y redacción en apps de notas o correo para macOS: el tamaño de 1,2 B y la cuantización int8 permiten mantener el modelo residente en memoria mientras el usuario escribe, con latencia baja en Apple Silicon.
- Clasificación y resumen de texto local: útil para preprocesar documentos o correos en el propio dispositivo antes de cualquier sincronización, reduciendo exposición de datos sensibles.
- Prototipado rápido de funciones de IA generativa en Swift: el paquete ofrece una ruta directa desde el modelo de Hugging Face hasta una app con el SDK Aether, sin necesidad de montar infraestructura de inferencia propia.
- Respuestas de ayuda contextual en apps de productividad: con un modelo de 1,2 B es viable generar sugerencias breves (plantillas, respuestas cortas) dentro de flujos de UI sin bloquear la interfaz.
- Pruebas de regresión y evaluación de pipelines de cuantización: los registros de verificación T0-T3 del repo sirven como referencia reproducible para equipos que quieran validar sus propias conversiones a Core AI.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las pruebas de verificación del propio bundle, no benchmarks estándar del modelo base.

| Prueba | Resultado cuantizado | Referencia sin cuantizar | Ítems | Dispositivo |
|---|---|---|---|---|
| GSM8K (test-500) | 40,4 % | 40,4 % | 500 | Mac17,6, macOS 26A434 |
| Copy-fidelity-v1 | 80,0 % | 80,0 % | 50 | Mac17,6, macOS 26A434 |
| T2 strict (fixture `adbdef8a32ca3c1b`) | 20/20 | 20/20 | 20 | Mac17,6 e iPhone18,2 |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 1,29 GB en int8, por lo que la inferencia requiere del orden de 1,3-2 GB de memoria unificada, dependiendo del runtime y del contexto.
- GPU recomendadas: GPU integradas de Apple Silicon en Mac (verificado en Mac17,6) y en iPhone (verificado en iPhone18,2). No se documenta soporte para GPU NVIDIA o AMD en este paquete.
- Cabe en hardware de consumo: sí, está diseñado específicamente para iPhone y Mac con GPU Apple.
- Opciones de despliegue: SDK Aether (comando `aether run` y API Swift `Aether`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio; para esos runtimes habría que usar el modelo base de Zyphra.
- Latencia y throughput: no disponibles en la información proporcionada. El artefacto se especializa en el primer arranque, lo que añade un coste inicial de compilación no cuantificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| aether-models/zamba2-1.2b-instruct | ~1,2 B | No disponible | Apache-2.0 | Core AI (`.aimodel`), SDK Aether | Paquete para iOS/macOS 27+ |
| Zyphra/Zamba2-1.2B-Instruct-v2 | ~1,2 B | No disponible | Apache-2.0 | PyTorch (Hugging Face) | Modelo base; requiere runtime propio |
| Zyphra/Zamba2-1.2B (base) | ~1,2 B | No disponible | Apache-2.0 | PyTorch | Variante sin ajuste de instrucciones |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría (por ejemplo, modelos de ~1 B para dispositivo) en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo es utilizable con el SDK Aether y en iOS/macOS 27+; no es portable a otros runtimes sin volver al modelo base.
- La cuantización int8 puede introducir degradaciones no capturadas por las pruebas publicadas (GSM8K y copy-fidelity), especialmente en tareas de código o contextos largos.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinación inherente a un modelo de 1,2 B: no es adecuado para tareas que requieran precisión factual alta sin verificación externa.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base de Zyphra no incluye fichero de licencia en su repositorio; el bundle incorpora el texto canónico de apache.org.
- El modelo base declara Apache-2.0 en su model card, pero la ausencia de fichero de licencia en origen es un caveat a revisar antes de un despliegue comercial.
- El repositorio tiene un número muy bajo de descargas (2) y de likes (1), por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aether-models/zamba2-1.2b-instruct
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B-Instruct-v2
- Revisión del modelo base referenciada: `960222dd212c071e2b7e3734573ee5297b1c075d`
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
