# master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Web-Qwen4-35B-A3B-Uncensored, un ajuste fino desarrollado por el usuario master-is-six sobre Qwen/Qwen4-35B-A3B. Está especializado en la generación de frontend de un solo archivo (HTML, CSS y JavaScript autocontenidos), escenas 3D con WebGL y Three.js, visualización de datos y SVG procedimental. La variante "Uncensored" indica que el modelo ha sido sometido a un proceso de abliteration para reducir los rechazos en dominios creativos.

El modelo emplea una arquitectura Mixture of Experts (MoE) con 55.518.065.792 parámetros totales y aproximadamente 3B parámetros activos por token, lo que permite un rendimiento de inferencia notablemente superior al de un modelo denso de tamaño equivalente. Se distribuye en dos cuantizaciones, Q4_K_M y Q8_0, con pesos nativos en la arquitectura qwen4exp, que requiere versiones recientes de llama.cpp.

La relevancia de esta ficha radica en que combina tres factores poco habituales: una especialización vertical muy marcada en generación de código frontend verificada en Chromium real, un formato GGUF listo para ejecución local en hardware de consumo (a partir de 24 GB de VRAM) y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), variante nativa qwen4exp |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa 16384 tokens) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 55.518 millones de parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de cada paso de inferencia. La arquitectura nativa de los pesos se denomina qwen4exp y requiere una compilación reciente de llama.cpp que la soporte de forma explícita. El ajuste fino parte de Qwen/Qwen4-35B-A3B y ha sido especializado por master-is-six en generación de frontend, 3D WebGL y SVG.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card menciona un proceso de abliteration para eliminar los rechazos, así como una divergencia KL declarada de 0.0118 respecto al modelo base en la variante BF16, lo que sugiere que el ajuste preserva en buena medida la distribución original. El repositorio GGUF es una cuantización Day-0 del modelo BF16 padre, sin reentrenamiento adicional.

## Capacidades

- Generación de documentos HTML, CSS y JavaScript autocontenidos en un único archivo, con cierre correcto de etiquetas (la model card reporta una mejora de 12 veces en la tasa anti-truncado de `</html>`).
- Creación de escenas 3D interactivas con Three.js y WebGL.
- Visualización de datos (dataViz) y generación de gráficos SVG procedimentales.
- Desarrollo de juegos interactivos en navegador y prototipado rápido de interfaces.
- Razonamiento general y matemáticas, con rendimiento declarado de ARC 97%, GSM8K 96% y HumanEval 90% en el modelo padre.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "uncensored" o abliterated: reduce los rechazos en peticiones creativas o de contenido sensible.
- No se especifica soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Prototipado de interfaces web: el modelo genera un archivo HTML completo y funcional a partir de una descripción, lo que permite validar diseños en minutos sin escribir CSS ni JavaScript manualmente.
- Creación de demos 3D en el navegador: produce escenas Three.js y WebGL listas para ejecutar, útil para agencias y equipos de marketing que necesitan visualizaciones interactivas rápidas.
- Generación de dashboards de visualización de datos: a partir de un conjunto de datos descrito, el modelo construye gráficos SVG y componentes de dataViz autocontenidos.
- Desarrollo de videojuegos ligeros en navegador: genera lógica de juego, renderizado en canvas y controles en un solo archivo, adecuado para game jams y pruebas de concepto.
- Automatización de landing pages: integrado en un pipeline de CI/CD, puede producir variantes de páginas de aterrizaje para pruebas A/B con contexto de hasta 16K tokens.
- Asistente local de desarrollo frontend: desplegado con Ollama o llama-server en una estación de trabajo con 24-32 GB de VRAM, ofrece generación de código sin enviar datos a servicios externos.
- Generación de ilustraciones vectoriales: crea SVG procedimentales para iconos, diagramas y elementos gráficos exportables.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| Parent frontend_eval_50 (Live Chromium) | 98.0 | 49 de 50 casos superados |
| Parent web_hard_30 (Live Chromium) | 93.3 | Mejora de +23.3 puntos sobre el modelo base |
| Parent HTML Closure Anti-Truncation | 80.0 | Tasa de cierre correcto de etiquetas |
| Parent Macro Average (260) | 94.33 | Media macro sobre 260 casos |
| ARC (modelo padre) | 97% | Dato declarado en la model card |
| GSM8K (modelo padre) | 96% | Dato declarado en la model card |
| HumanEval (modelo padre) | 90% | Dato declarado en la model card |

Los benchmarks de frontend se evaluaron sobre el conjunto master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench, con renderizado real en Chromium. No se han publicado resultados independientes que confirmen estas cifras.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: 24-32 GB, con posibilidad de descarga parcial a CPU.
- VRAM estimada para Q8_0: 48-64 GB según la model card, aunque la tabla de estabilidad indica 64-96 GB para la referencia casi sin pérdida.
- BF16 sin hooks: 80-96 GB de VRAM (RTX PRO 6000, A100 o H100), manteniendo las 40 capas, model.visual y lm_head en GPU (unos 68 GiB).
- GPU de consumo: cabe en tarjetas con 24 GB o más, como la RTX 4090 o la RTX 3090, usando Q4_K_M; en configuraciones de 16 GB requiere offload parcial a CPU.
- Opciones de despliegue: llama.cpp (compilación master con soporte qwen4exp), llama-server con API compatible con OpenAI, Ollama, LM Studio, Jan y Open WebUI.
- Rendimiento declarado: 72.8 tokens por segundo en generación con Q4_K_M en CUDA Blackwell mediante llama-cli; la model card cita un rango de 73-190 t/s en GPUs modernas.
- Parámetros de muestreo recomendados: temperature 0.6, top_p 0.95, max_tokens 8192.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-GGUF (este) | 55.5B totales / ~3B activos | No disponible | Frontend, 3D, SVG | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 55.5B totales / ~3B activos | No disponible | Generalista | No disponible | BF16 |
| Qwen4-35B-A3B-Abliterated-GGUF | 55.5B totales / ~3B activos | No disponible | Generalista sin censura | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-RP-Uncensored | 55.5B totales / ~3B activos | No disponible | Rol y escritura literaria | No disponible | BF16 |

Las alternativas de la misma familia comparten la arquitectura MoE y el proceso de abliteration, pero difieren en la especialización: el modelo generalista prioriza ARC, GSM8K y HumanEval, mientras que la variante RP se orienta a narrativa y la presente ficha a frontend. No se dispone de datos de benchmarks comparables con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen4, es previsible que herede sesgos del corpus original.
- Riesgo de alucinación: el modelo puede generar APIs, propiedades CSS o funciones de Three.js inexistentes; la validación en navegador real es imprescindible en producción.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Licencia: Apache 2.0 permite uso comercial, pero el proceso de abliteration puede afectar a la calidad en tareas de seguridad y moderación.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al BF16; para máxima fidelidad en HTML y WebGL detallados se recomienda Q8_0.
- Requiere una versión reciente de llama.cpp con soporte nativo qwen4exp; compilaciones antiguas no cargarán los pesos.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El contexto máximo no está especificado en la información disponible; el ejemplo de arranque usa 16K tokens, pero no debe asumirse como límite superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo padre BF16: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante generalista: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Variante generalista GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Variante RP: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Demo en vivo: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Dataset de evaluación: https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench
