# MidhatN/Qwen3.8-27B-V100-FP6-Diamond

## Resumen

Qwen3.8-27B-V100-FP6-Diamond es una cuantización multimodal del modelo Qwen/Qwen3.8-27B publicada por el usuario MidhatN en Hugging Face. Su objetivo es hacer viable la inferencia de un modelo de gran tamano en GPUs NVIDIA anteriores a la introduccion de los Tensor Cores FP8, es decir, arquitecturas Volta (SM70), Turing (SM75), Ampere (SM80) y RTX 3090/A40/A6000 (SM86). Para ello combina dos esquemas de cuantizacion propietarios: planos de bits FP6 (E2M3) con grupo de 64 para las proyecciones lineales de atencion y MLP, e INT8 con grupo de 64 para las proyecciones mas sensibles.

El resultado es un repositorio de 51,4 GB que contiene 6 shards unificados de 22,31 GiB (frente a 51,7 GiB en BF16, una reduccion de 2,32 veces), con el codificador de vision completo en FP16/FP32 sin cuantizar y con los drafter especulativos DFlash2 co-cuantizados. El modelo declara una perplexity de 4,7339 y una caida relativa de 0,243 por ciento frente a BF16, con un 97,71 por ciento de acuerdo en el argmax top-1.

La relevancia actual del modelo radica en que permite ejecutar un modelo multimodal de gran contexto (256K tokens) en hardware que de otro modo quedaria excluido de los flujos de trabajo modernos, mediante el runtime propietario voltasm, que no depende de bibliotecas externas. Esta pensado para despliegues en 2x V100-16GB con NVLink (TP=2) o en 1x V100-32GB con modo single-card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion lineal hibrida y multi-token prediction (MTP); derivada de Qwen3.8-27B |
| Parametros totales | 10.071.885.552 (segun safetensors); el nombre comercial indica 27B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (declarado en la model card) |
| Tipos de cuantizacion | FP6 (E2M3, g=64) para 288 tensores lineales; INT8 (g=64) para 66 tensores sensibles; FP16/FP32 para vision encoder, RMSNorm, conv1d, MTP y tokenizer |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato diamond-vfp6-v2, compatible con v1) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion lineal hibrida (linear_attn y self_attn combinadas) y un modulo de multi-token prediction (MTP) con 15 tensores dedicados. La cuantizacion de MidhatN preserva intactos los tensores de normalizacion RMSNorm, las convoluciones conv1d, los parametros A_log y dt_bias de la atencion lineal, asi como las tablas de permutacion fr_spec y los ficheros de tokenizer originales. El codificador de vision (model.visual.*) mantiene sus 333 tensores en FP16/FP32 con una similitud coseno de 0,9999997839 frente al mmproj-F16.gguf independiente.

La innovacion principal es el esquema Diamond v2, que combina planos de bits FP6 con distancia 8 {s, m0} sin huecos para las proyecciones de atencion y MLP, e INT8 con desplazamiento binario (0x4800 - 9.0h, scale_shift=128.0) para las proyecciones de salida y el lm_head permutado con FR-Spec. Ademas, se incluyen drafter especulativos DFlash2 co-cuantizados para decodificacion especulativa sin perdida. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-dominio (codigo, matematicas, ciencias naturales y razonamiento duro), segun los benchmarks declarados por el autor.
- Procesamiento multimodal image-text-to-text: el codificador de vision se mantiene sin cuantizar, por lo que conserva las capacidades visuales del modelo base.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa sin perdida mediante los drafter DFlash2 co-cuantizados, que aceleran la generacion.
- Multi-token prediction (MTP) para mejorar el throughput en generacion autoregresiva.
- Soporte de modo thinking y no-thinking (la model card menciona 89/102 en no-think y 33/40 en think), aunque no se detalla el mecanismo exacto de activacion.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia en infraestructura legacy con GPUs Volta o Turing: el modelo esta disenado especificamente para V100-16GB en configuracion TP=2 con NVLink o V100-32GB en modo single-card, lo que permite reutilizar hardware anterior a FP8 sin sustituirlo.
- Analisis de documentos largos con contexto de 256K tokens: util para revision de contratos, expedientes o bases de conocimiento extensas donde el modelo puede mantener el contexto completo sin truncamiento.
- Procesamiento de imagenes y texto combinados: al conservar el vision encoder en FP16, puede emplearse en tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas visuales.
- Razonamiento matematico y cientifico: los benchmarks declarados muestran un 68,89 por ciento en matematicas y un 26,67 por ciento en ciencias naturales (R0), lo que lo hace adecuado para asistencia en calculo y resolucion de problemas cuantitativos, con cautela en el dominio cientifico.
- Generacion de codigo en entornos con restricciones de hardware: con un 60 por ciento de acierto en codigo (R0) y 66,67 por ciento (R3), puede integrarse en asistentes de programacion o pipelines de revision automatizada en infraestructura V100.
- Despliegue con runtime sin dependencias: el runtime voltasm permite ejecutar el modelo sin bibliotecas externas, lo que simplifica el empaquetado en entornos aislados o con requisitos de seguridad estrictos.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de FP6 e INT8 con grupo de 64 frente a BF16 en tareas de razonamiento y vision.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | R0 (Base + DFlash2) | R3 (ACE/GEPA RSI) |
|---|---|---|---|
| 4-Domain Macro Accuracy | accuracy | 48,89 | 58,33 |
| Coding Accuracy (n=15) | accuracy | 60,00 | 66,67 |
| Natural Science Accuracy (n=15) | accuracy | 26,67 | 33,33 |
| Mathematics Accuracy (n=15) | accuracy | 68,89 | 66,67 |
| Hard Reasoning Accuracy (n=15) | accuracy | 40,00 | 66,67 |

| Metrica de cuantizacion | Valor |
|---|---|
| Perplexity (V100-FP6-Diamond) | 4,7339 |
| Delta relativo de perplexity vs BF16 | 0,243 % |
| Acuerdo top-1 argmax vs BF16 | 97,71 % |

El conjunto de evaluacion es strat60 4-Domain Blind Test (N=60, seed=2026). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,31 GiB para los pesos en formato Diamond v2; el repo completo ocupa 51,4 GB.
- Configuraciones recomendadas: 2x V100-16GB con NVLink en TP=2 (configuracion insignia) o 1x V100-32GB en modo single-card.
- GPUs compatibles segun la model card: SM70 (Volta), SM75 (Turing), SM80 (A100/A30), SM86 (RTX 3090/A40/A6000/A10/A5000).
- Para una sola V100-16GB existe la edicion compacta text-only Qwen3.8-27B-V100-Diamond-v3 (13,85 GB, INT3 g=128, contexto 32K), que no es sustituto de calidad de esta version.
- Opciones de despliegue: runtime voltasm (main, soporte nativo v1/v2/v3, TP=2 y single-card TP=1). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-V100-FP6-Diamond | 10.071.885.552 (segun safetensors) | 256K | Apache-2.0 | safetensors (diamond-vfp6-v2) | Multimodal, runtime voltasm, orientado a V100/Turing/Ampere |
| Qwen/Qwen3.8-27B (base) | 27B (nominal) | no disponible | no disponible | safetensors BF16 | Modelo original sin cuantizar; requiere hardware con mayor VRAM |
| Qwen3.8-27B-V100-Diamond-v3 | no disponible | 32K | Apache-2.0 | safetensors | Edicion compacta text-only, 13,85 GB, INT3 g=128, para 1x V100-16GB |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia entre el nombre comercial (27B) y los parametros reales reportados por safetensors (10.071.885.552); conviene verificar antes de dimensionar el despliegue.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false); el conjunto de evaluacion es propio (strat60, N=60) y no equivale a benchmarks estandar.
- El rendimiento en ciencias naturales es bajo (26,67 por ciento en R0), lo que desaconseja su uso como asistente cientifico sin supervision.
- La cuantizacion introduce una perdida minima pero real (perplexity 4,7339, delta de 0,243 por ciento frente a BF16); en tareas de alta precision puede haber degradacion adicional.
- El runtime voltasm es propietario y no se menciona compatibilidad con ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni restricciones adicionales de la licencia Apache-2.0 mas alla de las habituales.
- El modelo esta optimizado para GPUs concretas (SM70-SM86); en hardware mas reciente (Hopper, Blackwell) puede no aprovechar las ventajas del formato.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el bajo rendimiento en dominios especificos como ciencias naturales.

## Enlaces

- Hugging Face: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Edicion compacta v3: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-Diamond-v3
- Runtime voltasm: https://github.com/midhatn/voltasm
- Manual de ingenieria Diamond v1 a v3: https://github.com/midhatn/voltasm/blob/main/docs/DIAMOND_V1_TO_V3_MANUAL.md
- Resultados de evaluacion: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond/blob/main/eval_results/eval_summary.json
- Informe de evaluacion Diamond: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond/blob/main/diamond_eval_report.json
- Checksums: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond/blob/main/SHA256SUMS
