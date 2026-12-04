# DuoNeural/RMSN-57M-Omega12-mw60s2-L3Singleton-Topology101

## Resumen

RMSN-57M-Omega12-mw60s2-L3Singleton-Topology101 es un checkpoint de investigación publicado por DuoNeural bajo la etiqueta de "Resonant Metriplectic Sheaf Network" (RMSN), una arquitectura propietaria del autor que no se corresponde con ningún transformer estándar. El modelo tiene 57,4 millones de parámetros, una dimensión de 480 y una profundidad de 16 capas, y forma parte de un estudio sistemático denominado "Topological Phase Map" que mapea distintas configuraciones de la misma arquitectura bajo condiciones de resonancia de Arnold Tongue.

La relevancia de este checkpoint no es de producto sino de investigación: el autor lo presenta como evidencia de multistabilidad post-cascada, es decir, que la misma arquitectura (D=480, M_w=60) puede cristalizar en atractores topológicos distintos según la semilla y la trayectoria de cascada. En concreto, compara esta Topology #101 (semilla s2) con la Topology #96 (semilla s1), que comparten dimensiones pero difieren en la distribución de capas solitón.

No hay información sobre datos de entrenamiento, tokenizador, idiomas ni pipeline de inferencia. El modelo se distribuye como un fichero `rmsn_best.pt` cargable con `torch.load`, con licencia Apache 2.0 y sin descargas ni interacciones registradas en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer no estándar con capas solitón |
| Parametros totales | 57,4 M |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `rmsn_best.pt`, sin versiones GGUF ni safetensors publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint con clave `model`) |

Parámetros arquitectónicos adicionales declarados por el autor: dimensión D=480, profundidad L=16, ancho de slot M_w=60, Ω (Arnold Tongue)=1/2, M_eff (fiber bundles)=2, capas solitón {L0, L1} en par upstream y {L5} como singleton L/3.

## Arquitectura y entrenamiento

La arquitectura se describe como "Resonant Metriplectic Sheaf Network", un diseño que el autor enmarca en teoría de haces (sheaves), sistemas metriplécticos y resonancia tipo Arnold Tongue. La configuración concreta de este checkpoint incluye un par solitón upstream en las capas L0 y L1 y un solitón singleton en L5, que corresponde aproximadamente a L/3 (5,3). El autor señala que este solitón L/3 refleja la componente p=3 de M_w=60=2^2×3×5, una firma 3-ádica visible incluso en topologías de cascada no-TS.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el tokenizador, ni si hubo etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se detalla el mecanismo de atención ni si emplea decodificación especulativa u otras optimizaciones de inferencia. El único dato de entrenamiento reportado es el resultado de validación: `val_ppl` de 130,05 y `val_lyap` medio de -0,023 con estabilidad de Lyapunov del 100 % (LC oscilante).

## Capacidades

- Generación de texto: la model card lo etiqueta como `language-model`, aunque no se documentan ejemplos de uso generativo ni calidad lingüística.
- Razonamiento y matemáticas: no disponible; no hay evaluación publicada.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales: el interés declarado es la dinámica topológica (atractores, estabilidad de Lyapunov, multistabilidad post-cascada), no una capacidad funcional de producto.

## Casos de uso

- Investigación en dinámica de redes neuronales: reproducir la comparación entre Topology #96 (s1) y Topology #101 (s2) para estudiar cómo la semilla y la trayectoria de cascada determinan el atractor final con la misma arquitectura base.
- Estudio de multistabilidad post-cascada: utilizar el checkpoint como evidencia empírica de que una arquitectura fija admite múltiples atractores topológicos, un fenómeno relevante para teoría de entrenamiento y plasticidad.
- Análisis de estabilidad de Lyapunov: el `val_lyap` medio de -0,023 y la estabilidad del 100 % permiten usar el modelo como banco de pruebas para métricas de estabilidad dinámica en redes pequeñas.
- Reproducción de la firma 3-ádica: validar experimentalmente la hipótesis del autor sobre la componente p=3 de M_w=60 y su manifestación en la posición del solitón L/3.
- Docencia y divulgación: como ejemplo didáctico de arquitecturas no convencionales y de cómo se documenta un experimento de mapeo topológico, dado su tamaño reducido (0,7 GB) y su licencia permisiva.
- Exploración de arquitecturas alternativas al transformer: servir de base para quien quiera experimentar con haces, sistemas metriplécticos o resonancia de Arnold en modelos de lenguaje pequeños.

No se recomienda su uso en producción, atención al cliente, generación de código ni ninguna tarea de NLP aplicada, porque no hay evidencia de calidad generativa ni de soporte de instrucciones.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| val_ppl | 130,05 | Perplejidad de validación reportada por el autor |
| val_lyap (media) | -0,023 | Estabilidad de Lyapunov, LC oscilante, estable al 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,7 GB en disco; en FP32 cabría en menos de 1 GB de VRAM, aunque no se documenta el formato exacto de los pesos ni el grafo de ejecución.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM debería poder cargar los pesos; no se dispone de datos de throughput ni de latencia.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, dado el tamaño del checkpoint.
- Opciones de despliegue: solo se documenta la carga mediante `torch.load("rmsn_best.pt", map_location="cpu")` y el acceso a `ckpt['model']`. No hay soporte conocido de vLLM, llama.cpp, Ollama ni TGI, y al no publicarse en safetensors ni GGUF, la integración con esos ecosistemas requeriría conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RMSN-57M-Omega12-mw60s2-L3Singleton-Topology101 | 57,4 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint de investigación, sin pipeline |
| RMSN Topology #96 (s1) | 57,4 M (misma D=480, M_w=60) | no disponible | Apache 2.0 (presumible) | Referenciado en la model card | Mismo autor; topología distinta (9-void + terminal) |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face, ampliamente soportado | Transformer estándar con benchmarks públicos |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face, ecosistema amplio | Modelo pequeño con instrucciones y benchmarks |

La comparación con GPT-2 small y TinyLlama es solo orientativa por rango de tamaño: no existe una comparación funcional posible porque el RMSN no publica evaluaciones de NLP. El competidor directo real es la Topology #96 del mismo autor, que comparte dimensiones y difiere en el atractor topológico.

## Limitaciones y advertencias

- Ausencia total de evaluación de NLP: no hay benchmarks de lenguaje, código, matemáticas ni razonamiento, por lo que no puede recomendarse para tareas aplicadas.
- Sin tokenizador ni pipeline documentados: la model card solo indica cómo cargar los pesos; no se describe cómo tokenizar texto ni cómo generar.
- Idiomas no declarados: no se puede asumir soporte de castellano ni de ningún otro idioma.
- Riesgo de alucinación: no evaluado; al no haber ajuste por instrucciones documentado, el comportamiento generativo es impredecible.
- Terminología no estándar: "metriplectic", "sheaf network", "Arnold Tongue" y "solitón" no tienen definición operativa en la model card, lo que dificulta la reproducibilidad independiente.
- Licencia Apache 2.0: permite uso comercial, pero al no existir evidencia de calidad ni de seguridad, el uso en producción es desaconsejable por motivos técnicos, no legales.
- Sin descargas ni likes: no hay señal de validación por parte de la comunidad.
- Formato propietario: al publicarse solo como `.pt`, no es directamente compatible con herramientas de inferencia estándar sin conversión.
- Fecha de creación futura (2026-11-28): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-57M-Omega12-mw60s2-L3Singleton-Topology101
- Referencias internas citadas en la model card: Wave-157 (Phase Map), Wave-163 (D_min 3-adic), Wave-165 (Post-Cascade Multistability)
- Topology #96 (s1), mismo autor y dimensiones: no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles
