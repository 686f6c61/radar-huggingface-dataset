# bishoygaloaa/ViMoLa

## Resumen

ViMoLa es un modelo de generación de vídeo condicionada por lenguaje desarrollado por Bishoy Galoaa y Sarah Ostadabbas (Northeastern University), aceptado en WACV 2027. Su propuesta central es predecir tokens discretos de movimiento a partir de una instrucción textual e inyectarlos en un backbone de difusión de vídeo Wan 2.2 TI2V congelado, de modo que el modelo base no se reentrena y el control de movimiento se ejerce mediante adaptadores ligeros.

El problema que resuelve es concreto: los modelos image-to-video como Wan 2.2 tienden a producir vídeos casi estáticos cuando el prompt describe un movimiento global o de cámara que no está implícito en el primer fotograma. ViMoLa añade una señal de movimiento explícita derivada del texto, sin necesidad de trayectorias, puntos de control ni máscaras en inferencia.

Arquitectura: un VQ-VAE espacial de movimiento (tokenizer), un transformer texto-a-movimiento (t2m) y adaptadores zero-gated insertados en Wan 2.2 TI2V-5B. El repositorio de pesos ocupa 4.7 GB y se distribuye bajo licencia MIT, con la salvedad de que el modelo base Wan 2.2 conserva su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VQ-VAE espacial de movimiento + transformer texto-a-movimiento + adaptadores zero-gated sobre Wan 2.2 TI2V-5B (difusión) |
| Parametros totales | no disponible (repositorio de pesos de 4.7 GB; el backbone Wan 2.2 TI2V es de 5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (pesos y código ViMoLa); Wan 2.2 y los datasets conservan sus licencias |
| Formato de pesos | checkpoints PyTorch (.pt): tokenizer.pt, t2m.pt, adapters.pt; backbone en formato Diffusers |

## Arquitectura y entrenamiento

ViMoLa se compone de tres piezas. Primero, un VQ-VAE espacial que tokeniza campos de movimiento en un vocabulario discreto de tokens. Segundo, un transformer texto-a-movimiento que traduce la instrucción en lenguaje natural a una secuencia de esos tokens discretos. Tercero, adaptadores con compuerta inicializada a cero (zero-gated) que inyectan la información de movimiento en el backbone Wan 2.2 TI2V-5B, el cual permanece congelado durante el entrenamiento y la inferencia.

La innovación principal es el uso de tokens discretos de movimiento como interfaz entre texto y difusión de vídeo: en lugar de condicionar con trayectorias explícitas, el modelo aprende una representación compacta del movimiento que se puede predecir solo desde el texto. En inferencia no se requieren trayectorias ni anotaciones adicionales: basta con la imagen inicial y el prompt. La model card recomienda un valor de `--adapter_strength` de 0.1, lo que sugiere que la inyección de movimiento debe ser sutil para no degradar la fidelidad visual del backbone. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de vídeo image-to-video condicionada por texto sobre el backbone Wan 2.2 TI2V.
- Control de movimiento global derivado del lenguaje (por ejemplo, desplazamientos, acción de empujar, movimiento de cámara implícito en el prompt).
- Predicción de campos de movimiento a partir de texto mediante tokens discretos.
- Inyección de movimiento sin trayectorias en inferencia: solo prompt e imagen inicial.
- Integración con el ecosistema Diffusers y con los pesos oficiales de Wan 2.2 TI2V-5B-Diffusers.
- Ajuste de intensidad del efecto de movimiento mediante el parámetro `adapter_strength`.
- Idioma: únicamente inglés según los metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, audio ni visión más allá del primer fotograma de entrada.

## Casos de uso

- Prototipado de vídeo generativo con control de movimiento: un estudio puede partir de un fotograma y un prompt para obtener una animación con desplazamiento explícito, usando ViMoLa como capa sobre Wan 2.2 sin reentrenar el backbone.
- Investigación en representaciones discretas de movimiento: el tokenizer VQ-VAE y el transformer t2m sirven como base para experimentos sobre tokenización de movimiento y su alineación con lenguaje.
- Generación de clips para previsualización de guiones: a partir de un keyframe y una descripción de acción, generar un clip corto que muestre el movimiento descrito antes de producir el plano final.
- Animación de ilustraciones o fotografías con acción dirigida por texto: por ejemplo, animar una imagen fija con la instrucción de que un objeto se desplace, aprovechando que no hacen falta trayectorias manuales.
- Docencia y demostraciones de modelos de difusión de vídeo: el repositorio incluye scripts de descarga de pesos e inferencia (`scripts/infer.sh`), lo que facilita reproducir el ejemplo del teaser con una sola GPU.
- Comparación de métodos de control de movimiento: al ser un adaptador sobre un backbone congelado, permite aislar el efecto de la señal de movimiento frente a Wan 2.2 sin adaptadores con el mismo prompt y primer fotograma.
- Base para investigación en edición de vídeo: los campos de movimiento predichos pueden reutilizarse como señal auxiliar en pipelines de edición o retargeting, aunque esto requeriría trabajo adicional no documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente presenta una comparación cualitativa en el teaser (mismo prompt y primer fotograma: Wan 2.2 permanece casi estático frente a ViMoLa, que produce el movimiento de subida descrito en el texto), sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El backbone Wan 2.2 TI2V-5B es un modelo de difusión de 5B parámetros, por lo que se requiere una GPU con memoria suficiente para difusión de vídeo; el repositorio de ViMoLa añade 4.7 GB de checkpoints.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del backbone, se espera el uso de GPUs de centro de datos (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM.
- ¿Cabe en GPU de consumo? No confirmado en la documentación; depende de la VRAM del backbone Wan 2.2 TI2V-5B y de la resolución y duración del vídeo.
- Opciones de despliegue: scripts oficiales del repositorio (`scripts/download_weights.py`, `scripts/infer.sh`) sobre Diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Control de movimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViMoLa | Adaptador sobre difusión de vídeo | Backbone 5B + adaptadores (tamano no disponible) | no disponible | Tokens discretos de movimiento desde texto, sin trayectorias | MIT (ViMoLa); Wan 2.2 aparte | Hugging Face y GitHub |
| Wan 2.2 TI2V-5B | Difusión image-to-video | 5B | no disponible | Solo prompt e imagen; tendencia a movimiento estático según el teaser | Licencia propia de Wan | Hugging Face |
| Alternativas de image-to-video con control de movimiento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos cuantitativos que permitan comparar ViMoLa con otros métodos de control de movimiento (por ejemplo, enfoques basados en trayectorias) más allá del backbone Wan 2.2.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- El efecto de movimiento depende del parámetro `adapter_strength` (se recomienda 0.1); valores altos podrían degradar la calidad visual, aunque no se cuantifica.
- La evaluación presentada es cualitativa (un ejemplo en el teaser); no hay métricas de fidelidad, consistencia temporal ni alineación texto-movimiento publicadas en la información disponible.
- Riesgo de que el movimiento predicho no coincida con la física o la semántica esperada en escenas complejas; no se documentan análisis de fallos.
- La licencia MIT cubre los pesos y el código de ViMoLa, pero el uso comercial requiere revisar también la licencia de Wan 2.2 y de los datasets empleados.
- El modelo requiere descargar el backbone Wan 2.2 TI2V-5B-Diffusers por separado, lo que añade requisitos de almacenamiento y VRAM.
- Modelo de investigación con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan sesgos específicos; al ser un modelo de vídeo, puede reproducir sesgos presentes en los datos de entrenamiento del backbone y del tokenizer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bishoygaloaa/ViMoLa
- Paper (arXiv): https://arxiv.org/abs/2610.25595
- PDF del paper: https://arxiv.org/pdf/2610.25595
- Código en GitHub: https://github.com/ostadabbas/ViMoLa
- Modelo base Wan 2.2 TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Conferencia WACV 2027: https://wacv2027.thecvf.com/
