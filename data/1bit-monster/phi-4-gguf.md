# 1bit-MONSTER/phi-4-GGUF

## Resumen

`1bit-MONSTER/phi-4-GGUF` es un repositorio espejo que redistribuye sin modificaciones la cuantización oficial Q4_K_M de `microsoft/phi-4` publicada originalmente por Microsoft en `microsoft/phi-4-gguf`. No se trata de un modelo nuevo ni de una cuantización propia: el autor indica explícitamente que no ha cuantizado, convertido ni reescrito los bytes del modelo, sino que re-aloja la revisión `6edc2ef6664b739a8e11e62f2672ff6afe0c15ac` junto con mediciones de rendimiento para su motor de inferencia (1bit engine) sobre hardware AMD Strix Halo.

El modelo subyacente, Phi-4, es un transformer denso de 14.659.507.200 parámetros (unos 14,7 mil millones) desarrollado por Microsoft, con licencia MIT y orientado a razonamiento, matemáticas y generación de código. El repositorio contiene un único archivo GGUF en cuantización Q4_K_M de aproximadamente 9,1 GB, lo que permite ejecutarlo en equipos con memoria unificada o GPU de gama alta sin necesidad de precisión completa.

Su relevancia actual es acotada: sirve como punto de entrada práctico para desplegar Phi-4 con llama.cpp o derivados en entornos locales, pero el propio autor advierte que la calidad de esta cuantización queda por debajo de su umbral interno (93,4 % de coincidencia en top-1 y KLD media de 0,0203 frente al bf16 de referencia), recomendando Q8_0 o superior cuando la calidad sea prioritaria. El repositorio registra 364 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `microsoft/phi-4`) |
| Parametros totales | 14.659.507.200 (14,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (archivo `phi-4-Q4_K.gguf`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 9,1 GB |
| Revision de referencia del mirror | `6edc2ef6664b739a8e11e62f2672ff6afe0c15ac` |
| Modelo base | `microsoft/phi-4` |
| Pipeline | No disponible |
| Creado / actualizado | 2026-09-26 / 2026-12-28 |

## Arquitectura y entrenamiento

Este repositorio no aporta información sobre la arquitectura ni sobre el proceso de entrenamiento de Phi-4 más allá de heredar los metadatos del modelo base `microsoft/phi-4`. Los datos disponibles en la ficha permiten confirmar una arquitectura transformer densa de 14.659.507.200 parámetros, sin expertos mezclados (no es un modelo MoE).

Respecto a los datos del propio repositorio: el archivo GGUF re-alojado corresponde al publicado por Microsoft en `microsoft/phi-4-gguf` en la revisión `6edc2ef6664b739a8e11e62f2672ff6afe0c15ac`, con hash sha256 de referencia `c0cdb8adae6864ae…`. El autor declara que los bytes se han mantenido sin cambios. No hay información disponible sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones como decodificación especulativa o atención lineal en el material proporcionado.

Sí se documenta una medición de calidad de la cuantización: frente al archivo `phi-4-bf16.gguf` de Microsoft, el Q4_K alcanza un 93,4 % de coincidencia en top-1 y una divergencia KL media de 0,0203, medido con `llama-perplexity --kl-divergence` sobre 8 × 512 de wikitext-2 en CPU el 2026-12-16. El umbral que el autor exige para publicar una cuantización como recomendada es del 95 %, por lo que etiqueta este archivo como "por debajo de su nivel de calidad" y sugiere Q8_0 o superior para uso sensible a calidad.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y es compatible con endpoints.
- Razonamiento, matemáticas y código: capacidades heredadas del modelo base Phi-4 (no se detallan en la información proporcionada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible en la información proporcionada; el modelo base Phi-4 es de texto, pero el repositorio espejo no lo documenta.

## Casos de uso

- Despliegue local en hardware Strix Halo: el repositorio incluye instrucciones explícitas para ejecutar el archivo con el motor 1bit (`1bit serve -m phi-4-Q4_K.gguf --device hrx`) sobre equipos con Ryzen AI MAX+ 395 y GPU Radeon 8060S. Es el escenario para el que el autor mantiene este mirror.
- Prototipado conversacional en estaciones de trabajo sin GPU dedicada: el archivo GGUF Q4_K_M de ~9 GB puede servirse con llama.cpp o derivados en CPU o memoria unificada, permitiendo probar un modelo de 14,7 mil millones de parámetros en entornos con menos de 16 GB de memoria libre.
- Generación de código asistida en entornos con restricciones de red: al distribuirse bajo licencia MIT y en formato GGUF, el modelo puede integrarse en idEs con backends locales compatibles con GGUF sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de fidelidad (93,4 % top-1, KLD 0,0203 frente a bf16) que permiten a un equipo decidir si el ahorro de memoria de Q4_K_M compensa respecto a Q8_0 o bf16 en sus tareas.
- Servicio de chat con API compatible con endpoints: la etiqueta `endpoints_compatible` indica que el artefacto puede cargarse en servidores que consumen GGUF estándar y exponer una API conversacional, útil para integrar el modelo en prototipos internos.
- Reproducción de benchmarks de motor: los datos de rendimiento medidos por el autor (543 tok/s en prefill pp512 y 19,4 tok/s en decodificación tg128 sobre Strix Halo con backend Vulkan) sirven para validar el comportamiento de motores de inferencia alternativos en ese hardware, teniendo en cuenta que el backend Vulkan fue retirado del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos publicados son los de fidelidad de la cuantización y los de rendimiento del motor 1bit:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a bf16 | 93,4 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| Divergencia KL media | 0,0203 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Prefill pp512 | 543 tok/s | Strix Halo, backend Vulkan (retirado en 2026-09) |
| Decodificacion tg128 | 19,4 tok/s | Strix Halo, backend Vulkan (retirado en 2026-09) |

El autor advierte que los números de rendimiento se midieron en septiembre de 2026 con el backend Vulkan, posteriormente eliminado, y que el motor ahora ejecuta este archivo por la ruta HRX GPU, cuyas mediciones están pendientes de actualización.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 9,1 GB en disco; en ejecución suele requerir algo más de memoria por el contexto y las estructuras de KV cache, por lo que un entorno con 12-16 GB de memoria unificada o VRAM es un punto de partida razonable (estimación basada en el tamaño del archivo, no publiсada por el autor).
- GPU recomendadas: no hay lista publicada; el repositorio está orientado específicamente a AMD Strix Halo (Ryzen AI MAX+ 395 con GPU Radeon 8060S y NPU XDNA 2). Otras GPU no se mencionan.
- ¿Cabe en GPU de consumo? Probablemente en modelos con 12-16 GB de VRAM o en sistemas de memoria unificada equivalentes, aunque el autor no publica requisitos mínimos verificados.
- Opciones de despliegue: motor 1bit (`1bit serve`) con ruta `--device hrx`; al ser un GGUF estándar, es en principio compatible con llama.cpp y derivados, aunque el repositorio no lo documenta.
- Latencia y throughput estimados: 543 tok/s en prefill pp512 y 19,4 tok/s en decodificación tg128 medidos sobre Strix Halo con Vulkan en septiembre de 2026; los valores actuales en la ruta HRX están pendientes de re-medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/phi-4-GGUF` (este repo) | 14,7 mil millones | No disponible | GGUF Q4_K_M | MIT | Mirror de Microsoft con mediciones propias |
| `microsoft/phi-4-gguf` | 14,7 mil millones | No disponible en la informacion | GGUF (incluye bf16 y cuantizaciones) | MIT | Repositorio oficial de Microsoft |
| `microsoft/phi-4` | 14,7 mil millones | No disponible en la informacion | Pesos originales | MIT | Repositorio oficial de Microsoft |
| Otras cuantizaciones GGUF de Phi-4 de terceros | 14,7 mil millones | No disponible en la informacion | GGUF | MIT (heredada) | No disponible |

La comparativa relevante es interna a la familia Phi-4: este repositorio no aporta un modelo distinto, sino una revisión idéntica a la de Microsoft más datos de fidelidad de la cuantización y de rendimiento en hardware Strix Halo. La principal diferencia práctica respecto al repositorio oficial es el etiquetado de calidad del autor, que desaconseja Q4_K_M como opción preferente y recomienda Q8_0 o superior.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 93,4 % de coincidencia top-1 frente al 95 % que el propio autor considera mínimo para recomendar una cuantización; se sugiere usar Q8_0 o mayor para tareas sensibles a calidad.
- No es un modelo propio: es un mirror byte a byte de `microsoft/phi-4-gguf` en la revisión `6edc2ef6`. Cualquier limitación del modelo base Phi-4 se traslada sin cambios.
- Ausencia de benchmarks de tareas: no hay resultados publicados de MMLU, HumanEval, GSM8K u otras evaluaciones en la información disponible; no se puede validar el rendimiento del modelo sin consultar la documentación oficial de Microsoft.
- Parámetros de inferencia no documentados: la longitud de contexto efectiva, los idiomas soportados y las capacidades de tool calling no aparecen en la ficha y deben verificarse en el modelo base.
- Rendimiento medido en hardware muy específico: las cifras de tok/s se obtuvieron en Strix Halo con un backend Vulkan ya retirado del motor 1bit; no son extrapolables a otras GPU ni reflejan el rendimiento actual en la ruta HRX.
- Licencia MIT: permisiva y apta para uso comercial, pero el aviso de licencia y atribución al modelo base deben conservarse.
- Sesgos y riesgo de alucinación: no hay información específica en el repositorio; son riesgos generales de los modelos de lenguaje de su tamaño y deben evaluarse con pruebas propias antes de llevar a producción.
- Repositorio con muy poca tracción (364 descargas, 0 likes) y mantenido por un autor externo; para producción conviene priorizar el repositorio oficial de Microsoft salvo que se necesiten las mediciones específicas del motor 1bit.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/phi-4-GGUF
- Modelo base en Hugging Face: https://huggingface.co/microsoft/phi-4
- GGUF oficial de Microsoft: https://huggingface.co/microsoft/phi-4-gguf
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Space de notas semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
