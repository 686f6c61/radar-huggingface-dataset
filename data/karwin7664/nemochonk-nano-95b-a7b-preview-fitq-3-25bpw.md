# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 mediante el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization). Se trata de una conversión automática realizada en la "EPYC2 FITQ Model Factory" que comprime un modelo de aproximadamente 96,86B parámetros a una tasa efectiva de 3,25 bits por peso (bpw), reduciendo el repositorio a 41,60 GB. El objetivo declarado es doble: por un lado, habilitar la ejecución en GPUs de consumo con 8 GiB de VRAM (referencia RTX 3070, sm_86); por otro, ofrecer un formato hardware-neutral que funcione sin reconversión en CUDA sm_70 hasta sm_120 y Apple Metal.

El modelo hereda del base la arquitectura mixta y la etiqueta de pipeline image-text-to-text, lo que indica capacidades multimodales de entrada imagen+texto. Al ser una cuantización, no añade capacidades nuevas: su relevancia radica en la portabilidad y en la reducción de huella de memoria, no en mejoras de calidad. La licencia es mistral-5-ecosystem-open-weight-license, heredada del modelo original.

Es importante señalar que el checkpoint no cabe íntegramente en 8 GiB de VRAM: el propio autor indica que requiere modo de offload híbrido GPU+CPU/RAM (incluso a 2 bits haría falta ≥29,62 GiB por tarjeta). La etiqueta "8gb" describe el presupuesto de asignación de cuantización, no la capacidad de cargar todos los pesos en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview; pipeline image-text-to-text) |
| Parametros totales | ~96,86B (según la model card: "96.86B model") |
| Parametros activos | No disponible explícitamente; la nomenclatura A7B del base sugiere ~7B activos (MoE), dato no confirmado en la información proporcionada |
| Longitud de contexto | 256k (262.144 tokens, según la model card) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,25 bpw; KV q8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del base) |
| Formato de pesos | .fitq (FITQ 1.0), hardware-neutral; verificación SHA-256 incluida en SHA256SUMS.txt |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su nombre (NemoChonk-Nano-95B-A7B-Preview), que sugiere un transformer de tipo mixture-of-experts con ~95B parámetros totales y ~7B activos, y de la etiqueta de pipeline image-text-to-text, que implica un componente de visión. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovación técnica del checkpoint es el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization): un formato determinista y hardware-neutral que, según la especificación enlazada, permite usar el mismo archivo .fitq en CUDA sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y Apple Metal sin reconversión específica por arquitectura. La asignación de cuantización depende del presupuesto de VRAM, el contexto y el dtype de KV. La conversión se realizó con el fork público wjsghk7664/fitq-Volta (derivado de Morrowmake/fitq, Apache-2.0) sobre GPUs Tesla V100-SXM2 (sm_70) y se verificó con `fitq verify PASS`.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base (calidad no verificada tras la cuantización a 3,25 bpw).
- Entrada multimodal imagen+texto (pipeline_tag: image-text-to-text).
- Contexto largo de hasta 256k tokens, con KV cache en q8.
- Ejecución con offload híbrido GPU+CPU/RAM para modelos que exceden la VRAM disponible.
- Portabilidad entre backends CUDA (sm_70 a sm_120) y Apple Metal sin reconversión.
- No se documentan capacidades específicas de tool calling, function calling, agentes, thinking mode ni audio en la información proporcionada.

## Casos de uso

- Inferencia multimodal en estación de trabajo con GPU de consumo: el checkpoint permite probar un modelo de ~97B parámetros en una RTX 3070 (8 GiB) mediante offload híbrido GPU+CPU/RAM, útil para prototipado y evaluación de calidad antes de escalar a hardware mayor.
- Procesamiento de documentos largos con imágenes: gracias a la ventana de 256k tokens y la entrada image-text-to-text, puede emplearse para analizar informes extensos con figuras, tablas o capturas, resumiendo y respondiendo preguntas sobre el contenido.
- Evaluación comparativa de cuantizaciones: al ser un checkpoint FITQ determinista con verificación SHA-256, sirve como referencia reproducible para medir la degradación de calidad frente al modelo base en tareas de razonamiento y visión.
- Despliegue en entornos con restricciones de memoria: en servidores con varias GPUs pequeñas o con RAM abundante y GPU modesta, el offload automático permite servir el modelo sin adquirir aceleradores de gama alta.
- Investigación sobre formatos portables: el archivo .fitq permite estudiar el comportamiento de la cuantización trellis a 3,25 bpw y su transferencia entre arquitecturas (Volta, Ampere, Ada, Hopper, Blackwell, Metal).
- Integración en pipelines de experimentación con librería fitq: útil para desarrolladores que quieran validar la compatibilidad de su runtime con el formato FITQ 1.0 y el modo de offload automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM objetivo declarada: 8 GiB (referencia NVIDIA GeForce RTX 3070, sm_86), con KV cache en q8.
- El modelo completo (~96,86B parámetros, 41,60 GB en disco) no cabe en 8 GiB: la model card indica que incluso a 2 bits haría falta ≥29,62 GiB por tarjeta, por lo que se requiere offload híbrido GPU+CPU/RAM.
- GPUs compatibles por formato: CUDA sm_70 (V100), sm_80 (A100), sm_86 (RTX 30), sm_89 (RTX 40), sm_90 (H100), sm_100/sm_120 (Blackwell/RTX 50) y Apple Metal.
- Conversión realizada en hasta 6× Tesla V100-SXM2 (sm_70) con el fork fitq-Volta.
- Opciones de despliegue: runtime fitq (librería declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw | ~96,86B | 256k | FITQ 3,25 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~96,86B | no disponible | pesos originales | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base oficial) |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | ~96,86B | no disponible | no disponible | heredada del base | no disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de otros checkpoints comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,25 bpw implica degradación de calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El checkpoint no cabe en 8 GiB de VRAM: requiere offload GPU+CPU/RAM, lo que reduce el throughput y aumenta la latencia frente a una ejecución totalmente en GPU.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-19: no hay evidencia comunitaria de uso ni validación independiente.
- La model card está parcialmente en coreano y no documenta idiomas soportados, sesgos ni riesgos de alucinación.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que impone términos específicos del ecosistema Mistral.
- El formato .fitq depende del runtime fitq y de su fork Volta; no hay constancia de soporte en los frameworks de inferencia más habituales.
- El pipeline image-text-to-text sugiere capacidades de visión, pero no se detallan resoluciones, número de imágenes ni limitaciones multimodales.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el riesgo típico de los modelos de lenguaje de este tamaño tras cuantización agresiva.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio Morrowmake/fitq (Apache-2.0): https://github.com/Morrowmake/fitq
- Fork Volta: https://github.com/wjsghk7664/fitq-Volta
