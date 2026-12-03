# manina-ai/Manina-4B-HD-1.0

## Resumen

Manina-4B-HD-1.0 es un modelo de visión-lenguaje de 4.660 millones de parámetros (4,66 B) desarrollado por manina-ai, especializado en *GUI grounding*: localizar elementos de interfaz (botones, iconos, filas, campos de texto) a partir de capturas de pantalla en crudo, en una única pasada hacia adelante. Se construye como un ajuste fino de `Qwen/Qwen3.5-4B` sobre el que se añade una cabeza de lectura espacial ligera (`manina_locator`) que predice presencia del objetivo, caja delimitadora normalizada `[x1, y1, x2, y2]`, punto de clic `(x, y)` y confianza de localización, sin generar dígitos de coordenadas token a token.

El modelo está pensado para agentes móviles, de escritorio y web (*computer-use*) que necesitan "ojos" fiables y de baja latencia sobre interfaces reales. Frente a enfoques multi-turno con recortes y *zoom-in*, opera con un presupuesto visual fijo de como máximo 1.280 tokens visuales (32x32 px por token visual fusionado), lo que reduce coste y latencia y hace viable su ejecución local.

Su relevancia actual radica en que iguala o supera a modelos de GUI de mayor tamaño (8 B) en ScreenSpot-v2 móvil, manteniendo un tamaño de 4 B desplegable en hardware modesto. Se publica bajo licencia propia `manina-research-1.0` y con pesos en `safetensors` compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (base Qwen3.5) con cabeza de lectura espacial `manina_locator` para grounding |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto visual máximo de 1.280 tokens visuales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y chino simplificado (según evaluación bilingüe); lista oficial no disponible |
| Licencia | `manina-research-1.0` (categoría "other") |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer multimodal de tipo visión-lenguaje, y le incorpora una cabeza de lectura espacial denominada `manina_locator`. En lugar de decodificar coordenadas como texto, esta cabeza predice directamente, sobre la representación de los tokens visuales, cuatro salidas: presencia del objetivo, caja delimitadora normalizada, punto de clic y calidad de localización. El presupuesto visual es de 1.280 tokens como máximo, con tokens visuales fusionados de 32x32 px, y no se emplean recortes iterativos ni *zoom-in* multi-turno.

El ajuste se realizó sobre Qwen3.5-4B con estricta ausencia de capturas de pantalla, registros o trazas de interacción de usuarios finales, y con aislamiento estricto respecto a las imágenes de evaluación de ScreenSpot-v2. La evaluación se declara determinista, con decodificación greedy y una sola pasada, sin ensembles ni reintentos en tiempo de prueba. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Localización de elementos de interfaz (*GUI grounding*) en capturas de pantalla de móvil, escritorio y web.
- Predicción de caja delimitadora normalizada `[x1, y1, x2, y2]` y punto de clic `(x, y)` en una sola pasada.
- Salida de confianza de localización para filtrar predicciones de baja calidad.
- Soporte bilingüe inglés y chino simplificado en interfaces reales, con rendimiento declarado superior al 93 % en ambos.
- Capacidad de manejar interfaces densas de *super-apps* con muchos elementos por pantalla.
- Integración como módulo de "ojos" para agentes de *computer-use* que descompongan objetivos multi-paso en llamadas de localización concretas.
- No se documenta soporte de *tool calling* ni de razonamiento multi-paso nativo en el propio modelo; la descomposición de tareas se delega al planificador del agente.

## Casos de uso

- Automatización de pruebas de interfaz móvil: el modelo localiza botones e iconos en capturas de pantalla de apps Android/iOS para generar acciones de clic en suites de test end-to-end, con latencia de unos 300 ms en ZeroGPU.
- Agentes de *computer-use* en escritorio: integrado como módulo de percepción que recibe una instrucción concreta ("icono de búsqueda arriba a la derecha") y devuelve la caja y el punto de clic para que el planificador ejecute la acción.
- Asistentes de accesibilidad: localización de controles en pantallas para guiar a usuarios con dificultades motoras o visuales, traduciendo descripciones en lenguaje natural a coordenadas accionables.
- Automatización de flujos web (RPA): localización de campos, botones y enlaces en páginas renderizadas para pipelines de extracción o rellenado de formularios, aprovechando el rendimiento del 90,62 % en ScreenSpot-v2 web.
- Agentes móviles en dispositivo o en borde: con 4,66 B de parámetros y presupuesto visual de 1.280 tokens, es candidato a despliegue en servidores modestos o GPUs de consumo para asistentes que operan sobre la pantalla del teléfono.
- Soporte a clientes con interfaz gráfica: localización de elementos en capturas enviadas por el usuario para generar tutoriales paso a paso o instrucciones de clic precisas.
- Verificación visual en CI/CD: comprobación de que un elemento esperado existe y está en la posición correcta tras un despliegue, usando la confianza de localización como señal de regresión.

## Benchmarks y rendimiento

Resultados declarados por el autor en ScreenSpot-v2, en una sola pasada y sin *zoom-in*:

| Modelo | Params | Tokens visuales máx. | Mobile Text (290) | Mobile Icon (211) | Mobile Total (501) | Desktop (334) | Web (437) | All (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GUI-Owl-1.5-4B | 4B | — | — | — | 94,3 % | — | — | — |
| UI-Venus-1.5-2B | 2B | — | — | — | 95,4 % | — | — | — |
| UI-Venus-1.5-8B | 8B | — | — | — | 96,6 % | — | — | — |
| Qwen3.5-4B (`computer_use`, mismo presupuesto) | 4B | 1.280 | 99,31 % | 89,57 % | 95,21 % (477) | 93,41 % | 90,39 % | 93,08 % (1.184) |
| Qwen3.5-4B (`computer_use`, 3,1x presupuesto) | 4B | 4.000 | 99,31 % | 88,15 % | 94,61 % (474) | 94,01 % | 91,53 % | 93,40 % (1.188) |
| **Manina-4B-HD-1.0** (`support_kl`) | 4B | 1.280 | 99,31 % | 93,36 % | **96,81 % (485)** | 94,91 % (317) | 90,62 % (396) | 94,18 % (1.198) |
| **Manina-4B-HD-1.0** (`support_kl_iou`) | 4B | 1.280 | 99,31 % | 92,89 % | 96,61 % (484) | **95,21 % (318)** | 91,08 % (398) | **94,34 % (1.200)** |

Datos adicionales declarados: 93,36 % en iconos móviles sin etiqueta (197/211) y 99,31 % en texto móvil (288/290); reducción del 36,4 % en la tasa de error en iconos móviles respecto a Qwen3.5-4B con el mismo presupuesto. En ScreenSpot-v2 móvil, solo dos modelos de 72 B del *leaderboard* público puntúan más alto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,66 B de parámetros, en `bfloat16` los pesos ocupan aproximadamente 9,3 GB, a lo que se suma el coste de activaciones y del codificador visual.
- GPU recomendadas: no se especifican. La demo usa Hugging Face ZeroGPU; el servicio comercial `Lite-1.0` se ejecuta sobre A100 con CUDA Graph.
- GPU de consumo: no se confirma compatibilidad; por tamaño, encajaría en GPUs con 16-24 GB de VRAM en precisión reducida, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` (librería declarada), con script `manina_hd.py` que solo requiere `torch`, `transformers`, `safetensors` y `Pillow`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 300 ms en caliente sobre ZeroGPU y unos 650 ms con `transformers` estándar, según el autor.

## Comparativa con modelos similares

| Modelo | Params | Enfoque | ScreenSpot-v2 Mobile (501) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Manina-4B-HD-1.0** | 4,66 B | Grounding de una pasada con cabeza espacial, 1.280 tokens visuales | 96,81 % | `manina-research-1.0` | Pesos abiertos en HF |
| UI-Venus-1.5-8B | 8 B | Modelo de GUI de mayor tamaño | 96,6 % | no disponible | no disponible |
| UI-Venus-1.5-2B | 2 B | Modelo de GUI compacto | 95,4 % | no disponible | no disponible |
| GUI-Owl-1.5-4B | 4 B | Modelo de GUI de tamaño comparable | 94,3 % | no disponible | no disponible |
| Qwen3.5-4B (`computer_use`) | 4 B | Modelo base con prompt de computer-use | 95,21 % | no disponible | Pesos abiertos en HF |

## Limitaciones y advertencias

- El modelo solo devuelve cajas y puntos de clic; no ejecuta acciones ni planifica. Para "manos" hace falta un planificador externo o el servicio comercial `Lite-1.0`, que sí incluye la acción `Act`.
- Los resultados de benchmarks son autoinformados por el autor y se han obtenido con configuraciones concretas (`support_kl`, `support_kl_iou`); la reproducibilidad externa no está verificada de forma independiente en la información disponible.
- Idiomas: la evaluación se limita a inglés y chino simplificado; no hay datos de rendimiento en castellano ni en otras lenguas.
- Riesgo de alucinación de elementos: si el objetivo no está presente, la cabeza predice presencia y confianza, pero no se documenta el comportamiento en pantallas ambiguas o con elementos solapados.
- Licencia `manina-research-1.0`: es una licencia propia de investigación; conviene revisar el archivo `LICENSE` antes de cualquier uso comercial, ya que las condiciones exactas no se detallan en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a capturas de baja resolución, temas oscuros o interfaces no vistas.
- No se especifican requisitos de VRAM ni compatibilidad con motores de inferencia de alto rendimiento, lo que dificulta planificar despliegues en producción.
- El modelo base Qwen3.5-4B puede arrastrar sesgos propios; no se han publicado análisis específicos para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper (arXiv 2612.00985): https://arxiv.org/abs/2612.00985
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio del agente móvil (ESP32/iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- API comercial Manina Lite: https://manina.ai/
- Documentación de la API: https://manina.ai/docs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
