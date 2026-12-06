# manina-ai/Manina-4B-HD-1.0

## Resumen

Manina-4B-HD-1.0 es un modelo de visión-lenguaje de 4.660 millones de parámetros, desarrollado por manina-ai, especializado en localización de elementos de interfaz (GUI grounding) sobre capturas de pantalla en un único paso forward. Se construye mediante fine-tuning sobre Qwen/Qwen3.5-4B y añade una cabeza de lectura espacial ligera denominada `manina_locator` que predice presencia del objetivo, caja delimitadora normalizada `[x1, y1, x2, y2]`, punto de clic `(x, y)` y calidad de localización, en lugar de generar dígitos de coordenadas token a token.

El modelo opera con un presupuesto visual de como máximo 1.280 tokens visuales (32x32 píxeles por token visual fusionado), sin recortes iterativos ni zoom-in multi-turno. Está orientado a agentes móviles, de escritorio y web (computer-use), y declara resultados de 96,81% en ScreenSpot-v2 mobile y 94,18% en ScreenSpot-v2 global, superando a modelos GUI de 8B como UI-Venus-1.5-8B en el subconjunto móvil.

Su relevancia actual radica en que ofrece grounding de alta precisión en un tamaño de 4B desplegable localmente, con un coste visual reducido y una latencia declarada de aproximadamente 300 ms en una demo ZeroGPU. La licencia es propietaria (manina-research-1.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-4B) con cabeza de lectura espacial `manina_locator` |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; se reporta funcionamiento bilingüe inglés y chino simplificado en evaluación |
| Licencia | manina-research-1.0 (other) |
| Formato de pesos | safetensors |
| Presupuesto visual | máximo 1.280 tokens visuales (32x32 px por token fusionado) |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer vision-lenguaje, y le incorpora una cabeza de lectura espacial ligera (`manina_locator`) que sustituye la generación autoregresiva de coordenadas por una predicción directa sobre las representaciones visuales. En una sola pasada forward, la cabeza estima la presencia del objetivo, la caja delimitadora normalizada, el punto de clic y una puntuación de confianza. El presupuesto visual está limitado a 1.280 tokens (32x32 píxeles por token visual fusionado), sin recortes iterativos ni ensembles en tiempo de test.

La model card indica que el modelo se construyó con cero capturas de pantalla, registros o trazas de interacción de usuarios finales, y que existe aislamiento estricto respecto a las imágenes de evaluación de ScreenSpot-v2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Se referencia el paper arXiv:2612.00985 como documentación técnica asociada.

## Capacidades

- Localización de elementos de interfaz (GUI grounding) sobre capturas de pantalla de móvil, escritorio y web en un único paso.
- Predicción de caja delimitadora normalizada, punto de clic y puntuación de confianza de localización.
- Grounding bilingüe inglés y chino simplificado, con resultados declarados superiores al 93% en ambos idiomas en interfaces reales de teléfono.
- Manejo de iconos móviles sin etiqueta y de texto en pantalla (99,31% en texto móvil, 93,36% en iconos móviles en ScreenSpot-v2 mobile).
- Orientación a agentes computer-use y mobile-agent: el modelo actúa como módulo de percepción ("ojos") que un planificador externo descompone en objetivos concretos.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso autónomo ni modalidades de audio en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) más allá de las etiquetas think propias del modelo base, si las hubiera.

## Casos de uso

- Automatización de pruebas de interfaz móvil: el modelo localiza botones e iconos sobre capturas reales para que un framework de testing genere toques programáticos, aprovechando su precisión del 96,81% en ScreenSpot-v2 mobile y su presupuesto visual reducido.
- Agentes de computer-use en escritorio: integrado como módulo de percepción, traduce instrucciones como "el icono de búsqueda arriba a la derecha" en coordenadas de clic sobre pantallas de escritorio (94,91% en el subconjunto Desktop de ScreenSpot-v2).
- Asistencia a usuarios con discapacidad visual: dado un objetivo descrito en lenguaje natural, el modelo devuelve el punto exacto donde pulsar en la pantalla del teléfono, con una latencia declarada de unos 300 ms en la demo alojada.
- Automatización de flujos en super-apps densas: su rendimiento declarado superior al 93% en chino simplificado lo hace adecuado para localizar elementos en interfaces con alta densidad de información, típicas de aplicaciones de mensajería y pago.
- RPA web: localización de controles en páginas renderizadas (90,62% en el subconjunto Web de ScreenSpot-v2) para pipelines de automatización de procesos que necesitan identificar elementos sin selectores DOM estables.
- Despliegue en dispositivo o en servidor propio: con 4,66B parámetros y pesos safetensors de 9,4 GB, puede ejecutarse en infraestructura propia como componente de percepción de un agente, sin depender de una API externa.
- Investigación en grounding visual: la publicación de predicciones item a item (`screenspot_v2_predictions.jsonl`) y del fichero `.eval_results/screenspot_v2.yaml` facilita la reproducción y comparación de resultados.

## Benchmarks y rendimiento

Resultados declarados en la model card para ScreenSpot-v2 (una pasada, greedy, sin zoom-in ni ensembles):

| Modelo | Parametros | Tokens visuales max. | Texto movil (290) | Icono movil (211) | Total movil (501) | Escritorio (334) | Web (437) | Global (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GUI-Owl-1.5-4B | 4B | — | — | — | 94,3% | — | — | — |
| UI-Venus-1.5-2B | 2B | — | — | — | 95,4% | — | — | — |
| UI-Venus-1.5-8B | 8B | — | — | — | 96,6% | — | — | — |
| Qwen/Qwen3.5-4B (computer_use, mismo presupuesto) | 4B | 1.280 | 99,31% | 89,57% | 95,21% (477) | 93,41% | 90,39% | 93,08% (1.184) |
| Qwen/Qwen3.5-4B (computer_use, 3,1x presupuesto) | 4B | 4.000 | 99,31% | 88,15% | 94,61% (474) | 94,01% | 91,53% | 93,40% (1.188) |
| Manina-4B-HD-1.0 (support_kl) | 4B | 1.280 | 99,31% | 93,36% | 96,81% (485) | 94,91% (317) | 90,62% (396) | 94,18% (1.198) |
| Manina-4B-HD-1.0 (support_kl_iou) | 4B | 1.280 | 99,31% | 92,89% | 96,61% (484) | 95,21% (318) | 91,08% (398) | 94,34% (1.200) |

La model card afirma además que, en ScreenSpot-v2 mobile, solo dos modelos de 72B del leaderboard público superan su resultado, y que reduce la tasa de error en iconos móviles de Qwen3.5-4B con el mismo presupuesto en un 36,4%. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,66B parámetros y pesos safetensors de 9,4 GB en precisión de origen, se requiere al menos esa cantidad de memoria más el overhead del procesador visual y de activaciones.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos de 9,4 GB sugiere que podría requerir cuantización para caber en GPUs de consumo de 8-12 GB, pero no se documentan cuantizaciones.
- Opciones de despliegue: la model card proporciona el script `manina_hd.py` (~139 líneas) con dependencias de `torch`, `transformers`, `safetensors` y `Pillow`; se ha desplegado una demo interactiva en Hugging Face Spaces ZeroGPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se declara una verificación en navegador de aproximadamente 300 ms en la demo ZeroGPU. La API comercial Lite-1.0, distinta del modelo abierto, reporta 84 ms (`/v1/locate`) y 113 ms (`/v1/act`) de P50 en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | ScreenSpot-v2 mobile | ScreenSpot-v2 global | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Manina-4B-HD-1.0 | 4,66B | 96,81% | 94,18% | manina-research-1.0 (propietaria) | Pesos abiertos en Hugging Face |
| UI-Venus-1.5-8B | 8B | 96,6% | no disponible | no disponible | no disponible |
| UI-Venus-1.5-2B | 2B | 95,4% | no disponible | no disponible | no disponible |
| GUI-Owl-1.5-4B | 4B | 94,3% | no disponible | no disponible | no disponible |
| Qwen/Qwen3.5-4B (computer_use) | 4B | 95,21% | 93,08% | no disponible | Pesos abiertos en Hugging Face |

## Limitaciones y advertencias

- Licencia manina-research-1.0 de tipo propietaria: es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; no se detallan en la información disponible las restricciones concretas.
- El modelo solo devuelve cajas estáticas de localización; no ejecuta acciones ni planifica tareas multi-paso por sí mismo, por lo que requiere un planificador externo.
- La model card recomienda pasar un único objetivo visible concreto por llamada; objetivos compuestos o ambiguos pueden degradar la precisión.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de grounding, el riesgo principal es la localización errónea de elementos o la predicción de baja confianza ante objetivos no presentes.
- Los idiomas soportados no se detallan formalmente; la evaluación bilingüe se limita a inglés y chino simplificado, sin datos sobre otras lenguas.
- No se documentan la longitud de contexto, los tipos de cuantización ni el soporte de tool calling, lo que limita la planificación de despliegues en producción.
- Los benchmarks reportados son de ScreenSpot-v2 y de evaluación propia; no hay resultados en benchmarks generales que permitan situar al modelo fuera del dominio de grounding de GUI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio de agente móvil (ESP32/iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- API comercial Manina Lite: https://manina.ai/llm
- Documentación de la API: https://manina.ai/docs
