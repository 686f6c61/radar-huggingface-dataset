# karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw

## Resumen
Muse-Glimmer-1.5-30B-FITQ-4.5bpw es una versión cuantizada del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664. Se trata de un checkpoint derivado con la técnica FITQ 1.0 (Fewest-Instruction Trellis Quantization), verificada con el comando `fitq verify` y pensada para inferencia portable sobre GPUs NVIDIA con CUDA `sm_70+`, `sm_80+` y Metal. El pipeline declarado es image-text-to-text, por lo que el modelo base es un modelo de visión y lenguaje (VLM) conversacional.

La cuantización se realiza a 4,50 bits por peso, lo que reduce el peso efectivo del modelo hasta 18,81 GB y permite acomodarlo en 24 GiB de VRAM (referencia NVIDIA GeForce RTX 3090, arquitectura Ampere `sm_86`) con KV cache cuantizada en `q8`. El autor mantiene un ecosistema de motores de inferencia propios (CUDAXceed y sus forks por arquitectura: Volta, Turing, Ampere, Ada, Hopper y Blackwell) y una cadena de herramientas de cuantización (`fitq-Volta`).

Es relevante para desarrolladores que quieran ejecutar localmente un modelo VLM de escala ~30B sin GPUs de datacenter, ya que ofrece un formato empaquetado `.fitq` con verificación de integridad SHA-256, un presupuesto de VRAM explícito de 24 GiB y compatibilidad declarada con múltiples generaciones de GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la ficha (modelo base multimodal image-text-to-text; la cuantización se describe como "trellis quantization" y "tensorfold") |
| Parametros totales | 2.772.159.744 según metadatos del Hub del repositorio cuantizado (el modelo base se denomina "30B", pero el dato exacto de parámetros totales no está confirmado) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | 128k (objetivo declarado en la conversión) |
| Tipos de cuantizacion | FITQ 1.0 a 4,50 bpw; KV cache `q8` (se menciona también FITQ-128) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0); también etiquetado como `gguf` en los tags del Hub |

## Arquitectura y entrenamiento
El modelo base, meta-models/Muse-Glimmer-1.5-30B, no tiene ficha detallada en la información proporcionada más allá de su pipeline `image-text-to-text`, lo que indica que acepta imagen y texto como entrada y produce texto. La capa de cuantización es la aportación de este repositorio: FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización en retículo (trellis) que el autor empaqueta en un formato propietario `.fitq`, portable entre arquitecturas CUDA `sm_70+`, `sm_80+` y Metal, y que se relaciona con la técnica "TensorFold" citada en los tags.

La conversión se ha realizado con el "EPYC2 FITQ Model Factory" y se verificó con `fitq verify` (hash SHA-256 `49b3918f603133ad9f1f0ceb...`). No se proporciona información sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si se aplicó RLHF o DPO. La cadena de herramientas pública declarada es `fitq-Volta` (cuantificador y verificador FITQ).

## Capacidades
- Conversación multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que el modelo recibe imágenes y texto y genera respuestas textuales.
- Generación de texto conversacional: la etiqueta `conversational` aparece en los metadatos del Hub.
- Contexto largo: la conversión está configurada para 128k tokens.
- Ejecución portable en GPU de consumo: cabe en 24 GiB de VRAM con KV cache en `q8`.
- Compatibilidad multi-arquitectura: soporte declarado sobre CUDA `sm_70+` (Volta), `sm_80/86` (Ampere), `sm_89` (Ada), `sm_90a` (Hopper), `sm_100a/103a/120a/121a` (Blackwell) y Metal.
- Tool calling, agentes, razonamiento multi-paso, capacidades de código o matemáticas: no disponibles en la información proporcionada.

## Casos de uso
- Asistentes de atención al cliente con imágenes adjuntas: el modelo puede recibir capturas de pantalla o fotos junto a la consulta del usuario y responder en contexto conversacional, aprovechando la ventana de 128k tokens para mantener historiales largos.
- Ejecución local en estaciones de trabajo con RTX 3090 o GPU Ampere: la cuantización a 4,50 bpw y el presupuesto de 24 GiB permiten desplegar un modelo de escala ~30B en hardware de consumo sin depender de servicios en la nube.
- Prototipado de aplicaciones de visión-lenguaje en entornos CUDA `sm_86`: el formato `.fitq` con verificación SHA-256 permite reproducir resultados entre máquinas y detectar corrupción de pesos.
- Despliegue con motores CUDAXceed: el ecosistema del autor incluye repositorios específicos por arquitectura (AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense) que permiten compilar e inferir el modelo en su GPU objetivo.
- Evaluación de formatos cuantizados para investigación: investigadores que comparan calidad de cuantización (FITQ 4,50 bpw frente a GGUF estándar) pueden usar este checkpoint como referencia reproducible gracias al hash de integridad.
- Descripción automática de imágenes en pipelines de anotación: el modelo puede generar descripciones o etiquetas en un flujo de procesamiento masivo de imágenes, siempre que la latencia y el despliegue en GPU lo permitan.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 24 GiB de VRAM con KV cache `q8` (presupuesto objetivo declarado); el checkpoint cuantizado ocupa 18,81 GB.
- GPU recomendadas por el autor: NVIDIA GeForce RTX 3090 24GB (`sm_86`) como referencia principal. Compatibilidad declarada con Volta (V100, Titan V), Turing (2080 Ti, T4, Quadro RTX), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50).
- Cabe en GPU de consumo: sí, en GPUs con 24 GiB o más (RTX 3090 como referencia; también RTX 4090 según la compatibilidad declarada para `sm_89`).
- Opciones de despliegue: motores CUDAXceed (CUDAXceed, AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense); la ficha no confirma despliegue con vLLM, llama.cpp u Ollama, aunque los tags incluyen `gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables (mismo tamaño o misma tarea) en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-4.5bpw | Metadatos Hub: 2.772.159.744 (base denominada 30B) | 128k | apache-2.0 | Hugging Face, 356 descargas, 0 likes | Checkpoint cuantizado a 4,50 bpw, 18,81 GB, formato `.fitq` |
| meta-models/Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | apache-2.0 | No disponible | Modelo base multimodal image-text-to-text |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se aportan en la búsqueda |

## Limitaciones y advertencias
- No se ha publicado información sobre sesgos del modelo base ni sobre riesgos de alucinación.
- La ficha no detalla los idiomas soportados ni limitaciones de idioma.
- Existe una discrepancia entre el nombre del modelo ("30B") y los parámetros totales reportados en los metadatos del Hub (2.772.159.744); conviene verificar el tamaño real antes de planificar el despliegue.
- El formato `.fitq` requiere utilizarse con las herramientas propietarias del autor (CUDAXceed y forks); aunque los tags incluyen `gguf`, no se confirma compatibilidad directa con llama.cpp, vLLM u Ollama.
- No se han publicado benchmarks que respalden la calidad de la cuantización a 4,50 bpw frente a otros esquemas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `LICENSE` del repositorio para confirmar las condiciones heredadas del modelo base.
- El repositorio tiene muy poca tracción (356 descargas, 0 likes) y la model card incluye enlaces promocionales y de afiliación (Vast.ai, RunPod), por lo que la información técnica debe tratarse con cautela hasta su validación independiente.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork Volta: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork Turing: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork Ada: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork Hopper: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork Blackwell: https://github.com/wjsghk7664/BlackwellXceed-Dense
