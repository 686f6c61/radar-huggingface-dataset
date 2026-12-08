# Alissonerdx/SuperSAM

## Resumen

SuperSAM es un sistema de segmentación de imágenes y vídeo que combina un modelo de visión-lenguaje (Molmo-3 4B) con un modelo de segmentación (SAM 3.1) mediante un mecanismo denominado "Plato's Key". En lugar de encadenar ambos modelos mediante generación de texto o puntos de coordenadas, SuperSAM proyecta los estados internos de Molmo-3 en la capa 28 directamente sobre SAM 3.1 en un único forward pass, sin generación de texto intermedia. El resultado es un pipeline que acepta prompts en lenguaje natural multilingüe y devuelve máscaras de segmentación de alta precisión.

El modelo está desarrollado por el usuario Alissonerdx (repositorio asociado a alisson-anjos) y se distribuye a través de Hugging Face. La relevancia principal reside en que habilita segmentación guiada por lenguaje natural en seis idiomas (inglés, portugués, español, francés, alemán y japonés) sobre SAM 3.1, que de forma nativa no soporta estos prompts, además de permitir segmentación por imagen de referencia externa (Re-ID) en escenas con múltiples personas u objetos, incluyendo cortes de cámara en vídeo.

El repositorio ocupa 31 GB e incluye los pesos del "Plato's Key" (~85 MB), los donantes de Molmo-3 4B en bf16 e int8, y los pesos unificados. El sistema se puede usar como librería Python/PyTorch o como nodo personalizado de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Molmo-3 4B (VLM) + proyección Plato's Key + SAM 3.1 (segmentación) |
| Parametros totales | no disponible (Molmo-3 4B + SAM 3.1; el key añadido pesa ~85 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 e int8 (convrot) para los pesos de Molmo-3 |
| Idiomas soportados | EN, PT, ES, FR, DE, JA (prompts de segmentación) |
| Licencia | Apache 2.0 (código, Plato's Key y bridge); SAM 3.1 sujeto a SAM License de Meta |
| Formato de pesos | safetensors |
| Tamano del repositorio | 31.0 GB |

## Arquitectura y entrenamiento

SuperSAM no es un modelo único entrenado desde cero, sino un sistema de acoplamiento entre dos modelos preentrenados. Molmo-3 4B (de AllenAI, licencia Apache 2.0) actúa como codificador de la intención del prompt en lenguaje natural; sus estados internos de la capa 28 se proyectan mediante "Plato's Key" (un adaptador ligero de ~85 MB que incluye LoRA y un componente denominado Molmo3InstanceBridge) directamente sobre el espacio de SAM 3.1 Multiplex (de Meta). Todo el proceso ocurre en un único forward pass, sin llamadas a `molmo.generate()` ni encadenamiento de puntos (x, y).

El entrenamiento del key se realiza con la herramienta LatentFlow, también del mismo autor, que permite entrenar un key especializado (~85 MB) para un dominio concreto (imagen médica, inspección industrial, productos de comercio electrónico, personajes personalizados) en una única GPU de consumo en minutos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Segmentación de imágenes y vídeo guiada por prompt en lenguaje natural.
- Prompts multilingües nativos: inglés, portugués, español, francés, alemán y japonés (conceptos como "homem de jaqueta amarela", "óculos", "xícara", "frasco", "顔").
- Segmentación por imagen de referencia externa (Re-ID): aislar una persona u objeto concreto en escenas con múltiples personas, incluso con cambios de ropa, reflejos en cristal o cortes de cámara en vídeo.
- Razonamiento visual sobre color y atributos (por ejemplo, seleccionar "la persona con camiseta roja").
- Procesamiento de vídeo por lotes (acepta batches de fotogramas).
- Salidas: máscara, imagen superpuesta (overlay) y mapa de atención de la capa 28.
- Integración como nodo de ComfyUI (Loader y Segment) y como librería Python (`SuperSAMPipeline`).
- Entrenamiento de keys especializados por dominio mediante LatentFlow.

## Casos de uso

- **Edición de vídeo y postproducción:** aislar a una persona concreta a lo largo de un clip con cortes de cámara duros, usando una imagen de referencia; el sistema mantiene la identidad entre planos (Re-ID con score 0.91 reportado).
- **Comercio electrónico:** segmentar un producto exacto (botella, frasco, taza) en fotos de catálogo con varios objetos similares, usando prompts como "frasco" o "xícara" y una imagen de referencia del producto.
- **Atención al cliente visual / búsqueda por imagen:** permitir que un usuario describa en su idioma ("la taza junto al jarrón") y obtener la máscara del objeto para recortes o búsquedas.
- **Automatización de flujos en ComfyUI:** integrar los nodos SuperSAM en pipelines de generación o edición de imagen para enmascarar regiones antes de aplicar inpainting o composición.
- **Vigilancia y análisis de multitudes:** aislar a una persona concreta en una escena con un grupo de tres o cuatro personas, filtrando por referencia visual.
- **Entrenamiento de modelos especializados:** usar LatentFlow para crear un key de ~85 MB adaptado a imagen médica o inspección industrial en una GPU de consumo, sin reentrenar los modelos base.
- **Investigación en acoplamiento de modelos:** estudiar la comunicación entre estados internos de un VLM y un modelo de segmentación como alternativa al encadenamiento por texto.

## Benchmarks y rendimiento

Los datos disponibles son benchmarks visuales cualitativos publicados por el autor, no benchmarks estándar (MMLU, HumanEval, etc.):

| Escenario | Comparación | Resultado reportado |
|---|---|---|
| Vídeo de grupo de 3 personas | SAM 3.1 solo texto (det=3, 119 ms) vs SuperSAM PT "pessoa" + Ref (det=1, 245 ms) | 120/120 fotogramas (100%), avg_score 0.973 |
| Taza sobre mesa reflectante | SAM 3.1 solo texto (det=4, engañado por reflejo y jarrón) vs SuperSAM PT "xícara" + Ref (det=1, 267 ms) | Aísla solo la taza real; det=0 cuando la taza sale de escena |
| Par de botellas cosméticas | SAM 3.1 solo texto (det=2) vs SuperSAM PT "frasco" + Ref (det=1, 277 ms) | 96.7% de tasa de detección, avg_score 0.863 |
| Grupo de 4 personas + Re-ID en vídeo | Imagen de referencia externa (0 puntos, 0 generate()) | 5/5 aislamientos det=1 pixel-perfect; Re-ID entre cortes con score 0.91 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; requiere cargar Molmo-3 4B (en bf16 o int8) más SAM 3.1 Multiplex, por lo que se necesita una GPU con memoria suficiente para ambos modelos (orientativamente 16-24 GB en función de la cuantización, dato no confirmado en la información).
- GPU recomendadas: no especificadas; el autor menciona que el entrenamiento de un key con LatentFlow cabe en una "single consumer GPU".
- Cabe en GPU de consumo: sí para el entrenamiento del key (~85 MB); para inferencia completa depende de la VRAM disponible para Molmo-3 4B + SAM 3.1.
- Opciones de despliegue: librería Python/PyTorch (`from supersam import SuperSAMPipeline`), nodos personalizados de ComfyUI (carpeta `ComfyUI/custom_nodes/SuperSAM`, checkpoints en `models/checkpoints/`), plantillas de entrenamiento LatentFlow.
- Latencia reportada: entre 245 ms y 277 ms por fotograma en los escenarios de benchmark (con `det=1`), frente a 119 ms de SAM 3.1 solo texto.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperSAM | VLM + segmentación acoplados | Molmo-3 4B + SAM 3.1 | no disponible | Apache 2.0 + SAM License | Hugging Face, ComfyUI, pip |
| SAM 3.1 (facebook/sam3.1) | Segmentación | no disponible | no disponible | SAM License | Hugging Face |
| Molmo-3 4B (allenai/Molmo3-4B) | VLM | 4B | no disponible | Apache 2.0 | Hugging Face |
| SAM 2 / SAM (versiones previas) | Segmentación | no disponible | no disponible | Apache 2.0 / SAM License | Hugging Face |

La comparativa se limita a los modelos base citados por el autor; no se dispone de datos de otros sistemas equivalentes de segmentación guiada por lenguaje con Re-ID para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- No se han publicado evaluaciones en benchmarks estándar ni comparaciones independientes; los resultados provienen de showcases del propio autor.
- La licencia del componente SAM 3.1 es la SAM License de Meta, con posibles restricciones para uso comercial; debe revisarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- Depende de dos modelos externos (Molmo-3 4B y SAM 3.1) cuyas versiones y disponibilidad pueden cambiar.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser segmentación, el riesgo principal es falsos positivos o máscaras incorrectas en escenas ambiguas.
- El rendimiento en dominios no cubiertos por el key universal puede degradarse; el autor recomienda entrenar un key específico con LatentFlow.
- No se especifican límites de longitud de contexto ni de resolución de imagen/vídeo.
- La información sobre requisitos de hardware y latencia es parcial y basada en los benchmarks del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alissonerdx/SuperSAM
- Repositorio LatentFlow: https://github.com/alisson-anjos/LatentFlow
- Repositorio SuperSAM: https://github.com/alisson-anjos/SuperSAM
- Molmo-3 4B: https://huggingface.co/allenai/Molmo3-4B
- SAM 3.1 Multiplex: https://huggingface.co/facebook/sam3.1
