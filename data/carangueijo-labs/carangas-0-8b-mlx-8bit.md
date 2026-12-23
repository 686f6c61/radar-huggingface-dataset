# Carangueijo-Labs/Carangas-0.8B-MLX-8bit

## Resumen

Carangas-0.8B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo base Carangueijo-Labs/Carangas-0.8B, desarrollado por Carangueijo-Labs. Se trata de un modelo denso de aproximadamente 0,75B de parametros orientado a portugues de Brasil (pt-br) e ingles, y esta optimizado especificamente para ejecucion en Apple Silicon (M1/M2/M3/M4) mediante la libreria mlx-lm.

El modelo parte de la arquitectura qwen3_5 (segun las etiquetas del repositorio) y hereda el entrenamiento del modelo base Carangas-0.8B. La version MLX-8bit busca ofrecer una fidelidad equivalente al BF16 con un consumo de memoria reducido: segun la model card, alcanza unos 141 tokens por segundo y aproximadamente 0,92 GB de RAM en un M3 Pro. El repositorio ocupa 0,8 GB.

Su relevancia radica en que permite ejecutar localmente en portatiles y equipos Mac un modelo afinado para portugues brasileño con requisitos de memoria muy bajos, lo que facilita prototipado y despliegue en entornos sin GPU dedicada. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer denso, segun etiquetas del repo) |
| Parametros totales | 0,75B (0.8B nominal) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (version cuantizada del base; el base dispone de Q4 segun la model card) |
| Idiomas soportados | pt (pt-br), en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada a 8 bits en MLX del modelo base Carangueijo-Labs/Carangas-0.8B, que segun las etiquetas del repositorio emplea la arquitectura qwen3_5 en configuracion densa de 0,75B de parametros. La cuantizacion MLX-8bit esta disenada para Apple Silicon y, segun la model card, mantiene una fidelidad equivalente al BF16.

No se han publicado en la informacion disponible datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo soporta un modo "thinking" desactivable mediante el parametro `enable_thinking` en la configuracion de plantilla de chat, lo que sugiere que el entrenamiento incluyo un modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto en portugues de Brasil e ingles.
- Razonamiento con modo "thinking" opcional, desactivable mediante `enable_thinking=false` en la plantilla de chat.
- Generacion de codigo (evaluado con HumanEval pass@1 en la familia de modelos).
- Capacidades multilingues limitadas a pt y en.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision o audio.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.chat` o `mlx_lm.generate` para experimentar con generacion de texto en portugues sin necesidad de GPU dedicada, aprovechando el bajo consumo de memoria (~0,92 GB en M3 Pro).
- Aplicaciones de escritorio para usuarios brasileños: integrar el modelo en apps nativas de macOS para tareas de redaccion, resumen o asistencia textual en pt-br, con latencia baja (~141 tok/s en M3 Pro).
- Generacion de codigo asistida en entornos sin conexion: el modelo base obtiene 37,20% en HumanEval pass@1, adecuado para autocompletado o sugerencias basicas en editores locales.
- Educacion y experimentacion: servir como modelo de referencia pequeno para estudiar tecnicas de cuantizacion MLX y comparar fidelidad frente a BF16.
- Clasificacion y etiquetado de texto en portugues: usar el modelo para tareas de procesamiento de lenguaje natural en pt-br con requisitos de hardware minimos.
- Evaluacion de modelos: reproducir los benchmarks de la familia (ENEM, BLUEX, MMLU-Pro, HumanEval) en modo instruct con decodificacion greedy para validar el rendimiento en un entorno local.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base Carangas-0.8B (no a la version MLX-8bit) segun la model card, evaluados en modo instruct con `enable_thinking=False` y decodificacion greedy en HumanEval:

| Modelo | Parametros | ENEM Full (1.431) | BLUEX Full (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Avg |
|---|---|---:|---:|---:|---:|---:|
| Carangas-0.8B | 0,75B dense | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen3.5-0.8B | 0,75B dense | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Tucano3-0.5B-Instruct | 0,5B dense | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

No se han publicado resultados de benchmarks especificos para la version MLX-8bit en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,92 GB de RAM en un Apple M3 Pro segun la model card; el repositorio ocupa 0,8 GB.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 (optimizado para MLX). No hay datos sobre GPUs NVIDIA.
- Cabe en equipos consumer: si, en Mac con chip Apple Silicon.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat`, `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 141 tokens por segundo en M3 Pro segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ENEM | BLUEX | MMLU-Pro | HumanEval | Licencia |
|---|---|---|---|---|---|---|---|
| Carangas-0.8B (base) | 0,75B dense | no disponible | 52,30% | 45,07% | 25,00% | 37,20% | Apache-2.0 |
| Qwen3.5-0.8B | 0,75B dense | no disponible | 40,71% | 36,33% | 26,60% | 32,93% | no disponible |
| Tucano3-0.5B-Instruct | 0,5B dense | no disponible | 52,34% | 40,91% | 15,80% | 14,02% | no disponible |

La version MLX-8bit conserva las caracteristicas del base Carangas-0.8B pero con cuantizacion optimizada para Apple Silicon. Frente a Qwen3.5-0.8B, Carangas-0.8B mejora notablemente en ENEM, BLUEX y HumanEval, con un MMLU-Pro ligeramente inferior. Frente a Tucano3-0.5B-Instruct, Carangas-0.8B obtiene mejor rendimiento en BLUEX, MMLU-Pro y HumanEval, con ENEM practicamente identico.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el tamano reducido (0,75B) implica mayor probabilidad de errores factuales en tareas complejas.
- Limitaciones de contexto o idioma: solo se declara soporte para pt y en; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones relevantes.
- Caveats para produccion: el modelo esta optimizado exclusivamente para Apple Silicon via MLX; no hay informacion sobre despliegue en otros entornos. Los benchmarks publicados corresponden al modelo base, no a la version MLX-8bit. El alcance del recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Documentacion de la familia: https://github.com/Carangueijo-Labs/carangas-docs
