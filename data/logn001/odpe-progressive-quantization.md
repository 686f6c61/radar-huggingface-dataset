# Logn001/odpe-progressive-quantization

## Resumen

ODPE (Oscillation-Driven Precision Expansion) es una técnica de cuantización progresiva desarrollada por Levon Ginosyan (Logn001) que invierte el flujo habitual de la cuantización: en lugar de entrenar en alta precisión y comprimir después, inicializa los pesos en baja precisión (1 bit en el FFN, entre 1,585 y 2 bits en la atención, 4 bits en la cabeza) y aumenta la precisión únicamente en las neuronas críticas que oscilan durante el entrenamiento. El repositorio publicado en Hugging Face incluye tanto la librería (disponible como paquete `odpe` en PyPI) como una serie de checkpoints experimentales de modelos causales de 10,85 M, 99,17 M y 99,50 M de parámetros entrenados para tareas de NLI y chatbot generativo en ruso e inglés.

La relevancia del proyecto radica en que demuestra empíricamente que la ratio de compresión y la precisión pueden mejorar simultáneamente al aumentar la escala: en el modelo de 100 M de parámetros de la serie V7 se alcanzan 1,19 bits por peso (26,89× de compresión) con un 0 % de pesos en FP16/FP32 y aproximadamente 30,87 MiB de checkpoint en `.safetensors` sub-byte. Todo el código y los pesos se distribuyen bajo licencia Apache 2.0 con términos comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama-style: RMSNorm, RoPE, QK-Norm, SwiGLU) con cuantizacion progresiva dinamica |
| Parametros totales | 99,50 M (V7/V7.1) y 86,92 M (V7.2 FP16 con weight tying); 99,17 M en V6; 10,85 M / 10,67 M en V1-V5.9 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Escalera ternaria BitNet 1,585-bit y niveles dinamicos 1 / 1,585 / 2 / 4 / 8 / 16 / 32 bits; escalas de grupo FP16 con `group_size=64`; GGUF; runtime nativo CUDA INT8/INT4 para KV-cache |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 con terminos comerciales adicionales (`licenses/COMMERCIAL_LICENSE.md`) |
| Formato de pesos | `.safetensors` sub-byte, PyTorch, GGUF |

## Arquitectura y entrenamiento

Los modelos usan un transformer causal de estilo Llama con `d_model=768`, 12 capas, 12 cabezas y `d_ff=2240` (en la escala de 100 M), con RMSNorm, RoPE, QK-Norm y SwiGLU. Sobre esa base se aplica el mecanismo ODPE: un router (`PrecisionRouter`) detecta las neuronas cuyos pesos oscilan durante el entrenamiento y promueve su precisión a lo largo de una escalera de niveles (desde 1 bit o 1,585-bit ternario hasta 32 bits), mientras que las neuronas estables se consolidan hacia abajo (`consolidate_down`). El proceso incluye reasignación de bloques de neuronas homogéneos (`reallocate_blocks`), penalizaciones de rollback causal, calibración en dos fases (restauración del mejor checkpoint Stage-1 + EMA Stage-2 en Stage-2), Sharpness-Aware Minimization en Stage-2 y protección de atención y cabeza.

Las variantes V5.9 y V7 introducen enrutado sin buffer mediante Sign-EMA, un árbitro global de utilidad con cuotas de bits por tier y grupo, backoff anti ping-pong por neurona y routers locales jerárquicos (`LocalRouterNode`) coordinados por un Master Arbiter. V7.2 añade weight tying entre embeddings y cabeza de salida, transferencia de escalas de tier al promover, embeddings empaquetados en FP16 y una cabeza draft EAGLE.

Los datos de entrenamiento proceden de múltiples fuentes: NLI multilingüe (`facebook/xnli`, `MoritzLaurer/multilingual-NLI-26lang-2mil7`, `stanfordnlp/snli`) para la rama NLI, y para la rama generativa SFT de chat y razonamiento (`IlyaGusev/saiga_scored`, `HuggingFaceH4/ultrachat_200k`, `Vikhrmodels/GrandMaster-PRO-MAX`, `Den4ikAI/russian_instructions_2`, `HuggingFaceTB/smol-smoltalk`, `HuggingFaceH4/CodeAlpaca_20K`, `OpenCoder-LLM/opc-sft-stage2`, `ise-uiuc/Magicoder-OSS-Instruct-75K`), además de matemáticas (`TIGER-Lab/MathInstruct`, `d0rj/MathInstruct-ru`, `d0rj/orca-math-word-problems-200k-ru`, `s85io/math-logic-ru`, `openai/gsm8k`, `d0rj/gsm8k-ru`). El protocolo de la rama generativa emplea una semilla fija (`seed=42`) con 24,32 M de tokens únicos / 48,64 M totales. No se indica en la información disponible el uso de RLHF o DPO explícito.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés (formato chat, tags conversacionales).
- Clasificación de implicación natural (NLI) en la rama específica de NLI para los datasets XNLI/mNLI/SaNi/SNLI.
- Razonamiento matemático básico y resolución de problemas verbales (entrenado sobre GSM8K, MathInstruct y datasets matemáticos en ruso).
- Generación de código (CodeAlpaca, Magicoder, OpenCoder SFT).
- Inferencia altamente comprimida: los pesos quedan por debajo de 2 bits de media (1,19-1,35 bits según variante) con un 0 % de parámetros en FP16/FP32.
- KV-cache con cuantización nativa INT8/INT4 en CUDA.
- Cabeza draft EAGLE para decodificación especulativa en la variante V7.2.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se mencionan tool calling, visión ni audio en la información disponible.

## Casos de uso

- Chatbot de bajo consumo en producción: los checkpoints de 100 M caben en ~31 MiB en `.safetensors` sub-byte y ~8,2 GiB de VRAM pico durante entrenamiento; en inferencia puede desplegarse en GPU consumer con presupuesto de VRAM muy reducido, adecuado para asistentes conversacionales ru/en.
- Clasificación NLI multilingüe ru/en: la variante entrenada sobre XNLI/mNLI26/SNLI permite la detección de contradicciones y equivalencias semánticas entre oraciones, aplicable a moderación de contenido o verificación factual en buscadores internos.
- Educación matemática en ruso: los datos incluyen `d0rj/gsm8k-ru`, `MathInstruct-ru` y `s85io/math-logic-ru`, por lo que el modelo puede resolver problemas verbales y explicar soluciones paso a paso a estudiantes.
- Asistente de programación ligero: con `CodeAlpaca_20K`, `opc-sft-stage2` y `Magicoder-OSS-Instruct-75K` en el SFT, es viable como autocompletado o generación de fragmentos de código de uso común en entornos con memoria limitada.
- Investigación en cuantización progresiva: el paquete `odpe` expone `prepare`, `ODPE`, `save_packed` y `to_cuda`, lo que permite reproducir los experimentos de 10 M / 100 M / 501 M y extenderlos a otras arquitecturas sin partir de pesos preentrenados en alta precisión.
- Experimentación educativa y reproducibilidad: la serie documentada V1-V7 (incluyendo comparaciones a igual protocolo de FP32 vs V7 vs V7.1 vs V7.2 FP16) es un caso de estudio reproducible para cursos sobre cuantización y BitNet ternario.
- Despliegue on-premise con privacidad: al ser un modelo de 100 M con pesos por debajo de 2 bits, se puede embarcar en dispositivos con memoria restringida (edge, portátiles sin GPU dedicada) para asistentes por idioma ruso o inglés.

## Benchmarks y rendimiento

| Modelo / configuración | Escala | Compresión (bits / ratio) | Accuracy NLI BestVal o Stress | ECE Test | VRAM pico entrenamiento | Rollbacks |
|---|---|---|---|---|---|---|
| Adaptive V5.8 (g64) | 10,67 M | 1,94 b / 16,48× | 52,04 % (Ep. 8 Stress) | no disponible | no disponible | 30.798 |
| Adaptive V5.9.1 | 10 M | 1,56 b / 20,56× | 52,23 % (Test) | no disponible | no disponible | 10.682 |
| Adaptive V5.9.1 | 100 M | 1,35 b / 23,74× | 54,48 % (BestVal Stress 20k) | 0,0080 | 10.241,4 MiB | no disponible |
| Adaptive V6 | 99,17 M | 1,23 b / 26,07× | 54,51 % (Stress 20k Ep. 4) | no disponible | 13.815,9 MiB | 17.535 |
| Adaptive V7 (Layer) | 100 M | 1,19 b / 26,89× (1,44 b con escalas / 22,22×) | 54,79 % BestVal / 54,62 % Stress 20k | 0,0099 BestVal / 0,0146 Stress | 8.212,1 MiB | 1.762 |
| Adaptive V7 (Block) | 10 M | 1,25 b / 25,63× | no disponible | no disponible | 4.311,7 MiB | 418 |
| Classical FP32 (referencia) | 100,51 M | 32 b / 1× | 50,31 % (Stress 20k, implícito por +4,48 pp de V7) | no disponible | no disponible | no disponible |

Rendimiento temporal reportado: V7 Layer entrena 2,36× más rápido que Adaptive V6 a 100 M (3.799,2 s vs 8.963,4 s) y reduce la VRAM pico en 5,47 GiB. V5.9.1 a 10 M corre en 442,6 s frente a 1.078,9 s de V5.8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K numéricos) en la información disponible; los datos reportados son accuracy sobre NLI (XNLI/mNLI/SaNi/SNLI) y ECE.

## Requisitos de hardware

- Los checkpoints de 100 M pesan ~30,87-32,61 MiB en `.safetensors` sub-byte gracias a la cuantización por debajo de 2 bits, por lo que caben holgadamente en cualquier GPU consumer (p. ej. una GTX 1650, RTX 3060, RTX 4090) e incluso en CPU con decenas de MB de RAM.
- VRAM pico durante entrenamiento reportada: 8.212,1 MiB (V7 Layer a 100 M) y 10.241,4 MiB (V5.9.1 a 100 M); V6 llegó a 13.815,9 MiB. Un segmento de 8-16 GiB (RTX 4080/4090, A10, L4) es suficiente para reentrenar; para escalas 501 M se requiere probablemente hardware superior, dato no disponible.
- Para inferencia con KV-cache en INT8/INT4 nativo CUDA se recomienda cualquier GPU Ampere o superior (RTX 30xx/40xx, A100, H100).
- Despliegue: soportado formato GGUF (compatible con llama.cpp y Ollama); el paquete `odpe` expone `to_cuda` para ejecución PyTorch nativa; endpoints de Hugging Face compatibles. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput no disponibles. Como referencia de coste de entrenamiento, V7 Layer a 100 M ejecutó 1.762 rollbacks en 3.799,2 s; el modelo es lo bastante pequeño como para que la inferencia sea de milisegundos por token en GPU consumer, aunque no se aportan medidas directas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODPE V7 Layer (100 M) | 99,50 M | no disponible | 54,79 % BestVal NLI; 1,19 b de media | Apache 2.0 + terminos comerciales | Hugging Face y PyPI (`odpe`) |
| ODPE V7.2 FP16 (100 M) | 86,92 M (weight tying) | no disponible | no disponible en la informacion | Apache 2.0 + terminos comerciales | Hugging Face |
| BitNet b1.58 (Microsoft) | 700 M / 1,3 B / 3,9 B | no disponible | no disponible en la informacion | MIT (referencia pública) | Repositorio Microsoft BitNet |
| Modelos Llama de 100-135 M (p. ej. TinyLlama-adjuntos) | ~110-135 M | 2.048 tokens (tipico) | no disponible comparable en NLI | Apache 2.0 | Hugging Face |

La comparación directa con modelos similares entrenados bajo el mismo protocolo (Classical FP32 vs V7 vs V7.1 vs V7.2 FP16) se reporta en la model card, pero los números completos de V7.1 y V7.2 no están disponibles en la información proporcionada. Frente a BitNet b1.58 (solo entrenamiento en 1,585 bits desde cero), ODPE destaca por la escalera dinámica 1→32 bits como innovación. No hay más alternativas comparables publicadas con métricas en la información disponible.

## Limitaciones y advertencias

- El modelo es de 100 M de parámetros: no compite con LLM modernos en razonamiento complejo ni en conocimiento enciclopédico general; es esencialmente un caso de estudio de cuantización y un chatbot de escala muy limitada.
- Cobertura idiomática restringida a ruso e inglés; el rendimiento en castellano no está documentado y probablemente sea pobre.
- Riesgo de alucinación alto para hechos del mundo real: los datos de entrenamiento son principalmente NLI, chat y matemáticas, sin preentrenamiento masivo de conocimiento factual documentado.
- La licencia es Apache 2.0 con términos comerciales adicionales (archivo `licenses/COMMERCIAL_LICENSE.md`); conviene revisar dichos términos antes de uso comercial, ya que podrían imponer condiciones no estándar respecto a Apache 2.0 puro.
- El tamaño de parámetros "sin verificar" según Hugging Face; el autor declara 99,50 M (V7) y 86,92 M (V7.2), pero estos valores no están validados por el hub.
- La model card no especifica la longitud de contexto; cualquier uso con conversaciones largas requiere verificar empíricamente el límite real.
- Algunas promociones/rollbacks dependen de hiperparámetros del router (cuotas por tier, `group_size=64`, cooldown anti ping-pong); sin ellos puede degradarse la calidad y la compresión.
- Los benchmarks publicados son accuracy sobre NLI y ECE, no MMLU, HumanEval ni GSM8K numéricos; no hay evidencia de rendimiento de código o matemáticas cuantitativa más allá de los datasets de entrenamiento.
- El modelo está etiquetado `chatbot` y `conversational`, pero no se documenta alineamiento (RLHF/DPO/Safety tuning), por lo que puede producir contenido sesgado o inapropiado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Logn001/odpe-progressive-quantization
- Paquete PyPI: https://pypi.org/project/odpe/
- Documentación de PyTorch: https://pytorch.org/
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Licencia comercial: `licenses/COMMERCIAL_LICENSE.md` (referenciado en la model card; no se proporciona URL directa en la información disponible)
