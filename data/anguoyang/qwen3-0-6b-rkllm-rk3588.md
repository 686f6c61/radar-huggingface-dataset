# anguoyang/qwen3-0.6b-rkllm-rk3588

## Resumen

Este repositorio contiene una conversión del modelo Qwen3-0.6B de Alibaba Qwen al formato RKLLM, optimizada para ejecutarse en la NPU del SoC Rockchip RK3588. La conversión la firma el usuario anguoyang, no está afiliada a Qwen ni a Rockchip, y se distribuye con licencia Apache-2.0, la misma del modelo base. El artefacto principal es un único fichero `.rkllm` de 937.450.244 bytes cuantizado en W8A8, generado con rkllm-toolkit 1.3.1.

El valor diferencial no es el modelo en sí (Qwen3-0.6B es un transformer denso de 0,6 millardos de parámetros con ventana de contexto de 32.768 tokens y modo de razonamiento), sino la publicación de una medición independiente sobre hardware real: una placa RK3588 (ztl A588) con Ubuntu 22.04.5, kernel 6.1.118, librknnrt 2.3.2, rkllm-runtime 1.3.1 y driver NPU 0.9.8, con 3 núcleos NPU activos.

El autor compara explícitamente sus cifras con la tabla oficial de Rockchip y documenta la discrepancia: el prefill medido (281 tok/s, estimación de dos puntos con ±15%) supera el oficial (199,09 tok/s), mientras que el decode medido (15,59 tok/s) es aproximadamente la mitad del oficial (32,91 tok/s). El protocolo se detalla en la model card, lo que convierte al repositorio en una referencia útil para quien despliegue LLM en RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B), exportado a RKLLM para NPU Rockchip |
| Parametros totales | 0,6 millardos (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | W8A8 (weights 8 bits, activations 8 bits), algoritmo "normal" |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rkllm` (formato propietario RKLLM); fichero de 937.450.244 bytes |
| Tamano del repo | 0,9 GB |
| Modelo base | Qwen/Qwen3-0.6B |
| Toolkit de conversion | rkllm-toolkit 1.3.1 (torch 2.6.0+cu126, transformers 5.8.0) |
| Plataforma objetivo | Rockchip RK3588, 3 nucleos NPU |
| Runtime requerido | rkllm-runtime 1.3.1, librknnrt 2.3.2, driver NPU 0.9.8 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3. No se ha reentrenado ni afinado: el repositorio es una conversión de pesos a formato RKLLM con cuantización post-entrenamiento W8A8. El proceso de conversión se documenta de forma reproducible mediante la API `RKLLM` del toolkit: carga del modelo Hugging Face en `cuda`, llamada a `build` con `do_quantization=True`, `optimization_level=1`, `quantized_dtype="w8a8"`, `quantized_algorithm="normal"`, `target_platform="rk3588"` y `num_npu_core=3`, y exportación con `export_rkllm`.

El conjunto de calibración fue un JSON de 24 pares `{"input", "target"}` cortos en chino e inglés, formato que exige la API del toolkit para modelos de texto. El autor advierte de que los pesos se obtuvieron de ModelScope porque las descargas desde Hugging Face fallaban de forma intermitente con el safetensors de 1,5 GB. También documenta que el mismo toolkit no puede exportar el modelo de lenguaje de Qwen2-VL-2B (falla con `ERROR: layer running Error: 'mrope_section'!` tanto en w8a8 como en w8a8_g128, y rechaza w4a16 para export multimodal en rk3588), mientras que Qwen3 denso de texto exporta sin problemas. No hay datos sobre el entrenamiento original de Qwen3-0.6B (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino, heredadas del modelo base Qwen3-0.6B.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think), sujeto a que la conversión RKLLM las preserve; la model card no lo verifica explícitamente.
- Ejecución en la NPU del RK3588 con cuantización W8A8, pensada para inferencia en el propio dispositivo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en esta conversión.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del repositorio.

## Casos de uso

- Asistentes locales en placas RK3588: desplegar un chatbot de texto que corra íntegramente en la NPU del SoC sin conexión a la nube, usando el runtime RKLLM y el demo `rkllm_api_demo` del repositorio airockchip/rknn-llm.
- Dispositivos de borde con requisitos de privacidad: procesar texto sensible en el propio hardware (cajas industriales, quioscos, equipos de campo) donde enviar datos a un servicio externo no es viable.
- Automatización industrial y domótica: generar resúmenes o respuestas cortas a partir de entradas de sensores o registros, aprovechando el bajo consumo del RK3588 frente a una GPU.
- Prototipado y evaluación de despliegues edge: usar las cifras medidas (prefill 281 tok/s, decode 15,59 tok/s, carga de modelo 2,35 s) como referencia para dimensionar aplicaciones con latencia interactiva en RK3588.
- Educación y laboratorios: reproducir la conversión completa con rkllm-toolkit 1.3.1 y comparar los resultados con la tabla oficial de Rockchip para entender las diferencias de rendimiento entre mediciones.
- Traducción o generación de texto bilingüe chino-inglés en dispositivos empotrados: el modelo base cubre ambos idiomas y el conjunto de calibración de esta conversión también es zh+en.
- Evaluación comparativa de runtimes: servir como caso de estudio de las diferencias entre prefill y decode en NPU y de cómo afecta la carga del sistema (board load ≈ 1,8–2,1 durante las pruebas).

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre una placa RK3588 real (ztl A588), comparadas con la tabla oficial de Rockchip:

| Metrica | Esta placa (rk3) | Benchmark oficial rknn-llm |
|---|---|---|
| Prefill (tok/s, 128 in / 64 out) | 281 (estimacion de dos puntos, ±15%) | 199,09 |
| Decode (tok/s, 128 in / 64 out) | 15,59 | 32,91 |
| End-to-end, 64 tokens, sin carga de modelo | 14,23 tok/s | no disponible |
| End-to-end, 64 tokens, con carga de modelo | 9,35 tok/s | no disponible |
| Carga de modelo | 2,35 s | no disponible |

Protocolo declarado: una ejecución de calentamiento descartada, tres ejecuciones independientes en procesos separados, mediana reportada, recuento de tokens verificado por ejecución (64/64/64 tokens, sonda de 1 token exactamente 1 token), cronometraje wall-clock en la placa y separación prefill/decode por el método de dos puntos (ejecuciones de 64 tokens frente a 1 token, con la inicialización medida aparte mediante ejecuciones solo de salida). Condiciones de la placa: RK3588 (ztl A588), Ubuntu 22.04.5, kernel 6.1.118, librknnrt 2.3.2, rkllm-runtime 1.3.1, driver NPU 0.9.8, 3 núcleos NPU, carga del sistema ≈ 1,8–2,1. El autor señala que la causa de la diferencia con las cifras oficiales (overhead del demo, planificación de CPU o condiciones de prueba oficiales) no está aislada.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 con NPU (3 núcleos recomendados), no GPU convencional.
- Memoria: el fichero `.rkllm` ocupa 937.450.244 bytes (≈ 0,9 GB); se necesita RAM del sistema suficiente para cargarlo y para el runtime, además del espacio de trabajo del runtime NPU.
- Software: rkllm-runtime 1.3.1, librknnrt 2.3.2, driver NPU 0.9.8 (versiones probadas por el autor); conviene usar la versión de librkllmrt que corresponda a la placa.
- No es compatible con GPUs de consumo tipo RTX 4090 ni con A100/H100: es un artefacto específico para NPU Rockchip.
- Opciones de despliegue: `rkllm_api_demo` del repositorio airockchip/rknn-llm (`deploy/src/llm_demo.cpp`) o cualquier runtime compatible con RKLLM para rk3588. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: prefill 281 tok/s, decode 15,59 tok/s, end-to-end 14,23 tok/s (64 tokens, sin carga) y 9,35 tok/s (con carga), carga de modelo 2,35 s.
- Conversión: requiere un host x86_64 con GPU (el autor usó una RTX 3090) para la calibración con rkllm-toolkit 1.3.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| anguoyang/qwen3-0.6b-rkllm-rk3588 | 0,6 B | no disponible | RKLLM W8A8 para RK3588 | Apache-2.0 | Medicion independiente publicada; decode 15,59 tok/s |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en la informacion | safetensors (Hugging Face) | Apache-2.0 | Requiere runtime generico (transformers, llama.cpp, etc.), no NPU Rockchip |
| Otras conversiones RKLLM de Qwen3-0.6B | 0,6 B | no disponible | RKLLM para RK3588 | Apache-2.0 (presumible) | El autor indica que existen; no se aportan cifras comparativas |
| Benchmark oficial rknn-llm (Qwen3-0.6B) | 0,6 B | no disponible | RKLLM para RK3588 | no disponible | Prefill 199,09 tok/s, decode 32,91 tok/s |

## Limitaciones y advertencias

- El decode medido es aproximadamente la mitad del oficial de Rockchip (15,59 frente a 32,91 tok/s); la causa no está aislada y conviene validar el rendimiento en la placa concreta antes de comprometer cifras en producción.
- La medición de prefill es una estimación de dos puntos con ±15% de incertidumbre, no una medición directa.
- Las condiciones de la placa (carga ≈ 1,8–2,1) pueden haber favorecido el prefill; los resultados no son necesariamente extrapolables a un sistema cargado.
- Solo se soportan inglés y chino; no hay evidencia de otras lenguas.
- No se documenta soporte de tool calling, agentes ni multimodalidad en esta conversión.
- No se verifican en la model card las capacidades de razonamiento (etiquetas think) del modelo base tras la cuantización W8A8.
- La cuantización W8A8 puede degradar la calidad respecto al modelo base en tareas sensibles; no se publican evaluaciones de calidad.
- Es una conversión comunitaria no afiliada a Qwen ni a Rockchip; el soporte y el mantenimiento dependen del autor.
- El toolkit no puede exportar el modelo de lenguaje de Qwen2-VL-2B en rk3588 (fallo con `mrope_section`), lo que limita la reutilización del flujo para modelos multimodales.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar también las condiciones del modelo base Qwen3-0.6B y del runtime RKLLM de Rockchip.
- Riesgo de alucinación inherente a un modelo de 0,6 B; no apto para tareas que exijan alta fiabilidad factual sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anguoyang/qwen3-0.6b-rkllm-rk3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio airockchip/rknn-llm (toolkit y demo): https://github.com/airockchip/rknn-llm
- Solicitudes de evaluación del autor: https://forwarddeployedge.com/solutions/evaluation/
