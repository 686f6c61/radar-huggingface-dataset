# miniFranka/agentic-wam-pretrain-yamego3k-soup-e1

## Resumen

AW-0 (Agentic World Action Models) es un checkpoint preentrenado de un modelo tri-modal de tipo world-action model orientado a robótica, desarrollado por el autor miniFranka y publicado junto al artículo arXiv:2610.30136. El modelo combina tres modalidades en un único proceso de difusión conjunta: vídeo futuro, código ejecutable y acciones motoras. No es un modelo de lenguaje al uso, sino una base para políticas robóticas que razonan generando código y predicen la evolución visual del entorno antes de actuar.

La arquitectura se apoya en una Mixture-of-Transformers con auto-atención conjunta por capa, que acopla un experto de vídeo basado en Cosmos-Predict2.5-2B (con VAE de Wan2.2), un experto de código con cuerpo SDAR-1.7B y una cabeza de acción de difusión. La observación visual se codifica mediante una torre de visión Qwen3-VL-2B congelada con un merger entrenable. El resultado es un modelo que consume instrucciones en lenguaje natural, observaciones visuales y propiocepción, y produce trayectorias de acción en un espacio unificado de 64 dimensiones.

Su relevancia radica en el enfoque "code-as-policy": el modelo genera código intermedio que actúa como representación de razonamiento, co-difundido con el vídeo futuro y las acciones. Este checkpoint es el punto de partida de todas las recetas de post-entrenamiento del repositorio agentic-wam, tanto para robots reales (brazos bimanuales YAM) como para simulación (RoboTwin).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers tri-modal (vídeo + código + acción) con auto-atención conjunta por capa; todos los expertos 28 capas × 16 cabezas × 128 |
| Parametros totales | no disponible (repo de 10.0 GB; componentes: vídeo 2B, código 1.7B, visión 2B) |
| Parametros activos | no disponible (no es MoE en el sentido clásico, sino Mixture-of-Transformers con expertos acoplados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en .pt, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (instrucciones vía encoder Cosmos-Reason1-7B) |
| Licencia | BSD 2-Clause (componentes públicos mantienen sus propias licencias) |
| Formato de pesos | PyTorch (.pt, diccionario con `model` state_dict y `step`) |
| Espacio de accion | 64 dimensiones (espacio unificado) |
| Tag de pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un World-Action Model tri-modal que difunde de forma conjunta tres flujos: tokens de vídeo futuro, tokens de código y acciones continuas. El experto de vídeo se basa en Cosmos-Predict2.5-2B con el VAE de Wan2.2; el experto de código usa el cuerpo de SDAR-1.7B, con el código co-difundido junto al vídeo y la acción; y la cabeza de acción es un cabezal de difusión. La observación se procesa mediante una torre de visión Qwen3-VL-2B congelada con un merger entrenable, y existe además un encoder de propiocepción. Todos los expertos están acoplados mediante una Mixture-of-Transformers con auto-atención conjunta por capa, lo que permite el intercambio de información entre modalidades en cada nivel.

El entrenamiento usó una mezcla de dos fuentes de datos: "yam" (brazos robóticos bimanuales con pinzas paralelas y 3 cámaras) y "ego" (vídeo egocéntrico de manos humanas), ambas en el espacio de acción unificado de 64 dimensiones con etiquetas de código por fotograma. La receta es `pretrain_magic_soup.yaml` del repositorio agentic-wam, con una época, 115.213 pasos de optimizador, batch de 6 por GPU con acumulación de gradiente de 9, learning rate 1e-4 con decaimiento coseno y precisión bf16. El checkpoint no incluye los componentes públicos congelados (VAE de Wan2.2, encoder de instrucciones Cosmos-Reason1-7B, cuerpo SDAR-1.7B y torre Qwen3-VL-2B), que se cargan desde sus releases originales.

## Capacidades

- Generación conjunta de vídeo futuro, código y acciones en un único proceso de difusión.
- Políticas robóticas "code-as-policy": el modelo produce código intermedio como representación de razonamiento antes de la acción.
- Razonamiento multimodal visión-lenguaje-acción: procesa instrucciones en lenguaje natural, observaciones visuales de 3 cámaras y propiocepción.
- Predicción de mundo: anticipa la evolución visual del entorno (world model) para planificar.
- Control bimanual de brazos robóticos con pinzas paralelas (datos YAM).
- Aprendizaje de vídeo egocéntrico humano (datos ego), útil para transferencia desde demostraciones humanas.
- Espacio de acción unificado de 64 dimensiones que permite mezclar fuentes heterogéneas.
- Soporte de post-entrenamiento para robots reales y simulación (RoboTwin).
- No disponible: soporte de tool calling genérico, agentes multi-paso de texto, capacidades multilingües o modo thinking al uso.

## Casos de uso

- Post-entrenamiento en robots bimanuales YAM: el checkpoint se carga como `foundation_ckpt` y se ajusta con un dataset propio de brazos YAM, aprovechando el espacio de acción de 64 dimensiones ya alineado con la morfología.
- Manipulación robótica en simulación RoboTwin: las recetas de `docs/ROBOTWIN.md` permiten evaluar políticas derivadas del checkpoint antes de transferirlas a hardware real.
- Investigación en world models para robótica: el modelo permite estudiar la coherencia entre la predicción de vídeo futuro y la acción generada, comparando modalidades en un mismo proceso de difusión.
- Aprendizaje desde vídeo egocéntrico humano: la mezcla "ego" permite investigar transferencia de habilidades desde demostraciones de manos humanas a pinzas paralelas.
- Generación de código como política: útil para estudiar representaciones intermedias ejecutables que hagan las políticas más interpretables y depurables.
- Base para ablaciones de arquitectura: al ser un checkpoint preentrenado con configuración documentada (`config.yaml`), sirve como punto de partida para experimentos sobre acoplamiento de expertos y atención conjunta.
- Prototipado de políticas multi-cámara: el uso de 3 cámaras en los datos YAM lo hace adecuado para escenarios que requieren percepción multivista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo pesa 10.0 GB en `.pt`; sumando los componentes congelados (VAE Wan2.2, encoder Cosmos-Reason1-7B, SDAR-1.7B, Qwen3-VL-2B) el consumo es sustancialmente mayor y no está cuantificado en la información.
- GPU recomendadas: no disponible. Por el tamaño de los componentes (varios modelos de 1.7B a 7B acoplados) se requiere GPU de datacenter; no se documenta compatibilidad con consumer.
- ¿Cabe en GPU consumer?: no disponible; improbable sin cuantización, que no está publicada.
- Opciones de despliegue: exclusivamente mediante el repositorio agentic-wam (librería `agenticwam`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros world-action models o VLA. Se indica "no disponible".

## Limitaciones y advertencias

- El checkpoint es solo un punto de partida de preentrenamiento; no es un modelo listo para producción sin post-entrenamiento específico de la tarea y morfología.
- No incluye los componentes públicos congelados: requiere descargar por separado Wan2.2 VAE, Cosmos-Reason1-7B, SDAR-1.7B y Qwen3-VL-2B, cada uno con su propia licencia.
- La licencia BSD 2-Clause del checkpoint no cubre los componentes de terceros, que mantienen sus términos originales; revisar cada licencia antes de uso comercial.
- Idiomas soportados no documentados; las instrucciones dependen del encoder Cosmos-Reason1-7B.
- No hay información sobre sesgos, tasas de alucinación ni robustez fuera de la distribución de entrenamiento (YAM y vídeo egocéntrico).
- Longitud de contexto y límites de secuencia no documentados.
- Formato de pesos únicamente `.pt`; sin versiones cuantizadas ni GGUF, lo que limita el despliegue en hardware modesto.
- Sin benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- Proyecto con pocas descargas (69) y pocos likes (8); madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miniFranka/agentic-wam-pretrain-yamego3k-soup-e1
- Paper (arXiv:2610.30136): https://huggingface.co/papers/2610.30136
- Página del proyecto: https://agentic-wam.github.io/
- Repositorio de código: https://github.com/ZhuoyangLiu2005/agentic-wam
- VAE Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Encoder de instrucciones Cosmos-Reason1-7B: https://huggingface.co/nvidia/Cosmos-Reason1-7B
- Cuerpo del experto de código SDAR-1.7B: https://huggingface.co/JetLM/SDAR-1.7B-Chat
- Torre de visión Qwen3-VL-2B: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
