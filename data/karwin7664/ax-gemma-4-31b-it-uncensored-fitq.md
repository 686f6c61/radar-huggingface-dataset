# karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ

## Resumen

AX-Gemma-4-31B-it-Uncensored-FITQ es una conversión cuantizada en formato GGUF del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`, un derivado "uncensored" de Gemma 4 31B en su variante instruction-tuned. Lo publica el usuario `karwin7664` (ecosistema Xceed / CUDAXceed) como pesos nativos para el motor de inferencia Amperexceed-Dense (`amperexceed-dense`), orientado a GPUs NVIDIA de arquitectura Ampere y superiores.

El modelo resuelve el problema de ejecutar un LLM denso de 30.700 millones de parámetros con cuantización entrelazada propietaria (FITQ, *trellis quantizer*) y decodificación especulativa integrada mediante un drafter DFlash de 5 capas con bloque de 16 tokens. Incluye dos variantes de cuantización (3 y 3,5/4 bits efectivos) más el drafter, con tamaños de 12,05 GiB, 13,75 GiB y 756 MiB, lo que permite encajarlo en GPUs de 16 GB y 24 GB respectivamente.

Su relevancia práctica es doble: por un lado, demuestra la cuantización de precisión mixta extremadamente agresiva sobre un modelo de 31B con verificación de integridad en silicio real; por otro, al derivar de una variante sin filtros de contenido ("heretic"), está dirigido a casos de uso donde las restricciones de seguridad estándar de Gemma resultan limitantes. La licencia `gemma` del modelo base se mantiene y arrastra sus condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense), con decodificacion especulativa opcional (drafter DFlash 5L B=16) |
| Parametros totales | 30.697.345.340 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ_T3 (LocalFFN T3 + Attn/GlobFFN T3P5, 12,05 GiB); FITQ_T3P5_T4 (LocalFFN T3P5 + Attn/GlobFFN/Head T4, 13,75 GiB); drafter DFlash en FITQ_T4 (756 MiB); formato GGUF |
| Idiomas soportados | No disponibles en metadatos; la verificacion del autor reporta generacion coherente en ingles y coreano |
| Licencia | gemma |
| Formato de pesos | GGUF cuantizado con FITQ (trellis quantizer, FITQ 1.0 / FITQ-128) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30.697.345.340 parámetros derivado de Gemma 4 31B instruction-tuned, concretamente de la variante `gemma-4-31B-it-uncensored-heretic-v1`, que retira o atenúa las capas de alineación de seguridad del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base; el autor no los documenta en la información proporcionada.

La aportación técnica de esta ficha es la cuantización FITQ (FITQ 1.0 y FITQ-128, un cuantizador *trellis*), aplicada de forma heterogénea por componente: las capas FFN locales y los bloques de atención/FFN global/head reciben precisiones distintas (T3, T3P5 y T4) para equilibrar huella de memoria y fidelidad. El drafter DFlash (`z-lab/gemma-4-31B-it-DFlash`) se incluye empaquetado como modelo auxiliar de 5 capas con bloque de 16 tokens para decodificación especulativa; el autor reporta verificación especulativa sin pérdida (*lossless*) y un SQNR de 21,59 dB para el drafter cuantizado en FITQ_T4. Los artefactos se validan extremo a extremo en hardware físico con sumas de verificación en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto en inglés y coreano verificada explícitamente en silicio real (según el autor); otros idiomas no documentados.
- Razonamiento y código: la suite de evaluación de extremo a extremo usada en la model card se denomina `sparkDash EN Code`, con decodificación especulativa verificada.
- Decodificación especulativa con el drafter DFlash incluido, con verificación sin pérdida.
- Comportamiento "uncensored": el modelo base revierte el alineamiento de seguridad de Gemma, lo que amplía la cobertura de solicitudes que el modelo responde.
- Regresión de instrucciones propia de una variante instruction-tuned (Gemma 4 IT).
- Capacidades de visión: no documentadas para esta conversión, aunque el trozo de repositorio objetivo de Amperexceed-Dense contempla Dense/VLM; no se confirma soporte multimodal en los GGUF.
- Tool calling y uso de agentes: no documentados.

## Casos de uso

- Redacción técnica sin restricciones de contenido intermedio: para entornos de documentación interna donde las capas de seguridad de Gemma rechazan contenido legítimo (por ejemplo, análisis de ciberseguridad defensiva o explicación de vulnerabilidades), la variante *heretic* responde sin negativas automáticas.
- Inferencia en GPUs de gama media-alta con memoria limitada: la cuantización FITQ_T3 (12,05 GiB) permite ejecutar un modelo de 30,7B en una RTX 3060 de 12 GB mediante esquema híbrido en tres vías, o íntegramente en VRAM con 16 GB.
- Servicio de inferencia con licencia comercial normalizada: al heredar la licencia `gemma`, puede desplegarse en productos comerciales que ya cumplan con las condiciones de Gemma, siempre que se verifiquen las obligaciones de uso aceptable.
- Evaluación de cuantización y verificación de integridad: el repositorio incluye checksums y benchmarks en silicio real, lo que lo convierte en referencia para comparar fidelidad de cuantización FITQ frente a GGUF estándar (Q4_K_M, Q8_0) sobre arquitecturas Ampere.
- Investigación sobre decodificación especulativa: el drafter DFlash de 756 MiB permite medir aceleraciones con el motor correspondiente (CUDAXceed o forks de arquitectura) y comparar con decodificación autoregresiva clásica.
- Integración en pipelines existentes: los GGUF son compatibles con endpoints HTTP (etiqueta `endpoints_compatible`), lo que permite desplegarlo tras una API de inferencia compatible con el formato GGUF en lugar de safetensors.

## Benchmarks y rendimiento

Única medición publicada en la model card (configuración V100 con FITQ_T3P5_T4 + DFlash, temperatura 0,0, best-of-3, extremo a extremo verificado):

| Configuracion | Suite de prompt | Temp | Rendimiento | Notas |
|---|---|---:|---:|---|
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash EN Code | 0,0 | 151,88 tok/s | E[τ]=9,81, lossless |
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash-KO | 0,0 | No disponible | Datos truncados en la informacion |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de fidelidad de cuantización es el SQNR de 21,59 dB para el drafter DFlash en FITQ_T4.

## Requisitos de hardware

- VRAM para inferencia: 12,05 GiB (FITQ_T3, con esquema híbrido en tres vías) y 13,75 GiB (FITQ_T3P5_T4) para los pesos del modelo; el drafter DFlash añade 756 MiB.
- GPU recomendadas por el autor: RTX 3060 12 GB (3-Way Hybrid) o GPUs de 16 GB para la variante T3; RTX 3090 24 GB o A100 para la variante T3P5_T4 con drafter.
- Cabe en GPU de consumo: sí, RTX 3060 12 GB (híbrido) y RTX 3090/4090 24 GB para la variante de mayor precisión; la V100 16 GB se usa como referencia verificada en los benchmarks.
- Despliegue: el repositorio está pensado para el motor CUDAXceed y sus forks por arquitectura (AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense), todos compatibles con NVIDIA `sm_70` a `sm_121a`. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints HTTP. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no documentada.
- Latencia y throughput estimados: 151,88 tok/s en V100 con la variante T3P5_T4 y DFlash sobre `sparkDash EN Code`, con E[τ]=9,81 (ventaja de la decodificación especulativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| AX-Gemma-4-31B-it-Uncensored-FITQ | 30,7B (dense) | No disponible | GGUF FITQ | gemma | Hugging Face, 3.027 descargas, 0 likes |
| `llmfan46/gemma-4-31B-it-uncensored-heretic-v1` | 31B (dense, Gemma 4 IT) | No disponible | No disponible | gemma | Hugging Face (modelo base) |
| `z-lab/gemma-4-31B-it-DFlash` | 5L B=16 (drafter) | No aplica | No disponible | no disponible | Hugging Face (modelo auxiliar) |

No se han proporcionado datos de rendimiento comparativos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Licencia `gemma`: el uso comercial y el despliegue deben cumplir las condiciones de la Gemma Terms of Use; la variante *heretic* no exime de esas obligaciones y su alineación puede entrar en conflicto con la política de uso aceptable de Gemma.
- Alineación de seguridad eliminada: el modelo base "heretic" retira o atenúa filtros, por lo que puede producir contenido que los modelos Gemma estándar rechazan; no es adecuado para aplicaciones cara al público sin moderación adicional.
- Riesgo de alucinación y de degradación de calidad: múltiples recortes de precisión (FITQ_T3 sobre capas FFN) pueden degradar fidelidad frente al modelo original; solo se reporta SQNR de 21,59 dB para el drafter, no para el modelo principal.
- Datos incompletos: no se documentan la longitud de contexto, los idiomas soportados fuera de inglés y coreano, ni resultados de benchmarks estándar.
- Verificación en un único hardware: los benchmarks se declaran en V100; el rendimiento en otras arquitecturas (Ampere, Hopper, Blackwell) no está publicado.
- Dependencia de motor propietario: los pesos FITQ están diseñados para CUDAXceed y sus forks, con verbosidad de soporte por arquitectura; el uso con vLLM, llama.cpp u Ollama no está documentado.
- Modelo publicado por un autor individual con 0 likes y 3.027 descargas; no hay revisión independiente de calidad ni de seguridad del contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Configurador GPU interactivo y simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil de X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense (https://github.com/wjsghk7664/<nombre>)
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
