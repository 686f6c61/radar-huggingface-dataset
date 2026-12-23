# Carangueijo-Labs/Carangas-4B-MLX-4bit

## Resumen

Carangas-4B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Carangas-4B de Carangueijo-Labs, un modelo denso de 4,2 mil millones de parametros orientado a portugues (con enfasis en pt-BR) e ingles. Esta variante esta optimizada para ejecutarse en Apple Silicon (M1/M2/M3/M4) mediante la libreria `mlx-lm`, lo que permite inferencia local en equipos de consumo con un uso de memoria reducido (aproximadamente 2,6 GB de RAM en un M3 Pro segun la model card).

El modelo se presenta como una alternativa ligera para tareas de razonamiento, codigo y conocimiento general en portugues, con resultados competitivos en benchmarks como ENEM, BLUEX, MMLU-Pro y HumanEval frente a otros modelos de tamano similar como Qwen3.5-4B, S5-nano o Tucano3-4B-Instruct. Su relevancia radica en ofrecer una opcion de codigo abierto (Apache-2.0) que se ejecuta en portatiles Mac sin GPU dedicada, manteniendo un rendimiento razonable en tareas en portugues.

La cuantizacion a 4 bits sacrifica algo de fidelidad factual frente a la version de 8 bits (segun advierte el propio autor), pero multiplica el throughput (aproximadamente 51 tok/s frente a 29 tok/s en MLX-8bit) y reduce el consumo de memoria a menos de la mitad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 4,2B (segun la tabla de benchmarks del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base ofrece tambien Q4 imatrix y MLX-8bit |
| Idiomas soportados | Portugues (pt, pt-BR), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Carangas-4B v2 es un transformer denso de 4,2B parametros construido sobre la arquitectura Qwen3.5 (segun el tag `qwen3_5` de la ficha). Esta variante concreta es una cuantizacion de 4 bits realizada con la libreria MLX de Apple, pensada para ejecucion en Apple Silicon. El modelo base tiene una version Q4 imatrix de 2,74 GB, y esta variante MLX-4bit ocupa aproximadamente 2,6 GB de RAM en un M3 Pro.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La model card menciona un "modo thinking" configurable mediante `enable_thinking` en la plantilla de chat, lo que sugiere que el modelo fue entrenado con capacidades de razonamiento extendido (etiquetas think), aunque los benchmarks se reportan con `enable_thinking=False`.

## Capacidades

- Generacion de texto en portugues (pt-BR) e ingles.
- Razonamiento y conocimiento general, evaluado en ENEM, BLUEX y MMLU-Pro.
- Generacion de codigo, evaluado en HumanEval con 80,49% pass@1 en el modelo base.
- Modo thinking configurable (activado o desactivado via `enable_thinking` en la plantilla de chat).
- Conversacion multi-turno mediante plantilla de chat (compatible con `mlx_lm.chat`).
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo en portatiles Apple Silicon (M1-M4) mediante `mlx-lm` sin GPU dedicada, con un consumo de RAM de aproximadamente 2,6 GB, ideal para desarrollo y pruebas offline.
- Asistente de codigo en portugues: generar y explicar codigo en pt-BR con un rendimiento de 80,49% pass@1 en HumanEval (modelo base), adecuado para autocompletado y revision en entornos de desarrollo locales.
- Educacion y preparacion de examenes: el modelo rinde en ENEM (76,03%) y BLUEX (68,73%), por lo que puede usarse como tutor de preguntas y respuestas en portugues para estudiantes brasileiros.
- Prototipado rapido de chatbots en portugues: gracias a la plantilla de chat y al modo thinking configurable, sirve para iterar en diseno de conversaciones sin infraestructura cloud.
- Procesamiento de texto en portugues en entornos con restricciones de privacidad: al ejecutarse localmente, permite tratar documentos sensibles sin enviar datos a servicios externos.
- Evaluacion comparativa de modelos: util como referencia ligera en harness deterministicos junto a otros modelos de 4B, con licencia Apache-2.0 que facilita su redistribucion en investigacion.
- Generacion de contenido en pt-BR para blogs o documentacion tecnica, aprovechando el soporte nativo del idioma y la licencia permisiva para uso comercial.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base Carangas-4B v2 (no a la version MLX-4bit), evaluados en modo instruct con `enable_thinking=False` y decodificacion greedy en HumanEval, segun la model card:

| Modelo | Parametros | ENEM Full (1.431) | BLUEX Full (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---|---|---|---|---|---|
| Carangas-4B (v2) | 4,2B dense | 76,03% | 68,73% | 50,20% | 80,49% (132/164) | 68,86% |
| Qwen3.5-4B | 4,2B dense | 74,21% | 67,74% | 48,20% | 83,54% (137/164) | 68,42% |
| Carangas-26B | 26,4B Looped MoE (5,4B act) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| S5-nano | 4,2B dense | 79,47% | 69,46% | 45,80% | 65,85% (108/164) | 65,15% |
| Qwen3-4B | 4,0B dense | 69,81% | 58,10% | 36,00% | 79,27% (130/164) | 60,79% |
| Tucano3-4B-Instruct | 4,0B dense | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |

Nota: la model card indica que la version 4-bit MLX prioriza ahorro de memoria (~51 tok/s, ~2,6 GB RAM en M3 Pro) frente a la version MLX-8bit (~29 tok/s, ~4,7 GB RAM), recomendando la 8-bit para maxima fidelidad factual. No se publican benchmarks especificos de la variante 4-bit.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,6 GB de RAM en un Apple M3 Pro para la version MLX-4bit (segun la model card); el repo ocupa 4,8 GB en disco.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4) mediante MLX. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.chat` o `mlx_lm.generate` via `uvx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput estimados: aproximadamente 51 tok/s en M3 Pro para la version 4-bit (frente a ~29 tok/s en MLX-8bit).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-4B (base) | 4,2B dense | No disponible | 68,86% | Apache-2.0 | Hugging Face |
| Qwen3.5-4B | 4,2B dense | No disponible | 68,42% | No disponible en la informacion | Hugging Face |
| S5-nano (maritaca-ai) | 4,2B dense | No disponible | 65,15% | No disponible en la informacion | Hugging Face |
| Tucano3-4B-Instruct | 4,0B dense | No disponible | 54,72% | No disponible en la informacion | Hugging Face |

Carangas-4B se posiciona como el mejor de la comparativa en media general (68,86%) y en MMLU-Pro (50,20%) entre los modelos de 4B, aunque Qwen3.5-4B le supera en HumanEval (83,54% frente a 80,49%) y S5-nano en ENEM y BLUEX. La ventaja diferencial de esta variante MLX-4bit es la ejecucion nativa en Apple Silicon con bajo consumo de memoria, algo que no ofrecen las alternativas en el mismo formato.

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce la fidelidad factual frente a la version MLX-8bit, segun advierte el propio autor; para tareas sensibles a la precision se recomienda la 8-bit.
- Solo soporta portugues e ingles; no hay soporte declarado de otros idiomas.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de casos de uso con documentos largos.
- Riesgo de alucinacion inherente a modelos de 4B; no se documentan tasas de alucinacion.
- No se mencionan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial y redistribucion, pero no se detallan restricciones adicionales del autor.
- El formato MLX limita el despliegue a hardware Apple; no es directamente portable a CUDA ni a entornos Linux con GPU NVIDIA sin reconversion.
- Los benchmarks reportados corresponden al modelo base, no a esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-4B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Version MLX-8bit: https://huggingface.co/Carangueijo-Labs/Carangas-4B-MLX-8bit
- Documentacion de la familia: https://github.com/Carangueijo-Labs/carangas-docs
