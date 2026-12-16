# KonoyoBC/TWNM

## Resumen

TWNM (The World is Not Mono) es un conjunto de checkpoints de código abierto para un modelo de audio-lenguaje espacial desarrollado por KonoyoBC. El objetivo es dotar a los grandes modelos de audio-lenguaje (LALM) de capacidad de comprensión espacial real mediante la incorporación de audio en formato de ambisonics de primer orden (FOA, first-order ambisonics) en lugar de audio monofónico. El repositorio publica los pesos entrenados del codificador espacial, el proyector híbrido y los adaptadores LoRA, que deben combinarse con un decodificador base congelado Audio-Flamingo-3 / Qwen2.5-7B y el codificador semántico Whisper nativo de AF3.

La propuesta técnica se articula en cuatro etapas: un codificador FOA sin pérdidas de 129 bins (con variantes baseline EINV2 y Sp-ACCDOA), un proyector híbrido denso, un ajuste supervisado (SFT) con LoRA y una etapa final de optimización SAPO. El checkpoint principal (`stage4_sapo_full/best.pt`) alcanza un 61,50 % en el benchmark interno `test1000_v2`, lo que supone una mejora de 15,50 puntos porcentuales frente al control monofónico W-only, y un 53,20 % en STARSS23-QA-500. El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0, con la salvedad de que los términos de los datasets upstream son de solo investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador espacial FOA (129 bins) + proyector híbrido denso + LoRA sobre decodificador congelado Audio-Flamingo-3 / Qwen2.5-7B |
| Parametros totales | no disponible (el decodificador base Qwen2.5-7B aporta aproximadamente 7,6 mil millones; el tamaño exacto de los adaptadores no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (con términos de solo investigación para datasets upstream según NOTICE.md) |
| Formato de pesos | checkpoints PyTorch (.pt), verificados con SHA-256 mediante `seed_20261207_manifest.json` |

## Arquitectura y entrenamiento

El sistema se construye sobre un decodificador congelado Audio-Flamingo-3 / Qwen2.5-7B y el codificador semántico Whisper nativo de AF3. La innovación principal reside en el codificador espacial FOA, que procesa audio ambisonics de primer orden en convención ACN `[W, Y, Z, X]` con polaridad izquierda-positiva. El entrenamiento se organiza en cuatro etapas: la etapa 1 entrena el codificador FOA sin pérdidas de 129 bins en dos fases (fase I con datos sintéticos de estado estacionario y fase II con una mezcla 70/30 sim-to-real sobre STARSS23); la etapa 2 entrena un proyector híbrido denso P2; la etapa 3 aplica SFT con LoRA sobre el proyector y el decodificador; y la etapa 4 aplica optimización SAPO durante 800 pasos.

Se emplea una semilla global única (`20261207`) para garantizar reproducibilidad. La etapa 1 incluye dos baselines comparativos, EINV2 y Sp-ACCDOA, que permiten aislar la contribución del diseño del codificador. El checkpoint de la fase II del codificador sin pérdidas reporta una mejora de +23,41 pp en el apéndice H respecto a las alternativas. La etapa 3 compara de forma controlada el ajuste con audio FOA completo frente a un control monofónico W-only, demostrando que la ganancia proviene de la información espacial y no del ajuste genérico.

## Capacidades

- Comprensión espacial de audio en formato FOA: localización de fuentes (DOA), conteo de fuentes y estimación de distancia.
- Respuesta a preguntas sobre escenas sonoras (audio question answering) con información direccional.
- Razonamiento multi-paso sobre escenas de audio, con consistencia ante permutación de opciones del 88,60 % en el checkpoint final.
- Integración con el pipeline de Audio-Flamingo-3 / Qwen2.5-7B para generación de texto condicionada por audio.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Localización de fuentes en salas y entornos reales: el codificador FOA de la etapa 1 reporta un MAE de DOA de 16,34° y un MAE de distancia de 0,385 m sobre STARSS23, lo que lo hace adecuado para sistemas de monitorización acústica que necesitan identificar dirección y distancia de eventos sonoros.
- Análisis de escenas para robótica y vehículos autónomos: la combinación de conteo de fuentes (77,5 % en STARSS23) y localización permite alimentar módulos de percepción que deben distinguir múltiples fuentes simultáneas en el entorno.
- Sistemas de asistencia auditiva: el modelo puede responder preguntas sobre la procedencia de sonidos en una escena, útil para aplicaciones de accesibilidad que describen el entorno sonoro al usuario.
- Evaluación de calidad de grabaciones espaciales: el benchmark público TWNM-FOA-Benchmark y el evaluador online permiten medir la capacidad espacial de modelos antes de desplegarlos en producción.
- Investigación en modelos de audio-lenguaje: los checkpoints por etapa (codificador, proyector, SFT y SAPO) permiten reproducir ablaciones y comparar baselines EINV2 y Sp-ACCDOA en condiciones controladas.
- Generación de descripciones de escenas para vigilancia y seguridad: el modelo puede combinar la información direccional con el decodificador de lenguaje para producir descripciones textuales de eventos sonoros con atributos espaciales.
- Desarrollo de agentes conversacionales con conciencia espacial: al integrarse en el pipeline de AF3, el modelo puede mantener diálogos multi-turno sobre lo que se escucha y desde dónde.

## Benchmarks y rendimiento

| Checkpoint | Benchmark | Resultado |
|---|---|---|
| `stage1_lossless_v2_phase1/best.pt` | Sim Count | 90,8 % |
| `stage1_lossless_v2_phase1/best.pt` | DOA MAE | 7,65° |
| `stage1_lossless_v2_phase1/best.pt` | 5s count | 92,6 % |
| `stage1_lossless_v2_phase2/best.pt` | STARSS23 Count | 77,5 % |
| `stage1_lossless_v2_phase2/best.pt` | DOA MAE | 16,34° |
| `stage1_lossless_v2_phase2/best.pt` | Dist MAE | 0,385 m |
| `stage1_einv2_v2_phase2/best.pt` | STARSS23 Count | 73,7 % |
| `stage1_einv2_v2_phase2/best.pt` | DOA MAE | 16,64° |
| `stage1_einv2_v2_phase2/best.pt` | Dist MAE | 0,460 m |
| `stage1_sp_accdoa_v2_phase2/best.pt` | STARSS23 Count | 73,4 % |
| `stage1_sp_accdoa_v2_phase2/best.pt` | DOA MAE | 17,56° |
| `stage1_sp_accdoa_v2_phase2/best.pt` | Dist MAE | 0,464 m |
| `stage2_p2/best.pt` | test1000_v2 | 40,20 % |
| `stage3_w_only_sft/best.pt` | test1000_v2 | 46,00 % (Spatial 33,81 %) |
| `stage3_full_foa_sft/best.pt` | test1000_v2 | 60,10 % (+14,10 pp vs W-only, p=3,56e-14) |
| `stage3_full_foa_sft/best.pt` | STARSS23-QA-500 | 47,60 % |
| `stage4_sapo_full/best.pt` | test1000_v2 | 61,50 % (+15,50 pp vs W-only, p=2,68e-16) |
| `stage4_sapo_full/best.pt` | synth_dev_v3 | 68,40 % |
| `stage4_sapo_full/best.pt` | STARSS23-QA-500 | 53,20 % (+5,60 pp vs SFT, p=9,06e-3) |
| `stage4_sapo_full/best.pt` | Option-shuffle consistency | 88,60 % |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 1,0 GB, pero la inferencia completa requiere cargar el decodificador base Audio-Flamingo-3 / Qwen2.5-7B congelado, lo que eleva el requisito a varios GB adicionales según la cuantización elegida.
- GPU recomendadas: no disponible. Por el tamaño del decodificador base (Qwen2.5-7B), se requiere al menos una GPU con suficiente memoria para un modelo de 7B; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; un modelo de 7B en cuantización de 4 bits suele caber en GPUs de 16-24 GB, pero no se confirma en la documentación.
- Opciones de despliegue: no disponible. La librería declarada es PyTorch y los pesos son checkpoints `.pt`, sin formatos GGUF ni integraciones documentadas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TWNM (KonoyoBC) | Decodificador 7B + adaptadores | no disponible | Audio-lenguaje espacial FOA | Apache 2.0 (datasets upstream solo investigación) | Hugging Face, checkpoints por etapa |
| Audio-Flamingo-3 | no disponible | no disponible | Audio-lenguaje monofónico | no disponible | Base congelado usado por TWNM |
| Qwen2.5-7B | ~7,6B | no disponible | Lenguaje | no disponible | Decodificador base usado por TWNM |

No se dispone de datos suficientes para comparar TWNM con alternativas de audio-lenguaje espacial de la misma categoría; la información proporcionada no incluye otros modelos comparables con métricas de DOA o conteo de fuentes.

## Limitaciones y advertencias

- Los términos de los datasets upstream son de solo investigación según `NOTICE.md`, lo que puede restringir el uso comercial aunque la licencia del repositorio sea Apache 2.0.
- El modelo solo soporta inglés; no se documenta cobertura multilingüe.
- Los checkpoints no son autónomos: requieren el decodificador congelado Audio-Flamingo-3 / Qwen2.5-7B y el codificador Whisper de AF3, lo que añade dependencias y complejidad de despliegue.
- No se han publicado datos de sesgos, tasas de alucinación ni comportamiento en dominios fuera de los benchmarks reportados.
- La convención FOA es específica (ACN `[W, Y, Z, X]` con polaridad izquierda-positiva); usar otra convención de entrada puede degradar el rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- No se documentan requisitos de hardware, latencia ni opciones de cuantización, lo que dificulta la planificación de despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/KonoyoBC/TWNM
- Código y reproducción: https://github.com/Konoyo-014/TWNM
- Benchmark público v2: https://huggingface.co/datasets/KonoyoBC/TWNM-FOA-Benchmark
- Evaluador online y leaderboard: https://huggingface.co/spaces/KonoyoBC/TWNM-FOA-Evaluator
