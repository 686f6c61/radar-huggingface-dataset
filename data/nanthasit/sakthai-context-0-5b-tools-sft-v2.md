# Nanthasit/sakthai-context-0.5b-tools-sft-v2

## Resumen
SakThai Context 0.5B Tools SFT v2 es un adaptador LoRA para generación de texto y llamada de herramientas desarrollado por Nanthasit (House of Sak). Se construye sobre el modelo base Nanthasit/sakthai-context-0.5b-tools, que a su vez deriva de Qwen2.5-0.5B-Instruct, y se ha entrenado con TRL SFT para invocación precisa de funciones y generación de llamadas JSON. Su objetivo es ejecutar agentes de tool calling en entornos de bajos recursos como Raspberry Pi 5, dispositivos móviles y equipos CPU edge.

Con 0.5 mil millones de parámetros, el modelo es relevante por su enfoque en eficiencia extrema: permite correr agentes funcionales en hardware de menos de 1 GB de memoria. Sin embargo, la model card lo marca explícitamente como obsoleto y recomienda migrar a sakthai-context-0.5b-tools-sft-v8 o, si se prefiere un modelo fusionado, a sakthai-context-0.5b-merged-v8. Está disponible bajo licencia Apache-2.0 y en formato PEFT/safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parámetros totales | 0.5 B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) y tailandés (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA montado sobre el modelo base Nanthasit/sakthai-context-0.5b-tools, que hereda la arquitectura del transformer Qwen2.5-0.5B-Instruct. El entrenamiento se realizó mediante SFT con la librería TRL (SFTTrainer), especializando el base en llamadas a herramientas y generación de invocaciones JSON estructuradas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni la aplicación de técnicas adicionales como RLHF o DPO.

La innovación principal es la optimización para despliegue en tejado (edge): el adaptador permite inferencia de tool calling en hardware modesto como Raspberry Pi 5, móviles y CPU, sin necesidad de GPUs dedicadas. La arquitectura funcional sigue el patrón de chat template con soporte de herramientas, tal y como se muestra en el ejemplo de uso con el tokenizer.

## Capacidades
- Generación de texto conversacional y razonamiento básico en inglés y tailandés.
- Tool calling y function calling con generación de invocaciones JSON estructuradas.
- Soporte de agentes y razonamiento multi-paso de forma limitada, orientado a pipelines de herramientas.
- Capacidades multilingües limitadas a inglés y tailandés.
- Capacidad especial: ejecución optimizada en dispositivos con recursos muy reducidos (menos de 1 GB de memoria).
- No se han documentado capacidades de visión, audio ni modos de razonamiento extendido.

## Casos de uso
- Asistente de herramientas en dispositivos edge: el adaptador puede ejecutarse en Raspberry Pi 5 o móviles para interpretar comandos del usuario y emitir llamadas JSON a APIs locales, gracias a su tamaño de 0.5B.
- Automatización doméstica en domótica: uso como motor de agente que invoca funciones de control de dispositivos (luces, sensores, climatización) localmente sin conexión a servicios externos.
- Agente de consulta meteorológica en aplicaciones móviles: integración en apps Android o iOS para traducir preguntas en inglés o tailandés a llamadas de API estructuradas.
- Pruebas de concepto de agentes funcionales en CPU: desplegado en entornos sin GPU para validar pipelines de tools antes de escalar a modelos mayores de la familia SakThai.
- Atención al cliente en mercados tailandeses: asistente conversacional multi-turno para consultas simples con invocación de funciones de consulta de pedidos, aunque limitado por el contexto no especificado.
- Clasificación y extracción estructurada: generación de JSON con campos extraídos de texto de usuario para integrar en flujos de automatización de bajo coste.

## Benchmarks y rendimiento
La model card individual de esta versión no publica resultados propios de benchmarks. Sin embargo, la card de familia incluye la siguiente tabla comparativa de modelos SakThai, de la que se extraen los datos del modelo recomendado sustituto (sft-v8) y de otros tamaños. No se han encontrado métricas específicas para sft-v2.

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selección | bench-v2 estricto |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | no disponible |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | no disponible |
| sakthai-context-0.5b-merged-v8 (sustituto recomendado) | 0,5B | Pesos completos | 47,6% | 84,4% | 32,0% |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | Adaptador LoRA | 47,6% | 84,4% | 32,0% |
| sakthai-context-0.5b-tools-sft-v10 | 0,5B | Adaptador LoRA | 44,4% | 83,6% | 31,0% |

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1 GB para el modelo fusionado de 0.5B en cuantización baja; el adaptador LoRA requiere cargar el modelo base, por lo que el consumo es similar.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU y en aceleradores edge.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, incluidas GTX 1060 o superiores; también en Apple Silicon.
- Opciones de despliegue: Transformers con PEFT (AutoPeftModelForCausalLM), llama.cpp para modelos fusionados en GGUF, Ollama y vLLM para modelos base compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Rendimiento (BFCL v3 AST) |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v2 (este) | 0.5B | no disponible | LoRA | Apache-2.0 | no disponible |
| sakthai-context-0.5b-tools-sft-v8 | 0.5B | no disponible | LoRA | Apache-2.0 | 47,6% |
| sakthai-context-0.5b-merged-v8 | 0.5B | no disponible | Pesos completos | Apache-2.0 | 47,6% |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | no disponible | LoRA | Apache-2.0 | 65,6% |

## Limitaciones y advertencias
- Modelo obsoleto: la model card indica explícitamente que sft-v2 está deprecado y recomienda usar sakthai-context-0.5b-tools-sft-v8 o merged-v8.
- Sesgos conocidos: no se han documentado, pero al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base preentrenado.
- Riesgo de alucinación: existente, como en cualquier modelo de 0.5B de parámetros, especialmente en llamadas a herramientas fuera de distribución.
- Limitaciones de idioma: solo inglés y tailandés; no se garantiza un rendimiento correcto en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base y su licencia.
- Caveat de producción: el tamaño de 0.5B implica capacidades limitadas de razonamiento y planificación multi-paso; no recomendado para agentes complejos sin validación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v2
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Adaptador recomendado sustituto: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo fusionado recomendado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Librería TRL: https://github.com/huggingface/trl
