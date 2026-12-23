# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw es una cuantización mixta en formato EXL3 de 2,1833 bits por peso (bpw) del modelo NemoChonk-Nano-95B-A7B-Preview-HF, publicado por abliter8-ai y construido sobre el modelo de Mistral de 95.000 millones de parámetros totales y 7.000 millones activos de arquitectura MoE híbrida. El objetivo no es otro que hacer viable en GPUs de consumo (16, 24 y 32 GiB de VRAM) un modelo con capacidad de nivel 95B, algo que en BF16 resultaría completamente inaccesible.

La cuantización emplea la técnica GSQ-RCO (mapa de sensibilidad denso combinado con perfiles de enrutamiento de expertos) para guiar la asignación de bits, evitando expertos por debajo de 2,0 bpw y protegiendo el tronco denso y la cabeza de salida (`lm_head`). Incluye además una cabecera MTP (multi-token prediction) en BF16 embebida para decodificación especulativa, y soporta colocación diferenciada de memoria para tarjetas de 16, 24 y 32 GiB.

El modelo es multimodal (pipeline `image-text-to-text`), soporta diez idiomas y se distribuye bajo licencia open weight de Mistral. Las métricas de calidad reportadas por el autor muestran mejoras de entre el 28% y el 33% en KLD mediano frente a una cuantización uniforme de 2,12 bpw comparable, con un throughput de hasta 247,3 tok/s con VRAM completa y 63,4 tok/s con cap de 24 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrida (base: NemoChonk-Nano-95B-A7B de Mistral), con cabecera MTP embebida |
| Parámetros totales | 95B (95.000 millones) |
| Parámetros activos | 7B (7.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 (mul1), GSQ-RCO, 2,1833 bpw mixto; expertos mínimo 2,0 bpw, top 14% (2.007 pares) entre 2,5 y 3,0 bpw, tronco denso 4,0–6,0 bpw, `lm_head` 6,0 bpw, MTP `s125` en BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | EXL3 (exllamav3), safetensors, con código personalizado (`custom_code`) |

Nota: el recuento de parámetros del repositorio no está verificado; el tamaño del repo es de 30,6 GB.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE híbrido de Mistral con 95B de parámetros totales y 7B activos, orientado a inferencia eficiente mediante activación dispersa de expertos. La cuantización EXL3 aplica codificación trellis con transformada de Hadamard (variante `mul1`) y técnicas LDLQ sobre una asignación de bits heterogénea guiada por un mapa de sensibilidad denso generado en la campaña GSQ-RCO del autor.

El mapa de sensibilidad se combina con un perfil de enrutamiento cross-domain (selección de 94,85 millones de elementos) para determinar qué expertos son más «calientes» o sensibles. El resultado: ningún experto por debajo de 2,0 bpw, un techo de 3,0 bpw en los especialistas más críticos (que cubren el 36,44% de las lecturas activas de expertos), tronco denso a 4,0–6,0 bpw y `lm_head` a 6,0 bpw para preservar los logits del vocabulario de 262.144 tokens. La cabecera MTP `s125` se mantiene en BF16 sin pérdida para decodificación especulativa.

El proceso de asignación de bits de memoria se orienta a tres perfiles de hardware: residencia completa en 32 GiB (31,00 GiB residentes), y residencia parcial con streaming de expertos fríos desde RAM UVA fijada (pinned) para 24 GiB (21,81 GiB en VRAM + 8,95 GiB en RAM) y 16 GiB (13,78 GiB en VRAM + 16,95 GiB en RAM). El número de expertos «calientes» fijados en VRAM es de 8.741 en el nivel de 24 GiB y 3.280 en el nivel de 16 GiB. La variable `TF_NEMOCHONK_VRAM_CAP_GIB` controla el nivel de VRAM.

## Capacidades

- Generación de texto multilingüe en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`): el modelo acepta entrada de imagen y entradas de texto.
- Razonamiento y generación de código (se menciona una prueba unitaria de Python con aciertos 7/10 frente a 6/10 de la cuantización uniforme).
- Decodificación especulativa observada mediante cabecera MTP BF16 embebida, que mantiene el 100% de la tasa de aceptación de borrador del Tier 1.
- Conversación multi-turno (tag `conversational`).
- Capacidad de ejecución en GPUs de consumo con colocación adaptativa de expertos.
- No se mencionan capacidades de tool calling, agentes de múltiples pasos ni audio en la información disponible.

## Casos de uso

- **Asistente multimodal en escritorio:** con soporte `image-text-to-text`, el modelo puede procesar capturas de pantalla o documentos escaneados en un equipo con 16 o 24 GiB de VRAM, manteniendo el tronco denso y los expertos más usados residentes en GPU.
- **Generación de código en local:** el rendimiento de 7/10 en pruebas unitarias de Python indica capacidad para asistencia de programación en máquinas de gama alta (RTX 4090, RTX 5090) sin depender de la nube.
- **Procesamiento multilingüe (diez idiomas):** útil para aplicaciones de atención al cliente o localización con contexto multilingüe, aprovechando los idiomas europeos y asiáticos soportados.
- **Chat multi-turno de contexto medio:** el tag `conversational` y la arquitectura MoE permiten mantener conversaciones interactivas con 7B activos por token, con latencia más favorable que un modelo denso de 95B.
- **Investigación y evaluación de cuantización:** este checkpoint sirve como referencia para estudiar técnicas GSQ-RCO y EXL3, al publicar métricas comparativas de KLD y perplejidad frente a cuantizaciones uniformes.
- **Despliegue en nodos AMD ROCm:** la etiqueta `amd-rocm` sugiere soporte para ejecución en GPUs AMD, útil en entornos con hardware MI250/MI300 o tarjetas Radeon.
- **Sistemas de razonamiento con decodificación especulativa:** la cabecera MTP permite acelerar la inferencia en entornos con VRAM completa (hasta 247,3 tok/s según el autor).

## Benchmarks y rendimiento

El autor reporta métricas comparativas frente a una cuantización uniforme de 2,12 bpw (turboderp `sc_2.12bpw`):

| Métrica | Este modelo (GSQ-RCO EXL3 2,18bpw) | Uniforme 2,12 bpw | Mejora |
|---|---|---|---|
| KLD mediano (in-domain) | no disponible (valor absoluto) | no disponible | -28,3% |
| KLD mediano (WikiText-2) | no disponible (valor absoluto) | no disponible | -33,1% |
| KLD medio / p90 | reducido | referencia | menor |
| Perplejidad | reducida | referencia | menor |
| Pruebas de código Python | 7/10 | 6/10 | +1 |
| Aceptación borrador MTP | 100% del Tier 1 | no disponible | igual |

Throughput reportado: 63,4 tok/s con cap de 24 GiB; 247,3 tok/s con VRAM completa.

No se proporcionan valores absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 31,00 GiB para residencia completa en 32 GiB; 21,81 GiB en VRAM + 8,95 GiB en RAM para 24 GiB; 13,78 GiB en VRAM + 16,95 GiB en RAM para 16 GiB.
- GPUs recomendadas: RTX 5090 (32 GiB, residencia completa), RTX 4090/3090 (24 GiB, con streaming de expertos fríos), RTX 5080, RTX 5070 Ti, RTX 5060 Ti 16 GB (para el nivel de 16 GiB).
- GPUs de hojas: no se recomienda en GPUs de menos de 16 GiB sin mecanismos adicionales de swap.
- Opciones de despliegue: exllamav3 (librería oficial), con la variable `TF_NEMOCHONK_VRAM_CAP_GIB` para ajustar el nivel de VRAM. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 63,4 tok/s a 24 GiB; 247,3 tok/s con VRAM completa (datos del autor).
- Soporte AMD ROCm indicado por tag.
- Para GPUs con 40 GiB o más se sugiere la variante de 3,02 bpw del mismo autor.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95B / 7B | EXL3 2,18 bpw mixto | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (exllamav3) |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (uniforme 2,12bpw) | 95B / 7B | EXL3 2,12 bpw uniforme | no disponible | derivada | Hugging Face |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw | 95B / 7B | EXL3 3,02 bpw | no disponible | derivada | Hugging Face |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF (base) | 95B / 7B | BF16 (presumible) | no disponible | mistral | Hugging Face |

Diferencias cualitativas: el modelo de 2,18 bpw supera al uniforme de 2,12 bpw en KLD, perplejidad y pruebas de código, y está orientado a GPUs de 16–32 GiB; el de 3,02 bpw se recomienda para GPUs de 40 GiB o más. Otros modelos comparables del mismo tamaño no están disponibles en la información.

## Limitaciones y advertencias

- La cuantización agresiva a 2,18 bpw introduce degradación previsiblemente mayor que el modelo base en tareas sensibles a precisión; el autor solo reporta métricas relativas (KLD, perplejidad) sin cifras absolutas.
- La licencia es `other` (mistral-5-ecosystem-open-weight-license), con posibles restricciones de uso comercial, redistribución y marcas; se debe consultar el archivo `LICENSE.md`.
- El pipeline `image-text-to-text` implica código personalizado (`custom_code`) en el repositorio; requiere `trust_remote_code` y auditar dicho código antes de producción.
- El tamaño del repo (30,6 GB) y la necesidad de RAM adicional (8,95 GiB o 16,95 GiB) para los modos de 16/24 GiB pueden ser un cuello de botella en equipos con poca RAM del sistema.
- El rendimiento depende en gran medida del enrutamiento de expertos: cargas con expertos «fríos» fuera de los 8.741/3.280 fijados en VRAM sufrirán penalizaciones de latencia por streaming PCIe.
- No se han publicado datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se puede garantizar un nivel concreto de rendimiento.
- Sesgos potenciales del modelo base (no documentados aquí) y riesgo de alucinación inherente a los modelos de lenguaje.
- No hay información sobre la longitud de contexto efectiva ni sobre consumo eléctrico.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Modelo base (Hugging Face): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Cuantización uniforme comparada (turboderp): https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Perfil del autor: https://huggingface.co/abliter8-ai
- Perfil TensorFold: https://huggingface.co/TensorFold
- Paper 1: arxiv:2604.18556
- Paper 2: arxiv:2605.00649
