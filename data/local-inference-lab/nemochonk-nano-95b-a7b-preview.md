# local-inference-lab/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de texto e imagen de tipo mezcla de expertos (MoE) híbrida, desarrollado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition y distribuido bajo la licencia Mistral 5 Ecosystem Open Weight License. El repositorio publicado por local-inference-lab no contiene pesos en formato estándar, sino paquetes firmados del runtime Flare, un motor de inferencia nativo en Rust de NVIDIA pensado para ejecución local en GPU, con kernels precompilados y grafos de ejecución capturados.

El modelo cuenta con 95B parámetros totales y 7B parámetros activos repartidos en 72 capas, con una ventana de contexto de 1.048.576 tokens, codificador visual Pixtral, soporte de tool calling y razonamiento de Mistral, y una arquitectura que combina atención lineal Gated Delta Product, capas Sparse MQA y capas MoE latentes. Está empaquetado específicamente para una única GPU NVIDIA RTX PRO 6000 Blackwell (SM120, TP=1) con 62,15 GiB de VRAM ocupados y cero offload a host.

Su relevancia radica en que demuestra la viabilidad de servir un modelo MoE multimodal de 95B con contexto de un millón de tokens en un solo acelerador, con rendimientos declarados de hasta 29,3K tokens/s en prefill de 8K y 2.081 tokens/s con concurrencia 16. La contrapartida es que el formato es propietario de Flare: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE multimodal: 32 capas Gated Delta Product (atención lineal), 8 capas Sparse MQA, 28 capas MoE latentes, 4 capas FFN densas; 72 capas en total; ancho oculto 3.072; 3 flujos de conexiones residuales anchas |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (GDP/MQA/FFN/shared/MTP), BF12 sin pérdida (LM head), NVFP4 (cabeza draft), FP8 (indexador DSA), CSF de 1 bit sin pérdida, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (license: other) |
| Formato de pesos | Paquete firmado de Flare: `model.safetensors` primario de metadatos, ficheros companion direccionados por contenido y `publisher.json`; no compatible con safetensors estándar, GGUF ni otros formatos abiertos |

Otros datos técnicos declarados: 512 expertos MXFP4 enrutados con top-10, dimensión latente 768, hidden de experto 4.096, más un experto compartido; 8 capas Sparse MQA con 16 cabezas de consulta, 1 cabeza KV y `head_dim` 256, con `topk` 2.048 seleccionados por un indexador DSA FP8 de 4 cabezas y 128 dimensiones; una capa MTP draft; vocabulario de 262.144 entradas; codificador visual Pixtral. Tamaño del repositorio: 124,6 GB. Fecha de creación: 17 de diciembre de 2026. Descargas: 0. Likes: 1.

## Arquitectura y entrenamiento

La arquitectura es híbrida y combina tres mecanismos de atención distintos en 72 capas: 32 capas de Gated Delta Product (un mecanismo de atención lineal de estado recurrente), 8 capas de Sparse MQA con un indexador DSA en FP8 que selecciona 2.048 tokens por consulta, y 28 capas de MoE latentes con 512 expertos enrutados en MXFP4, enrutado top-10 y un experto compartido adicional. A ello se suman 4 capas FFN densas y 3 flujos de conexiones residuales anchas sobre un ancho oculto de 3.072. El componente de visión es un codificador Pixtral integrado en el mismo grafo de inferencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon etapas de RLHF o DPO; esos datos no están disponibles. Lo que sí se indica es que el checkpoint se entrenó conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition, y que incluye una capa MTP (multi-token prediction) que actúa como draft para decodificación especulativa. El paquete Flare incorpora además optimizaciones propias del runtime: Unified Compact-Sparse MoE (`C2`), descrita como poda estática de neuronas muertas sin pérdida más representación K-major `E4M1`/`E3M1` `W2_T` bit-exacta con KLD de prefill verificada en 0,00000, y decodificación adaptativa MTP-7 con anchos 1, 2, 4 y 8.

## Capacidades

- Generación de texto y razonamiento con soporte explícito de modo de razonamiento de Mistral (reasoning).
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`) mediante codificador visual Pixtral; el encoder queda residente en VRAM.
- Tool calling y function calling en el formato de Mistral.
- Contexto de hasta 1.048.576 tokens por petición, con pruebas declaradas de recuperación en aguja en heno (NIAH) de 8K a 64K con 4/4 aciertos.
- Decodificación especulativa nativa mediante capa MTP draft (MTP-3 y MTP-7, con anchos variables 1, 2, 4 y 8) y cabeza draft en NVFP4.
- Servicio mediante API compatible con OpenAI en `/v1`, con endpoint de salud en `/health`, bajo el nombre de modelo `NemoChonk-Nano-95B-A7B-Preview`.
- Concurrencia de hasta C=16 con KV cache íntegramente en VRAM (5.283.840 tokens de KV puros, 741 slots de snapshot compartidos).
- Capacidades multilingües: no disponible (la model card no lista idiomas).

## Casos de uso

- Atención al cliente automatizada con historial extenso: el modelo puede mantener conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite adjuntar bases de conocimiento o historiales completos de clientes sin truncado y atender hasta 16 sesiones concurrentes en una sola GPU.
- Análisis de documentos e imágenes combinados: al aceptar entrada image-text-to-text, permite extraer datos de facturas, formularios o capturas de pantalla y razonar sobre ellos en la misma petición.
- Asistente de código con tool calling: el soporte de function calling de Mistral permite integrarlo en flujos que consultan repositorios, ejecutan linters o llaman a APIs internas, con el razonamiento activado para tareas de depuración.
- Generación aumentada por recuperación (RAG) sobre corpus muy grandes: el contexto de un millón de tokens reduce la necesidad de fragmentación agresiva y de reordenación de pasajes; los resultados NIAH 8K–64K publicados respaldan la recuperación en contextos largos.
- Inferencia de baja latencia en estación de trabajo local: el paquete gb202 está optimizado para una única RTX PRO 6000 Blackwell con TP=1, útil para prototipado de agentes y demostraciones sin depender de la nube.
- Procesamiento por lotes de alta concurrencia: con C=16 y 2.081 tokens/s declarados en ese régimen, es adecuado para clasificación, resumen o extracción masiva de información sobre lotes de documentos y pares imagen-texto.
- Evaluación de modelos MoE híbridos: investigadores pueden servirlo con el runtime Flare para medir el impacto de la poda `C2`, la cuantización MXFP4/MXFP8 y la decodificación MTP en tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos que aparecen son métricas de rendimiento del runtime Flare sobre 1× RTX PRO 6000 Blackwell (SM120, TP=1) con el paquete `gb202`:

| Metrica | Valor |
|---|---|
| VRAM ocupada (pesos + vision, 0 B offload) | 62,15 GiB sobre 58,24 GiB del paquete (100% residente) |
| KV cache puro en VRAM | 32,27 GiB / 5.283.840 tokens (82.560 paginas × 64, 741 slots de snapshot) |
| Concurrencia maxima | C=16 |
| Prefill en frio, 8K / 32K / 128K | 29,3K / 28,1K / 26,7K tok/s |
| Decodificacion C=1, MTP-3 Tetris | 154 tok/s (391,8 tok/s en Tetris MTP-3, 489,9 en 1s-pk, b1w4 = 7,34 ms) |
| Decodificacion C=1, MTP-7 Tetris | 495,6 tok/s en 1s-pk (b1w8 = 9,93 ms) |
| Throughput C=16 | 2.081 tok/s (1.962 tok/s a 32K) |
| Prueba `hotel-lights` a C=16 | 16/16 EXACT |
| Prueba NIAH 8K–64K | 4/4 PASS, 0 errores de servidor |

## Requisitos de hardware

- VRAM estimada: 62,15 GiB de ocupación efectiva para el paquete `gb202` completo, con cero offload a host; el paquete directorio ocupa 58,24 GiB y el repositorio 124,6 GB.
- GPU objetivo: una única NVIDIA RTX PRO 6000 Blackwell de 96 GB (arquitectura SM120, `gb202`), configurada en tensor-parallel TP=1 con `--gpus 0`.
- No cabe en GPU de consumo: la model card solo documenta el perfil gb202 para RTX PRO 6000 Blackwell; no hay revisión publicada para RTX 4090 ni GPUs con menos de 62 GiB de VRAM.
- Despliegue: exclusivamente mediante el runtime Flare (`flare-inference` v0.7.8 o superior), instalable desde el repositorio APT firmado `ppa.local-inference-lab.ai`, o mediante imagen de contenedor. Flare soporta además tensor-parallel multi-GPU y multi-host mediante Orbit.
- Comandos de referencia: `flare download local-inference-lab/NemoChonk-Nano-95B-A7B-Preview --revision gb202` y `flare run ... --gpus 0 --max-concurrency 16 --mtp-draft-tokens 3 --host 0.0.0.0 --port 8000`.
- Latencia y throughput: 7,34 ms por paso en b1w4 con MTP-3 y 9,93 ms en b1w8 con MTP-7; 29,3K tokens/s de prefill a 8K; 2.081 tokens/s agregados a C=16.
- vLLM, SGLang, llama.cpp, Ollama y TGI no son opciones viables: la model card indica explícitamente que no pueden cargar este formato.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural del propio modelo, cabe señalar que dentro de su categoría (MoE multimodal con contexto de un millón de tokens) los datos disponibles solo cubren este paquete; no se han publicado cifras de alternativas para contrastar.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1.048.576 | Mistral 5 Ecosystem Open Weight License | Paquete firmado Flare | Solo runtime Flare, GPU RTX PRO 6000 Blackwell |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Formato propietario: el paquete no es cargable por Transformers, vLLM, SGLang ni llama.cpp; cualquier integración existente debe migrarse al runtime Flare, escrito en Rust y con API compatible con OpenAI.
- Dependencia de hardware: la única revisión publicada (`gb202`) exige una RTX PRO 6000 Blackwell SM120 de 96 GB; no hay soporte documentado para otras GPU, y el modelo no cabe en GPU de consumo.
- Dependencia de software: se requiere `flare-inference` v0.7.8 o superior, instalado desde un repositorio APT firmado o desde contenedor, además de aceptar la licencia del publicador y del modelo en el primer uso.
- Integridad del paquete: deben conservarse el `model.safetensors` primario, todos los ficheros companion y `publisher.json` con sus nombres originales; no se deben mezclar ficheros entre revisiones, y Flare verifica las firmas antes de cargar.
- Idiomas soportados no documentados: la model card no lista qué lenguas cubre, lo que impide garantizar calidad multilingüe más allá del inglés sin evaluación propia.
- Sesgos y alucinación: la model card no incluye sección de sesgos ni de mitigación de alucinaciones; el riesgo debe asumirse como no evaluado en la documentación pública.
- Licencia: se distribuye bajo la Mistral 5 Ecosystem Open Weight License, con términos de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en producción; no es una licencia Apache o MIT.
- Madurez del repositorio: 0 descargas y 1 like en el momento de la consulta, con creación el 17 de diciembre de 2026, lo que indica una publicación muy reciente y sin validación externa conocida.
- Datos de entrenamiento no divulgados: sin información sobre número de tokens, composición del corpus ni etapas de alineación (RLHF/DPO), lo que limita la evaluación de riesgos de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-inference-lab/NemoChonk-Nano-95B-A7B-Preview
- Configuración gb202 (1× RTX PRO 6000 Blackwell, TP=1): https://huggingface.co/local-inference-lab/NemoChonk-Nano-95B-A7B-Preview/blob/gb202/README.md
- Licencia del modelo: https://huggingface.co/local-inference-lab/NemoChonk-Nano-95B-A7B-Preview (fichero `LICENSE.md`)
- Documentación del runtime Flare: https://github.com/NVIDIA/flare-local-inference
- Repositorio APT firmado de Flare: https://ppa.local-inference-lab.ai
