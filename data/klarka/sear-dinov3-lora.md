# Klarka/SEAR-DINOv3-LoRA

## Resumen

SEAR-DINOv3-LoRA es un adaptador LoRA para el codificador de regiones del sistema SEAR-VLM (*Semantic Embedding for Any Region Learned with Structured MLLM Annotations*), desarrollado por Klarka Janouskova y colaboradores (VRG, Universidad Tecnica Checa en Praga). Su funcion es convertir cualquier region de una imagen —definida por una mascara booleana o una caja delimitadora— en un embedding semantico comparable con embeddings de texto, lo que permite reconocimiento de regiones en vocabulario abierto (*open-vocabulary*) sin reentrenar el modelo para nuevas clases.

El modelo parte del backbone congelado DINOv3 ViT-L/16 junto con la cabeza de vision y el codificador de texto de dino.txt (Meta), y sobre ellos aprende adaptadores LoRA de rango 16 y alpha 32 en las proyecciones de atencion de los 24 bloques del backbone y en partes de la cabeza dino.txt. El repositorio solo almacena los 15,20 millones de parametros aprendidos (143 tensores, 0,1 GB), no el modelo base, que se descarga de su fuente original y esta sujeto a acceso restringido.

Es relevante porque propone una arquitectura de codificacion de regiones eficiente: la imagen se codifica una sola vez y los tokens de patch en cache se agrupan (*pool*) segun la consulta, evitando recodificar la imagen por cada region. El checkpoint liberado corresponde al paso de entrenamiento 33.167 y alcanza un micro top-1 de 43,27 en el subconjunto de 5.000 imagenes de LVIS v1 val.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT-L/16 (DINOv3) con cabeza de vision y codificador de texto dino.txt; adaptadores LoRA sobre atencion |
| Parametros totales | 15,20 M aprendidos (143 tensores); el backbone base congelado no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no hay contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el codificador de texto es de dino.txt; no se documentan idiomas) |
| Licencia | DINOv3 License (licencia "other", heredada de los pesos base de Meta) |
| Formato de pesos | safetensors (`sear_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un backbone de vision transformer ViT-L/16 de DINOv3, cargado mediante la entrada `torch.hub` `dinov3_vitl16_dinotxt_tet1280d20h24l` de `facebookresearch/dinov3`. Esa entrada carga el backbone `dinov3_vitl16_pretrain_lvd1689m-8aa4cbdd.pth` y la cabeza de vision y el codificador de texto de dino.txt (`dinov3_vitl16_dinotxt_vision_head_and_text_encoder-a442d8f5.pth`). Los adaptadores LoRA (rango 16, alpha 32) se aplican a las proyecciones de atencion de los 24 bloques del backbone, al primer bloque de la cabeza dino.txt, al ultimo bloque de la cabeza, al layernorm final de la cabeza y a la escala de logits. El codificador de texto permanece congelado.

El entrenamiento se realizo sobre las anotaciones estructuradas region-texto del dataset STRAP (`vrg-prague/STRAP`), con la receta `conf/finetune/aaai_s1_qwen_dino_loraall_hn.yaml` del repositorio SEAR-VLM. El checkpoint liberado es el seleccionado sobre el conjunto de desarrollo, en el paso 33.167. La innovacion principal es el mecanismo de codificacion de regiones: se codifica la imagen una vez, se cachean los tokens de patch y se agrupan (*pool*) sobre la mascara o caja de consulta para producir un embedding que se compara por similitud con embeddings de texto. El repositorio incluye `config.yaml` con la receta y `sear_release.json` con huellas de los pesos base congelados para verificar su integridad al cargar.

## Capacidades

- Clasificacion de imagenes zero-shot a nivel de region (no solo de imagen completa).
- Reconocimiento de regiones en vocabulario abierto: las clases se definen mediante texto en tiempo de inferencia, sin reentrenar.
- Codificacion de regiones mediante cajas delimitadoras (`encode_boxes`) o mascaras booleanas (`encode_masks`).
- Codificacion de imagen completa (`encode_image`) con reutilizacion de tokens de patch en cache.
- Comparacion region-texto mediante logits y `argmax` para asignar la etiqueta mas probable.
- Integracion en el pipeline de evaluacion de SEAR-VLM (por ejemplo, el benchmark LVIS de reconocimiento de regiones).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: es un modelo de embedding vision-lenguaje.

## Casos de uso

- Etiquetado denso de imagenes en produccion: dado un detector de objetos que devuelve cajas, SEAR-DINOv3-LoRA convierte cada caja en un embedding y lo compara con una lista de etiquetas textuales, permitiendo anadir o cambiar clases sin reentrenar el modelo.
- Segmentacion guiada por texto: combinando mascaras propuestas (por ejemplo, de un segmentador generico) con `encode_masks`, se asignan etiquetas open-vocabulary a cada region para construir mapas semanticos.
- Indexado y busqueda visual a nivel de region: se codifican regiones de un catalogo de imagenes y se almacenan sus embeddings para recuperar regiones concretas a partir de consultas textuales.
- Analisis de imagenes medicas o industriales con taxonomias cambiantes: al definir las clases en texto, el equipo puede incorporar nuevas categorias de defectos o hallazgos sin reentrenar el adaptador.
- Anotacion asistida en herramientas de etiquetado: el modelo propone etiquetas para cajas o mascaras dibujadas por un anotador humano, acelerando la revision y reduciendo el coste de anotacion.
- Evaluacion comparativa de codificadores de regiones: el checkpoint se integra en `scripts/eval/dense_bench.py` para reproducir el benchmark LVIS y comparar variantes del sistema SEAR.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imagenes, 1.203 clases) | Micro top-1 de reconocimiento de regiones (mascaras GT, readout `region_pool`) | 43,27 |

El autor indica que el checkpoint completo de entrenamiento obtiene el mismo 43,27 en las mismas condiciones. No se han publicado en la informacion disponible resultados de otros benchmarks ni comparativas numericas con modelos alternativos.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB (solo los adaptadores LoRA); el backbone DINOv3 ViT-L/16 y la cabeza dino.txt se descargan aparte y dominan el consumo de memoria.
- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un ViT-L/16 con cabeza de texto, se espera un consumo en el orden de varios GB en precision nativa, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El ejemplo de uso emplea `device="cuda"`.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: la libreria `sear-vlm` del repositorio `klarajanouskova/SEAR-VLM`, con `SEAR.from_pretrained("hf://Klarka/SEAR-DINOv3-LoRA", device="cuda")`; tambien se puede descargar con `hf download` para el pipeline de evaluacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a un codificador de regiones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAR-DINOv3-LoRA | 15,20 M aprendidos (LoRA sobre ViT-L/16) | No aplica | 43,27 micro top-1 en LVIS v1 val (5.000 imagenes) | DINOv3 License | Hugging Face, requiere aceptar la licencia del backbone |
| DINOv3 ViT-L/16 (base) | No disponible en el repo | No aplica | No disponible | DINOv3 License | Hugging Face, acceso restringido |
| dino.txt (cabeza y codificador de texto) | No disponible | No aplica | No disponible | DINOv3 License | Incluido en el repositorio DINOv3 |

No se dispone de datos numericos de otros codificadores de regiones open-vocabulary en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia DINOv3 License: restringe algunos usos; hay que leerla antes de usar o redistribuir los pesos. El modelo base no se incluye y tiene su propia licencia.
- Los pesos del backbone DINOv3 estan restringidos (*gated*): es necesario aceptar la licencia de Meta en la pagina del backbone o a traves del repositorio DINOv3 antes de cargarlo.
- El modelo no genera texto ni razona: solo produce embeddings de region e imagen; no sirve para tareas generativas.
- El reconocimiento de regiones depende de la calidad de las cajas o mascaras de entrada; no se documentan umbrales ni comportamiento ante regiones ambiguas.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica al no ser generativo).
- No se especifican idiomas soportados por el codificador de texto.
- El checkpoint liberado corresponde al paso 33.167 seleccionado en desarrollo; el rendimiento en dominios distintos de STRAP/LVIS no esta documentado.
- Requiere ejecutar desde un checkout del repositorio SEAR-VLM con sus dependencias y la libreria `sear-vlm`; no es un modelo autonomo de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Klarka/SEAR-DINOv3-LoRA
- Paper (arXiv:2612.35003): https://arxiv.org/abs/2612.35003
- Codigo: https://github.com/klarajanouskova/SEAR-VLM
- Pagina del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Backbone en Hugging Face: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Receta de entrenamiento: https://github.com/klarajanouskova/SEAR-VLM/blob/main/conf/finetune/aaai_s1_qwen_dino_loraall_hn.yaml
