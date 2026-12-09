# anguoyang/qwen3-0.6b-rkllm-rk3588

## Resumen

Qwen3-0.6B para RK3588 es una conversión del modelo denso Qwen3-0.6B de Alibaba Qwen al formato RKLLM, optimizado para la NPU del SoC Rockchip RK3588. La ha publicado el usuario anguoyang con rkllm-toolkit 1.3.1 y cuantización W8A8, y su principal valor añadido es que incluye una medición de rendimiento hecha en una placa real (no en simulador ni con cifras del fabricante), con el protocolo completo documentado. El modelo base es un transformer denso de 0,6 mil millones de parámetros con ventana de contexto de 32.768 tokens, pensado para razonamiento, código y conversación multilingüe.

El interés de esta ficha no está en el modelo en sí, sino en el artefacto de despliegue: un único fichero `.rkllm` de 937.450.244 bytes (~0,94 GB) listo para ejecutarse en la NPU del RK3588 con el runtime rkllm-runtime 1.3.1. Es relevante para quien quiera llevar un LLM pequeño a hardware embebido de bajo consumo (placas tipo Orange Pi 5, Radxa Rock 5, tarjetas industriales con RK3588) sin pasar por el proceso de conversión, y para quien necesite cifras de latencia y throughput honestas en lugar de las tablas oficiales.

La licencia es Apache-2.0, heredada del modelo base, y el repo tiene un tamaño de 0,9 GB con 29 descargas en el momento de la consulta. La model card advierte explícitamente de que es una conversión comunitaria no afiliada ni a Qwen ni a Rockchip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B), exportado a formato RKLLM para NPU Rockchip |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-0.6B soporta 32.768 tokens) |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits), algoritmo `normal`, `optimization_level=1` |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rkllm` (937.450.244 bytes); pesos originales del modelo base en safetensors |
| Plataforma objetivo | Rockchip RK3588, 3 nucleos NPU |
| Toolkit de conversion | rkllm-toolkit 1.3.1 |
| Runtime requerido | rkllm-runtime 1.3.1, librknnrt 2.3.2, driver NPU 0.9.8 |
| Dataset de calibracion | 24 pares cortos `{"input", "target"}` en zh+en |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros desarrollado por Alibaba Qwen. La información proporcionada no detalla la composición del dataset de preentrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen, no a esta conversión.

Lo específico de este repo es el pipeline de conversión: se carga el modelo en Hugging Face con `RKLLM.load_huggingface` sobre una GPU RTX 3090 (usada para la calibración), se cuantiza a W8A8 con `quantized_algorithm="normal"` y `optimization_level=1`, se fija `target_platform="rk3588"` con `num_npu_core=3` y se exporta el binario `.rkllm`. La calibración usó 24 pares cortos chino/inglés en formato JSON de lista de objetos `{"input", "target"}`. El autor documenta que los pesos se obtuvieron de ModelScope porque las descargas desde Hugging Face fallaban de forma repetida con el safetensors de 1,5 GB, y que los pesos son idénticos al repo oficial de Qwen.

Como advertencia técnica relevante, la model card señala que el mismo toolkit no puede exportar el modelo de lenguaje de Qwen2-VL-2B: falla en la optimización de código cerrado con `ERROR: layer running Error: 'mrope_section'!` tanto en w8a8 como en w8a8_g128, y w4a16 se rechaza directamente para export multimodal en rk3588. Qwen3 denso de texto, en cambio, exporta sin problemas.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-0.6B.
- Generación de código y resolución de problemas matemáticos básicos, limitados por el tamaño de 0,6B parámetros.
- Ejecución local en NPU sin conexión a red ni GPU dedicada.
- Inferencia por lotes de un solo flujo en la NPU del RK3588 (3 núcleos NPU configurados).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión ni audio para esta conversión concreta.

## Casos de uso

- Asistentes de voz o chat en dispositivos empotrados: el modelo corre íntegramente en la NPU del RK3588 con un consumo bajo, lo que permite integrarlo en altavoces, paneles industriales o electrodomésticos sin depender de la nube.
- Clasificación y enrutado de texto en el borde: con una latencia de decodificación de ~15,6 tok/s se pueden generar etiquetas o respuestas cortas (menos de 64 tokens) en tiempo aceptable para triaje de tickets o moderación local.
- Generación de resúmenes breves en inglés y chino: útil para dispositivos que capturan notas o transcripciones y necesitan un resumen local antes de sincronizar, gracias a que el modelo base maneja contextos de decenas de miles de tokens (aunque la ventana efectiva de esta conversión no está documentada).
- Prototipado de producto con IA generativa en hardware Rockchip: sirve para validar la viabilidad de un LLM local en una placa RK3588 antes de invertir en un modelo mayor o en un acelerador dedicado, usando las cifras de latencia reales de este repo como referencia.
- Educación y demos de IA en el borde: el fichero `.rkllm` y el `rkllm_api_demo` permiten montar una demo funcional en una placa de bajo coste para talleres o ferias, sin GPU.
- Automatización industrial con requisitos de privacidad: al no salir los datos del dispositivo, encaja en entornos donde no se permite enviar texto a servicios externos, como mantenimiento predictivo con informes en lenguaje natural o asistentes de operario.
- Evaluación comparativa de runtimes: las métricas publicadas (prefill 281 tok/s, decode 15,59 tok/s) sirven como baseline para medir el impacto de cambios de versión de librknnrt, del driver NPU o de la carga de la placa.

## Benchmarks y rendimiento

Mediciones del propio autor en una placa RK3588 (ztl A588) con Ubuntu 22.04.5, kernel 6.1.118, librknnrt 2.3.2, rkllm-runtime 1.3.1, driver NPU 0.9.8 y 3 núcleos NPU. Protocolo: una ejecución de calentamiento descartada, 3 ejecuciones independientes en procesos separados, mediana reportada, con recuento de tokens verificado por ejecución (64/64/64 tokens). La carga de la placa fue de ≈1,8–2,1 durante las pruebas.

| Metrica | Esta placa (rk3) | Benchmark oficial de rknn-llm |
|---|---|---|
| Prefill (tok/s, 128 in / 64 out) | 281 (estimación de dos puntos, ±~15%) | 199,09 |
| Decode (tok/s, 128 in / 64 out) | 15,59 | 32,91 |
| End-to-end, 64 tokens, sin carga de modelo | 14,23 tok/s | no disponible |
| End-to-end, 64 tokens, con carga de modelo | 9,35 tok/s | no disponible |
| Carga del modelo | 2,35 s | no disponible |

El autor señala que el prefill es más rápido que el oficial en esta placa y el decode aproximadamente la mitad, medido con el mismo método en las mismas ejecuciones; la causa de la diferencia (sobrecarga de la demo, planificación de CPU o condiciones del test oficial) no está aislada. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el modelo se ejecuta en la NPU del RK3588. El fichero ocupa ~0,94 GB, por lo que se necesita al menos esa cantidad de memoria del sistema accesible para el runtime.
- GPU recomendadas: ninguna para inferencia; para la conversión se usó una RTX 3090 (CUDA) en un host x86_64 con rkllm-toolkit 1.3.1, torch 2.6.0+cu126 y transformers 5.8.0.
- ¿Cabe en GPU de consumo? Irrelevante: el destino es una NPU integrada. Para inferencia en GPU habría que usar el modelo base Qwen3-0.6B en formato safetensors o GGUF, no este `.rkllm`.
- Placas compatibles: cualquier dispositivo con RK3588 y runtime RKLLM compatible (por ejemplo placas ztl A588, Orange Pi 5, Radxa Rock 5, según el soporte del fabricante).
- Opciones de despliegue: `rkllm_api_demo` del repo airockchip/rknn-llm (`deploy/src/llm_demo.cpp`) con el `librkllmrt` correspondiente, o cualquier runtime compatible con RKLLM para rk3588.
- Latencia y throughput: prefill ~281 tok/s, decode ~15,59 tok/s en las condiciones medidas; end-to-end de 64 tokens a 14,23 tok/s sin contar la carga y 9,35 tok/s incluyéndola; carga del modelo en 2,35 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anguoyang/qwen3-0.6b-rkllm-rk3588 (este) | 0,6B | no disponible | `.rkllm` para NPU RK3588 | Apache-2.0 | Hugging Face, 29 descargas |
| Qwen/Qwen3-0.6B (base) | 0,6B | 32.768 tokens | safetensors, GPU/CPU | Apache-2.0 | Hugging Face oficial |
| Otras conversiones RKLLM de Qwen3-0.6B | 0,6B | no disponible | `.rkllm` | Apache-2.0 | citadas en la model card sin enlace |
| Qwen2-VL-2B en RKLLM | 2B | no disponible | no exportable con este toolkit | Apache-2.0 | falla en la conversión (`'mrope_section'`) |

La comparación de rendimiento con otras conversiones no es posible con los datos disponibles: el único punto de referencia cuantitativo es la tabla oficial de Rockchip (prefill 199,09 / decode 32,91 tok/s), ya incluida arriba.

## Limitaciones y advertencias

- Modelo de 0,6B parámetros: capacidad de razonamiento y conocimiento factual muy limitada en comparación con modelos de 7B o superiores; no es adecuado para tareas que exijan precisión alta sin verificación.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización W8A8, que puede introducir degradación adicional en tareas sensibles.
- Idiomas soportados únicamente inglés y chino según la model card; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La ventana de contexto efectiva de esta conversión no está documentada; no se debe asumir que herede los 32.768 tokens del modelo base.
- El throughput de decodificación medido (~15,6 tok/s) limita la generación de respuestas largas: 500 tokens tardarían del orden de 32 segundos solo en decodificación.
- La medición de prefill es una estimación de dos puntos con ±~15% de incertidumbre, y la carga de la placa durante las pruebas fue inusualmente baja (≈1,8–2,1), lo que puede favorecer el prefill.
- Licencia Apache-2.0 permite uso comercial, pero es una conversión comunitaria sin garantías ni soporte; no está afiliada a Qwen ni a Rockchip.
- Dependencia estricta de versiones de runtime (rkllm-runtime 1.3.1, librknnrt 2.3.2, driver NPU 0.9.8); cambios de versión pueden alterar el rendimiento o la compatibilidad.
- El toolkit no soporta la exportación de modelos multimodales como Qwen2-VL-2B en esta plataforma, lo que limita la evolución hacia variantes con visión.
- La model card incluye un enlace a un servicio externo de evaluación; no es un recurso técnico del modelo y conviene tratarlo con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anguoyang/qwen3-0.6b-rkllm-rk3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Toolkit y demo de Rockchip: https://github.com/airockchip/rknn-llm
- Enlace de evaluación citado en la model card: https://site-ai-gateway.com/solutions/evaluation/
