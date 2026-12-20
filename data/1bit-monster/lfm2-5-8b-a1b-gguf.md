# 1bit-MONSTER/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B-GGUF es un repositorio espejo (mirror) del archivo GGUF Q4_K_M publicado por LiquidAI para su modelo LFM2.5-8B-A1B, un modelo de lenguaje de arquitectura híbrida con mezcla de expertos (MoE) que combina 8.467.856.832 parámetros totales con aproximadamente 1.000 millones de parámetros activos por token. El modelo original lo desarrolla Liquid AI y este repositorio lo reempaqueta 1bit-MONSTER sin modificar los bytes, añadiendo mediciones de rendimiento para su motor de inferencia propio (1bit engine) sobre hardware Strix Halo.

La relevancia de este repositorio es doble: por un lado ofrece una cuantización de 4 bits (Q4_K_M) que reduce el peso del modelo a un archivo de aproximadamente 5 GB, apto para GPUs de consumo y APUs; por otro, incluye una advertencia explícita del autor del espejo indicando que esa cuantización concreta queda por debajo de su umbral de calidad (78,7 % de coincidencia top-1 y KLD medio de 0,1771 frente al BF16 de referencia), recomendando Q8_0 o superior para uso en producción.

El modelo está orientado a conversación y despliegue en entornos con recursos limitados, con licencia LFM Open License v1.0 que permite uso no comercial, investigación y uso comercial por debajo de 10 millones de dólares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con mezcla de expertos (MoE); detalles internos no disponibles |
| Parametros totales | 8.467.856.832 (~8,47 B) |
| Parametros activos | ~1 B (denominación A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 5,2 GB |
| Modelo base | LiquidAI/LFM2.5-8B-A1B |
| Revision de referencia | LiquidAI/LFM2.5-8B-A1B-GGUF @ 49c14831707011e64d70b2ebd8462ba08d608434 |

## Arquitectura y entrenamiento

La model card del espejo describe el modelo como un "hybrid LFM2 MoE" de Liquid AI con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token. No se proporcionan en la información disponible detalles sobre el número de capas, el tipo de atención, el número de expertos, la función de enrutamiento ni si la arquitectura híbrida combina atención con capas recurrentes o de estado. Tampoco se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

La innovación técnica destacable en este repositorio no está en el modelo en sí, sino en el proceso de cuantización y medición: el archivo Q4_K_M fue evaluado con `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU (fecha 2026-12-16, fork 345dbad3c), obteniendo un 78,7 % de coincidencia top-1 y un KLD medio de 0,1771 frente al GGUF BF16 de referencia. El autor del espejo fija su umbral de calidad para cuantizaciones anunciadas en el 95 %, por lo que marca explícitamente este archivo como por debajo de ese estándar.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en los metadatos del Hub).
- Razonamiento y generación de código: no documentado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el repositorio está marcado como `endpoints_compatible`.

## Casos de uso

- Despliegue en APUs y GPUs de gama media: el archivo Q4_K_M de ~5 GB cabe en una APU AMD Ryzen AI Max+ 395 (Radeon 8060S) y permite inferencia local con 139 tok/s de generación y 4.560 tok/s de prefill, según las mediciones del autor, lo que lo hace adecuado para asistentes locales en equipos sin GPU dedicada.
- Prototipado e investigación: al ser un espejo sin modificar del GGUF oficial de LiquidAI, sirve para reproducir experimentos de cuantización y comparar calidad (KLD, top-1) frente al BF16 de referencia en pipelines de evaluación propios.
- Evaluación de motores de inferencia: el repositorio incluye comandos y mediciones para el motor 1bit (`1bit serve -m LFM2.5-8B-A1B-Q4_K_M.gguf --device hrx`), útil para comparar rendimiento entre backends (HRX frente al antiguo Vulkan, que daba 3.448 tok/s de prefill y 166 tok/s de generación).
- Chat local con presupuesto de memoria ajustado: con ~1 B de parámetros activos por token, el coste computacional por token es bajo, lo que permite ejecutar conversaciones multi-turno en hardware de consumo con latencia interactiva.
- Integración en aplicaciones de escritorio o edge: el formato GGUF es compatible con llama.cpp, lo que facilita incrustar el modelo en aplicaciones locales sin dependencias de servidores externos.
- Base para cuantizaciones de mayor calidad: dado que el propio autor desaconseja Q4_K_M para producción, el repositorio sirve como punto de partida para generar Q8_0 u otras variantes a partir del GGUF oficial de LiquidAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia del autor del espejo:

| Metrica | Valor | Entorno |
|---|---|---|
| Prefill (pp512) | 4.560 ± 45 tok/s | Strix Halo, HRX, llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| Generacion (tg128) | 139 ± 1,4 tok/s | Strix Halo, HRX, misma configuracion |
| Prefill (pp512), backend Vulkan antiguo | 3.448 tok/s | Strix Halo, 2026-09 |
| Generacion (tg128), backend Vulkan antiguo | 166 tok/s | Strix Halo, 2026-09 |
| Coincidencia top-1 vs BF16 | 78,7 % | Q4_K_M, wikitext-2, 8 × 512, CPU |
| KLD medio vs BF16 | 0,1771 | Q4_K_M, wikitext-2, 8 × 512, CPU |

## Requisitos de hardware

- VRAM estimada para inferencia: ~5 GB para el archivo Q4_K_M (tamaño del repositorio 5,2 GB); para Q8_0 o BF16 el requisito sería sustancialmente mayor (no disponible en la información).
- GPU recomendadas: el autor mide sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, APU Strix Halo) con el backend HRX; no se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, el Q4_K_M de ~5 GB cabe en GPUs con 8 GB o más de VRAM y en APUs con memoria unificada; el modelo base BF16 no cabría en GPUs de consumo típicas.
- Opciones de despliegue: llama.cpp (usado en las mediciones), motor 1bit (`1bit serve`), y por extensión cualquier runtime compatible con GGUF (Ollama, etc., aunque no se documentan explícitamente).
- Latencia y throughput estimados: 139 tok/s de generación y 4.560 tok/s de prefill en Strix Halo con HRX; 166 tok/s y 3.448 tok/s respectivamente con el backend Vulkan anterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo en la información proporcionada, por lo que la comparativa se limita a características estructurales:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B (Q4_K_M, este repo) | ~8,47 B | ~1 B | no disponible | LFM Open License v1.0 | GGUF |
| LFM2.5-8B-A1B (BF16 oficial) | ~8,47 B | ~1 B | no disponible | LFM Open License v1.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de la cuantización Q4_K_M: el propio autor del espejo advierte que el archivo queda por debajo de su umbral de calidad (78,7 % de coincidencia top-1 frente al 95 % exigido), y recomienda Q8_0 o superior para uso en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; debe asumirse el riesgo habitual de los modelos de lenguaje en tareas factuales.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: LFM Open License v1.0 permite uso no comercial, investigación y uso comercial solo por debajo de 10 millones de dólares de ingresos anuales; por encima de ese umbral se requiere una licencia separada de Liquid AI.
- Caveat de producción: este repositorio es un espejo de terceros; para despliegues críticos conviene verificar la integridad de los bytes frente al repositorio oficial de LiquidAI y considerar el GGUF oficial como fuente primaria.
- Rendimiento medido en una sola ventana sobre una máquina compartida: las cifras de throughput del autor no deben tomarse como garantía en otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF oficial de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia 1bit: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
