# gatheluck/dinov3-7b-lvis-v1-probes

## Resumen

DINOv3-7B LVIS v1 probes es un conjunto de cabeceras de segmentación de instancias entrenadas sobre el backbone congelado DINOv3 ViT-7B/16 de Meta. Lo publica el usuario gatheluck como material complementario de su informe "Vision Model Baselines", en concreto de la figura 5, donde se evalúan dos protocolos de entrenamiento (linear probe y attentive probe) sobre el conjunto de validación de LVIS v1. No es un modelo generativo ni un detector listo para usar: son únicamente los pesos entrenados de las cabeceras (FPN, RPN y cabezas de caja y máscara, más un adaptador de atención en el protocolo AP) que deben ensamblarse con el backbone original para reconstruir un detector Mask R-CNN.

El interés práctico es acotado pero claro: sirve como referencia reproducible para medir hasta qué punto las representaciones congeladas de un ViT de 7.000 millones de parámetros son útiles en segmentación de instancias de vocabulario abierto sobre LVIS (1.203 categorías de primer plano). Los resultados son modestos (Mask AP de 6,08 con LP y 6,55 con AP), lo que refleja la dificultad del benchmark con backbone congelado y sin ajuste fino del encoder.

El repositorio ocupa 0,3 GB y contiene exclusivamente los tensores de las cabeceras en safetensors, junto con un fichero de configuración que describe nombres de parámetros, formas, resultados de validación y sumas de comprobación. La licencia es la DINOv3 License de Meta, no una licencia de código abierto estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN (FPN + RPN + cabezas de caja y mascara) sobre backbone ViT-7B/16 congelado; el protocolo AP anade un adaptador de atencion |
| Parametros totales | no disponible (solo se distribuyen las cabeceras entrenadas; el backbone DINOv3 ViT-7B/16 se obtiene por separado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (`lp-seed-0.safetensors`, `ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El sistema completo es un Mask R-CNN de la evaluacion extendida de Vision Model Baselines, con el encoder DINOv3 ViT-7B/16 fijado en la revision `b80367753773648a6793235ab9c65cdbb029506f`. Sobre las caracteristicas del backbone se montan una feature pyramid network, una region proposal network y cabezas de clasificacion, regresion de caja y mascara. El protocolo LP entrena FPN, RPN y las cabezas; el protocolo AP entrena ademas un adaptador de atencion. En ningun caso se actualiza el backbone.

Cada probe se entreno con semilla 0 durante 12 epocas y se evaluo con la API oficial de LVIS sobre las 19.809 imagenes de validacion, con un limite de 300 detecciones por imagen. Las etiquetas de primer plano son las 1.203 categorias de LVIS ordenadas por ID oficial creciente, reservando la etiqueta 0 para el fondo. El autor verifico que los tensores exportados reproducen byte a byte cajas, etiquetas, puntuaciones y mascaras del checkpoint completo original en tres imagenes de validacion; los AP reportados provienen de las ejecuciones completas originales, no de la reexportacion.

## Capacidades

- Segmentacion de instancias sobre las 1.203 categorias de primer plano de LVIS v1, con salida de cajas, etiquetas, puntuaciones de confianza y mascaras.
- Extraccion de caracteristicas visuales mediante el backbone DINOv3 ViT-7B/16 subyacente (no incluido en el repositorio).
- Evaluacion reproducible de protocolos linear probe y attentive probe sobre un encoder congelado.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision-lenguaje, audio ni ninguna modalidad distinta de la imagen.

## Casos de uso

- Investigacion en representaciones congeladas: usar las cabeceras como linea base para medir la calidad de features de DINOv3 ViT-7B/16 en segmentacion de instancias frente a otros encoders, manteniendo el backbone fijo.
- Reproduccion de resultados: reconstruir el detector Mask R-CNN con la revision exacta del backbone y cargar `lp-seed-0.safetensors` o `ap-seed-0.safetensors` para verificar los AP publicados en la figura 5 del informe.
- Estudio de protocolos de adaptacion: comparar directamente LP (Mask AP 6,08) y AP (Mask AP 6,55) para cuantificar la ganancia de anadir un adaptador de atencion sobre un backbone congelado de gran tamano.
- Prototipado de segmentacion de vocabulario amplio: emplear el detector como punto de partida en entornos de investigacion donde se necesite segmentar objetos de las 1.203 categorias de LVIS, asumiendo la precision limitada.
- Analisis de errores en LVIS: inspeccionar las mascaras y puntuaciones producidas para estudiar que categorias fallan mas con representaciones congeladas y hasta 300 detecciones por imagen.
- Referencia para destilacion o inicializacion: usar las cabeceras entrenadas como inicializacion en experimentos posteriores de ajuste parcial del backbone, comparando contra el punto de partida congelado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion de LVIS v1 (19.809 imagenes, maximo 300 detecciones por imagen, API oficial de LVIS):

| Protocolo | Mask AP | Box AP | Checkpoint |
|---|---:|---:|---|
| LP (linear protocol) | 6,08 | 7,29 | `weights/lp-seed-0.safetensors` |
| AP (attentive protocol) | 6,55 | 8,17 | `weights/ap-seed-0.safetensors` |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni desgloses por categoria, area o escala.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El backbone ViT-7B/16 en precision completa requiere del orden de decenas de GB, pero no se aporta una cifra oficial.
- GPU recomendadas: no disponible. Por el tamano del backbone cabe esperar la necesidad de GPU de centro de datos (A100, H100) para ejecucion en fp16/bf16, sin confirmacion por parte del autor.
- Compatibilidad con GPU de consumo: no confirmada; un ViT de 7.000 millones de parametros dificilmente cabe en GPUs de consumo sin cuantizacion o descarga a CPU, y no se documentan opciones al respecto.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file` y `model.load_state_dict(tensors, strict=False)` sobre el detector Mask R-CNN ensamblado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores o cabeceras de segmentacion, ni resultados de terceros sobre LVIS v1 en condiciones equivalentes (backbone congelado, 12 epocas, semilla 0).

## Limitaciones y advertencias

- No es un modelo autonomo: solo contiene las cabeceras entrenadas. Sin el backbone DINOv3 en la revision exacta y sin el codigo del detector Mask R-CNN de la evaluacion extendida, los pesos no son utilizables.
- Precision baja en terminos absolutos: Mask AP de 6,08 y 6,55 sobre LVIS v1, insuficiente para la mayoria de aplicaciones en produccion.
- Entrenamiento limitado: 12 epocas con semilla 0 y backbone congelado; no se documenta variabilidad entre semillas ni ajuste fino del encoder.
- Cobertura restringida a las 1.203 categorias de LVIS v1; cualquier objeto fuera de ese vocabulario se etiquetara como fondo o se confundira con una clase cercana.
- Riesgo de falsos positivos y mascaras imprecisas inherente a un detector con AP bajo, agravado por el limite de 300 detecciones por imagen.
- Licencia DINOv3 License de Meta, no una licencia de codigo abierto permisiva: es necesario revisar el fichero LICENSE antes de cualquier uso comercial o redistribucion, y el uso del backbone DINOv3 se reconoce en NOTICE.
- Las imagenes de origen, las anotaciones de LVIS y el backbone no se distribuyen con el repositorio y deben obtenerse por separado, con sus propias condiciones de uso.
- No se documentan sesgos demograficos ni de otro tipo; al ser un modelo de vision entrenado sobre LVIS, hereda los sesgos de anotacion de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-lvis-v1-probes
- Backbone base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revision fija del backbone: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Informe Vision Model Baselines (figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Licencia DINOv3: fichero LICENSE del repositorio
- Aviso de atribucion: fichero NOTICE del repositorio
- Configuracion de la tarea: fichero task_config.json del repositorio
