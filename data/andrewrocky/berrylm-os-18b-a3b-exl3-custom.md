# AndrewRocky/BerryLM-OS-18B-A3B-exl3-custom

## Resumen

BerryLM-OS-18B-A3B-exl3-custom es una colección de cuantizaciones EXL3 (ExLlamaV3) del modelo base rwb-ai/BerryLM-OS, publicada por el usuario AndrewRocky. El modelo subyacente es un MoE híbrido de aproximadamente 18.300 millones de parámetros totales con unos 3.200 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos eficientes en cómputo de inferencia. Su arquitectura combina atención lineal KDA (Kimi Delta Attention) con atención completa en una proporción 3:1, además de un mecanismo denominado Gated Block AttnRes.

La relevancia de esta publicación es fundamentalmente práctica: ofrece pesos ya cuantizados en cuatro niveles de precisión (de 1,70 a 6,90 bits por peso) listos para servir con ExLlamaV3, lo que reduce drásticamente los requisitos de VRAM frente al modelo original en BF16. La rama de 4,32 bpw ocupa 9,94 GB y la de 1,70 bpw tan solo 4,60 GB, lo que abre la puerta a despliegues en GPUs de consumo.

El modelo está orientado a generación de texto con soporte de razonamiento explícito (etiquetas think) y tool calling en formato Qwen3-Coder. Los idiomas declarados son ruso e inglés, y la licencia es Apache 2.0. Una advertencia importante: estas cuantizaciones requieren una compilación personalizada de ExLlamaV3, ya que la versión upstream 1.7.2 no incluye soporte nativo para la arquitectura BerryLMForCausalLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal KDA y atención completa (3:1), más Gated Block AttnRes |
| Parametros totales | ~18,3 mil millones |
| Parametros activos | ~3,2 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3): 6,90 bpw, 6,70 bpw, 4,32 bpw y 1,70 bpw |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), codebook `mul1`, `out_scales=auto` |

## Arquitectura y entrenamiento

El modelo base BerryLM-OS emplea una arquitectura MoE híbrida en la que cada capa combina atención lineal KDA con atención completa en una proporción de 3 a 1. La atención KDA (Kimi Delta Attention) es una variante de atención lineal con proyección GQA y una proyección `in_proj_z` de rango completo, lo que reduce el coste computacional en contextos largos frente a la atención cuadrática tradicional. El componente Gated Block AttnRes actúa como mecanismo de agregación residual con compuertas, presumiblemente para estabilizar el entrenamiento y mejorar el flujo de gradiente en una red profunda con componentes híbridos.

No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Las cuantizaciones EXL3 se generaron con per-expert routing-affinity Hessians (`--moe_affinity_eps 0.01`) y promoción de alta calidad (`-hq`) para las capas de atención, atención lineal KDA y expertos compartidos, lo que indica un proceso de calibración consciente de la estructura MoE. Las capas de atención y expertos compartidos se mantienen a 8 bpw en las ramas de mayor precisión para preservar calidad.

## Capacidades

- Generación de texto en ruso e inglés.
- Razonamiento explícito mediante etiquetas think, activado por defecto y desactivable por petición con `enable_thinking: false`.
- Tool calling / function calling con formato XML compatible con Qwen3-Coder (`<tool_call><function=...><parameter=...>`).
- Razonamiento multi-paso y uso en agentes, derivado del soporte de tool calling y del modo de razonamiento.
- Capacidades multilingües limitadas a ruso e inglés según los metadatos declarados.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes conversacionales en ruso e inglés: el modelo puede gestionar diálogos multi-turno con modo de razonamiento activable, útil para atención al cliente donde se requiera justificar respuestas.
- Agentes con herramientas: gracias al formato de tool calling Qwen3-Coder, puede integrarse en pipelines que invoquen APIs externas, bases de datos o funciones de cálculo.
- Despliegue en hardware de consumo: la rama de 1,70 bpw (4,60 GB) permite ejecutar el modelo en GPUs con 8 GB de VRAM, adecuado para prototipado local y entornos de desarrollo.
- Servicio de inferencia de alta concurrencia: la rama de 4,32 bpw (9,94 GB) con solo 3,2B parámetros activos ofrece un buen equilibrio entre calidad y throughput en una sola GPU de 16-24 GB.
- Generación de código asistida: el soporte de tool calling y el modo de razonamiento permiten su uso en asistentes de programación que necesiten invocar linters, compiladores o ejecutores de tests.
- Investigación sobre arquitecturas híbridas: al ser un MoE con atención lineal KDA, sirve como banco de pruebas para estudiar el comportamiento de atención lineal frente a atención completa en tareas de razonamiento largo.
- Procesamiento de documentación técnica bilingüe ruso-inglés: traducción y resumen de textos técnicos con contexto moderado, siempre que la longitud de contexto real del modelo lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según rama: 1,70 bpw ≈ 4,60 GB; 4,32 bpw ≈ 9,94 GB; 6,70 bpw ≈ 14,86 GB; 6,90 bpw ≈ 15,28 GB (tamaños de repo indicados por el autor, sin contar overhead de contexto KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para las ramas de 4,32 a 6,90 bpw; RTX 4080/4070 Ti Super (16 GB) para 4,32 bpw; RTX 3060/4060 (8-12 GB) para 1,70 bpw.
- Cabe en GPU de consumo: sí, todas las ramas caben en GPUs consumer de 8 GB o más, siendo la de 1,70 bpw la única viable en 8 GB con margen.
- Opciones de despliegue: ExLlamaV3 con compilación personalizada (obligatorio, upstream 1.7.2 no soporta BerryLMForCausalLM); TabbyAPI como servidor compatible. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El reducido número de parámetros activos (3,2B) sugiere un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BerryLM-OS-18B-A3B (este) | ~18,3B / ~3,2B | no disponible | Apache 2.0 | EXL3 vía ExLlamaV3 custom |
| Qwen3-30B-A3B | 30B / 3B | 32K (extensible) | Apache 2.0 | GGUF, safetensors, múltiples runtimes |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache 2.0 | GGUF, safetensors, amplio ecosistema |
| DeepSeek-V2-Lite | 15,7B / 2,4B | 32K | MIT | safetensors, soporte comunitario |

La comparativa se ofrece como referencia de categoría (MoE eficientes); no se dispone de datos de rendimiento del modelo evaluado para comparar calidad. BerryLM-OS destaca por su menor tamaño total frente a Mixtral y por el soporte nativo de ruso, pero su ecosistema de despliegue es mucho más restringido que el de Qwen3 o Mixtral.

## Limitaciones y advertencias

- Requiere una compilación personalizada de ExLlamaV3 (`exl3-custom`); la versión upstream 1.7.2 no carga la arquitectura. Esto limita la portabilidad y complica el mantenimiento.
- Solo se declaran ruso e inglés; el rendimiento en castellano no está garantizado.
- No se dispone de datos sobre sesgos, tasa de alucinación ni evaluaciones de seguridad.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Las cuantizaciones de 1,70 bpw y 4,32 bpw pueden degradar la calidad frente al modelo en BF16; no hay evaluaciones comparativas publicadas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del funcionamiento de los pesos.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificarse contra la licencia del modelo base rwb-ai/BerryLM-OS.
- El formato de tool calling Qwen3-Coder debe respetarse estrictamente; otros formatos pueden fallar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AndrewRocky/BerryLM-OS-18B-A3B-exl3-custom
- Modelo base: https://huggingface.co/rwb-ai/BerryLM-OS
- ExLlamaV3 (repositorio upstream): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
