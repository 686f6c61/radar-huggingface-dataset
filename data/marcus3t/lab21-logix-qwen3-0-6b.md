# Marcus3T/lab21-logix-qwen3-0.6b

## Resumen

Marcus3T/lab21-logix-qwen3-0.6b es un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario Marcus3T como entrega educativa ("LAB 21 · LogiX tool contract"). El objetivo declarado es el ajuste fino del modelo base para seguir un contrato de herramientas (tool contract) denominado LogiX, es decir, especializarlo en la emisión estructurada de llamadas a funciones. Se distribuye también una versión GGUF Q4_K_M que fusiona el adaptador con el modelo base y cuantiza los pesos resultantes.

El modelo hereda la arquitectura y el tamaño del Qwen3-0.6B original: aproximadamente 596 millones de parámetros en safetensors, lo que lo sitúa en la gama ultraligera, apta para entornos con recursos muy limitados o para ejecución en CPU. La relevancia práctica es acotada: se trata de un artefacto de carácter didáctico, sin descargas ni valoraciones en el momento de la consulta, y sin resultados de benchmarks publicados en la información disponible.

La licencia declarada es Apache 2.0, coherente con la del modelo base Qwen3-0.6B. No se especifican idiomas soportados ni pipeline en los metadatos de Hugging Face, por lo que estos datos deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); adaptador LoRA sobre el modelo base |
| Parametros totales | 596.049.920 (safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version publicada); el adaptador PEFT se distribuye sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con unos 596 millones de parámetros. El adaptador se entrena específicamente sobre el "LogiX tool contract", un esquema de llamadas a herramientas definido por el autor, con el objetivo de que el modelo genere invocaciones de funciones conformes a dicho contrato. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La distribución incluye dos artefactos: el adaptador PEFT en safetensors (que requiere cargar el modelo base por separado) y un GGUF Q4_K_M en el que el adaptador se ha fusionado con los pesos del modelo base y posteriormente cuantizado. Esta segunda vía permite inferencia directa con llama.cpp u Ollama sin necesidad de gestionar el adaptador por separado. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-0.6B.
- Seguimiento de un contrato de herramientas (LogiX tool contract) para emitir llamadas a funciones estructuradas, que es el propósito declarado del ajuste.
- Soporte de tool calling / function calling orientado al esquema LogiX.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en los metadatos; dependen del modelo base y no se documentan para este ajuste.
- No se documentan capacidades de visión, audio, modo thinking explícito ni razonamiento multi-paso más allá de lo que herede el modelo base.

## Casos de uso

- Prototipado de agentes con tool calling: el modelo puede integrarse en un bucle de agente ligero que emita llamadas estructuradas según el contrato LogiX, útil para validar pipelines de funciones antes de escalar a modelos mayores.
- Experimentación educativa con LoRA: sirve como ejemplo práctico de ajuste fino PEFT sobre un modelo de 0,6B, adecuado para cursos y talleres sobre adaptadores y cuantización GGUF.
- Inferencia en entornos con recursos mínimos: al ser un modelo de ~596M parámetros con versión Q4_K_M, puede ejecutarse en CPU o en GPU de gama baja para pruebas de integración.
- Pruebas de conformidad de esquemas de funciones: se puede usar para generar invocaciones de ejemplo y validar el parser o validador del contrato LogiX en un backend.
- Demostraciones de despliegue GGUF: la versión Q4_K_M permite montar una demo con llama.cpp u Ollama sin infraestructura GPU dedicada.
- Evaluación comparativa de adaptadores: como referencia base para medir cuánto mejora (o no) un ajuste LoRA pequeño en tareas de function calling frente al Qwen3-0.6B sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un informe de evaluación externo (LAB 21 report) alojado en GitHub, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2 GB en FP16 para los pesos (~596M parámetros); aproximadamente 0,4-0,5 GB con la cuantización Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también cabe en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF Q4_K_M; transformers + PEFT para el adaptador; vLLM y TGI son compatibles en teoría con el modelo fusionado, aunque no se documenta su uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Marcus3T/lab21-logix-qwen3-0.6b | ~596M | no disponible | Apache 2.0 | PEFT + GGUF | Ajuste LoRA educativo para tool contract |
| Qwen/Qwen3-0.6B | ~596M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste; referencia directa |
| Qwen/Qwen3-1.7B | ~1,7B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa de mayor tamaño de la misma familia |
| SmolLM2-360M / 1.7B (HuggingFaceTB) | 360M / 1,7B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelos pequeños comparables en gama ultraligera |

La comparación se limita a parámetros, licencia y disponibilidad; no hay datos de rendimiento publicados para el modelo evaluado que permitan contrastar calidad.

## Limitaciones y advertencias

- Modelo de carácter educativo y experimental: sin descargas ni validación comunitaria en el momento de la consulta.
- Sin benchmarks publicados en la información disponible; el rendimiento real en tool calling no está cuantificado.
- Al estar basado en un modelo de 0,6B, la capacidad de razonamiento y la fiabilidad en contratos complejos de herramientas serán limitadas en comparación con modelos mayores.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en la generación de argumentos de funciones.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo base y no se ha verificado para este ajuste.
- Longitud de contexto no disponible; conviene consultar la model card del Qwen3-0.6B antes de usarlo con prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base y de los datos de entrenamiento del adaptador.
- El contrato LogiX es específico del autor; su esquema no está estandarizado, lo que limita la interoperabilidad con otros sistemas de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Marcus3T/lab21-logix-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Informe de evaluación (LAB 21 report): https://github.com/Youngboy1609/K5-L3B-Track3-Day21-HoTrongNghia-2A202603729-LoRASFT/blob/main/submission/REPORT.md
