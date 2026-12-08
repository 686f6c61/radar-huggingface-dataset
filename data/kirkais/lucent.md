# KirkAis/Lucent

## Resumen

Lucent 5.0 es un modelo de lenguaje especializado en ingeniería de cliente de Minecraft y desarrollo de mods, publicado por KirkAI bajo el identificador `KirkAis/Lucent`. Según su model card, se presenta como un modelo denso de 72,7 mil millones de parámetros orientado a generación de código para ecosistemas Forge 1.8.9, Fabric y NeoForge, con énfasis en modificación de bytecode (Mixin), redes de paquetes, renderizado y simulación de anticheats. El repositorio declara licencia Apache 2.0 y soporte únicamente de inglés.

Existe, sin embargo, una discrepancia crítica entre la documentación y los datos reales del repositorio: los pesos en formato safetensors suman 14.770.033.664 parámetros (unos 14,8 B), no los 72,7 B que afirma la model card. El tamaño del repositorio (92,6 GB) tampoco es coherente con un modelo denso de 14,8 B en BF16 (que ocuparía aproximadamente 30 GB), lo que sugiere pesos en mayor precisión, múltiples formatos o artefactos adicionales. Cualquier evaluación debe partir de esta inconsistencia.

El modelo deriva de la familia Qwen2 según los tags de Hugging Face y se distribuye en safetensors y GGUF, con soporte declarado para transformers, text-generation-inference y endpoints compatibles. Su relevancia es de nicho: no compite en capacidades generales, sino que apunta a un dominio muy concreto (modding de Minecraft) donde la mayoría de modelos generalistas rinden de forma superficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (causal LM), familia Qwen2 según tags |
| Parámetros totales | 14.770.033.664 según safetensors; la model card declara 72,7 B (discrepancia no resuelta) |
| Parámetros activos | no disponible (no es MoE según la documentación) |
| Longitud de contexto | 32.768–131.072 tokens según model card; entrenado con secuencias de 8.192 |
| Tipos de cuantización | BF16/FP16 nativo, QLoRA 4-bit, GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card describe un transformer decoder-only denso con arquitectura causal-LM, sin mezcla de expertos ni mecanismos híbridos. Los tags de Hugging Face lo vinculan a Qwen2, lo que apunta a un ajuste fino sobre una base de esa familia, presumiblemente con Unsloth (aparece en los tags). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; toda esa información figura como no disponible.

La innovación declarada no es arquitectónica sino de proceso: un "protocolo de análisis en 8 etapas" (reconocimiento, hipótesis, decisión, construcción, informe de pruebas, autoevaluación) y un sistema de etiquetado de afirmaciones en VERIFIED, REASONED y UNVERIFIED, junto con la promesa de eliminar placeholders y ruido de descompilación. Se trata de convenciones de prompting y estilo de salida, no de cambios en el modelo. La model card también menciona parámetros de inferencia recomendados: temperatura 0.3, top_p 0.9 y máximo 1.024 tokens nuevos.

## Capacidades

- Generación de código Java para mods de Minecraft en Forge 1.8.9 (MCP/Searge) y Fabric/NeoForge 1.20–1.21+ (Mojang mappings, Yarn).
- Autoría de Mixins de SpongePowered, Access Wideners y CoreMods de Forge.
- Razonamiento sobre pipelines de paquetes, canales Netty, contadores de transacción y predicción de estado cliente-servidor.
- Cálculo de rotaciones silenciosas, stepping de sensibilidad GCD del ratón y movimiento vectorial.
- Renderizado: shaders GLSL, MSDF para fuentes y APIs de dibujo modernas (`DrawContext`, `RenderSystem`).
- Formato conversacional con etiquetas de chat tipo ChatML (`im_start`/`im_end`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible como característica formal; el "protocolo de 8 etapas" es una convención de respuesta.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Desarrollo de mods para Fabric 1.21: el modelo puede generar Mixins completos con `@Inject` y `@Redirect`, además de Access Wideners, partiendo de la API de Mojang mappings. Adecuado por su entrenamiento declarado en esas versiones y mappings.
- Migración de código de Forge 1.8.9 a NeoForge moderno: traducción de símbolos MCP (`EntityPlayerSP`, `C03PacketPlayer`) a equivalentes Mojang (`LocalPlayer`, `ServerboundMovePlayerPacket`) y adaptación de APIs de renderizado.
- Ingeniería de módulos de cliente (AutoSprint, rotaciones, movimiento): generación de módulos que cumplen sistemas de anotaciones propios (`@RegisterModule`) y lógica de stepping de sensibilidad.
- Depuración de pipelines de paquetes: análisis de flujos inbound/outbound, contadores de transacción y desincronizaciones cliente-servidor, con código de diagnóstico completo en lugar de stubs.
- Autoría de shaders y pipelines de renderizado: generación de GLSL de post-proceso y código de fuentes MSDF para interfaces de cliente.
- Asistencia en entornos de estudio de anticheats: simulación y razonamiento sobre detección de rotaciones y movimiento, útil para investigación defensiva y pruebas de robustez.
- Generación de código Java 21 con Gradle para proyectos de modding: el modelo declara fluidez en toolchains modernos y Java 8 legacy, lo que permite scaffolding de proyectos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para los 14,77 B reales en BF16, unos 30 GB; en GGUF Q4_K_M, aproximadamente 9–10 GB; en Q8_0, unos 16 GB. Si los pesos reales fueran de 72,7 B, las cifras se multiplicarían por cinco (unos 145 GB en BF16).
- GPU recomendadas: A100 40/80 GB o H100 para BF16; RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 o 4080 para Q4_K_M.
- Compatibilidad con GPU de consumo: sí en cuantización Q4_K_M para el tamaño safetensors declarado; improbable para un modelo de 72,7 B incluso en 4 bits.
- Despliegue: transformers, text-generation-inference, endpoints compatibles, llama.cpp/Ollama (la model card indica `ollama run hf.co/KirkAis/Lucent`) y vLLM como opción habitual para safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KirkAis/Lucent | 14,77 B reales (declara 72,7 B) | 32K–128K declarado | Modding de Minecraft, cliente y anticheat | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen2.5-Coder-14B | 14,7 B | 128K | Código general | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite | 16 B (2,4 B activos, MoE) | 128K | Código general | DeepSeek License | Hugging Face |
| Codestral 22B | 22 B | 32K | Código general | MNPL (no comercial) | Hugging Face |

La comparación es aproximada: no hay benchmarks publicados de Lucent que permitan contrastar calidad. Frente a los modelos de código generalistas, Lucent ofrece presuntamente mayor profundidad en un dominio estrecho, a costa de menor cobertura y de un inglés exclusivo.

## Limitaciones y advertencias

- Discrepancia grave entre parámetros declarados (72,7 B) y reales en safetensors (14,77 B); no debe asumirse ninguno de los dos sin verificar los pesos.
- El tamaño del repositorio (92,6 GB) no cuadra con un modelo de 14,77 B en BF16, lo que indica artefactos adicionales o pesos en otra precisión; conviene auditar antes de desplegar.
- Solo inglés: inadecuado para documentación o conversación en castellano.
- Dominio muy restringido: el rendimiento en tareas generales de código o razonamiento no está documentado y probablemente sea inferior al de modelos generalistas del mismo tamaño.
- Riesgo de alucinación en APIs y símbolos de Minecraft: aunque la model card promete etiquetado VERIFIED/REASONED/UNVERIFIED, no hay evidencia independiente de que se cumpla.
- Sin benchmarks publicados: no hay base objetiva para comparar calidad.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad sobre el código generado (incluido el relacionado con anticheats) recae en el usuario.
- El contenido sobre evasión de anticheats puede tener implicaciones legales o de términos de servicio según el uso; la model card no ofrece advertencias al respecto.
- Las afirmaciones de la model card sobre "cero placeholders" y "cero ofuscación" son promesas del autor, no garantías verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/KirkAis/Lucent
- Sitio del autor: https://ai.kirkclient.com
- Imagen del modelo: https://iili.io/CxhPxMG.jpg
