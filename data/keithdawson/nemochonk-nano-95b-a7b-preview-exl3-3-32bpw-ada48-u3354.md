# keithdawson/NemoChonk-Nano-95B-A7B-Preview-exl3-3.32bpw-Ada48-U3354

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral, con 95.000 millones de parámetros totales y unos 7.000 millones activos por token. Esta ficha describe la cuantización EXL3 a 3,32 bits por peso (bpw medio en las 28 capas MoE ruteadas) publicada por keithdawson, pensada para ejecutarse en una única GPU de 48 GiB (RTX 6000 Ada, arquitectura AD102, compute capability sm89).

La cuantización reduce el peso total a 43,47 GiB de tensores, de los cuales 38,86 GiB residen en la GPU con el runtime Hyperflare. El paquete incluye pesos EXL3, una capa de borrador MTP (multi-token prediction) de 3/5 bits, la torre de visión Pixtral y el proyector multimodal en BF16, además del tokenizador y la plantilla de chat. Es relevante porque permite servir un modelo MoE multimodal de ~95B en hardware de estación de trabajo con 48 GiB de VRAM manteniendo una divergencia KL de 0,01353 frente al modelo profesor MXFP4.

La cuantización es una build experimental: el autor solo ha verificado pruebas de forward en tres capas MoE de muestra, la torre de visión Pixtral sobre dos imágenes pequeñas y el bloque MTP sobre estados ocultos sintéticos. No hay verificación de generación completa del modelo, ni de servidores de terceros como TabbyAPI o ExUI, ni de un export extremo a extremo en 48 GiB.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral NemoChonk-Nano, con torre de visión Pixtral, capa MTP y proyector multimodal) |
| Parámetros totales | 95B (según nombre del modelo; recuento sin verificar en la información disponible) |
| Parámetros activos | ~7B (según sufijo A7B del nombre; sin verificar) |
| Longitud de contexto | 1.048.576 tokens (según límite del modelo citado en la model card) |
| Tipos de cuantización | EXL3 con medias de 3,32 bpw en capas MoE ruteadas (3/3,5/4 bits por capa, 512 expertos por capa); 5 bits en proyecciones densas y `lm_head`; BF16 en `embed_tokens`, Pixtral y proyector |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", ver secciones 2 y 3 del LICENSE.md para condiciones comerciales y excepciones) |
| Formato de pesos | Safetensors (EXL3), 43 ficheros; biblioteca `exllamav3` |
| Tamaño del repositorio | 46,8 GB |
| Pipeline | image-text-to-text |
| Visión | Torre Pixtral + `multi_modal_projector` en BF16 (3,11 GiB) |
| Capa MTP | EXL3 3 bits ruteado / 5 bits denso (1,185 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Mistral con 28 capas MoE ruteadas y 512 expertos por capa, complementado con una torre de visión Pixtral y un proyector multimodal que permiten entrada image-text-to-text. Incorpora una capa de predicción multi-token (MTP) para decodificación especulativa. Los parámetros totales rondan los 95B con ~7B activos, aunque el recuento de parámetros no está verificado en la información disponible.

Esta publicación es una cuantización EXL3 realizada por keithdawson sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Cada capa MoE ruteada usa una única tasa de bits para sus 512 expertos, con un promedio de 3,32 bpw empleando configuraciones `mul1` (3, 3,5 y 4 bits según la capa). Las proyecciones densas y la cabeza de salida se mantienen a 5 bits, y tanto los embeddings como la torre de visión y el proyector se conservan en BF16. La cuantización introduce técnicas propias de los tags, como `dead-pair-zeroing` y `hyperflare`, orientadas a reducir el tamaño sin degradar la distribución de tokens frente al profesor MXFP4. No se detallan en la información disponible los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (image-text-to-text) mediante la torre Pixtral y el proyector multimodal.
- Razonamiento y matemáticas: la cuantización incluye evaluaciones específicas de `reasoning`, `math` y `science` frente al profesor.
- Tool calling / function calling: la model card mide divergencia KL de los tokens de tool call, aunque aclara que no ejecuta herramientas en esas pruebas.
- Decodificación especulativa mediante capa MTP (borrador de 3/5 bits) para acelerar la generación.
- Multilingüe: 10 idiomas declarados (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Soporte de agentes y razonamiento multi-paso: no detallado explícitamente en la información disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Atención al cliente con imágenes: el modelo acepta entradas image-text-to-text y soporta conversaciones multi-turno con contexto de hasta 1.048.576 tokens, útil para resolver incidencias con capturas o fotos adjuntas.
- Asistente multimodal en estación de trabajo con una RTX 6000 Ada de 48 GiB: los pesos del dispositivo (38,86 GiB con Hyperflare) dejan margen para KV cache y runtime, permitiendo ejecutar el modelo en una sola GPU.
- Generación de código con llamadas a herramientas: la cuantización conserva buena fidelidad en tokens de tool call (KLD 0,00097 frente al profesor), adecuada para pipelines de agentes que invocan APIs.
- Análisis de documentos largos: el contexto de 1.048.576 tokens permite procesar contratos, manuales o trazados de logs extensos en una sola pasada.
- Razonamiento matemático y científico asistido por ordenador: la cuantización muestra KLD especialmente baja en filas de matemáticas (0,01623), lo que la hace apta para cuaderno de cálculo o asistencia técnica.
- Servicio multilingüe (soporte en 10 idiomas) para usuarios de Europa y Asia sin cambiar de modelo.
- Investigación sobre cuantización MoE: el repositorio publica comparativas de KLD y top-1 frente a otras cuantizaciones (WynnD V8, turboderp sc_3.12, etc.), útil como referencia para estudios de cuantización.

## Benchmarks y rendimiento

La model card compara esta cuantización frente al profesor nativo MXFP4 mediante divergencia KL y acuerdo top-1. No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Disco (excl. visión) | bpw ruteado | raw\_text KLD ↓ (Top-1) | reasoning KLD ↓ | tool\_call KLD ↓ | eos KLD ↓ | math ↓ | science ↓ | OOD KLD ↓ | raw\_p99.9 ↓ | reply τ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WynnD V8 (`1.73 QAD`) | 24,57 GiB | 1,73 | 0,07241 (90,93 %) | 0,04540 | 0,00411 | 0,01352 | 0,04948 | 0,09392 | 0,21979 | 3,1672 | 0,9105 |
| turboderp (`sc_3.12`) | 37,80 GiB | 3,12 | 0,01841 (94,64 %) | 0,01296 | 0,00174 | 0,01232 | 0,02702 | 0,04132 | 0,13005 | 0,7031 | 0,8944 |
| `Ada48-v5` (4-bkt MCKP) | 39,73 GiB | 3,30 | 0,01384 (95,58 %) | 0,00779 | 0,00076 | 0,00377 | 0,01814 | 0,02816 | 0,12064 | 0,6244 | 0,8960 |
| `Ada48-U34` (Int `3/4`) | 40,46 GiB | 3,32 | 0,01398 (95,57 %) | 0,00830 | 0,00153 | 0,00542 | 0,02273 | 0,03134 | 0,11610 | 0,5978 | 0,8991 |
| **`Ada48-U3354` (esta)** | **40,46 GiB** | **3,32** | **0,01353** (95,66 %) | 0,00846 | 0,00097 | 0,00476 | **0,01623** | 0,03252 | **0,11279** | **0,5606** | 0,8971 |
| turboderp (`sc_3.60`) | 43,15 GiB | 3,60 | 0,00990 (96,11 %) | 0,00656 | 0,00103 | 0,00293 | 0,01848 | 0,02643 | 0,09682 | 0,3472 | 0,8994 |

Los conjuntos de evaluación son `eval_dev_384.jsonl` (384 filas, 366.733 tokens) para texto crudo, fuera de dominio y `raw_p99.9`, y `eval_reply_gate.jsonl` (34 filas, 27.030 tokens generados) para razonamiento, tool-call, EOS, matemáticas y ciencia.

## Requisitos de hardware

- VRAM estimada: 38,86 GiB de pesos en GPU con Hyperflare (43,47 GiB de tensores totales; 43,48 GiB en disco). Diferencia respecto a 48 GiB nominales: 9,14 GiB para grafos, estado vivo, KV cache, headroom y otras aplicaciones.
- GPU recomendada: NVIDIA RTX 6000 Ada (sm89 / AD102, 48 GiB) para la que está construida. El autor solo ha probado componentes parciales en una RTX 4090.
- ¿Cabe en consumer GPU? Con 48 GiB no cabe en GPUs de consumo típicas (24 GiB); las RTX 3090/4090 de 24 GiB no tienen capacidad suficiente.
- Memoria de host: 1,50 GiB adicionales para `embed_tokens` mapeado en RAM con Hyperflare.
- Despliegue: Hyperflare (ruta de un solo GPU, contrato de modelo exportado text-only) y ExLlamaV3 1.7.6 stock; no verificado con TabbyAPI ni ExUI.
- Decodificación especulativa con capa MTP de 3/5 bits para mejorar throughput.
- KV cache (estimaciones del planificador CPU, páginas de 64 tokens): con 47,75 GiB libres y prefill 4096/concurrencia 8/señales 3, 13.679 páginas y 875.456 tokens compartidos; con 42 GiB libres y prefill 1024/concurrencia 2, 3.445 páginas y 220.480 tokens compartidos. Son límites del planificador en páginas de GPU, no mediciones reales.
- Latencia y throughput reales: no disponibles.

## Comparativa con modelos similares

| Modelo | Disco (excl. visión) | bpw ruteado | raw\_text KLD ↓ (Top-1) | reasoning KLD ↓ | tool\_call KLD ↓ | Notas |
|---|---:|---:|---:|---:|---:|---|
| WynnD V8 (`1.73 QAD`) | 24,57 GiB | 1,73 | 0,07241 (90,93 %) | 0,04540 | 0,00411 | Mucho más agresiva; cabe en GPUs de 24 GiB |
| turboderp (`sc_3.12`) | 37,80 GiB | 3,12 | 0,01841 (94,64 %) | 0,01296 | 0,00174 | Referencia intermedia |
| `Ada48-U3354` (esta) | 40,46 GiB | 3,32 | 0,01353 (95,66 %) | 0,00846 | 0,00097 | Mejor raw p99.9 y OOD en su rango de bpw |
| turboderp (`sc_3.60`) | 43,15 GiB | 3,60 | 0,00990 (96,11 %) | 0,00656 | 0,00103 | Mejor fidelidad global, mayor huella |

Todas son cuantizaciones del mismo modelo base Mistral `NemoChonk-Nano-95B-A7B-Preview`; no se dispone de comparativas con modelos de otros autores o familias en la información proporcionada. No disponible.

## Limitaciones y advertencias

- Build experimental: el autor no ha verificado generación completa del modelo, ni TabbyAPI, ni ExUI, ni un export extremo a extremo de 48 GiB.
- El contrato exportado con Hyperflare es text-only: la torre Pixtral se excluye en la ruta de un solo GPU; usar visión requiere ExLlamaV3 stock u otra configuración.
- En ExLlamaV3 stock solo se han ejecutado Pixtral sobre dos imágenes pequeñas, MTP sobre estados ocultos sintéticos y tres capas MoE de muestra en tests de forward aislados.
- No se han realizado mediciones reales de generación de larga duración ni de ajuste en 48 GiB.
- Las estimaciones de KV cache provienen de un planificador en CPU, no de ejecuciones reales; el planificador solo con metadatos del Hub sobreestima (41,29 GiB frente a pesos reales de dispositivo).
- Contexto de 1.048.576 tokens no está validado empíricamente en esta build.
- Riesgo de alucinación no cuantificado específicamente en esta cuantización; la degradación frente al profesor se mide por KLD, que puede subestimar errores en dominios fuera de la muestra.
- Licencia mistral-5-ecosystem-open-weight-license: uso comercial sujeto a las secciones 2 y 3 del LICENSE.md y a excepciones; revisar antes de producción.
- Funcionamiento en sm89/AD102: la cuantización está optimizada para esa arquitectura; en Ampere u otras arquitecturas el rendimiento y el layout de memoria (Hyperflare vs ExLlamaV3 stock) difieren.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, aunque creado el 2026-12-28; señal de que aún no tiene validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/keithdawson/NemoChonk-Nano-95B-A7B-Preview-exl3-3.32bpw-Ada48-U3354
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md del repositorio (secciones 2 y 3).
- Repositorio de cuantización y otros benchmarks: no disponibles en la información proporcionada.
