# apozz/gnm-safetensors

## Resumen
`apozz/gnm-safetensors` es un repositorio de conversion no oficial de los modelos GNM Head v4.0 de Google, publicados originalmente en formato TFLite y reconvertidos a safetensors para su ejecucion en PyTorch puro. Incluye tres redes de prediccion (un modelo identidad-expresion-camara, y dos estimadores de landmarks faciales 2D en version pequena y grande) mas el modelo parametrico de cabeza `gnm_head_v4_0.npz`. El autor es apozz, y no existe afiliacion ni aval de Google.

El problema que resuelve es de interoperabilidad: los modelos de Google solo se distribuian en TFLite, lo que complica su integracion en pipelines PyTorch y en nodos personalizados de ComfyUI. Esta conversion expone los pesos en float32 dentro de ficheros safetensors y guarda el grafo de operadores y los metadatos originales como JSON en los metadatos del fichero, de modo que un cargador `state_dict` convencional no basta: hace falta el reproductor de grafo `tflite_graph.py` de ComfyUI-GNM.

Es relevante para desarrolladores que trabajan en reconstruccion facial 3D, ajuste de modelos morfables 3DMM y generacion de cabezas humanas dentro de ComfyUI, porque permite usar los modelos en un stack PyTorch sin depender del runtime TFLite. El repo ocupa 3.5 GB y no se ha reentrenado ningun peso.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Redes de prediccion de cabezas GNM v4.0 (grafos TFLite convertidos; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | No disponible (pesos en float32; tamanos de fichero: 1,87 GB, 1,59 GB, 33 MB y 54 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision/3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; la model card no declara idiomas y las etiquetas de idioma no aparecen) |
| Licencia | Apache 2.0 (Copyright Google LLC) |
| Formato de pesos | safetensors (pesos float32) para los tres modelos de prediccion; NPZ para `gnm_head_v4_0.npz` |

## Arquitectura y entrenamiento
El repositorio agrupa tres redes procedentes de `google/gmr-v4` y `google/glr-v4`, junto al modelo parametrico de `google/gnm-v4`:

- `gmr_head_v4_0.safetensors` (1,87 GB): recibe un recorte de cara y devuelve identidad, expresion, rotaciones articulares y traslacion. Conserva unicamente la firma `inference_with_camera_to_image`, que toma `color_image` y `camera_to_image`.
- `glr_head_small_v4_0.safetensors` (33 MB): estima 729 landmarks faciales 2D con varianzas.
- `glr_head_large_v4_0.safetensors` (1,59 GB): misma tarea con un modelo mayor y mas preciso, aproximadamente 12 veces mas lento en CPU.
- `gnm_head_v4_0.npz` (54 MB): modelo de cabeza parametrica que mapea parametros a malla; es una copia byte a byte del `v4_0/gnm_head.npz` original, solo renombrada.

No hay entrenamiento ni ajuste fino en esta publicacion: los pesos provienen de los modelos de Google y se mantienen en float32 como en los originales. La innovacion tecnica del repo es la conversion de formato y la preservacion del grafo: el grafo de operadores y el `metadata.json` de Google se almacenan como JSON en los metadatos de los safetensors bajo las claves `graph` y `model_metadata`. Para ejecutarlos hay que reproducir el grafo con operaciones de PyTorch mediante `tflite_graph.py` de ComfyUI-GNM. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO; el informe tecnico de referencia es arXiv:2607.23687.

## Capacidades
- Regresion de parametros de cabeza 3DMM a partir de una imagen: identidad, expresion, rotaciones articulares y traslacion (`gmr_head`).
- Estimacion de 729 landmarks faciales 2D con varianzas asociadas (`glr_head_small` y `glr_head_large`).
- Generacion de malla de cabeza humana a partir de parametros (`gnm_head_v4_0.npz`).
- Integracion en ComfyUI mediante el nodo personalizado ComfyUI-GNM, que descarga los modelos automaticamente.
- Ejecucion en PyTorch puro reproduciendo el grafo TFLite con operaciones de torch.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Reconstruccion facial 3D a partir de fotos: usar `glr_head` para obtener landmarks con incertidumbre y `gmr_head` para estimar identidad y expresion, produciendo una malla de cabeza ajustada en piernas de postproduccion o captura de rostro.
- Ajuste de retratos para avatares digitales: los parametros de identidad y expresion permiten generar una cabeza coherente con una foto de entrada para personajes en tiempo real.
- Integracion en ComfyUI: el nodo ComfyUI-GNM descarga los safetensors y reproduce el grafo, habilitando flujos de trabajo de generacion de cabezas dentro de la interfaz.
- Alineamiento y deteccion de landmarks robusta: `glr_head_small` (33 MB) sirve para preprocesos rapidos de deteccion facial en pipelines de vision por computador, reservando la variante grande para casos que exigen precision.
- Investigacion en modelos morfables: `gnm_head_v4_0.npz` permite experimentar con el espacio de parametros de cabeza sin depender de TFLite.
- Datos sinteticos y aumento de dataset: muestrear parametros del modelo GNM y renderizar mallas para generar caras anotadas en tareas de vision.
- Prototipado en PyTorch: equipos que ya tienen un stack PyTorch pueden cargar los pesos sin instalar el runtime TFLite, a costa de reproducir el grafo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento aportada por el autor es que `glr_head_large` es aproximadamente 12 veces mas lenta que `glr_head_small` en CPU.

## Requisitos de hardware
- VRAM estimada: no disponible explicitamente. Por tamano de pesos en float32, `gmr_head_v4_0` (1,87 GB) y `glr_head_large` (1,59 GB) rondarian los 2-4 GB de memoria incluyendo activaciones; `glr_head_small` (33 MB) y `gnm_head_v4_0` (54 MB) son muy ligeros.
- GPU recomendadas: no hay lista publicada. Cualquier GPU con 4-6 GB de VRAM deberia poder ejecutar los modelos grandes; los pequenos funcionan en CPU.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas (GTX 1660, RTX 3050, RTX 4060 y superiores), segun estimacion por tamano de pesos.
- Opciones de despliegue: PyTorch puro en combinacion con `tflite_graph.py` de ComfyUI-GNM; ComfyUI con el nodo personalizado; vLLM, llama.cpp, Ollama y TGI no aplican.
- Latencia y throughput: no disponibles, salvo la relacion aproximada de 12x entre `glr_head_large` y `glr_head_small` en CPU.

## Comparativa con modelos similares
| Modelo | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `apozz/gnm-safetensors` | safetensors, NPZ | 3.5 GB totales (repartidos en 4 ficheros) | No aplica | Apache 2.0 | Hugging Face (conversion no oficial) |
| `google/gmr-v4` | TFLite | 1,87 GB en la firma `gmr_head` | No aplica | Apache 2.0 | Hugging Face oficial |
| `google/glr-v4` | TFLite | 33 MB (small) y 1,59 GB (large) | No aplica | Apache 2.0 | Hugging Face oficial |
| `google/gnm-v4` | NPZ | 54 MB | No aplica | Apache 2.0 | Hugging Face oficial |

La diferencia practica entre esta conversion y los originales de Google es el formato y el runtime de ejecucion: los modelos oficiales requieren TFLite, mientras que esta conversion permite PyTorch mediante la reproduccion del grafo. Los pesos son identicos en ambos casos.

## Limitaciones y advertencias
- Conversion no oficial: no esta afiliada ni avalada por Google; el autor atribuye todo el credito a los autores de google/GNM.
- No se ha reentrenado nada: los modelos conservan todas las limitaciones, sesgos y usos fuera de alcance que describen las model cards de Google, a las que remite el autor.
- Carga no estandar: un cargador `state_dict` convencional no es suficiente; hay que usar `tflite_graph.py` de ComfyUI-GNM para reproducir el grafo.
- Firma reducida: `gmr_head_v4_0.safetensors` solo conserva la firma `inference_with_camera_to_image`; otras firmas del modelo original no estan disponibles.
- Limitaciones de idioma y contexto: no aplica o no disponible; no es un modelo de lenguaje.
- Licencia: Apache 2.0 con Copyright Google LLC, permits uso comercial siempre que se respeten las condiciones de la licencia.
- Sin benchmark ni validacion publicada en el repo: se desconoce la fidelidad numerica exacta entre los pesos TFLite originales y la reproduccion en PyTorch.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy reciente, sin comunidad validadora.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/apozz/gnm-safetensors
- Nodo ComfyUI-GNM: https://github.com/PozzettiAndrea/ComfyUI-GNM
- Repositorio oficial de Google: https://github.com/google/GNM
- Informe tecnico: https://arxiv.org/abs/2607.23687
- Modelo base `google/gmr-v4`: https://huggingface.co/google/gmr-v4
- Modelo base `google/glr-v4`: https://huggingface.co/google/glr-v4
- Modelo base `google/gnm-v4`: https://huggingface.co/google/gnm-v4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
