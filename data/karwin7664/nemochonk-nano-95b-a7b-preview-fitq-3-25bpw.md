# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw

## Resumen
NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw es un checkpoint cuantizado en formato FITQ 1.0 del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, generado por el usuario karwin7664 en EPYC2 FITQ Model Factory. El modelo original es un MoE de 95B parametros totales con aproximadamente 7B parametros activos y ventana de contexto de 256k, orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text).

Su relevancia radica en la compresion: el peso completo en formato FITQ a 3,25 bits por peso (bpw) ocupa 41,6 GB en repositorio, pero el diseno permite ejecutarlo con un presupuesto de 8 GiB de VRAM y KV en cuantizacion q8 segun la model card del autor, pensado para GPUs consumer como la RTX 3070 (sm_86). La cuantizacion trellis FITQ 1.0 es hardware-neutra, lo que permite reutilizar los mismos ficheros .fitq entre arquitecturas CUDA (Volta, Ampere, Ada, Hopper, Blackwell) y Apple Metal sin reconversion, aunque requiere los motores de inferencia propios del autor (CUDAXceed y sus forks).

Dado que es una version preliminar ("Preview") y una cuantizacion de terceros de un modelo base, la evaluacion rigurosa debe considerar que no hay datos de benchmarks publicados en la informacion disponible, que no se detallan los idiomas soportados y que la licencia hereda restricciones del ecosistema Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (sparse Mixture of Experts, 95B totales / ~7B activos segun nombre del checkpoint); arquitectura interna detallada no disponible |
| Parametros totales | 95B |
| Parametros activos | Aproximadamente 7B (indicado por el sufijo A7B) |
| Longitud de contexto | 256k |
| Tipos de cuantizacion | FITQ 1.0 trellis, 3,25 bits por peso (bpw); KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (herencia del modelo base) |
| Formato de pesos | .fitq (formato propietario FITQ 1.0, con verificacion SHA-256) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 95B parametros totales con unos 7B activos, lo que explica la nomenglatura "Nano-95B-A7B": se trata de un modelo disperso que solo activa una fraccion de sus expertos por token, habilitando un contexto de 256k y una ventana de inferencia propicia para tareas de razonamiento con imagenes y texto (image-text-to-text). Los detalles de la arquitectura interna (numero de capas, dimensiones, numero de expertos, tipo de atencion) no estan disponibles en la informacion proporcionada.

La cuantizacion se realiza con FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion trellis que produce un formato .fitq deterministico y neutral en hardware. La model card indica que la conversion se ha verificado con `fitq verify PASS` y se ha validado en configuracion "quality fast" para contexto de 256k con presupuesto de 8 GiB de VRAM y KV cache en q8. No se aporta informacion sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre el proceso de cuantizacion (calibracion, dataset, perdida de calidad medida).

## Capacidades
- Generacion de texto y tareas de imagen-texto-a-texto (pipeline declarado image-text-to-text), segun el modelo base.
- Razonamiento multi-paso y gestion de conversaciones con contexto largo (hasta 256k tokens, segun la model card).
- Compatibilidad con tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; queda sujeto a las capacidades del modelo base Mistral NemoChonk.
- Capacidades de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo idiomas no aparece detallado en la model card).
- Ejecucion en hardware consumer de 8 GiB de VRAM merced a la cuantizacion FITQ a 3,25 bpw.
- Portabilidad de formato: los mismos ficheros .fitq se ejecutan sobre CUDA sm_70/sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y Apple Metal.

## Casos de uso
- Inferencia local en GPU de gama media: el checkpoint ocupa 41,6 GB en almacenamiento pero la model card especifica un presupuesto de 8 GiB de VRAM con KV q8, por lo que un desarrollador con una RTX 3070 (sm_86) puede ejecutar un MoE de 95B/7B activos sin recurrir a clusters.
- Asistentes de atencion al cliente con conversaciones largas: la ventana de 256k tokens permite mantener historiales extensos y contexto de documentos largos en un mismo prompt, ventaja practica para copilotos de soporte.
- Analisis de imagenes y documentos tecnicos (image-text-to-text): el pipeline permitido admite entradas combinadas imagen y texto, util para extraccion de informacion de capturas, diagramas o informes escaneados seguida de respuesta textual.
- Prototipado de agentes multi-paso en entornos de investigacion: el bajo requisito de VRAM facilita ejecutar el modelo en estaciones de trabajo individuales para probar flujos agenticos con historial largo y varias llamadas encadenadas.
- Despliegue en entornos air-gapped o edge con formato portable: al ser .fitq hardware-neutro, el mismo fichero se puede mover entre V100, A100, RTX 30/40/50 y Apple Silicon sin reconversion, simplificando la distribucion de un modelo grande a hardware heterogeneo.
- Experimentacion con tecnicas de cuantizacion trellis: el checkpoint sirve como caso de estudio reproducible (SHA-256 verificado) para evaluar la perdida de calidad de FITQ 3,25 bpw frente al modelo base en tareas de vision-lenguaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No existen cifras de MMLU, HumanEval, GSM8K, MMBench ni de perdida de calidad tras cuantizacion para este checkpoint; la model card solo reporta la verificacion de integridad (`fitq verify PASS`) y los parametros de cuantizacion.

## Requisitos de hardware
- VRAM estimada para inferencia: 8 GiB segun la model card del autor (configuracion de referencia con KV cache q8 y contexto de 256k). El almacenamiento en disco del repositorio es de 41,6 GB.
- GPU recomendadas: RTX 3070 8GB (sm_86) como referencia declarada; el ecosistema CUDAXceed cubre A100, CMP 170HX, V100, Titan V, Quadro RTX 6000/8000, 2080 Ti, T4, H100 SXM5/PCIe/NVL, H200, GH200, RTX 40, L40S, RTX 6000 Ada, B200, B300 Ultra, RTX PRO 6000, RTX 50 y DGX Spark segun su tabla de arquitectura.
- Cabe en GPU consumer: si, en modelos con 8 GiB de VRAM o mas (RTX 3070, RTX 2080 Ti, RTX 40/50 equivalentes), dentro del presupuesto indicado por el autor.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI hasta donde indica la informacion disponible; requiere el runtime FITQ (CUDAXceed y sus forks AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed) y la herramienta fitq-Volta para cuantizacion y verificacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw | 95B totales / ~7B activos | 256k | .fitq (3,25 bpw) | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime FITQ/CUDAXceed |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | 256k (segun este checkpoint) | pesos originales (no detallado) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato original |
| Alternativas de terceros de 90-100B MoE con ~7-8B activos | no disponible en la busqueda | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente a su modelo base, que comparte arquitectura y licencia pero no dispone de cuantizacion FITQ y, previsiblemente, ocupa un espacio mucho mayor en disco y VRAM. No se identifican en la informacion suministrada otros checkpoints comparables en cuanto a formato FITQ o requisito de 8 GiB de VRAM.

## Limitaciones y advertencias
- Es una version "Preview": el propio nombre del modelo base y del checkpoint la etiqueta como preliminar, por lo que su calidad puede no ser representativa de una version final.
- Cuantizacion agresiva a 3,25 bpw: la model card declara calidad "fast"; no se reporta cuantificacion del impacto en precision frente al modelo base, lo que supone un riesgo real de degradacion en razonamiento, codigo y tareas de vision.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en produccion debe añadirse verificacion de respuestas.
- Dependencia de runtime propietario: el formato .fitq no es soportado por los motores mainstream (vLLM, llama.cpp, Ollama, TGI), obligando a usar los repositorios CUDAXceed del autor y sus forks por arquitectura; esto limita la interoperabilidad y aumenta el riesgo de mantenimiento.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue en castellano u otros idiomas sin evaluacion propia.
- Licencia: mistral-5-ecosystem-open-weight-license, que no es una licencia open source tradicional; los terminos completos residen en LICENSE.md y deben revisarse antes de uso comercial.
- El numero de descargas es bajo (138) y no tiene likes, con lo que el checkpoint carece de validacion comunitaria amplia.
- La model card incluye enlaces a repositorios y cuentas del autor (CUDAXceed, sponsor) que deben tratarse como contenido del autor y no como garantia tecnica.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/HopperXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/BlackwellXceed
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
