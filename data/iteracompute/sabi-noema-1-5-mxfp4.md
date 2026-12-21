# IteraCompute/sabi-noema-1.5-MXFP4

## Resumen

sabi-noema-1.5-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo multimodal sabicap/sabi-noema-1.5, publicada por IteraCompute. El modelo base es un VLM de 27B parametros orientado a programacion agentica y uso de herramientas, construido sobre Qwen3.5 (Qwen3_5ForConditionalGeneration) con 64 capas hibridas (48 Gated DeltaNet y 16 de atencion completa) y un codificador de vision de 333 tensores. Esta version reduce el checkpoint de 50,96 GiB en BF16 a 17,68 GiB (-65,3%), lo que permite desplegarlo en una sola GPU de 24 GB.

La cuantizacion emplea bloques de 32 pesos con busqueda MSE de escalas E8M0 entre tres candidatas, alcanzando un SQNR medio de 18,956 dB. Los modulos sensibles se mantienen en BF16 nativo: las 48 compuertas de estado de Gated DeltaNet, los 333 tensores del codificador de vision, embeddings, lm_head y todas las normalizaciones. El modelo esta pensado para inferencia con vLLM sobre Blackwell, Marlin W4A16 en Ampere/Hopper y AMD ROCm.

Su relevancia radica en que habilita un VLM de 27B con capacidades agenticas y de codigo en hardware de consumo o GPUs de 24 GB, con licencia Apache-2.0 y artefacto verificable (SHA256SUMS y quantization-run.json).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (Qwen3_5ForConditionalGeneration): 64 capas (48 Gated DeltaNet + 16 atencion completa) + codificador de vision |
| Parametros totales | 27B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con busqueda MSE); modulos sensibles en BF16 nativo |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 1.584 tensores, 17,68 GiB |

## Arquitectura y entrenamiento

El modelo base combina 48 capas Gated DeltaNet (atencion lineal con estado recurrente) y 16 capas de atencion completa, una arquitectura hibrida que reduce el coste de atencion en contextos largos. Incluye un codificador de vision con 333 tensores (model.visual.*) que habilita la entrada image-text-to-text. El modelo es un fine-tune de Qwen3.8-27B orientado a programacion agentica y tool-use, segun la model card.

La cuantizacion de IteraCompute aplica busqueda de escalas E8M0 por micro-bloque de 32 pesos sobre las 400 proyecciones lineales 2D, evaluando tres candidatas (E_base - 1, E_base, E_base + 1) para minimizar el error cuadratico medio. El artefacto se genero mediante cuantizacion en streaming desde el commit fijado 5124b31c9d04218c82623a0bd963a4db5e16ef99, con validacion estructural previa (scripts/validate_artifact.py) y sumas SHA256 publicadas. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Programacion y generacion de codigo, con enfasis en flujos agenticos.
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Inspeccion de interfaces y capturas de pantalla mediante el codificador de vision.
- Soporte multilingue con ingles y chino como idiomas principales.
- Compatibilidad con vLLM y con kernels Marlin (W4A16) y ROCm.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede recibir capturas de pantalla de errores o interfaces junto con el codigo y proponer parches, gracias a su codificador de vision en BF16 y sus capacidades de tool-use.
- Agentes autonomos de desarrollo: con soporte de function calling y razonamiento multi-paso, puede encadenar llamadas a herramientas (ejecucion de tests, lectura de ficheros) en pipelines de CI/CD.
- Atencion al cliente multimodal: puede procesar imagenes enviadas por el usuario (capturas, documentos) y mantener conversaciones multi-turno, aunque la longitud de contexto no esta documentada.
- Automatizacion de tareas de oficina con documentos escaneados: extraccion de informacion de imagenes y generacion de respuestas estructuradas.
- Revision de codigo asistida por vision: analisis de diffs y capturas de resultados de tests para generar informes.
- Despliegue en estaciones de trabajo con una GPU de 24 GB: al ocupar 17,68 GiB, deja margen para el contexto KV y permite inferencia local en Blackwell, RTX 4090 o GPUs AMD con ROCm.
- Prototipado de agentes en investigacion: licencia Apache-2.0 y artefacto verificable facilitan la reproducibilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion: SQNR medio de 18,956 dB (minimo 18,25 dB) y RMSE aproximado del 11,28% en las proyecciones lineales.

## Requisitos de hardware

- VRAM estimada: 17,68 GiB de pesos; con overhead de contexto KV y activaciones, cabe en una GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), Ampere/Hopper con Marlin W4A16, AMD con ROCm; el modelo base en BF16 requeria 80 GB (A100/H100) o 2x 32-48 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090; la hermana NVFP4 esta orientada a 24-32 GB (RTX 5090/4090/L4).
- Opciones de despliegue: vLLM (libreria declarada), con kernels Marlin y ROCm; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | Licencia | Notas |
|---|---|---|---|---|---|
| sabicap/sabi-noema-1.5 (BF16) | 27B | no disponible | 50,96 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 80 GB |
| IteraCompute/sabi-noema-1.5-MXFP4 | 27B | no disponible | 17,68 GiB | Apache-2.0 | SQNR 18,956 dB; compatible Blackwell, Marlin y ROCm |
| IteraCompute/sabi-noema-1.5-NVFP4 | 27B | no disponible | 18,39 GiB | Apache-2.0 | SQNR 20,461 dB; group_size=16, escalas FP8-E4M3, orientado a NVIDIA |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad (SQNR 18,956 dB, RMSE ~11,28%); para tareas sensibles a precision puede ser preferible la variante NVFP4 o el modelo BF16.
- Los modulos sensibles (Gated DeltaNet, vision, embeddings, normalizaciones) se preservan en BF16, pero las proyecciones lineales cuantizadas pueden degradar el rendimiento en razonamiento numerico o generacion de codigo complejo.
- No hay datos publicados de benchmarks que permitan verificar la calidad frente al modelo base.
- El soporte de kernels depende del backend: Blackwell nativo, Marlin W4A16 en Ampere/Hopper y ROCm en AMD; otros entornos pueden no funcionar.
- La longitud de contexto no esta documentada; no se debe asumir una ventana concreta.
- Riesgo de alucinacion inherente a los VLM, especialmente en tareas de vision con imagenes de baja calidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es un fine-tune de Qwen3.8-27B; conviene revisar las condiciones del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/sabi-noema-1.5-MXFP4
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Variante NVFP4: https://huggingface.co/IteraCompute/sabi-noema-1.5-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
