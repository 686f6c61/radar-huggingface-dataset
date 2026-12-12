# IteraCompute/PaddleOCR-VL-1.8-NVFP4

## Resumen

PaddleOCR-VL-1.8-NVFP4 es una cuantizacion de precision mixta en 4 bits del modelo multimodal PaddleOCR-VL-1.8 de PaddlePaddle, orientado a OCR y comprension de documentos. El artefacto lo publica IteraCompute, un tercero independiente, no PaddlePaddle. El modelo base resuelve la conversion de imagenes de documentos (PDF, tablas, formulas, graficos y sellos) en texto estructurado, y esta version comprime el decodificador de lenguaje a 4 bits manteniendo intacto el codificador visual en BF16.

La relevancia de esta version es el ahorro de memoria y el despliegue en GPUs pequenas. El checkpoint pasa de 1,79 GiB (base) a 1,44 GiB, una reduccion del 19,1%, y esta pensado para servidores de OCR con alta concurrencia en GPUs NVIDIA Blackwell de 4-6 GB o mas. La cuantizacion afecta solo a las 126 proyecciones lineales del decodificador (0,13 GiB en 4 bits), mientras que el front-end visual completo (1,31 GiB) se conserva en BF16 nativo.

El modelo tiene 958.588.736 parametros totales y un repositorio de 1,6 GB. La ficha se centra en el artefacto cuantizado; los detalles de arquitectura y entrenamiento del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal (PaddleOCR-VL); decodificador transformer con codificador visual; cuantizacion W4A16 sobre el backbone |
| Parametros totales | 958.588.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas); codificador visual y proyector mlp_AR en BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 872 tensores |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento nuevo. Se construye a partir del commit fijado 104b2c073daf3dd0fa96d2f1eca46c5002f0e6f5 de PaddlePaddle/PaddleOCR-VL-1.8. La estrategia de precision mixta cuantiza las 126 matrices lineales del decodificador de lenguaje con el esquema nvfp4-pack-quantized de compressed-tensors (W4A16, grupo de 16, escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas), mientras que todos los pesos de visual.vision_model.* y mlp_AR.* se preservan byte a byte en BF16 para no degradar tipografia fina, simbolos matematicos ni maquetas densas.

La fidelidad de la cuantizacion se mide con SQNR por capa, con una media de 20,472 dB (minimo 20,41 dB, RMSE relativo aproximado del 9,47%), registrada en quantization-run.json. El autor incluye validacion estructural previa (scripts/validate_artifact.py) y sumas SHA256. La arquitectura interna del modelo base (numero de capas, dimensiones, datos de entrenamiento, uso de RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- OCR de documentos multilingue (ingles, chino y otros idiomas) a partir de imagenes.
- Reconocimiento de tablas, formulas matematicas, graficos y sellos en documentos.
- Conversion de imagenes de PDF y documentos escaneados en texto estructurado.
- Entrada imagen-texto a texto (pipeline image-text-to-text) con soporte conversacional.
- Preservacion de fidelidad visual en tipografia fina y maquetas densas gracias al codificador visual en BF16.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de PDF: el modelo procesa paginas escaneadas y extrae texto estructurado; su huella de 1,44 GiB permite ejecutar varios workers en una sola GPU de 4-6 GB para alto rendimiento.
- Extraccion de tablas financieras: convierte tablas de balances e informes en datos estructurados, apoyandose en la preservacion del codificador visual en BF16 para mantener la alineacion de columnas.
- Procesamiento de formulas cientificas: reconoce notacion matematica en articulos y apuntes, donde la proteccion de mlp_AR y vision_model evita la perdida de simbolos finos.
- Servidores de OCR en produccion: despliegue con vLLM en GPUs Blackwell para atender peticiones concurrentes de conversion de documentos con latencia baja.
- Procesamiento en el borde (edge): ejecucion en GPUs de 4-6 GB en entornos con recursos limitados, como estaciones de escaneo o dispositivos locales.
- Analisis de documentos administrativos con sellos: deteccion y lectura de sellos y campos en formularios, un caso que el modelo base cubre segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (126 capas lineales) | 20,472 dB |
| SQNR minimo por capa | 20,41 dB |
| RMSE relativo aproximado | 9,47% |
| Reduccion de tamano frente a la base | 19,1% (1,79 GiB a 1,44 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 4-6 GB o mas en una sola GPU NVIDIA Blackwell (objetivo declarado por el autor); el checkpoint ocupa 1,44 GiB en disco.
- GPU recomendadas: NVIDIA Blackwell (requerida para NVFP4 nativo). Para GPUs RTX 30/40, Hopper con Marlin o AMD ROCm, el autor recomienda la variante MXFP4 del mismo modelo.
- Cabe en GPU de consumo: si, en GPUs Blackwell de gama consumer con 4-6 GB o mas; en arquitecturas anteriores se necesita la variante MXFP4.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors); otras opciones no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | SQNR medio | Soporte de hardware | Licencia |
|---|---|---|---|---|---|
| IteraCompute/PaddleOCR-VL-1.8-NVFP4 | 958,6 M | 1,44 GiB | 20,472 dB | NVIDIA Blackwell | apache-2.0 |
| IteraCompute/PaddleOCR-VL-1.8-MXFP4 | 958,6 M | 1,44 GiB | 18,927 dB | Blackwell, RTX 30/40 Marlin, AMD ROCm | apache-2.0 |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | 958,6 M | 1,79 GiB | referencia (BF16) | GPUs de 4-8 GB o mas | apache-2.0 |

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere GPUs NVIDIA Blackwell para aprovechar el formato; en otras arquitecturas hay que usar la variante MXFP4 o el modelo base.
- La fidelidad de cuantizacion medida (SQNR medio 20,472 dB, RMSE relativo del 9,47%) implica una degradacion no nula respecto al modelo base; conviene validar la precision de OCR en documentos criticos antes de produccion.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en la transcripcion de texto o tablas: no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los idiomas declarados son ingles, chino y multilingue, sin lista completa.
- Licencia apache-2.0, que permite uso comercial; el artefacto es una cuantizacion de terceros (IteraCompute), no oficial de PaddlePaddle.
- El repositorio tiene pocas descargas (39) y ningun like en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-NVFP4
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante MXFP4: https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de scripts y sumas SHA256: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
