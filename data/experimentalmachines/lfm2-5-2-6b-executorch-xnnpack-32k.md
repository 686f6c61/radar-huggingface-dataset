# experimentalmachines/LFM2.5-2.6B-ExecuTorch-XNNPACK-32k

## Resumen

LFM2.5-2.6B-ExecuTorch-XNNPACK-32k es una exportación del modelo LiquidAI/LFM2.5-2.6B a formato ExecuTorch, preparada por el usuario experimentalmachines para su uso en dispositivos Android mediante la aplicación openweights. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base de Liquid AI a un runtime de inferencia on-device, con cuantización GPTQ de 8 bits en pesos y 4 bits en activaciones (8da4w) para el backend XNNPACK de CPU.

El paquete ofrece múltiples ventanas de contexto fijas (2k, 4k, 8k, 16k y 32k tokens) en archivos independientes, ya que el runtime de ExecuTorch asigna la totalidad de la caché KV en el momento de la carga. Además, incluye variantes optimizadas para las NPU MediaTek NeuroPilot de los chips Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991), lo que permite aceleración por hardware en móviles de gama alta con estos SoC.

Su relevancia radica en que demuestra un flujo completo de despliegue de un modelo de 2.6B parámetros en dispositivos móviles de consumo, con tamaños de archivo que van desde 1.78 GB (CPU, ventana de 2k) hasta 1.81 GB (CPU, ventana de 32k), y variantes NPU que fragmentan el modelo en tres archivos por ventana. El repositorio ocupa 27.2 GB en total debido a la multiplicidad de variantes y ventanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-2.6B), exportado a ExecuTorch |
| Parametros totales | 2.6B (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512, 2.048, 4.096, 8.192, 16.384 y 32.768 tokens según variante |
| Tipos de cuantizacion | XNNPACK: 8da4w GPTQ (8 bits pesos, 4 bits activaciones); MT6989: a16w4kv8 GPTQ; MT6991: a16w8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | .pte (ExecuTorch), tokenizer.json, embedding fp32 binario para NPU |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2.5-2.6B, un transformer de 2.6B parámetros desarrollado por Liquid AI. Esta ficha describe la exportación a ExecuTorch, no el entrenamiento original: no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada.

La innovación técnica de esta exportación reside en el pipeline de conversión: se aplica cuantización GPTQ con esquema 8da4w para el backend XNNPACK (CPU ARM64), y esquemas a16w4kv8 y a16w8 para las NPU MediaTek NeuroPilot. La caché KV se dimensiona de forma fija en el archivo, lo que implica que cada ventana de contexto requiere un archivo .pte distinto. Las variantes NPU se dividen en tres fragmentos (chunk1of3, chunk2of3, chunk3of3) y requieren un runner específico de MediaTek NeuroPilot, además de una tabla de embeddings fp32 leída desde disco.

## Capacidades

- Generación de texto autoregresiva, según el pipeline text-generation declarado.
- Inferencia on-device en Android sobre CPU ARM64 (XNNPACK) y NPU MediaTek (NeuroPilot).
- Soporte de ventanas de contexto desde 512 hasta 32.768 tokens, seleccionables por archivo.
- Ejecución en cualquier runtime ExecuTorch 1.4.0 para las variantes CPU y GPU Vulkan (aunque en este repositorio no se listan archivos Vulkan).
- Capacidades multilingües: no disponible.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistentes de texto embebidos en aplicaciones Android: el archivo XNNPACK de 1.78 GB con ventana de 2k permite integrar generación de texto en apps sin conexión, usando el runtime ExecuTorch 1.4.0 y el backend CPU.
- Procesamiento de documentos largos en el dispositivo: la variante de 32k tokens (1.81 GB) posibilita resumir o consultar documentos extensos localmente, sin enviar datos a la nube.
- Aceleración por NPU en móviles MediaTek de gama alta: en dispositivos con Dimensity 9300 o 9400, las variantes NeuroPilot reparten el modelo en tres fragmentos de 0.41-1.10 GB, reduciendo el uso de CPU y mejorando la eficiencia energética.
- Prototipado de aplicaciones on-device con openweights: la app Android openweights del autor permite cargar estos .pte directamente, facilitando pruebas de concepto sin infraestructura de servidor.
- Escenarios de privacidad estricta: al ejecutarse íntegramente en el dispositivo, el modelo es adecuado para aplicaciones donde los datos no pueden salir del terminal (sanidad, legal, finanzas personales).
- Evaluación comparativa de backends: los distintos archivos (CPU vs. NPU, distintas ventanas) permiten medir latencia y consumo en un mismo dispositivo para elegir la configuración óptima.
- Integración en pipelines de CI para validación de exportaciones: los archivos .pte y el tokenizer.json permiten verificar la estructura y el smoke test ("Paris") en entornos de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta un smoke test cualitativo ("Paris") superado en las variantes XNNPACK; las variantes NPU solo indican "structure checked (no host NPU runtime)", es decir, no se han ejecutado en hardware real durante la validación.

## Requisitos de hardware

- VRAM/RAM estimada: las variantes CPU ocupan entre 1.78 GB (2k) y 1.81 GB (32k) en disco; el runtime debe además reservar la caché KV completa al cargar, por lo que el presupuesto de memoria del dispositivo debe cubrir modelo más caché.
- Presupuesto de referencia: la model card menciona un presupuesto de 5 GB por dispositivo (`fits_phone_budget` en cada config.json).
- GPU recomendadas: no aplica para despliegue en servidor; el objetivo son SoC móviles ARM64. Las variantes NPU requieren MediaTek Dimensity 9300 (MT6989) o Dimensity 9400 (MT6991).
- Cabe en consumer GPU: no es el objetivo de esta exportación; está pensada para móviles, no para GPU de escritorio.
- Opciones de despliegue: runtime ExecuTorch 1.4.0; app Android openweights; runner MediaTek NeuroPilot para las variantes NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ExecuTorch-XNNPACK-32k (esta ficha) | 2.6B | 512-32.768 | .pte (ExecuTorch) | lfm1.0 | Hugging Face, 973 descargas |
| LiquidAI/LFM2.5-2.6B (modelo base) | 2.6B | no disponible | safetensors (presumible) | lfm1.0 | Hugging Face |
| Alternativas on-device de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta exportación y otras alternativas on-device en la información proporcionada.

## Limitaciones y advertencias

- La ventana de contexto es fija por archivo: no se puede ampliar en tiempo de ejecución sin cargar otro .pte, y el runtime reserva toda la caché KV al cargar.
- Las variantes NPU no han sido probadas en hardware real durante la validación ("structure checked"), por lo que su funcionamiento en dispositivo no está verificado por el autor.
- El smoke test es mínimo ("Paris") y no constituye una evaluación de calidad; no hay benchmarks publicados.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en esta ficha.
- La licencia lfm1.0 es de tipo "other"; deben revisarse los términos del archivo LICENSE antes de uso comercial.
- El repositorio ocupa 27.2 GB por la multiplicidad de variantes; conviene descargar solo los archivos necesarios.
- El modelo está orientado exclusivamente a ARM64/Android y NPU MediaTek; no es adecuado para despliegue en servidores con GPU convencionales.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-ExecuTorch-XNNPACK-32k
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- App openweights: https://github.com/alpharomercoma/openweights
