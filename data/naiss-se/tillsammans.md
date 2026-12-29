# naiss-se/tillsammans

## Resumen
Tillsammans ("juntos" en sueco) es una receta de inferencia y un sistema de reconocimiento automático del habla (ASR) para sueco publicado por NAISS, no un modelo acústico entrenado desde cero. Combina un export cuantizado en CTranslate2 de `KBLab/kb-whisper-large` (revisión `strict`), un segundo modelo acústico de arquitectura distinta (`KlangAI/pianissimo-sv`, FastConformer-TDT de 0,6B) y una etapa de gating semántico con `naiss-se/sv-embed-saga-v2`, además de un reranker LoRA sobre `Qwen/Qwen3.5-4B`.

Resuelve el problema de la transcripción en sueco con acusada variación dialectal y de dominio: el export `int8_float16` con `beam=5` obtiene un 4,815 % de WER en FLEURS `sv_se` con la mitad de VRAM que el modelo original en PyTorch, y la cascada con gating y ROVER/ILME reduce el WER medio en cinco benchmarks a 5,181 %, con ganancias estadísticamente significativas frente a `kb-whisper-large` por defecto y frente a `pianissimo-sv` en dialectos, Common Voice y NST.

Es relevante ahora porque demuestra una vía de mejora de ASR de bajo coste (cero reentrenamiento del modelo acústico) basada en cuantización, desacuerdo entre modelos y control de riesgo conformal, todo con licencia Apache 2.0 y artefactos listos para desplegar en `faster-whisper`. El repositorio ocupa 5,0 GB y se publica con informe técnico en PDF, código Python y CLI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada multi-modelo: Whisper large (encoder-decoder transformer) exportado a CTranslate2 + FastConformer-TDT (pianissimo-sv) en ONNX + gating semántico con modelo de embeddings y reranker LoRA sobre Qwen3.5-4B |
| Parámetros totales | No disponible en la información proporcionada (los componentes base incluyen `kb-whisper-large`, `KlangAI/pianissimo-sv` de 0,6B y `Qwen/Qwen3.5-4B`; el LoRA del reranker tiene 21,2 M parámetros) |
| Parámetros activos | No disponible (no es un MoE denso en sentido arquitectónico; el término "MoE" en la model card se refiere a un "Dual-Acoustic MoE" de enrutamiento entre dos modelos acústicos) |
| Longitud de contexto | No disponible (ventana de audiosegmento estándar de Whisper; no se especifica el tamaño de segmento en la información) |
| Tipos de cuantización | CTranslate2 `int8_float16` (Whisper); ONNX `encoder-model.int4` y `decoder_joint-model.int8` (pianissimo); LoRA en 82 MB sobre el reranker |
| Idiomas soportados | sueco (`sv`) |
| Licencia | Apache 2.0 (la model card menciona además CC-BY 4.0 para artefactos del informe) |
| Formato de pesos | CTranslate2, ONNX, safetensors, LoRA adapters |

## Arquitectura y entrenamiento
Tillsammans no reentrena un modelo acústico de 50.000 horas. El componente principal es un export a CTranslate2 (`faster-whisper`) de `KBLab/kb-whisper-large` en revisión `strict`, con `beam=5` y cuantización `int8_float16`, y con el `"dropout"` del BPE de `tokenizer.json` parcheado de 0,2 a `null` para lograr determinismo gratuito en el rescoring y la alineación. El segundo modelo acústico es `KlangAI/pianissimo-sv`, exportado a ONNX cuantizado (encoder int4, decoder joint int8), empleado para puntuación exacta TDT Forward DP y para enrutado rápido con control de riesgo conformal.

Sobre ambos se sitúan varias capas: un gating de acuerdo entre arquitecturas con `naiss-se/sv-embed-saga-v2` (0,34–1,11 ms por clip), un ROVER a nivel de palabra reparado (inserciones completas, sustituciones de longitud desigual y divisiones de compuestos suecos 1↔2), el esquema "Bayes-Margin Symmetric Dual-Acoustic MoE", alineación ILME mediante `CT2 align()` y un reranker opcional con LoRA de rango 16 sobre `Qwen/Qwen3.5-4B`, entrenado con 8.988 pares de desacuerdo de ASR en sueco. Los datasets citados como origen de datos de evaluación o entrenamiento del reranker son `google/fleurs`, `KlangAI/klang-dialects`, `KBLab/rixvox-v2` y `KTH/nst`.

## Capacidades
- Transcripción de voz a texto en sueco, con decodificación por haz (`beam=5`) y puntuación de CER/WER bajo normalización sueca consistente.
- Modos de ejecución duales: `sota` y `fast` mediante la CLI `tillsammans transcribe audio.wav --mode sota|fast`.
- Evaluación dual-acústica (Whisper más Pianissimo TDT) con enrutado por margen bayesiano y salida rápida conformal.
- Fusión de hipótesis a nivel de palabra con ROVER reparado, incluido el tratamiento de compuestos suecos con división 1↔2.
- Gating semántico por embeddings (`sv-embed-saga-v2`) con latencia de 0,34 a 1,11 ms por clip.
- Alineación y rescoring con `CT2 align()` ILME y, opcionalmente, con el LoRA sobre `Qwen/Qwen3.5-4B` entrenado para resolver desacuerdos entre transcripciones.
- No se documentan en la información disponible capacidades de traducción, visión, audio más allá de ASR ni tool calling; el sistema está especializado en transcripción en sueco.

## Casos de uso
- Transcripción de archivo de音频 en sueco con coste reducido: el export en CTranslate2 `int8_float16` ofrece un 4,815 % de WER en FLEURS con la mitad de VRAM que el modelo en PyTorch, apropiado para servidores con GPUs limitadas.
- Atención al cliente y call center: la cascada con gating y ROVER reduce el WER medio a 5,181 % en cinco benchmarks, con mejora significativa frente a `kb-whisper@default` en Common Voice (3,89 % frente a 4,05 %, p=0,0152), lo que reduce el corregido manual necesario en transcripciones de llamadas.
- Subtitulado y archivo parlamentario: en EuroSpeech-SV `test` (1.500 clips, 6,29 h) la cascada alcanza 9,970 % de WER con un CER de 6,718 %, convenientes para transcripción larga de discurso hablado formal.
- Procesado de dialectos suecos: en Klang Dialects (1.804 clips) el ROVER de tres vías obtiene 2,32 % de WER frente a 2,43 % de `strict@b5`, con p=0,0012, por lo que es preferible el modo cascada cuando el material es dialectal.
- Evaluación y control de calidad interno: el sistema incorpora control de riesgo conformal y un oráculo de techo de dos modelos (4,019 % de WER medio) que permite estimar el margen de mejora de la fusión en producción.
- Integración en pipelines de CI de un producto ASR en sueco: los artefactos CTranslate2 y ONNX son directamente consumibles por `faster-whisper` y ONNX Runtime, lo que facilita pruebas de regresión de WER con datos propios.
- Investigación reproducible: el repositorio incluye el informe en PDF con código fuente LaTeX, estilo BibTeX y un paquete Python `src/tillsammans/`, útil para replicar las comparativas con `jiwer` y bootstrap pareado a nivel de locución.

## Benchmarks y rendimiento
Los resultados publicados por el autor, evaluados en Berzelius (NVIDIA H100) con normalización sueca consistente, son los siguientes:

| Sistema / modelo | FLEURS `sv_se` WER (CER) | Klang Dialects WER (CER) | Common Voice 22 `sv-SE` (5.441 clips) | NST `KTH/nst` (2.000 held-out) | EuroSpeech-SV `test` (1.500 clips / 6,29 h) | Media 5 benchmarks |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Tillsammans CT2 (`kb-whisper@strict`, `int8_float16`, `b=5`) | 4,815 % (1,625 %) | 2,347 % (0,913 %) | 3,886 % (1,357 %) | 4,875 % (4,021 %) | 10,012 % (6,739 %) | 5,187 % |
| Tillsammans Cascade (`SagaV2` gate + ROVER / ILME) | 4,945 % (1,708 %) | 2,288 % (0,891 %) | 3,847 % (1,336 %) | 4,856 % (3,982 %) | 9,970 % (6,718 %) | 5,181 % |
| `KBLab/kb-whisper-large` (`strict`, PyTorch `b=5`) | 4,990 % (1,725 %) | 2,293 % (0,903 %) | no disponible | no disponible | no disponible | no disponible |
| `KBLab/kb-whisper-large` (`default`, greedy) | 5,166 % (1,652 %) | 2,492 % (0,985 %) | 4,053 % (1,443 %) | 5,479 % (4,760 %) | 10,206 % (6,925 %) | 5,479 % |
| `KlangAI/pianissimo-sv` (0,6B FastConformer-TDT) | 6,498 % (2,303 %) | 4,892 % (1,737 %) | 4,511 % (1,440 %) | 9,208 % (5,137 %) | 12,385 % (8,500 %) | 7,499 % |
| `Qwen/Qwen3-ASR-1.7B` (zero-shot) | 19,467 % (6,473 %) | 26,040 % (10,420 %) | no disponible | no disponible | no disponible | no disponible |
| Techo oráculo de dos modelos (`CT2 ∪ Pianissimo`) | 4,042 % | 1,622 % | 2,529 % | 3,188 % | 8,714 % | 4,019 % |

Significación estadística (bootstrap pareado a nivel de locución, 10.000 remuestreos):
- FLEURS (n=759): `strict@b5` (4,98 ± 0,47 %) supera a `default@b5` (5,17 ± 0,49 %, p=0,022) y a `pianissimo-sv` (6,50 ± 0,55 %, p<0,0001); el ROVER de tres vías (4,96 ± 0,46 %) supera a `default@b5` (p=0,0002).
- Klang Dialects (n=1.804): el ROVER de tres vías (2,32 ± 0,32 %) supera a `strict@b5` (2,43 ± 0,32 %, p=0,0012) y a `pianissimo-sv` (4,89 ± 0,44 %, p<0,0001); `strict@b5` frente a `default@b5` (2,36 ± 0,33 %) no es significativo (p=0,35).
- Common Voice 22 (n=5.441): Tillsammans CT2 (3,89 ± 0,25 %) supera a `kb-whisper@default` (4,05 ± 0,26 %, p=0,0152) y a `pianissimo-sv` (4,51 ± 0,27 %, p<0,0001).
- NST (n=2.000): Tillsammans CT2 (4,88 ± 0,64 %) supera a `kb-whisper@default` (5,48 ± 0,69 %, p<0,0001) y a `pianissimo-sv` (9,21 ± 0,87 %, p<0,0001).

## Requisitos de hardware
- El export principal está pensado para ejecutarse en `faster-whisper` con CTranslate2 `int8_float16`, con aproximadamente la mitad de VRAM que el modelo `KBLab/kb-whisper-large` en PyTorch; no se especifican cifras exactas de VRAM en la información proporcionada.
- Los benchmarks se ejecutaron en nodos Berzelius con NVIDIA H100.
- El componente `KlangAI/pianissimo-sv` es un FastConformer-TDT de 0,6B en ONNX (encoder int4, decoder joint int8), por lo que su huella de memoria es sustancialmente menor que la del Whisper large.
- No se documentan requisitos para GPUs de consumo ni latencias o throughput medidos, más allá de los 0,34–1,11 ms por clip del gating semántico.
- Opciones de despliegue indicadas: CTranslate2 / `faster-whisper`, ONNX Runtime para el segundo modelo acústico y la CLI propia `tillsammans transcribe`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- El repositorio de 5,0 GB incluye todos los artefactos, por lo que el aprovisionamiento en disco es inmediato al clonar o descargar.

## Comparativa con modelos similares

| Aspecto | Tillsammans (receta en cascada) | `KBLab/kb-whisper-large` | `KlangAI/pianissimo-sv` | `Qwen/Qwen3-ASR-1.7B` |
|---|---|---|---|---|
| Tipo | Receta y cascada sobre modelos base | Whisper large fine-tuned en sueco | FastConformer-TDT de 0,6B | Modelo ASR multilingüe zero-shot |
| Parámetros | No disponible (compone varios) | No disponible | 0,6B | 1,7B |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| FLEURS `sv_se` WER | 4,815 % (CT2) / 4,945 % (cascada) | 4,990 % (`strict`, b=5) / 5,166 % (`default`, greedy) | 6,498 % | 19,467 % |
| Klang Dialects WER | 2,288 % (cascada) / 2,347 % (CT2) | 2,293 % (`strict`) / 2,492 % (`default`) | 4,892 % | 26,040 % |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Formatos | CTranslate2, ONNX, safetensors, LoRA | Whisper/PyTorch | ONNX (int4 encoder, int8 decoder) | No disponible |

## Limitaciones y advertencias
- Sesgo de dominio: `KBLab/kb-whisper-large` se preentrenó con más de 50.000 horas de sueco que incluyen NST y RixVox parlamentario, por lo que los resultados en `KTH/nst` y EuroSpeech-SV pueden estar inflados por solapamiento de hablantes o dominio; los autores señalan FLEURS, Klang Dialects y SweMedASR como pruebas fuera de dominio más limpias.
- WER en EuroSpeech-SV relativamente alto (entorno al 10 %, CER 6,7 %), lo que anticipa más errores en discurso espontáneo largo.
- Especializado exclusivamente en sueco (`sv`); no se documenta soporte multilingüe.
- El término "MoE" de la model card no describe una arquitectura de mezcla de expertos entrenada, sino un esquema de enrutado entre dos modelos acústicos; conviene no confundirlo con un modelo MoE de parámetros activos reducidos.
- La mejora de Tillsammans CT2 frente a PyTorch `kb-whisper@strict` en Klang Dialects está dentro del ruido (2,288 % frente a 2,293 %); la ganancia real se concentra en FLEURS, VRAM y throughput.
- El reranker LoRA se entrenó con 8.988 pares de desacuerdo de ASR en sueco: su comportamiento fuera de ese distribución no está documentado.
- No se especifican en la información disponible restricciones de uso comercial adicionales más allá de Apache 2.0, pero los modelos base pueden arrastrar sus propias condiciones si difieren.
- Riesgo de alucinación de texto típico de Whisper en segmentos con silencio o ruido: no se documenta ninguna mitigación más allá del acuerdo entre modelos y el control conformal de riesgo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/naiss-se/tillsammans
- Modelo base Whisper sueco: https://huggingface.co/KBLab/kb-whisper-large
- Modelo base acústico secundario: https://huggingface.co/KlangAI/pianissimo-sv
- Modelo de embeddings de gating: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo reranker base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe técnico (PDF dentro del repositorio): https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_paper.pdf
- Datasets citados: https://huggingface.co/datasets/google/fleurs , https://huggingface.co/datasets/KlangAI/klang-dialects , https://huggingface.co/datasets/KBLab/rixvox-v2 , https://huggingface.co/datasets/KTH/nst
