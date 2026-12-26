# i-and-others/anj-1-block-mdlm-50m

## Resumen

ANJ-1 Block MDLM (50M, Turkish) es un modelo de lenguaje de tipo diffusion model enmascarado por bloques (block diffusion / MDLM) entrenado desde cero para turco por la organizacion I&Others (autores Muhammet Arslan y Umut Yanik). Con 50.148.864 parametros, forma parte de una suite de cuatro modelos de tamano identico pensada para comparar arquitecturas de forma reproducible, no para uso productivo.

Su rasgo diferencial es el mecanismo de decodificacion: causal entre bloques pero bidireccional dentro del bloque activo (block_size=32), compatible con KV-cache y con decodificacion WFC y backtracking. Esto lo convierte en un banco de pruebas para investigacion sobre decodificacion en modelos de difusion textual, calibracion y comparativa arquitectonica.

Se entreno sobre 999,8 millones de tokens turcos (FineWeb2-HQ, finepdfs-edu y Wikipedia) con un tokenizador BPE byte-level propio de 16.384 entradas. Su relevancia actual es cientifica: aporta una referencia abierta y trazable para idiomas con pocos recursos como el turco, con resultados verificados en Belebele-TR, ARC-TR y HakemBench, y con explicitas advertencias del autor sobre sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block Diffusion / Masked Diffusion Language Model (MDLM), causal entre bloques y bidireccional dentro del bloque activo (block_size=32) |
| Parametros totales | 50.148.864 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (seq_len de entrenamiento); no se especifica extension en inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/PyTorch; no se listan formatos cuantizados) |
| Idiomas soportados | Turco (tr) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0) |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

ANJ-1 Block MDLM es un modelo de difusion enmascarada por bloques: la generacion es causal entre bloques de 32 tokens, pero dentro del bloque activo la atencion es bidireccional. El modelo es compatible con KV-cache y soporta decodificacion con WFC (wave function collapse) y backtracking, tecnicas que el autor estudia como parte de su agenda de investigacion en decodificacion difusiva.

El entrenamiento se realizo en una NVIDIA A100-SXM4-40GB en BF16, con seq_len=512, batch efectivo de 64 (32.768 tokens por paso) y seed=42. El corpus suma 999.791.442 tokens turcos: 60% de epfml/FineWeb2-HQ, 25% de HuggingFaceFW/finepdfs-edu y 15% de wikimedia/wikipedia. El tokenizador es un BPE byte-level turco personalizado con vocabulario de 16.384 entradas (tokenizer.json). Se declara una descontaminacion exhaustiva con 0 de 9.030 coincidencias exactas de sondas de 16 tokens en ufakai/HakemBench y en los 7 benchmarks de tr-eval-harness (0,000%). No se documenta en la informacion disponible el uso de RLHF ni DPO, lo que es coherente con su naturaleza de modelo base.

## Capacidades

- Generacion de texto en turco mediante decodificacion difusiva por bloques (block_size=32).
- Decodificacion causal entre bloques y bidireccional dentro del bloque activo, con soporte de KV-cache.
- Decodificacion con WFC y backtracking, orientada a investigacion sobre estrategias de decodificacion.
- Evaluacion de conocimiento y comprension lectora en turco (Belebele-TR, ARC-TR).
- Evaluacion de calibracion y comportamiento en HakemBench (Brier score, ECE, eleccion multiple).
- Modelo base: no dispone de ajuste por instrucciones ni de modo de razonamiento explicito.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Investigacion en decodificacion difusiva: sirve como referencia abierta para comparar decodificacion por bloques con WFC y backtracking frente a decodificacion autoregresiva clasica en un presupuesto de 50M de parametros.
- Estudios de calibracion: los datos publicados de HakemBench (Brier 0,5237 y ECE 0,1478) permiten reproducir analisis de calibracion en modelos pequenos para turco.
- Comparativa de arquitecturas con presupuesto controlado: al estar emparejado en parametros con los otros tres modelos de la suite ANJ-1, permite aislar el efecto de la arquitectura sin confundirlo con el tamano.
- Investigacion en lenguas de bajos recursos: base reproducible para experimentos de tokenizacion BPE turca (vocabulario de 16.384) y de mezclas de corpus (FineWeb2-HQ, finepdfs-edu, Wikipedia).
- Educacion y didactica de modelos de difusion: el visualizador interactivo publicado por el autor facilita explicar el proceso de difusion enmascarada por bloques en clase o talleres.
- Punto de partida para fine-tuning academico: los 999,8M de tokens turcos y la licencia MITNC-1.0 permiten experimentos de ajuste supervisado en entornos de investigacion.
- Evaluacion de pipelines de benchmark en turco: integrable en tr-eval-harness como modelo de referencia de bajo coste computacional.

## Benchmarks y rendimiento

Resultados zero-shot verificados publicados en la model card:

| Metrica | Resultado |
|---|---:|
| Mejor loss de validacion (1B tokens) | 4,7708 (ppl = 118,05) |
| Belebele-TR (n=900, acc_norm) | 30,56% |
| ARC-TR (n=1.172, acc_norm) | 22,10% |
| HakemBench v1.0 Overall (n=4.275, 0% en entrenamiento) | 34,11% |
| HakemBench noul Brier | 0,5237 |
| HakemBench noul ECE | 0,1478 |
| HakemBench choice Acc (n=320) | 50,31% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para este modelo. El informe del autor incluye una comparativa de 10 modelos frente a ufakai/ufakzeka-1 (182,5M), pero los valores concretos de esa comparativa no estan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 0,1 GB de pesos (50M de parametros), mas overhead de activaciones y KV-cache; el repo ocupa 0,6 GB por incluir checkpoints y artefactos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se entreno en NVIDIA A100-SXM4-40GB, pero no es necesaria para inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch (library_name: pytorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un MDLM con decodificacion difusiva por bloques no es compatible de forma directa con runners autoregresivos estandar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANJ-1 Block MDLM 50M | 50,1M | 512 | Block diffusion / MDLM | MITNC-1.0 | Hugging Face y GitHub |
| ufakai/ufakzeka-1 | 182,5M | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la suite ANJ-1 (4 modelos emparejados) | 50,1M | 512 | no disponible por modelo | MITNC-1.0 | GitHub y Hugging Face |

La comparativa detallada de 10 modelos frente a ufakai/ufakzeka-1 (182,5M) se encuentra en el informe final del repositorio GitHub del autor; los valores no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- Modelo base de investigacion de 50M de parametros: el propio autor indica explicitamente que no esta pensado como chatbot de produccion en turco.
- Riesgo de alucinacion alto derivado del tamano y del regimen de entrenamiento (999,8M de tokens, sin ajuste por instrucciones ni RLHF/DPO documentados).
- Rendimiento bajo en tareas de conocimiento: ARC-TR 22,10% y Belebele-TR 30,56% en acc_norm, muy por debajo de modelos grandes.
- Contexto limitado a 512 tokens según la configuracion de entrenamiento; no se documenta extension en inferencia.
- Solo turco: no hay capacidades multilingues documentadas.
- Licencia MITNC-1.0 con identificador LicenseRef-MITNC-1.0: las condiciones exactas de uso comercial deben revisarse en el archivo LICENSE del repositorio, ya que no se detallan en la model card.
- La decodificacion por bloques con WFC y backtracking requiere herramientas especificas; no funciona con los runners autoregresivos habituales sin adaptacion.
- Los resultados de calibracion (ECE 0,1478) indican margen de mejora en fiabilidad de probabilidades.
- Decontaminacion verificada solo frente a HakemBench y tr-eval-harness, no frente a otros conjuntos externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-and-others/anj-1-block-mdlm-50m
- Organizacion: https://huggingface.co/i-and-others
- Codigo en GitHub: https://github.com/I-and-Others/anj-1
- Informe final: https://github.com/I-and-Others/anj-1/blob/master/reports/final_report.md
- Visualizador interactivo: https://i-and-others.github.io/anj-1/reports/anj1_interactive.html
- Corpus FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Corpus finepdfs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Corpus Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Benchmark HakemBench: https://huggingface.co/datasets/ufakai/HakemBench
- Modelo comparable ufakzeka-1: https://huggingface.co/ufakai/ufakzeka-1
- Apoyo al proyecto: https://buymeacoffee.com/iandothers
