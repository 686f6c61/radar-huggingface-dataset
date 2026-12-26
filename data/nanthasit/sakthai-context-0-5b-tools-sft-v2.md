# Nanthasit/sakthai-context-0.5b-tools-sft-v2

## Resumen

SakThai Context 0.5B Tools SFT v2 es un adaptador LoRA (PEFT) para generación de texto especializado en *tool calling* y llamada estructurada a funciones, desarrollado por Nanthasit (House of Sak). Se construye sobre el modelo base Nanthasit/sakthai-context-0.5b-tools, a su vez derivado de Qwen2.5-0.5B-Instruct, lo que le confiere una arquitectura transformer densa de aproximadamente 0,5 mil millones de parámetros.

El adaptador se ha entrenado con SFTTrainer de TRL para producir invocaciones JSON precisas en entornos de bajos recursos (Raspberry Pi 5, dispositivos móviles, equipos de CPU en el edge). Su relevancia radica en ofrecer capacidades de agente y function calling con una huella de memoria muy reducida, en inglés y tailandés.

Un dato crítico: el propio autor marca esta versión como **deprecada** y recomienda migrar a sakthai-context-0.5b-tools-sft-v8 (47,6 % BFCL v3 AST) o al modelo fusionado sakthai-context-0.5b-merged-v8, ambos con puntuaciones superiores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2.5-0.5B-Instruct con adaptador LoRA (PEFT) |
| Parámetros totales | ~0,5 mil millones (modelo base) más adaptador LoRA de tamaño no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio usa pesos en bfloat16/float32; cuantizaciones GGUF u otras no listadas) |
| Idiomas soportados | en, th |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); sin archivos GGUF publicados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen2.5-0.5B-Instruct, por lo que hereda la arquitectura transformer decoder-only del modelo base con atención por ventana y RoPE. El entrenamiento se realizó con SFTTrainer de TRL (supervised fine-tuning) sobre el modelo base sakthai-context-0.5b-tools, con el objetivo específico de precisión en function calling e invocación JSON.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas de inferencia (decodificación especulativa, atención linear, etc.). La librería declarada es PEFT y el pipeline, text-generation.

## Capacidades

- Generación de texto conversacional en inglés y tailandés.
- Tool calling y function calling con salida JSON estructurada.
- Integración con plantillas de chat que admiten el parámetro `tools` (apply_chat_template).
- Uso en modo agente simple (single-step tool selection y generación de argumentos).
- Despliegue en entornos de bajos recursos (edge, Raspberry Pi, móvil).
- No dispone de capacidades de visión, audio ni modos de razonamiento extendido (thinking) según la información disponible.
- Multi-turno: soportado por la plantilla de chat del modelo base; longitud de contexto no publicada.

## Casos de uso

- **Asistente de agente en edge**: ejecutar en Raspberry Pi 5 o dispositivos móviles un agente que selecciona herramientas (clima, calendario, control IoT) y genera los argumentos JSON correspondientes, con huella mínima de memoria.
- **Automatización en CPU de bajo coste**: servir un endpoint de function calling en un servidor sin GPU para prototipos o entornos embebidos; el adaptador LoRA añade poca huella adicional.
- **Integración con APIs de terceros en inglés y tailandés**: el modelo puede convertir consultas naturales en llamadas estructuradas a servicios REST, aprovechando su soporte bilingüe en/comercial.
- **Pruebas de pipeline de tool calling antes de escalar**: validar lógica de agente y esquemas JSON en 0,5B antes de migrar a modelos mayores (por ejemplo, sakthai-context-1.5b-tools-sft-v7 o 3b-merged-v8.1).
- **Prototipos de agentes en notebooks o entornos de investigación**: cargar con AutoPeftModelForCausalLM y experimentar con plantillas de herramientas y temperas bajas (0,3 en el ejemplo del autor).
- **Filtros o clasificadores de intención con salida estructurada**: usar el modelo para decidir si la consulta requiere llamada a herramienta y, en tal caso, emitir el JSON; útil en enrutado previo en arquitecturas de microservicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta versión en la información disponible. La model card no incluye puntuaciones de esta versión concreta; solo referencias a versiones más recientes:

| Modelo de la familia | Tamaño | Tipo | Estado | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v8 | 0,5B | pesos completos | Recomendado | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | adaptador | Recomendado | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-0.5b-tools-sft-v10 | 0,5B | adaptador | Rechazado | 44,4 % | 83,6 % | 31,0 % |
| sakthai-context-0.5b-merged-v9 | 0,5B | pesos completos | Público | 44,2 % | 83,8 % | 30,7 % |
| **sakthai-context-0.5b-tools-sft-v2 (este)** | 0,5B | adaptador | **Deprecado** | no disponible | no disponible | no disponible |

Los datos BFCL v3 AST corresponden a la evaluación externa Non-Live AST (1.240 filas) del leaderboard del autor.

## Requisitos de hardware

- **VRAM estimada**: ~1 GB en bfloat16 para el modelo base de 0,5B, más pequeño incremento del adaptador LoRA; no publicada cifra oficial.
- **GPU recomendadas**: cualquiera con más de ~1-2 GB de VRAM; el autor enfatiza despliegue en CPU, Raspberry Pi 5 y móviles.
- **Cabe en GPU consumer**: sí, en cualquier GPU consumer moderna (RTX 3060/4060 y superiores) con margen amplio; también en CPU.
- **Opciones de despliegue**: Transformers con PEFT (`AutoPeftModelForCausalLM`), integración con plantillas de chat; soporte de vLLM, llama.cpp, Ollama o TGI no está documentado para este adaptador.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v2 (este) | 0,5B (LoRA) | no disponible | no disponible | Apache-2.0 | Deprecado |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B (LoRA) | no disponible | 47,6 % | Apache-2.0 | Recomendado |
| sakthai-context-0.5b-merged-v8 | 0,5B (pesos completos) | no disponible | 47,6 % | Apache-2.0 | Recomendado; ~1 GB |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B (LoRA) | no disponible | 65,6 % | Apache-2.0 | Recomendado en su tamaño |
| sakthai-context-3b-merged-v8.1 | 3B (pesos completos) | no disponible | 86,5 % | Apache-2.0 | Flagship |

## Limitaciones y advertencias

- **Modelo deprecado**: el propio autor desaconseja su uso y recomienda v8 o superior.
- **Rango competencial limitado**: con 0,5B de parámetros, la precisión en tool calling complejo es baja (las versiones recomendadas rondan el 47,6 % BFCL v3 AST, y esta versión no publica puntuación).
- **Idiomas**: solo inglés y tailandés; no hay despliegue documentado en castellano u otros idiomas.
- **Sin benchmarks propios**: no hay datos verificables de rendimiento para esta versión concreta, lo que dificulta evaluarla en producción.
- **Longitud de contexto no documentada**: imposibilita garantizar conversaciones multi-turno largas.
- **Formato solo PEFT**: requiere cargar el modelo base sakthai-context-0.5b-tools y aplicar el adaptador; no hay pesos fusionados ni GGUF publicados para esta versión.
- **Riesgo de alucinación en argumentos**: como todo modelo pequeño entrenado con SFT, puede inventar parámetros o valores en JSON; conviene validación estricta con un esquema (jsonschema o Pydantic).
- **Licencia Apache-2.0**: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte y la deprecación indica abandono del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v2
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Recomendado 0,5B adaptador: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Recomendado 0,5B fusionado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo fusionado v9: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Adaptador v10 (rechazado): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Balanced 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Repositorio TRL: https://github.com/huggingface/trl
