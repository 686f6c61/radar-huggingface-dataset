# loom-draft/Qwen-Qwen3-30B-A3B-loom

## Resumen

Qwen-Qwen3-30B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por loom-port a partir del checkpoint GGUF sin modificar Qwen/Qwen3-30B-A3B-GGUF, concretamente la variante Q4_K_M. El autor del repositorio es loom-draft y el objetivo no es un nuevo modelo de lenguaje, sino un runtime alternativo para ejecutar Qwen3-30B-A3B sobre GPUs AMD, en particular Strix Halo, con un servidor compatible con la API de OpenAI.

El modelo subyacente, Qwen3-30B-A3B, es un transformer de tipo Mixture of Experts de la familia Qwen3 con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El paquete Loom permite servirlo con `loom-serve` o con Lemonade, ofreciendo una alternativa a llama.cpp ROCm en hardware AMD. Es relevante porque publica mediciones reproducibles frente a llama.cpp en Strix Halo a 85 W, aunque se trata de un runtime en estado de borrador y con puertas de corrección sin evidencia.

La licencia declarada es MIT. El repositorio tiene un tamaño de 0,0 GB, lo que indica que no almacena los pesos directamente, sino los artefactos de compilación y la configuración del preset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (modelo base Qwen3-30B-A3B); el paquete Loom contiene kernels y preset de ejecución |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (modelo base MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); el GGUF base soporta hasta 65.536 según los argumentos de llama.cpp usados en la comparativa |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-30B-A3B-Q4_K_M.gguf) más artefactos Loom (`.loom` y `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B, un transformer con capas de mezcla de expertos (MoE) de 30.000 millones de parámetros totales y unos 3.000 millones activos por token. El paquete Loom no modifica los pesos: toma el GGUF Q4_K_M publicado por Qwen y genera, mediante loom-port, un conjunto de programas `.loom` y una tarjeta `model.json` que describen cómo ejecutar el modelo sobre el runtime hrx-system de ROCm.

La generación se realizó con loom-port en el commit `85a695125d`, compilado contra ROCm/hrx-system en el commit `cffb8e5e85` con backports del runtime. No se ha utilizado ningún LLM en el bucle de generación. El paquete se publica como borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de loom-port. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional a través de un endpoint compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset Loom.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia de una única petición simultánea.
- Tool calling: no determinado en la model card del paquete.
- Razonamiento o modo thinking: no determinado en la model card del paquete.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está diseñado para ejecutar Qwen3-30B-A3B Q4_K_M sobre el runtime Loom en hardware AMD con un límite de potencia de 85 W, ofreciendo una alternativa a llama.cpp ROCm con un servidor compatible con OpenAI.
- Servicio de chat con API OpenAI: mediante `loom-serve` o Lemonade se expone `/v1/chat/completions`, lo que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de cliente.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede recibir documentos extensos en una sola llamada, aunque el rendimiento de prefill cae a 652,6 tok/s en documentos de 32k tokens.
- Evaluación comparativa de runtimes: el repositorio publica mediciones reproducibles frente a llama.cpp ROCm `b1412` en el mismo runner, útil para equipos que comparan motores de inferencia en AMD.
- Prototipado de despliegues en Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen3-30B-A3B-loom` facilita probar el paquete dentro del ecosistema Lemonade, aunque con la limitación de que la versión publicada aún no lo sirve.
- Integración en pipelines de CI para validación de kernels: el repositorio referencia puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) y ejecuciones de DevLab Dispatch, lo que permite usar el paquete como caso de prueba de compilación y precisión numérica del runtime.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, comparando Loom frente a llama.cpp ROCm `b1412` con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W y las mismas prompts. Valores en mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 87,5 | +12 % |
| Decode tok/s, contexto 2k | 77,0 | +7 % |
| Decode tok/s, contexto 32k | 26,8 | -27 % |
| Prefill tok/s, documento 1k | 1591,8 | -4 % |
| Prefill tok/s, documento 2k | 1668,7 | +2 % |
| Prefill tok/s, documento 8k | 1455,3 | +1 % |
| Prefill tok/s, documento 16k | 1023,7 | -9 % |
| Prefill tok/s, documento 32k | 652,6 | -19 % |
| 4 streams, decode agregado | No medido | No aplicable |
| Decodificación especulativa, tokens aceptados | No aplicable | No aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint es Q4_K_M de un MoE de 30.000 millones de parámetros totales.
- GPU objetivo: AMD Strix Halo (mediciones en runners AMD DevLab Dispatch, por ejemplo X2-LA05-S01-D07).
- GPU recomendadas: no disponibles; el paquete está orientado a AMD con ROCm y no se mencionan NVIDIA ni otras plataformas.
- Cabe en GPU de consumo: no disponible; Strix Halo es una APU con memoria unificada, no una GPU discreta de consumo convencional.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port) y Lemonade (con la limitación de que la versión publicada aún no sirve estos programas).
- Latencia y throughput: decode de 87,5 tok/s con prompt corto y 26,8 tok/s con contexto de 32k; prefill entre 652,6 y 1668,7 tok/s según la longitud del documento.
- Ajustes relevantes del runtime: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Límite de potencia de las mediciones: 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen3-30B-A3B-loom (Loom) | 30B totales, ~3B activos | 40.960 tokens por petición | Decode 87,5 tok/s (prompt corto) en Strix Halo | MIT | Repositorio HF con 86 descargas; runtime en borrador |
| Qwen3-30B-A3B Q4_K_M con llama.cpp ROCm `b1412` | 30B totales, ~3B activos | 65.536 tokens (`-c 65536`) | Referencia de la comparativa; Loom queda entre -27 % y +12 % según la métrica | MIT (modelo base) | Ampliamente disponible |
| Qwen3-30B-A3B GGUF original (Qwen/Qwen3-30B-A3B-GGUF) | 30B totales, ~3B activos | Hasta 65.536 tokens | No disponible en la información | MIT | Disponible en Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavía y es necesario compilar `loom-serve` desde ese commit.
- Puertas de corrección sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantía publicada de equivalencia numérica con llama.cpp.
- Concurrencia limitada a una petición simultánea, lo que restringe su uso en servicios con múltiples usuarios.
- Límite de 4.096 tokens de salida por petición en el preset.
- Rendimiento degradado en contextos largos: decode de 26,8 tok/s a 32k (-27 % frente a llama.cpp) y prefill de 652,6 tok/s a 32k (-19 %).
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Tool calling y modo de razonamiento no determinados en la model card del paquete.
- Idiomas soportados no disponibles en la información del repositorio.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; son atribuibles al modelo base Qwen3-30B-A3B.
- Licencia MIT declarada en el paquete; no se detallan restricciones adicionales para uso comercial.
- El repositorio tiene 0,0 GB, por lo que el usuario debe obtener los pesos GGUF por separado.
- Las mediciones se realizaron en runners concretos de AMD DevLab Dispatch y pueden variar entre sesiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-30B-A3B-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50633680636
