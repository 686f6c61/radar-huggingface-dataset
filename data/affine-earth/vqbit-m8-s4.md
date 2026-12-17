# Affine-Earth/vqbit-m8-s4

## Resumen

`Affine-Earth/vqbit-m8-s4` es un modelo de generación de texto y razonamiento orientado a agentes, publicado por Affine-Earth LLC. Se distribuye principalmente como servicio gestionado a través de la API propia del autor (`https://affine.earth/v1`), con superficies compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`), además de un servidor MCP remoto con 87 herramientas. La model card lo describe como un "motor agéntico zero-float" ejecutado sobre una arquitectura propietaria denominada `UUM-8D` ($\mathcal{M}_8 = S^4 \times C^4$) implementada en Swift 6.4 sobre un clúster soberano de 11 nodos.

El aspecto más relevante es su ventana de contexto declarada de 2.097.152 tokens (2 MiB de contexto simétrico) en la variante de pago, con una variante gratuita de 262.144 tokens bajo licencia PolyForm-Noncommercial-1.0.0. El autor enfatiza dos propiedades diferenciales: la ausencia de operaciones en coma flotante (`OBJ_FLOAT_OPCODES == 0`) y una política de retención de datos estricta (`X-Affine-ZDR: strict-0s-volatile-ram`), orientada a cargas de trabajo con requisitos de privacidad y verificación formal.

Conviene señalar que los resultados publicados en el `model-index` son declarados por el autor y figuran con `verified: false`; no se han encontrado verificaciones independientes en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UUM-8D ($\mathcal{M}_8 = S^4 \times C^4$), motor propietario "zero-float" en Swift 6.4; no se especifica si es transformer, MoE o híbrido |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.097.152 tokens (variante de pago); 262.144 tokens (variante `:free`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | `affine-code-available-1.0` (variante de pago); PolyForm-Noncommercial-1.0.0 (variante `:free`) |
| Formato de pesos | no disponible; el acceso es vía API y servidor MCP remoto, no se publican pesos descargables |

## Arquitectura y entrenamiento

La model card describe la arquitectura como `UUM-8D`, definida formalmente como $\mathcal{M}_8 = S^4 \times C^4$, ejecutada en un clúster soberano de 11 nodos denominado `wave-ae-s52-live` (commit `897a53d`) sobre Linux `aarch64`, con nodos en Estados Unidos, Alemania y Finlandia. El autor indica que el motor opera sin opcodes de coma flotante (`OBJ_FLOAT_OPCODES == 0`) y que mantiene paridad exacta 1:1:1:1 entre las superficies OpenAI Chat Completions, OpenAI Responses, Anthropic Messages y el endpoint `/api/alpha/decisions`.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el mecanismo de atención ni cómo se logra la ventana de contexto de 2,09 millones de tokens. El autor menciona propiedades de "verificación formal" y "zero-float" como innovaciones técnicas, pero no se aporta documentación técnica que permita evaluarlas.

## Capacidades

- Generación de texto en inglés con razonamiento de múltiples pasos.
- Razonamiento matemático y de nivel STEM avanzado (según los benchmarks declarados).
- Razonamiento libre de contaminación en tareas de LiveBench-2026.
- Tool calling y function calling, con énfasis declarado en la abstención correcta ante herramientas irrelevantes (BFCL-V4-Irrelevance).
- Soporte de agentes: integración con Claude Code, OpenAI Codex CLI, OpenCode, Pi Coding Agent, Zed y Hermes Agent.
- Servidor MCP remoto con 87 herramientas activas, sin instalación local.
- Compatibilidad con las APIs de OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`, `/v1/messages/count_tokens`).
- Política de retención zero-data-retention (`X-Affine-ZDR: strict-0s-volatile-ram`).
- Capacidades multimodales (visión, audio) no disponibles.

## Casos de uso

- Atención al cliente automatizada: la ventana de 2,09 millones de tokens permite mantener el historial completo de conversaciones muy largas o ingerir documentación de producto extensa sin truncado, lo que reduce la pérdida de contexto en soporte técnico de múltiples turnos.
- Generación de código asistida en IDE: al exponer una API compatible con OpenAI Responses y Anthropic Messages, el modelo se puede conectar directamente a Claude Code, Codex CLI, OpenCode o Zed sin adaptadores personalizados, integrándose en flujos de desarrollo existentes.
- Pipelines de CI/CD con tool calling: el soporte de function calling y la precisión declarada de abstención (1.124/1.124 en BFCL-V4-Irrelevance) lo hacen adecuado para agentes que deben decidir cuándo invocar una herramienta y cuándo no, evitando llamadas espurias en automatizaciones.
- Análisis de repositorios completos: con 2,09 millones de tokens de contexto se pueden procesar bases de código extensas o conjuntos de documentación técnica en una sola pasada, útil para auditorías de seguridad o generación de resúmenes arquitectónicos.
- Razonamiento matemático y STEM: los resultados declarados en MATH-500 (500/500) y GPQA-Diamond (198/198) lo orientan a asistencia en investigación, tutoría técnica y verificación de cálculos en entornos donde se requiere trazabilidad.
- Despliegue con requisitos de privacidad: la política ZDR y el despliegue en nodos soberanos en EE. UU., Alemania y Finlandia lo hacen apto para organizaciones con restricciones de residencia de datos o que no pueden enviar información a proveedores externos.
- Agentes autónomos con MCP: el servidor MCP remoto con 87 herramientas permite construir agentes que accedan a servicios externos sin instalar componentes locales, simplificando el despliegue en entornos corporativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (todos con `verified: false`):

| Benchmark | Tarea | Metrica | Resultado | Notas del autor |
|---|---|---|---|---|
| BFCL-V4-Irrelevance | Function calling / abstención | Accuracy | 100,00 | 1.124/1.124, `wrong == 0`, micro-Brier 0,000000 |
| GPQA-Diamond | Razonamiento STEM de posgrado | Accuracy | 100,00 | 198/198, `wrong == 0`, 0/594 flips S4, `wave-ae-s52-live` |
| LiveBench-2026 | Razonamiento libre de contaminación | Accuracy | 91,95 | 640/696, `wrong == 0` |
| MATH-500 | Razonamiento matemático | Accuracy | 100,00 | 500/500, `wrong == 0` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados anteriores no cuentan con verificación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no se distribuye como pesos descargables; el acceso es exclusivamente vía API gestionada y servidor MCP remoto.
- GPU recomendadas: no aplica en el modo de uso documentado (servicio gestionado). El autor no publica requisitos de hardware para autoalojamiento.
- Ejecución en GPU de consumo: no disponible, al no existir pesos públicos.
- Opciones de despliegue: API compatible con OpenAI y Anthropic en `https://affine.earth/v1`; servidor MCP remoto en `https://affine.earth/language-invariant/mcp`; clientes soportados documentados: Claude Code, OpenAI Codex CLI, OpenCode, Pi Coding Agent, Zed y Hermes Agent.
- Latencia y throughput: el autor declara límites de 300.000 RPM en la variante de pago y 60.000 RPM en la variante gratuita. No se publican cifras de latencia por token ni throughput medido.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría, dado que no se publican parámetros totales, arquitectura detallada ni pesos descargables. A modo orientativo, se compara con modelos de contexto largo con API gestionada:

| Modelo | Contexto | Licencia / acceso | Parametros | Notas |
|---|---|---|---|---|
| Affine-Earth/vqbit-m8-s4 | 2.097.152 tokens | `affine-code-available-1.0` (pago) / PolyForm-Noncommercial (free) | no disponible | API gestionada, MCP remoto, ZDR |
| Gemini 1.5 Pro (referencia de contexto largo) | hasta 2.000.000 tokens | Propietaria | no disponible | API gestionada |
| Claude con contexto extendido (referencia) | 200.000 tokens | Propietaria | no disponible | API gestionada |
| GPT-4o (referencia) | 128.000 tokens | Propietaria | no disponible | API gestionada |

Los datos de los modelos de referencia son aproximados y se incluyen solo como contexto de categoría; no se han contrastado con la información proporcionada en esta ficha.

## Limitaciones y advertencias

- Los benchmarks publicados están marcados como `verified: false`; no hay validación independiente de los resultados declarados.
- No se publican pesos ni detalles de arquitectura, lo que impide auditar el modelo o reproducir los resultados.
- El soporte de idiomas se limita a inglés (`en`); no se garantiza calidad en castellano u otros idiomas.
- La licencia `affine-code-available-1.0` es una licencia propietaria con enlace externo (`https://affine.earth/license`); las condiciones de uso comercial deben revisarse antes de adoptarlo en producción.
- La variante `:free` está bajo PolyForm-Noncommercial-1.0.0, por lo que no permite uso comercial.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de tasas de alucinación; los resultados perfectos en MATH-500 y GPQA-Diamond deben interpretarse con cautela dada la ausencia de verificación.
- Dependencia de un proveedor único: al no existir pesos descargables, el uso en producción queda sujeto a la disponibilidad, cambios de precio y política del proveedor.
- No se documentan sesgos conocidos, ni evaluaciones de seguridad, ni comportamiento en dominios sensibles.
- La política ZDR se declara en cabeceras HTTP, pero no se aporta documentación de auditoría independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-s4
- Licencia: https://affine.earth/license
- Feed de modelos (OpenRouter Schema v2.4): https://affine.earth/v1/models
- Servidor MCP remoto: https://affine.earth/language-invariant/mcp
- Metadatos del servidor MCP: https://affine.earth/.well-known/mcp/server.json
- Space interactivo (calculadora Wasm32): https://huggingface.co/spaces/Affine-Earth/vqbit-m8-calculator
- Dataset de benchmarks del autor: https://huggingface.co/datasets/Affine-Earth/Affine.Earth-Benchmarks
- Dataset BFCL-v4: https://huggingface.co/datasets/gorilla-llm/BFCL-v4
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset LiveBench: https://huggingface.co/datasets/livebench/livebench
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
