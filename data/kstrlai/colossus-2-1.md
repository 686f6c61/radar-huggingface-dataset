# KSTRLAI/Colossus-2.1

## Resumen

Colossus 2.1 es un modelo de lenguaje de 4.022 millones de parámetros (4.02B) desarrollado por KSTRL, derivado mediante un ajuste fino del modelo base Qwen/Qwen3-4B-Instruct-2507. Está orientado a conversación concisa y directa, con énfasis declarado en matemáticas, física, ingeniería y programación. Su propuesta principal es ofrecer respuestas sin preámbulos innecesarios y un despliegue local práctico.

El modelo se distribuye en formato Transformers (pesos fusionados en bf16 de 8 GB) y en dos cuantizaciones GGUF (Q4_K_M de 2.5 GB y Q8_0 de 4.3 GB), lo que permite ejecutarlo en GPU de consumo con 8 GB de VRAM. La configuración del modelo soporta hasta 262.144 tokens de contexto, aunque el propio autor recomienda arrancar con 8K en hardware limitado.

Es relevante para desarrolladores que necesitan un asistente técnico local sin dependencia de la nube, con licencia Apache 2.0 permisiva para uso comercial y compatibilidad con el ecosistema llama.cpp, Ollama y LM Studio. El repositorio acumula 481 descargas y 0 likes, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4.02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens (config); 8K recomendado en 8 GB VRAM |
| Tipos de cuantizacion | bf16 (16-bit), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, dos shards) y GGUF |

## Arquitectura y entrenamiento

Colossus 2.1 es un transformer decoder-only de 4.02B parámetros construido sobre Qwen/Qwen3-4B-Instruct-2507, del que hereda la arquitectura y el tokenizador. Los pesos se distribuyen fusionados en bf16 en dos archivos safetensors de 8 GB totales, acompañados de `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja`.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO durante el ajuste. Tampoco se documentan innovaciones técnicas específicas más allá de la herencia del modelo base. La model card sí especifica la configuración de muestreo recomendada (temperatura 0.7, top_p 0.8, top_k 20) alineada con el `generation_config.json` del repositorio.

## Capacidades

- Generación de texto conversacional con estilo conciso y directo, sin preámbulos.
- Razonamiento técnico en matemáticas, física e ingeniería.
- Generación y asistencia en programación.
- Ventana de contexto larga de hasta 262.144 tokens según configuración, útil para documentos extensos o conversaciones prolongadas.
- Plantilla de chat con roles `system`, `user` y `assistant`, aplicable vía `tokenizer.apply_chat_template` o `--jinja` en llama.cpp.
- Despliegue local en formatos GGUF para llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información.

## Casos de uso

- Asistente técnico local para desarrolladores: el modelo puede responder dudas de programación y matemáticas en una máquina con GPU de 8 GB usando el GGUF Q4_K_M, sin enviar código a servicios externos.
- Análisis de documentos largos: con hasta 262.144 tokens de contexto configurable, permite cargar manuales técnicos, papers o bases de código extensas en una sola sesión cuando el hardware lo permite.
- Tutor de física e ingeniería: su orientación declarada a estas disciplinas lo hace adecuado para resolver problemas y explicar cálculos paso a paso en entornos educativos.
- Chat de atención al cliente de baja latencia: el tamaño reducido y las cuantizaciones GGUF permiten servirlo con `llama-server` en infraestructura modesta, manteniendo conversaciones multi-turno con contexto de 8K.
- Generación de código en pipelines locales: integrable vía Transformers o llama.cpp en flujos de CI/CD o herramientas de desarrollo internas que requieran un modelo Apache 2.0 sin restricciones comerciales.
- Prototipado rápido con Ollama o LM Studio: el Modelfile incluido y la compatibilidad con LM Studio permiten levantar un asistente personal en minutos para pruebas de concepto.
- Sustituto local de asistentes en la nube: al ejecutarse íntegramente en hardware propio, sirve para entornos con requisitos de privacidad o sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - GGUF Q4_K_M: 2.5 GB de pesos; cabe holgadamente en 8 GB de VRAM con espacio para contexto.
  - GGUF Q8_0: 4.3 GB de pesos; también cabe en 8 GB de VRAM.
  - bf16 (16-bit): 8.0 GB de pesos; ajustado en 8 GB de VRAM, requiere offload o más memoria para contextos largos.
- GPU recomendadas: el autor cita GPU de 8 GB como objetivo mínimo para GGUF; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF en tarjetas de 8 GB.
- Opciones de despliegue: Transformers, llama.cpp (`llama-cli`, `llama-server` con `--jinja -ngl 99`), Ollama (mediante Modelfile) y LM Studio.
- Latencia y throughput estimados: no disponible en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Colossus 2.1 | 4.02B | hasta 262.144 (config); 8K recomendado | Apache 2.0 | safetensors + GGUF Q4_K_M/Q8_0 |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3-4B-Instruct-2507 es la referencia directa y el punto de comparación más fiable; no se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada. Para otras alternativas de la misma categoría no hay datos disponibles.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede equivocarse, especialmente en matemáticas, física o código complejos; recomienda verificar respuestas importantes y probar el código antes de usarlo.
- No es un sustituto de revisión profesional en contextos críticos.
- La model card no documenta sesgos conocidos ni evaluación de alucinación.
- Los idiomas soportados no están especificados; no hay garantía de calidad fuera del inglés.
- El contexto de 262.144 tokens es una capacidad de configuración: en GPU de 8 GB el autor recomienda 8K como punto de partida, por lo que el contexto efectivo depende del hardware.
- El bf16 (8 GB) es ajustado en tarjetas de 8 GB de VRAM y puede requerir offload para contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 del que deriva.
- El repositorio tiene 0 likes y 481 descargas, con ausencia de benchmarks publicados; la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/KSTRLAI/Colossus-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
