# Gabt123/SC117-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090

## Resumen

Este repositorio aloja un artefacto `.ninfer` v3 del modelo Qwen4-35B-A3B-abliterated, una variante sin mecanismos de rechazo (abliterated) del Qwen4-35B-A3B en cuantización UD-Q4_K_XL. El autor del artefacto es Gabt123, mientras que el modelo base procede de SC117, que a su vez deriva de la cuantización de unsloth. El artefacto está empaquetado específicamente para el motor de inferencia NInfer-3090, orientado a GPUs con arquitectura sm_70, sm_80, sm_86 y sm_89. No se trata de una recuantización, sino de un cambio de contenedor: los bancos de expertos enrutados se conservan en sus formatos K-quant originales (Q4_K, Q5_K, Q6_K) tal como los escribió llama.cpp.

El modelo es multimodal (texto e imagen) y emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce de la nomenclatura A3B. Incluye además un bloque MTP (multi-token prediction) para decodificación especulativa y soporte para un drafter externo DFlash2. La relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 35B en una RTX 3090 de 24 GB mediante residencia parcial en RAM y caché de expertos fijada en memoria del host.

El artefacto tiene 26,2 GB y se acompaña de un volumen n-gram PLE separado de 11,7 GB. El estado de validación es limitado: solo se probó la carga y generación en una GPU sm_120 (RTX PRO 4500 Blackwell) mediante compilación JIT del PTX embebido, sin verificar corrección a nivel SASS ni comportamiento real en hardware sm_86.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4ExpForCausalLM) con bloque MTP y soporte de visión |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 16.384 tokens verificados en la configuración de ejemplo; contexto largo (>16K) no probado |
| Tipos de cuantizacion | UD-Q4_K_XL (mezcla por capa de Q4_K, Q5_K y Q6_K); embedding IQ4_NL almacenado como Q8_0; cabeza de salida Q6_K; atención, GDN, expertos compartidos y MTP en Q8_0; normas y routers en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor propietario de NInfer), más volumen `.ninfer.ngram` separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones. El artefacto incluye componentes de texto, MTP y visión. La representación interna distribuye los expertos enrutados en 41 objetos con cuatro combinaciones de K-quant (`ggml_rec_q4_k_q5_k`, `ggml_rec_q4_k_q6_k`, `ggml_rec_q5_k_q6_k`, `ggml_rec_q5_k_q5_k`), mientras que atención, GDN (probablemente gated delta network u operador similar), expertos compartidos y el drafter MTP se almacenan en Q8_0. Las normas, routers, hiperconexiones y taps de convolución se guardan en BF16 o FP32.

El modelo base es una abliteración por transplante de tensores de SC117 sobre la cuantización UD-Q4_K_XL de unsloth: se modificaron 78 de 912 tensores, manteniendo cabecera y tipos idénticos al cuantizado original. La revisión de origen es la actualización MTP del 7 de diciembre de 2026, que incorpora un bloque NextN parcheado y redondeó 50.237.858 valores a BF16 durante la conversión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica destacable es el uso de decodificación especulativa mediante el bloque MTP integrado y, opcionalmente, un drafter externo DFlash2 que opera en paralelo al MTP. El motor NInfer permite residencia parcial en RAM con caché de expertos fijada en memoria del host, lo que posibilita ejecutar el modelo en GPUs de 24 GB.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con visión procedente del `mmproj-BF16.gguf` de unsloth.
- Decodificación especulativa mediante bloque MTP integrado.
- Soporte de drafter externo DFlash2 para aceleración adicional.
- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que no aplica filtrado interno de contenido.
- No se dispone de información sobre soporte de tool calling o function calling en la documentación proporcionada.
- No se dispone de información sobre capacidades de agente o razonamiento multi-paso en la documentación proporcionada.

## Casos de uso

- Inferencia local en RTX 3090: el artefacto está diseñado para ejecutarse en una GPU de 24 GB mediante residencia parcial en RAM, lo que permite desplegar un MoE de 35B en hardware de consumo. Se usaría con `--partial-ram-residency` y caché de expertos fijada en memoria del host.
- Generación de texto sin filtrado: al ser un modelo abliterated, es adecuado para aplicaciones donde se requiere ausencia de rechazos automáticos, como investigación sobre sesgos o generación de contenido creativo sin restricciones internas.
- Procesamiento de documentos con imagen: al soportar entrada image-text-to-text, puede emplearse para extracción de información de capturas, gráficos o documentos escaneados, aunque la visión no fue ejercitada en las pruebas del artefacto.
- Aceleración de inferencia con decodificación especulativa: el bloque MTP integrado y el drafter DFlash2 permiten reducir la latencia en generación autoregresiva, adecuado para servicios interactivos de baja concurrencia (`--max-concurrency 1`).
- Experimentación con cuantizaciones K-quant mixtas: investigadores que estudien el impacto de mezclas UD-Q4_K_XL por capa pueden usar este artefacto como referencia reproducible con checksums verificables.
- Despliegue en entornos con GPUs sm_70/sm_80/sm_86/sm_89: el motor NInfer-3090 está compilado para estas arquitecturas, lo que permite servir el modelo en tarjetas como V100, A100 o RTX 3090, aunque la validación real en estas arquitecturas no se ha realizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se midieron perplejidad, velocidad, memoria ni comportamiento de planificación en hardware sm_86, y que la visión, el contexto largo y el serving por lotes no fueron probados.

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 26,2 GB y el volumen n-gram 11,7 GB. En una GPU de 24 GB los expertos no caben y el motor transmite los fallos desde RAM del host fijada.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo declarado; arquitecturas sm_70, sm_80, sm_86 y sm_89 soportadas por el motor.
- Cabe en GPU de consumo: sí, en RTX 3090 mediante residencia parcial en RAM, con `ulimit -l unlimited` o `--ulimit memlock=-1` para fijar la caché de expertos.
- Opciones de despliegue: NInfer-3090 (`ninfer-serve`) en revisión `7cae5549d` o posterior. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.ninfer`.
- Latencia y throughput: no medidos en la información disponible. La conversión del artefacto tardó 41,1 s en CPU para 1198 objetos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables ni permite establecer una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado de validación muy limitado: solo se verificó carga y generación en una GPU sm_120 mediante JIT del PTX; no se comprobó corrección a nivel SASS ni comportamiento real en sm_86.
- La visión no fue ejercitada (`--vision` off) y el contexto superior a 16K no se probó.
- El drafter DFlash2 no forma parte del artefacto y debe pasarse como directorio externo en tiempo de serving.
- El modelo es abliterated, lo que elimina los rechazos internos y aumenta el riesgo de generar contenido inapropiado o dañino sin filtrado.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- La licencia Apache-2.0 se hereda del modelo base, pero el uso comercial del artefacto concreto no ha sido validado más allá de la herencia declarada.
- El formato `.ninfer` es propietario del motor NInfer, lo que limita la portabilidad a otras herramientas de inferencia.
- El autor declara el artefacto "as is", sin garantía de ningún tipo, y recomienda validarlo en la propia tarjeta antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/SC117-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090
- Modelo base (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cuantización original de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
