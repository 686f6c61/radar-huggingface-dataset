# asimshah/qwen25-trackf-gated-reasoning

## Resumen

`asimshah/qwen25-trackf-gated-reasoning` es un paquete de investigacion publicado por Asim Shah que contiene adaptadores LoRA, tensores de compuertas (gates) selectivas y utilidades de evaluacion sobre el modelo base Qwen2.5-1.5B-Instruct (Apache-2.0). No es un modelo fusionado ni un checkpoint autonoo: los pesos base se descargan del repositorio original de Qwen en tiempo de inferencia y el paquete aporta los tensores entrenados para reproducir los experimentos de razonamiento matematico descritos en el repositorio companion "Efficient Mathematical Reasoning".

El entrenamiento combina una fase de SFT con LoRA (rango 16, alpha 32, proyecciones q/k/v/o) sobre 593 ejemplos de GSM8K verificados aritmeticamente, seguida de GRPO con grupos de cuatro completions y recompensa numerica exacta mas formato. Sobre esa base se anade una "retrofit" Track F que introduce compuertas headwise en capas seleccionadas (5, 7, 24 y 26 en numeracion uno-based) para estudiar mecanismos de "sink-aware attention".

Su relevancia es metodologica y exploratoria, no de rendimiento: el autor indica explicitamente que la variante sink-aware (65% greedy, 50% sampled pass@1, 70% pass@4) no supera al baseline SFT sin cambios (67.5%, 50%, 70%) en los subconjuntos rapidos fijos. Publicado el 26 de diciembre de 2026, con 0 descargas y 0 likes, es un artefacto de investigacion para reproducir experimentos, no una solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) + LoRA SFT + GRPO + compuertas headwise selectivas |
| Parametros totales | 1.500 millones en el base (Qwen2.5-1.5B-Instruct); adaptadores y compuertas adicionales: 4.358.144 (LoRA SFT), 73.776 (gates de 4 capas) o 516.432 (variante all-layer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (se distribuyen tensores en safetensors; la cuantizacion dependeria del base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores y tensores de compuertas); requiere el base Qwen descargado aparte |

## Arquitectura y entrenamiento

El paquete no redistribuye pesos completos. Incluye adaptadores PEFT (fase SFT y fase GRPO), tensores especificos por variante (`continued_lora`, `all_layer`, `uniform_selective`, `sink_aware`), manifiestos con checksums SHA-256, perfiles de capas y ficheros de compatibilidad. La arquitectura subyacente es el transformer decoder-only de Qwen2.5-1.5B-Instruct, con la innovacion experimental de compuertas headwise aplicadas en cuatro capas (5, 7, 24, 26). En las variantes con gates solo se actualizan los pesos de las compuertas (73.776 parametros en la seleccion de 4 capas; 516.432 en la variante all-layer). La revision fijada del base para las evaluaciones controladas es `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.

El pipeline de entrenamiento consta de: SFT con LoRA rango 16 y alpha 32 sobre 593 ejemplos GSM8K con verificacion aritmetica; GRPO posterior sobre el adaptador SFT con grupos de cuatro completions y recompensa de correccion numerica exacta mas formato; y una retrofit supervisada separada para las compuertas. Los adaptadores gated no son PEFT standalone: requieren el adaptador SFT sin modificar, el base fijado, codigo de carga de compuertas y la seleccion de capas registrada. Cargar `weights.safetensors` con `AutoModelForCausalLM` o un loader PEFT estandar no funciona: es necesario usar `scripts/evaluate_trackf.py` del repositorio `github.com/Asim325/efficient-mathematical-reasoning`.

## Capacidades

- Razonamiento matematico aritmetico limitado al dominio GSM8K (problemas de primaria y secundaria de varias lineas).
- Generacion de texto en ingles en la practica, heredada del base (idiomas no declarados).
- Adaptadores para inferencia con carga via script del repositorio companion, no via PEFT estandar.
- Modo de evaluacion controlada con subconjuntos rapidos fijos (quick subsets) para comparacion de variantes.
- Variantes seleccionables: `continued_lora`, `all_layer`, `uniform_selective`, `sink_aware`.
- No se documentan tool calling, agentes, vision, audio ni thinking mode.

## Casos de uso

- Reproduccion de experimentos de investigacion: permite comparar variantes de compuertas headwise frente al baseline SFT sobre los mismos subconjuntos de GSM8K fijos mediante `scripts/evaluate_trackf.py`.
- Estudio de mecanismos de atencion: la variante sink-aware sirve para analizar empiriamente si las compuertas headwise afectan o no a la precision en tareas aritmeticas, con los resultados 65%/50%/70% publicados.
- Docencia y formacion: los checkpoints de la fase 1 (`phase1/outputs/`) documentan un transformer educativo con el que ilustrar el flujo SFT -> GRPO y la carga selectiva de adaptadores.
- Integracion en pipelines de investigacion con verificacion de integridad: los checksums SHA-256 del `weights_manifest.json` permiten validar la procedencia de los tensores antes de ejecutar evaluaciones.
- Generacion de respuestas a problemas de aritmetica como subcomponente: en un sistema mayor que verifique la respuesta numericamente, el modelo puede servir como generador candidato con recompensa verificable, aunque el base Qwen2.5-1.5B-Instruct sin cambios es igual o mejor en los numeros reportados.
- Benchmark interno de tecnicas de adaptacion parametrica: comparar coste en parametros (73.776 vs 516.432 vs 4.358.144) frente a precision en tareas cerradas de matematica elemental.

## Benchmarks y rendimiento

Resultados reportados por el autor en subconjuntos rapidos fijos de GSM8K:

| Variante | Greedy accuracy | Sampled pass@1 | Pass@4 |
|---|---|---|---|
| `sink_aware` | 65% | 50% | 70% |
| Baseline SFT sin cambios | 67.5% | 50% | 70% |

El autor declara explicitamente que la variante sink-aware no supera a los controles y que estos resultados son evidencia exploratoria, no demostracion de nuevas capacidades ni de ahorro computacional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del base Qwen2.5-1.5B-Instruct en fp16, son aproximadamente 3-4 GB de pesos, mas overhead de activaciones; no consta medicion del autor.
- GPU recomendadas: no disponibles; el autor solo indica que la inferencia necesita un entorno torch con CUDA compatible. Para la inspeccion de ficheros y restauracion por checksum no se requiere GPU ni descarga del base.
- Cabe en GPU de consumo (por tamano del base 1.5B), aunque no hay confirmacion del autor para las variantes con compuertas.
- Opciones de despliegue: solo el script del repositorio `efficient-mathematical-reasoning` (`scripts/evaluate_trackf.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Modelos publicados con adaptadores sobre Qwen2.5-1.5B-Instruct para razonamiento matematico con licencias permisivas:

| Modelo | Base | Contexto | Resultado GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asimshah/qwen25-trackf-gated-reasoning` | Qwen2.5-1.5B-Instruct | no disponible | 65-67,5% greedy (subconjuntos rapidos) | Apache-2.0 | HF, 0 descargas, requiere script |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | Qwen2.5 | 32K (segun ficha upstream) | no verificable en la informacion | Apache-2.0 | HF oficial, ampliamente usado |

No se dispone de informacion sobre otros adaptadores comparables con la misma configuracion de entrenamiento; la comparacion de referencia es con el propio modelo base, que en los subconjuntos evaluados rinde igual o ligeramente mejor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; heredados del base Qwen2.5-1.5B-Instruct y del corpus GSM8K (problemas escolares en ingles).
- Riesgo de alucinacion: presente como en cualquier modelo de 1.5B, agravado por un dominio de entrenamiento muy estrecho (593 ejemplos de GSM8K).
- Limitaciones de contexto e idioma: el paquete no declara longitud de contexto ni idiomas; el entrenamiento SFT es en ingles y sobre aritmetica.
- Restricciones de licencia: Apache-2.0 en el base y en los pesos propiedad del autor, sujeto a revision antes de la subida segun la model card; el codigo original de Qiu et al. es MIT y requiere atribucion separada. Se deben preservar atribuciones en `THIRD_PARTY_NOTICES.md`.
- No es un endpoint de inferencia alojado ni un modelo autonomo: cargar los pesos sin el script del repositorio falla o produce resultados incorrectos.
- La model card advierte que esta evidencia no prueba la existencia de atencion libre de sinks (sink-free attention), no demuestra ahorro computacional y no introduce capacidades nuevas.
- Licencia de los PDFs de papers y materiales de curso de terceros no redistribuidos: no se pueden reutilizar sin gestionar permisos.
- Con 0 descargas y 0 likes, no existe comunidad de uso ni veracion independiente de resultados.

## Enlaces

- [Ficha de Hugging Face](https://huggingface.co/asimshah/qwen25-trackf-gated-reasoning)
- [Repositorio companion Efficient Mathematical Reasoning](https://github.com/Asim325/efficient-mathematical-reasoning)
- [Modelo base Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Dataset openai/gsm8k](https://huggingface.co/datasets/openai/gsm8k)
- [Dataset GSM8K (paper)](https://arxiv.org/abs/2110.14168)
- [Referencia a Qiu et al. (codigo MIT citado en la model card)](https://github.com/Asim325/efficient-mathematical-reasoning)
