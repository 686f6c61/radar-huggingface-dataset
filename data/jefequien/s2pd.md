# jefequien/S2PD

## Resumen

S2PD (Serial-to-Parallel Diffusion) es un artefacto de investigación publicado por el autor jefequien en Hugging Face bajo el identificador `jefequien/S2PD`. No se trata de un modelo generativo de propósito general, sino de una colección de checkpoints y adaptadores LoRA entrenados para evaluar una propuesta metodológica de difusión aplicada a la generación de vídeo condicionada por imagen (pipeline `image-to-video`). El repositorio incluye pesos en formato safetensors organizados por variante de método (Bidirectional, cDF, BD y S2PD) y por conjunto de datos de evaluación.

La propuesta compara cuatro formulaciones de difusión sobre dos backbones: un DiT-B entrenado desde cero en espacio de píxeles y adaptadores LoRA sobre el backbone Wan-5B (Wan2.2-TI2V-5B-Diffusers). Los conjuntos de datos empleados son entornos sintéticos y deterministas (Conway, Chess, 2048, Fifteen Puzzle, Tetris, Snake, Rubik's Cube 3D, Double Pendulum, Three Body, Colliding Balls 2D/3D, Pong, Kubric MOVi-A y MOVi-C), lo que sitúa el trabajo en el terreno de la evaluación controlada de modelos de difusión para vídeo, no en el de la generación fotorrealista.

El interés actual del artefacto reside en que permite reproducir y auditar experimentalmente la comparativa Serial-to-Parallel frente a alternativas bidireccionales y de difusión causal, con pesos listos para usar y una licencia MIT permisiva. No se dispone de información sobre parámetros, contexto, idiomas ni benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT-B (Diffusion Transformer, variante base) en espacio de píxeles; adaptadores LoRA sobre Wan2.2-TI2V-5B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vídeo, sin interfaz de texto libre documentada) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de artefactos. La primera, `dit-b-pixel`, agrupa modelos Diffusion Transformer de tamaño base entrenados desde cero directamente en espacio de píxeles, sin autoencoder latente, sobre dominios sintéticos de dinámica conocida (juegos de tablero, puzzles, sistemas físicos como el péndulo doble o el problema de tres cuerpos). La segunda, `wan-5b-lora`, contiene adaptadores LoRA que requieren el backbone Wan2.2-TI2V-5B-Diffusers, orientados a los conjuntos Kubric MOVi-A y MOVi-C.

Cada conjunto de datos se entrena bajo cuatro variantes metodológicas: Bidirectional (BI), cDF, BD y S2PD (Serial-to-Parallel Diffusion). La model card no detalla el número de tokens de entrenamiento, la composición exacta de los datasets, ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias; tampoco describe innovaciones como decodificación especulativa o atención lineal. La información disponible se limita a la estructura de checkpoints y a los enlaces a la página del proyecto y al repositorio de código, donde presumiblemente se documenta el método.

## Capacidades

- Generación de vídeo condicionada por imagen (image-to-video) en dominios sintéticos y controlados.
- Modelado de dinámicas deterministas: juegos de tablero (Chess, 2048, Tetris, Snake, Pong), puzzles (Fifteen Puzzle, Rubik's Cube 3D) y sistemas físicos (Double Pendulum, Three Body, Colliding Balls 2D/3D).
- Evaluación comparativa de formulaciones de difusión: los cuatro checkpoints por dataset permiten contrastar Bidirectional, cDF, BD y S2PD bajo idénticas condiciones.
- Adaptación mediante LoRA sobre un backbone preentrenado de 5B (Wan2.2-TI2V-5B) para escenas tipo Kubric MOVi.
- Entrenamiento en espacio de píxeles con DiT-B, lo que facilita el análisis de la difusión sin la intermediación de un VAE.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos académicos: los checkpoints por método y dataset permiten replicar la comparativa Serial-to-Parallel frente a difusión bidireccional y causal sin reentrenar, usando el código del repositorio y los pesos safetensors publicados.
- Investigación en difusión para vídeo: el DiT-B en espacio de píxeles sirve como banco de pruebas de bajo coste para estudiar schedules de ruido, orden de denoising y consistencia temporal en secuencias cortas.
- Evaluación de métodos de difusión causal: los checkpoints cDF y BD permiten medir el impacto de la causalidad en la calidad de predicción sobre dinámicas deterministas como el péndulo doble o el problema de tres cuerpos.
- Estudio de adaptación LoRA sobre backbones de vídeo: los adaptadores Wan-5B sobre Kubric MOVi-A y MOVi-C permiten analizar cuánto conocimiento de un modelo preentrenado de 5B se transfiere a dominios sintéticos con pocos parámetros adicionales.
- Docencia y divulgación: la colección de dominios (ajedrez, Tetris, Rubik's Cube) hace tangible el comportamiento de distintos esquemas de difusión ante secuencias con reglas explícitas.
- Validación de pipelines de evaluación: el etiquetado por dataset y método facilita la integración en arneses automatizados de comparación de modelos de vídeo, con licencia MIT para uso interno y comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enumera los checkpoints por método y dataset, sin tablas de métricas (FVD, PSNR, SSIM u otras) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (109,2 GB) incluye todos los checkpoints de las dos familias; cada checkpoint individual es sustancialmente menor, pero no se especifica su tamaño.
- GPU recomendadas: no disponible. Para los adaptadores LoRA sobre Wan2.2-TI2V-5B se requiere cargar el backbone de 5B, lo que en la práctica exige GPUs con memoria amplia (A100, H100 o equivalentes); no se confirma en la documentación.
- Viabilidad en GPU de consumo: no confirmada. El DiT-B en espacio de píxeles es presumiblemente más ligero que el backbone de 5B, pero no se aportan cifras de VRAM ni resoluciones.
- Opciones de despliegue: la librería declarada es `s2pd`, con integración con `diffusers` según los tags; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S2PD (este) | no disponible (DiT-B y LoRA sobre Wan-5B) | no disponible | Difusión para vídeo en dominios sintéticos, comparativa de 4 métodos | MIT | Hugging Face |
| Wan2.2-TI2V-5B | 5B | no disponible | Image-to-video de propósito general | no disponible en esta ficha | Hugging Face (Wan-AI) |
| Otros modelos image-to-video de propósito general | no disponible | no disponible | Generación fotorrealista | variable | no disponible |

La comparación directa con modelos de vídeo de propósito general no es homogénea: S2PD está orientado a evaluación metodológica sobre dominios sintéticos, mientras que los backbones como Wan2.2 apuntan a generación realista. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Los modelos están entrenados exclusivamente sobre dominios sintéticos y deterministas; no cabe esperar generalización a vídeo natural ni a escenas abiertas.
- No se documentan sesgos conocidos, pero la ausencia de datos reales implica un sesgo de dominio evidente hacia entornos de juego y físicas simples.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar transiciones plausibles pero físicamente incorrectas, especialmente en sistemas caóticos como Three Body.
- No se especifican limitaciones de contexto, resolución, número de frames ni duración de los vídeos generados.
- La licencia MIT permite uso comercial, pero los adaptadores LoRA dependen del backbone Wan2.2-TI2V-5B, cuyos términos de licencia deben verificarse por separado antes de un despliegue comercial.
- El repositorio es de gran tamaño (109,2 GB) y contiene múltiples checkpoints; conviene descargar solo las variantes necesarias.
- Ausencia de benchmarks publicados en la información disponible: no es posible validar afirmaciones de rendimiento sin ejecutar los experimentos.
- El número de descargas (0) y la fecha de creación sugieren un artefacto de investigación reciente y poco contrastado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jefequien/S2PD
- Página del proyecto: https://jefequien.github.io/S2PD/
- Código: https://github.com/jefequien/S2PD
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Referencia arXiv citada en los tags: arxiv:2610.06847
