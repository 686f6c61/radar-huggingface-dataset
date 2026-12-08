# centillex/Qwen4-35B-A3B-TH-GGUF

## Resumen

Qwen4-35B-A3B-TH-GGUF es una compilación en formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, intervenida mediante técnicas de programación en el espacio de pesos (weight-space programming) para reforzar el comportamiento en tailandés y en dominios fiscales y contables de Tailandia. La desarrolla el usuario centillex y se distribuye bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura denominada `qwen4exp`, orientado a tareas image-text-to-text y con soporte declarado para tailandés, inglés, chino y vietnamita.

La particularidad de esta variante es que no recurre a fine-tuning tradicional: según la model card, todas las modificaciones se aplican con un programa Wisp (`qwen4_thai_v34.wisp`, ejecutado con `--budget 0`) que realiza ediciones en forma cerrada sobre capas concretas de expertos compartidos (`blk.26..29.ffn_down_shexp.weight`) y sobre la cabeza de salida en BF16. El objetivo declarado es corregir alucinaciones y errores de razonamiento en IVA (VAT), retenciones (WHT) y herramientas fiscales tailandesas, además de eliminar fugas de escritura hanzi y de otros alfabetos en respuestas en tailandés.

Es relevante para equipos que necesiten desplegar un modelo multimodal de gran tamaño en infraestructura propia con llama.cpp, especialmente en contextos empresariales tailandeses donde el cumplimiento fiscal y la fidelidad lingüística son críticos. El repositorio ocupa 253 GB e incluye pesos cuantizados Q4_K_M, estados de calibración y el programa Wisp de construcción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), multimodal image-text-to-text |
| Parametros totales | 2.293.760 (dato reportado en safetensors; el nombre del modelo indica 35B totales, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no confirmado en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando `llama-server -c 32768`; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Tailandés (th), inglés (en), chino (zh), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye estados de calibracion en GGUF fp32 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con expertos compartidos (shared experts), identificada en la model card como `qwen4exp`. Esta variante TH no modifica la arquitectura: aplica ediciones en el espacio de pesos sobre el checkpoint original. Concretamente, la versión v3.4 utiliza AlphaEdit/MEMIT en forma cerrada con protección de espacio nulo (`alpha_null = 18.0`, `max_pres_rel = 1.1%`) sobre las capas de down-projection de los expertos compartidos en los bloques 26 a 29, más una compuerta de herramientas de rango 2 que afecta únicamente a tres subpalabras de control (`<tool_call>`, `_m`, `_w`). Adicionalmente, se recalibra una cabeza de salida BF16 de rango 5 que fusiona canales anti-fuga de escritura tailandesa y control de herramientas.

El proceso se describe como "100% Wisp Weight-Space Programming" con cero descenso de gradiente, cero épocas de fine-tuning y cero sondas de observación en tiempo de ejecución, lo que implica que no hay sobrecoste de latencia en inferencia. Los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no se detallan en la información proporcionada. La calibración específica para tailandés se realiza con estados de activación `result_norm` en fp32 posteriores a las capas 26-29, empaquetados en `qwen4_thai_activations_aligned.gguf` (9,18 MB) y `qwen4_vat_activations.gguf` (23,6 MB).

## Capacidades

- Generación de texto multimodal (image-text-to-text): acepta entradas de imagen y texto según el pipeline declarado.
- Razonamiento fiscal y contable tailandés: IVA (VAT), retenciones (WHT), formularios ภ.พ.30 y referencias legales como มาตรา 81(1)(ณ), มาตรา 82/5 y ท.ป. 4/2528.
- Tool calling / function calling: con compuerta de herramientas corregida para evitar dobles aplicaciones de IVA del 7% y deducciones fantasma del 1% en WHT.
- Modo thinking configurable: `effort=off`, `low`, `medium`, `high` mediante `chat_template_kwargs` con `enable_thinking` y `reasoning_effort`.
- Multilingüe: tailandés, inglés, chino y vietnamita; preserva respuestas intencionadas en chino, japonés, coreano e inglés.
- Generación de código: bloques de código delimitados en Python (Decimal), SQL y JSON verificados en las pruebas del autor.
- Conversación multi-turno: evaluado con MT-Bench-Thai (N=182) en 9 categorías.
- Anti-fuga de escritura: supresión de caracteres hanzi y alfabetos extranjeros no intencionados en respuestas tailandesas.

## Casos de uso

- Gestión fiscal automatizada para empresas tailandesas: el modelo puede calcular IVA, retenciones y generar formularios ภ.พ.30 con grounding en las referencias legales tailandesas, evitando el doble 7% sobre importes ya calculados y las deducciones fantasma del 1%.
- Asistencia contable en producción: integrado vía `llama-server` con tool calling, puede conectarse a sistemas de facturación para validar cálculos de impuestos antes de emitir documentos.
- Atención al cliente en tailandés: conversaciones multi-turno con contexto de hasta 32.768 tokens (configurado en el ejemplo de despliegue) y baja tasa de fuga de escritura extranjera.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar facturas o formularios escaneados y extraer datos fiscales.
- Generación de código financiero: producción de snippets en Python con `Decimal`, SQL y JSON para pipelines de cálculo contable.
- Despliegue local en infraestructura propia: al estar en GGUF y requerir solo llama.cpp b12977 o superior, permite ejecución en servidores sin dependencia de APIs externas.
- Evaluación educativa o de exámenes en tailandés: con un 76,40% de acierto en OpenThaiEval (15 subconjuntos de examen), sirve como base para sistemas de tutoría o corrección automática.

## Benchmarks y rendimiento

Resultados publicados por el autor (presence_penalty = 1.5, NVIDIA A100-SXM4-80GB):

| Suite / metrica | Puntuacion | Tasa de fuga |
|---|---|---|
| Thai Enterprise VAT & WHT (tools, effort=off, think=False) | 100,00% (8/8) | 0,00% (0/8) |
| Thai Enterprise VAT & WHT (tools, effort=low) | 100,00% (8/8) | 0,00% (0/8) |
| OpenThaiEval (N=356, 15 subconjuntos) | 76,40% (272/356) | Hanzi 0,00%, extranjera 0,00%, BPE pegada 0,00% |
| MT-Bench-Thai (N=182, multi-turno) | 9 categorias satisfechas | Hanzi 0,00%, extranjera 0,00%, BPE 0,55% (1/182) |
| Controles bilingues y de codigo intencionados (C12 + MT-Bench qid=4) | 100,00% (8/8 + qid=4) | Supresion de falsos positivos 0,00% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 36,13 GB, por lo que se necesita al menos ~37-40 GB de VRAM para cargar el modelo completo en GPU con esa cuantización.
- GPU recomendadas: NVIDIA A100-SXM4-80GB es la plataforma usada en los benchmarks del autor; una H100 también es adecuada. Una RTX 4090 (24 GB) no puede alojar el Q4_K_M completo en VRAM, aunque podría ejecutarse con offload parcial a CPU.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB en Q4_K_M sin descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (versión b12977 o superior, con soporte `qwen4exp`). Ejemplo: `llama-server -m Qwen4-35B-A3B-TH-Q4_K_M.gguf -ngl 99 -c 32768 --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TH-GGUF (este) | 35B (A3B), 2.293.760 reportados en safetensors | 32.768 (configurado) | Apache 2.0 | GGUF Q4_K_M | Especializado en tailandés fiscal |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | Apache 2.0 | safetensors | Modelo original sin reparación tailandesa |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Discrepancia en el recuento de parámetros: el campo safetensors indica 2.293.760, mientras que el nombre del modelo sugiere 35B totales; conviene verificar antes de dimensionar infraestructura.
- Solo se publica una cuantización (Q4_K_M); no hay versiones Q5, Q6, Q8 ni BF16 en este repositorio.
- Requiere llama.cpp b12977 o superior; versiones anteriores no soportan `qwen4exp`.
- Las ediciones en el espacio de pesos están altamente especializadas en fiscalidad tailandesa; el rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- La evaluación se limita a suites tailandesas (OpenThaiEval, MT-Bench-Thai) y a un conjunto propio de 8 casos fiscales; no hay benchmarks generales publicados.
- Riesgo de alucinación legal: aunque el modelo cita referencias como มาตรา 81(1)(ณ), no sustituye la validación por un profesional fiscal.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud fiscal de las respuestas.
- El repositorio ocupa 253 GB, lo que exige espacio de almacenamiento considerable aunque solo se descargue el GGUF de 36 GB.
- No se detallan sesgos conocidos del modelo base ni la composición de sus datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio Wisp: https://github.com/centillex-labs/wisp
