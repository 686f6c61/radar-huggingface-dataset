# kaisers/Inkling-2-Mini-Uncensored-Pi-Tuned-MLX

## Resumen

Inkling-2-Mini-Uncensored-Pi-Tuned-MLX es una compilación comunitaria del modelo base Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario kaisers en Hugging Face. Se distribuye como un checkpoint completo en formato MLX (safetensors) pensado para inferencia local en Apple Silicon, con pesos en precisión híbrida 4-bit/8-bit/BF16 y una edición "uncensored" fusionada en los pesos del modelo. Incluye además el adaptador LoRA `s034`, entrenado para codificación agéntica eficiente en tokens dentro del entorno Pi.

El modelo conserva la arquitectura del base (denominada `inkling2_loop` en los tags) con 26.351.083.008 parámetros totales según los safetensors, y una ventana de contexto de 128K tokens según la model card. Su relevancia actual radica en que ofrece un checkpoint listo para ejecutarse en macOS con el framework MLX y el runtime oMLX, sin necesidad de GPUs NVIDIA, con cifras de rendimiento medidas en un M2 Max de 64 GiB.

La licencia declarada es Apache 2.0, heredada del modelo base, y el idioma soportado oficialmente es el inglés. Se trata de una release experimental de la comunidad, no de un modelo oficial de Thinking Machines Lab, y su reducción de rechazos hace especialmente importante revisar las acciones y comandos que ejecute en entornos agénticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (según tags; detalles internos no disponibles) |
| Parámetros totales | 26.351.083.008 (26,39B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K tokens (según model card) |
| Tipos de cuantización | Híbrida: 4-bit `nvfp4`, 8-bit `affine`, 8-bit `mxfp8`, BF16/F32 sin cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más adaptador LoRA en `omlx/` |

Desglose de precisión del snapshot:

| Precisión | Parámetros | Tamaño de pesos | Capas |
|---|---:|---:|---|
| 4-bit (`nvfp4`) | 51,5% (13,59B) | 32,5% (7,64 GB) | `experts.w13` (capas 0-19) |
| 8-bit (`affine`) | 30,9% (8,15B) | 39,0% (9,17 GB) | `experts.w2` (24 capas, edición uncensored fusionada) |
| 8-bit (`mxfp8`) | 10,3% (2,72B) | 11,9% (2,80 GB) | `experts.w13` (capas 20-23) |
| Sin cuantizar (BF16/F32) | 7,3% (1,93B) | 16,7% (3,92 GB) | Atención, embeddings, `lm_head`, visión, norms/routers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá del identificador `inkling2_loop` y de la presencia de pesos `experts.w13` y `experts.w2` por capas, lo que indica una estructura con expertos enrutados (MoE) distribuidos en 24 capas. Atención, embeddings, `lm_head`, visión y normas/routers se mantienen en BF16 o F32 sin cuantizar. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información disponible.

Sobre el base se aplicaron dos modificaciones: por un lado, la fusión de la LoRA "uncensored" de AtomicChat, que se almacena en 8-bit `affine` en los pesos `experts.w2` para preservar calidad donde el 4-bit perjudica más; por otro, el adaptador `s034`, una LoRA entrenada para codificación agéntica eficiente en tokens dentro del entorno Pi, que se mantiene modular en el directorio `omlx/` y se carga mediante el launcher. La compilación usa precisión mixta (48,5% de los parámetros a 8-bit o precisión completa, 67,6% de los bytes de pesos) en lugar de una cuantización uniforme a 4-bit.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Codificación agéntica: el adaptador `s034` está entrenado y evaluado con el formato de herramientas de Pi, lo que incluye uso de herramientas y flujo de trabajo de agente de código.
- Capacidades de visión: los pesos de visión se mantienen en BF16 según el desglose de precisión, aunque la model card no detalla tareas concretas de imagen.
- Razonamiento con "live thinking toggle" mencionado en la build complementaria; no se detalla su funcionamiento en esta ficha.
- Ejecución local en Apple Silicon mediante MLX y oMLX, con caché de prefijo que reutiliza contexto entre turnos.
- Búsqueda web opcional a través de una extensión con SearXNG que proporciona enlaces clasificados y extractos de páginas.
- Reducción de rechazos respecto al base por la edición uncensored fusionada.
- Soporte de tool calling implícito en el entorno Pi; no se documenta un formato genérico de function calling fuera de ese ecosistema.

## Casos de uso

- Codificación agéntica local en Mac: el adaptador `s034` fue entrenado con el formato de herramientas de Pi y alcanza un 47,1% de tasa de éxito en SWE sobre 103 tareas retenidas, con un 16,5% menos de tokens de salida por intento, lo que lo hace adecuado para sesiones de edición de código en local sin coste de API.
- Asistencia de programación con contexto largo: la ventana de 128K tokens y la caché de prefijo de oMLX (primer token en 0,63-0,91 s en aciertos de caché multi-turno) permiten trabajar sobre repositorios grandes manteniendo el contexto entre turnos.
- Desarrollo con privacidad de datos: al ejecutarse íntegramente en local sobre Apple Silicon, el modelo es apto para proyectos con código o datos sensibles que no pueden enviarse a servicios en la nube.
- Investigación sobre modelos sin rechazos: la edición uncensored permite estudiar comportamientos del modelo en dominios donde el base rechazaría responder, útil para evaluación de seguridad y alineación.
- Automatización de tareas de terminal: la combinación de Pi y el modelo permite ejecutar comandos y acciones de herramientas, con la advertencia de revisar cada acción antes de su ejecución.
- Consultas con información actual: con la extensión de búsqueda sobre SearXNG, el modelo puede responder preguntas que requieren fuentes actuales recibiendo enlaces y extractos de páginas.
- Prototipado de agentes en hardware de consumo: sirve como banco de pruebas para pipelines agénticos en Macs de 48-64 GiB sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

| Métrica | Resultado observado |
|---|---|
| Tasa de éxito SWE (`s034` sobre base original) | 47,1% en 103 tareas retenidas |
| Eficiencia de tokens (`s034`) | 16,5% menos tokens de salida por intento |
| Latencia de primer token en caliente (oMLX, caché de prefijo) | 0,63-0,91 s en aciertos de caché multi-turno |
| Primer token en frío | 7,5 s (primer turno); 11,12 s → 0,65 s mediana en repeticiones de 4,8K tokens |
| Velocidad de decodificación (build híbrida + `s034`) | ~25 tok/s sostenidos (24,6-25,3 tok/s en M2 Max 400 GB/s) |
| Velocidad con base 4-bit `oQ4e` | 37,8-40,6 tok/s |
| Velocidad en build Native Metal complementaria | 56-70 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el snapshot ocupa 23,7 GB en disco y consume aproximadamente 23-27 GB de memoria unificada en oMLX con contexto activo; recomendado para Macs Apple Silicon de 48-64+ GiB.
- Hardware probado: M2 Max con 64 GiB, Pi 1.6.0 y oMLX 0.8.2.
- Macs de 24-32 GiB: se recomienda usar el adaptador `s034` sobre el base 4-bit `oQ4e` de 16,9 GB (`kaisers/Inkling-2-Mini-Pi-Tuned-LoRA`).
- Compatibilidad: MLX funciona en Apple Silicon (M1-M5 según la build complementaria); no hay soporte documentado para GPUs NVIDIA en esta release.
- Software: macOS 15 o posterior, Node.js 22.19 o posterior, `uv` y el CLI `hf` de Hugging Face.
- Despliegue: runtime oMLX con el launcher `profiles/pi-native/start.sh`; build alternativa Native Metal + Q8 DFlash 2 en `kaisers/Inkling-2-Mini-Uncensored-Pi-Metal` con 56-70 tok/s.
- Throughput: ~25 tok/s en decodificación sostenida en M2 Max con la build híbrida; 37,8-40,6 tok/s con base 4-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-Pi-Tuned-MLX | 26,39B | 128K | Apache 2.0 | MLX (Apple Silicon), 891 descargas | Híbrido 4/8-bit/BF16, LoRA `s034` incluida |
| Inkling-2-Mini (base, Thinking Machines Lab) | no disponible en la información | no disponible | Apache 2.0 | Hugging Face | Sin edición uncensored ni tuning para Pi |
| Inkling-2-Mini-Uncensored-Pi-Tuned-LoRA | no disponible | no disponible | Apache 2.0 | Hugging Face | Solo adaptador LoRA sobre base 4-bit `oQ4e` de 16,9 GB |
| Inkling-2-Mini-Uncensored-Pi-Metal | no disponible | 128K | Apache 2.0 | Hugging Face | Build Native Metal + Q8 DFlash 2, 56-70 tok/s |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de la comunidad, no una release oficial de Thinking Machines Lab; puede presentar comportamientos no validados.
- La edición uncensored reduce los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o de ejecutar acciones peligrosas sin filtro; es imprescindible revisar comandos y acciones de herramientas antes de su ejecución.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Idioma soportado oficialmente solo inglés; el rendimiento en castellano no está evaluado.
- Requiere hardware Apple Silicon con 48-64+ GiB de memoria unificada para esta build; en Macs de 24-32 GiB hay que recurrir a la variante 4-bit.
- Dependencia del ecosistema Pi y oMLX para el formato de herramientas del adaptador `s034`; fuera de ese entorno el rendimiento del tuning puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las LoRAs de terceros (AtomicChat) deben verificarse por separado.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kaisers/Inkling-2-Mini-Uncensored-Pi-Tuned-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del proyecto: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi
- Documentación de evaluación: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/blob/main/docs/evaluation.md
- Guía de búsqueda web: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/blob/main/docs/pi-search.md
- Build Native Metal complementaria: https://huggingface.co/kaisers/Inkling-2-Mini-Uncensored-Pi-Metal
- LoRA sobre base 4-bit: https://huggingface.co/kaisers/Inkling-2-Mini-Pi-Tuned-LoRA
- LoRA uncensored de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Apple MLX: https://github.com/ml-explore/mlx
