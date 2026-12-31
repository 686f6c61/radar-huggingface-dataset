# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k es un checkpoint cuantizado del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por karwin7664 el 22 de diciembre de 2026. La conversion emplea FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato propietario orientado a portabilidad entre arquitecturas GPU CUDA (`sm_70` en adelante) y Metal, con un presupuesto de 16 GiB de VRAM y cuantizacion de la cache KV en `q8`.

El modelo resuelve el problema de servir un modelo de 30.000 millones de parametros en GPUs de gama profesional con 16 GB, como la NVIDIA RTX A4000 (`sm_86`), manteniendo una ventana de contexto de 32.000 tokens. El repo ocupa 15,3 GB y el checkpoint se almacena a 2,93 bits por peso (13,86 GB efectivos). La pipeline declarada es `image-text-to-text`, por lo que el modelo es multimodal de entrada imagen y texto.

Es relevante para desarrolladores que quieren evaluar inferencia local de un modelo de 30B con vision en hardware de 16 GB sin recurrir a cuantizaciones GGUF genericas. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de capas y atencion no publicados) |
| Parametros totales | 2.772.159.744 segun metadatos del Hub; el nombre del repo indica 30B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k (32.000 tokens, segun nombre y ficha de conversion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 2,93 bpw; cache KV en `q8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ (`.fitq`), con tag `gguf` en el Hub; libreria `fitq` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored: no consta si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o tipo de atencion. El modelo tiene pipeline `image-text-to-text`, lo que confirma capacidad de procesamiento conjunto de imagen y texto, pero no se detalla el codificador visual ni la estrategia de fusion multimodal.

Tampoco hay datos sobre el entrenamiento del modelo base: no se indica el numero de tokens, la composicion del dataset, si se aplico RLHF, DPO o filtrado de seguridad. La unica innovacion tecnica documentada corresponde a la cuantizacion: FITQ 1.0 es una cuantizacion trellis con verificacion automatica (`fitq verify PASS`) ejecutada en la EPYC2 FITQ Model Factory. El checkpoint se distribuye con etiquetas `--quality fast` y `32k` de contexto, y se declara compatible con CUDA `sm_70+`, `sm_80+` y Metal.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto en la misma conversacion (`image-text-to-text`).
- Ventana de contexto de 32.000 tokens para conversaciones largas o documentos extensos.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.
- El modelo es una variante "Uncensored", lo que implica que el modelo base ha sido ajustado para reducir rechazos o filtros editoriales, aunque no se documenta el metodo.

## Casos de uso

- Analisis de imagenes con preguntas en lenguaje natural: el modelo acepta imagen y texto como entrada, lo que permite describir capturas, diagramas o fotos y responder preguntas sobre ellas en un solo turno.
- Conversaciones multi-turno de contexto largo: con 32k tokens, puede mantener hilos extensos o procesar documentos largos acompanados de imagenes sin truncar el historial.
- Prototipado en estaciones de trabajo con RTX A4000 16 GB: al estar disenado para 16 GiB de VRAM y `sm_86`, permite ejecutar un modelo de clase 30B en hardware profesional de gama media sin multi-GPU.
- Despliegue portatil entre Windows/Linux y Apple Silicon: la cuantizacion FITQ declara compatibilidad con CUDA `sm_70+`, `sm_80+` y Metal, lo que facilita mover el mismo checkpoint entre entornos.
- Investigacion sobre cuantizacion trellis: el checkpoint sirve como referencia reproducible de FITQ 1.0 con 2,93 bpw y verificacion de integridad, util para comparar calidad frente a GGUF Q4 o AWQ.
- Asistencia sobre contenido sin restricciones editoriales: al ser una variante Uncensored, encaja en tareas de redaccion o analisis donde el modelo base aplicaria rechazos, siempre bajo responsabilidad del operador.
- Evaluacion de calidad multimodal en presupuesto de 16 GB: permite medir latencia y calidad de un VLM de 30B en una sola GPU consumer/prosumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha de conversion solo indica `fitq verify PASS` como verificacion de integridad, sin metricas de MMLU, HumanEval, GSM8K ni comparativas de calidad frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: 16 GiB para el presupuesto objetivo, con checkpoint de 13,86 GB (2,93 bpw) y cache KV en `q8`.
- GPU de referencia: NVIDIA RTX A4000 16 GB (`sm_86`, Ampere).
- GPUs compatibles declaradas: familia CUDA `sm_70` (Volta), `sm_80`/`sm_86` (Ampere), `sm_89` (Ada), `sm_90a` (Hopper) y `sm_100a`/`sm_120a`/`sm_121a` (Blackwell), ademas de Metal en Apple Silicon.
- Cabe en GPU consumer de 16 GB? El presupuesto de 16 GiB apunta a GPUs profesionales o consumer de gama alta con 16 GB o mas; no se confirma soporte en GPUs de 8-12 GB.
- Opciones de despliegue: los motores propietarios CUDAXceed (hub unificado y forks por arquitectura) y el toolchain `fitq-Volta`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, aunque el tag `gguf` sugiere compatibilidad parcial no confirmada.
- Latencia y throughput: no disponibles; el autor menciona "native Tensor-Core speed" en el banner sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k | 30B (nombre); 2.772.159.744 segun metadatos | 32k | FITQ (`.fitq`) | Apache 2.0 | Hugging Face (478 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | safetensors (base) | Apache 2.0 | Hugging Face |
| Otros modelos multimodales de 30B cuantizados a 16 GB | no disponible | no disponible | GGUF / AWQ | variable | no disponible |

La comparativa con alternativas concretas de la misma categoria (VLM de ~30B en 16 GB) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 2.772.159.744 parametros, mientras que el nombre del repo declara 30B; conviene verificar el modelo base antes de usarlo en produccion.
- El modelo base es una variante "Uncensored": puede producir contenido sensible o inapropiado que un modelo alineado rechazaria; el operador debe aplicar sus propios filtros.
- Riesgo de alucinacion inherente a modelos de 30B; no hay evaluaciones publicadas que cuantifiquen el impacto de la cuantizacion FITQ en la calidad.
- Idiomas soportados no documentados; no se garantiza un rendimiento equivalente en castellano frente a ingles.
- La cuantizacion a 2,93 bpw puede degradar tareas de razonamiento y matemicas frente al modelo base sin cuantizar; no hay benchmarks que lo confirmen.
- Dependencia de motores propietarios CUDAXceed y `fitq`: no se documenta soporte en ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad real.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no detalladas; se recomienda revisar el `LICENSE` del repo y del modelo base.
- El repositorio incluye enlaces de afiliado (Vast.ai, RunPod) en el banner; no afectan a la licencia pero conviene tenerlos en cuenta al leer la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Licencia: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k/blob/main/LICENSE
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- Toolchain de cuantizacion: https://github.com/wjsghk7664/fitq-Volta
