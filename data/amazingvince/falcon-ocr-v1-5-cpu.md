# amazingvince/falcon-ocr-v1.5-cpu

## Resumen

Falcon-OCR v1.5 CPU es un paquete de pesos preformateados del modelo `tiiuae/Falcon-OCR` v1.5, publicado por el usuario amazingvince para su uso con un runner de CPU escrito en Rust (falcon-ocr-cpu). No se trata de un checkpoint compatible con `transformers`, sino de una distribucion optimizada para inferencia en CPU sin GPU, con los tensores ya dispuestos en el layout que esperan los kernels del runner y mapeados en memoria para reducir el tiempo de carga a 10-20 ms.

El modelo resuelve el problema de ejecutar OCR de documentos (imagen a texto) en hardware sin acelerador grafico, ofreciendo cuatro modos de precision (FP32, INT16, INT8 GPTQ e INT4 QAT) con distintas relaciones entre fidelidad y velocidad. Incluye ademas cabezas de borrador EAGLE-3 entrenadas para decodificacion especulativa, que aceleran la generacion sin alterar los tokens de salida.

La relevancia actual radica en la posibilidad de desplegar un OCR de calidad en servidores sin GPU, portatiles o entornos embebidos x86-64 (AVX2/AVX-512) y aarch64 (NEON), con licencia Apache 2.0. El repositorio ocupa 6,8 GB e incluye pesos en varios formatos, tokenizador y configuracion. El modelo base es `tiiuae/Falcon-OCR`, revision `fe757d59`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-a-texto (Falcon-OCR), con atencion con "attention sinks" y ventana deslizante en las cabezas de borrador; no disponible el detalle completo del backbone |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las cabezas de borrador usan ventana deslizante W=1024 sobre tokens) |
| Tipos de cuantizacion | FP32, INT16 (escalas por grupo de 64), INT8 GPTQ (act-order, grupos de 64), INT4 QAT mixta (W4G32-Asym con W8G64 en capas puente 5-8), cache KV en FP32/INT16/INT8/INT4 Q4Rot con Q8 selectivo |
| Idiomas soportados | no disponible (la evaluacion mencionada usa paginas en ingles de OmniDocBench) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layouts propios `falcon-ocr-kernel-fp32-v1`, `falcon-ocr-kernel-v1`, `falcon-ocr-kernel-w4-v1`; cabezas `falcon-ocr-draft-head-w4g32-v1` y `-v2`) |

## Arquitectura y entrenamiento

El paquete deriva del modelo `tiiuae/Falcon-OCR` v1.5, un modelo imagen-a-texto orientado a OCR de documentos. Los pesos se han reorganizado para que cada tensor quede en el layout que leen los kernels del runner Rust, con embeddings, cabeza de vocabulario, normas, proyector y "attention sinks" incluidos en cada fichero. La cuantizacion INT4 emplea QAT (quantization-aware training) sobre el modelo base, con pesos mixtos W4G32 asimetricos y W8G64 en las capas puente 5-8, embeddings y cabeza de vocabulario en BF16 sin copia, y cache KV rotada Q4Rot con Q8 selectivo en las capas 13, 14 y 16.

La innovacion principal es la inclusion de cabezas de borrador EAGLE-3 (3 capas en indices 2, 11, 19 y variante de 4 capas en 2, 11, 19, 21) entrenadas para decodificacion especulativa, con ventana deslizante de 1024 tokens anclada a attention sinks y vocabulario refrescado de 16.384 tokens. Ademas, todos los ficheros incorporan un filtro exacto INT8 de Cauchy-Schwarz sobre la cabeza de vocabulario para seleccionar el mismo token greedy que la proyeccion completa. Los metadatos de safetensors registran el hash del checkpoint de origen, la receta y un digest SHA-256 por tensor, verificable con `--verify-model-file`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de imagenes de documentos y paginas, con salida de texto.
- Procesamiento por lotes de paginas mediante listas (`--list pages.txt`) y salida en JSONL.
- Modos de precision seleccionables: `exact` (FP32), `near-exact` (INT16, por defecto), `fast` (INT8 GPTQ) y `w4` (INT4 QAT, experimental).
- Decodificacion especulativa con cabezas EAGLE-3 para acelerar la generacion manteniendo los tokens de salida.
- Pipeline adaptativo agnostico a la CPU (`--adaptive`) y escalado por lotes en dos niveles (`--escalate`).
- Poda de parches (`--prune-patches safe`) y recorte de margenes (`--crop-margins`) para preprocesado.
- Herramienta de diagnostico (`doctor`) para inspeccionar el plan de ejecucion y el tiempo de carga.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos en servidores sin GPU: el modo `near-exact` procesa una pagina de revista de 6.544 tokens de imagen en 21,5 s en un Ryzen 9 7950X, adecuado para pipelines de conversion masiva por lotes con `--list`.
- Extraccion de texto de facturas y formularios en entornos de escritorio o portatiles: el modo `fast` reduce el coste a 12,6 s por pagina y 8,5 ms por token, viable en equipos consumer x86-64 con AVX2.
- Procesamiento por lotes de corpus documentales: la salida JSONL y el pipeline adaptativo permiten integrar el runner en scripts de ingesta y normalizacion de texto.
- Despliegue en arquitecturas ARM (aarch64 con NEON): el runner soporta este objetivo con fallback escalar, util para dispositivos edge o servidores ARM sin acelerador.
- Verificacion de integridad en produccion: el digest SHA-256 por tensor y `--verify-model-file` permiten auditar que los pesos desplegados coinciden con la receta publicada.
- Aceleracion de OCR interactivo: el modo `w4` (323 MB) con cabeza de borrador reduce el uso de memoria y acelera la decodificacion, adecuado para entornos con RAM limitada.
- Evaluacion comparativa de cuantizaciones: los cuatro modos permiten medir el compromiso entre fidelidad (KL por token) y velocidad en el hardware objetivo antes de fijar la configuracion de produccion.

## Benchmarks y rendimiento

Fidelidad frente al modelo FP32, evaluacion teacher-forced sobre 55 paginas de calibracion (24.262 tokens):

| Modo | KL medio por token | Tokens con eleccion greedy distinta |
|---|---:|---:|
| exact (FP32) | 0 | 0 |
| near-exact | 9e-8 | 1 |
| fast | 2,7e-4 | 63 |

Sobre 118 paginas nuevas en ingles de OmniDocBench (con las figuras que la verdad de referencia omite enmascaradas en todos los sistemas), `near-exact` produjo exactamente los tokens de FP32 en todas las paginas; `fast` coincidio token a token en 93 paginas y su tasa de error de caracteres fue 0,11 puntos inferior a la de FP32, sin bucles de repeticion.

Velocidad en Ryzen 9 7950X (16 nucleos, DDR5), Windows 11, flags por defecto y sin cabeza de borrador:

| Modo | Pagina de revista (6.544 tokens de imagen) | Decodificacion por token |
|---|---:|---:|
| exact (FP32) | 38 s | 29 ms |
| near-exact | 21,5 s | 15 ms |
| fast | 12,6 s | 8,5 ms |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni cifras de velocidad con la cabeza de borrador activa.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU. El consumo de RAM depende del fichero: 1.133 MB (FP32), 806 MB (INT16), 638 MB (INT8) y 323 MB (INT4), mas las cabezas de borrador (14,8-94 MB) y el overhead del runner.
- GPU recomendadas: no aplica; el runner es exclusivamente de CPU.
- CPU compatibles: x86-64 con AVX2 o AVX-512 y aarch64 con NEON, con fallback escalar. El balanceo de etapas es consciente de la topologia, sin numero de hilos fijado.
- Cabe en hardware consumer: si, en cualquier equipo de escritorio o portatil moderno; el modo `w4` (323 MB) es especialmente adecuado para equipos con poca RAM.
- Opciones de despliegue: runner `falcon-ocr-cpu` (Rust 1.94.0, compilador C/C++, CMake y NASM en x86). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no son checkpoints de `transformers`.
- Latencia y throughput: 38 s / 21,5 s / 12,6 s por pagina de 6.544 tokens de imagen en FP32 / INT16 / INT8 respectivamente; 29 / 15 / 8,5 ms por token de decodificacion. Carga del modelo en 10-20 ms gracias al mapeo en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Falcon-OCR v1.5 CPU (este) | no disponible | no disponible | Apache 2.0 | Runner Rust en CPU | Cuatro modos de cuantizacion, decodificacion especulativa EAGLE-3, sin GPU |
| tiiuae/Falcon-OCR v1.5 (original) | no disponible | no disponible | Apache 2.0 | `transformers` | Checkpoint FP32 de referencia; requiere cuantizacion al arrancar (~2 s) |
| Alternativas OCR de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Los pesos no son checkpoints de `transformers`: solo funcionan con el runner `falcon-ocr-cpu`; no se pueden cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- El modo `w4` es experimental (PR #21+) y su fidelidad frente a FP32 no se cuantifica en la informacion disponible con las mismas metricas que `near-exact` y `fast`.
- La evaluacion de calidad documentada se limita a paginas en ingles de OmniDocBench; no hay datos sobre otros idiomas ni sobre dominios distintos al documental.
- El modo `fast` difiere del FP32 en 63 tokens de 24.262 en la calibracion; aunque su CER global fue ligeramente mejor, la divergencia token a token puede importar en tareas que exijan reproducibilidad exacta.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; debe asumirse el comportamiento del modelo base `tiiuae/Falcon-OCR`, no evaluado aqui.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Requiere toolchain de compilacion especifico (Rust 1.94.0, CMake, NASM en x86); el soporte de plataformas esta limitado a x86-64 y aarch64.
- El rendimiento medido corresponde a un Ryzen 9 7950X; en CPUs con menos nucleos o menor ancho de banda de memoria las latencias seran mayores.

## Enlaces

- Hugging Face: https://huggingface.co/amazingvince/falcon-ocr-v1.5-cpu
- Modelo base: https://huggingface.co/tiiuae/Falcon-OCR
- Runner Rust: https://github.com/amazingvince/falcon-ocr-cpu
- Documentacion de modos: https://github.com/amazingvince/falcon-ocr-cpu/blob/main/docs/MODES.md
- Paper referenciado (arXiv:2603.27365): https://arxiv.org/abs/2603.27365
