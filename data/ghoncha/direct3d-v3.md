# ghoncha/Direct3D-v3

## Resumen

Direct3D-v3 es un modelo de difusion para generacion de mallas 3D a partir de una unica imagen (pipeline `image-to-3d`). El repositorio `ghoncha/Direct3D-v3` es un reempaquetado en formato de archivo unico (`diffusion-single-file`) de los pesos originales de `wushuang98/Direct3D-V3`, orientado a su uso directo en ComfyUI. El modelo original se distribuye bajo licencia MIT, mientras que el codificador visual que emplea (DINOv3 ViT-H/16+) esta sujeto a la DINOv3 License de Meta.

El repositorio incluye doce variantes de pesos organizadas por dos ejes: version del modelo (v3 y v3.1) y resolucion de trabajo (512, 1024 y 1536), cada una en dos precisiones (fp16/bf16 e int8 con rotacion de canales, `int8_convrot`). El tamano total del repositorio es de 27,1 GB. Es relevante porque ofrece una via sencilla de probar reconstruccion 3D monocular de alta resolucion dentro de un flujo ComfyUI, sin necesidad de integrar el codigo original del proyecto.

No se dispone de informacion sobre arquitectura interna, numero de parametros, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para image-to-3d (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, bf16 e int8 con rotacion de canales (`int8_convrot`) |
| Idiomas soportados | no disponible (modelo de imagen a 3D, sin interfaz textual) |
| Licencia | MIT (pesos Direct3D); DINOv3 License para el codificador visual |
| Formato de pesos | safetensors (archivo unico para ComfyUI) |

Variantes incluidas en el repositorio:

| Version | Resolucion | Precisones disponibles |
|---|---|---|
| v3 | 512 | fp16, int8_convrot |
| v3 | 1024 | fp16, int8_convrot |
| v3 | 1536 | fp16, int8_convrot |
| v3.1 | 512 | bf16, int8_convrot |
| v3.1 | 1024 | bf16, int8_convrot |
| v3.1 | 1536 | bf16, int8_convrot |

Codificador visual requerido: `dino_v3_vit_h_bf16.safetensors` (DINOv3 ViT-H/16+), que debe colocarse en `ComfyUI/models/clip_vision/`.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la documentacion disponible. Por la etiqueta `diffusion-single-file` y el pipeline `image-to-3d`, se trata de un modelo de difusion que condiciona la generacion de geometria 3D a una imagen de entrada, empleando un codificador visual DINOv3 ViT-H/16+ como extractor de caracteristicas de la imagen. No hay datos sobre el numero de parametros, el esquema de difusion (por ejemplo, si opera sobre latentes o sobre representaciones explicitas de malla), el numero de tokens de entrenamiento ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La unica innovacion documentada es operativa: el reempaquetado en archivos unicos por resolucion y precision, con variantes `int8_convrot` que aplican cuantizacion entera de 8 bits con rotacion de canales para reducir huella de memoria manteniendo la compatibilidad con ComfyUI. La version v3.1 cambia la precision base de fp16 a bf16.

## Capacidades

- Generacion de mallas o representaciones 3D a partir de una unica imagen (image-to-3d).
- Multiples resoluciones de salida: 512, 1024 y 1536.
- Dos versiones del modelo: v3 y v3.1.
- Ejecucion dentro de ComfyUI mediante nodos de difusion estandar.
- Cuantizacion int8 con rotacion de canales para despliegue con menor VRAM.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Prototipado rapido de assets 3D en ComfyUI: cargar una imagen de referencia y generar una malla con la variante de 512 en fp16 o int8 para iterar sobre diseno de personajes u objetos antes de pasar a modelado manual.
- Reconstruccion de alta fidelidad: usar la variante de 1536 en bf16 (v3.1) cuando se necesita mayor detalle geometrico en escaneos de productos o piezas de ingenieria a partir de fotografias.
- Generacion de assets para videojuegos y realidad aumentada: producir mallas base a partir de concept art para su posterior retopologia y texturizado en Blender o herramientas similares.
- Ecommerce y catalogos 3D: convertir fotografias de producto en modelos 3D visualizables en web o configuradores, empleando la variante int8 para reducir requisitos de memoria en servidores.
- Flujos de impresion 3D: obtener geometria inicial a partir de una foto de un objeto fisico para retoques posteriores antes de laminar.
- Investigacion en vision 3D: servir como linea base reproducible para comparar metodos de reconstruccion monocular, aprovechando que los pesos estan disponibles en safetensors y bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 27,1 GB en total, lo que sugiere que cada variante individual en fp16/bf16 pesa varios GB; las variantes `int8_convrot` reducen aproximadamente a la mitad el peso de los pesos de difusion respecto a fp16.
- GPU recomendadas: no disponibles. Por el tamano del repositorio y las resoluciones de hasta 1536, se requiere una GPU con memoria suficiente para cargar la variante elegida mas el codificador DINOv3 ViT-H/16+; no hay datos para concretar modelos.
- Compatibilidad con GPU de consumo: no confirmada. Las variantes int8 estan pensadas para reducir huella de memoria, pero no se especifica si caben en GPUs de consumo como RTX 4090 o inferiores.
- Opciones de despliegue: ComfyUI (formato y estructura de carpetas documentados). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion image-to-3d.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el repositorio original `wushuang98/Direct3D-V3`, del que este es un reempaquetado para ComfyUI.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghoncha/Direct3D-v3 | no disponible | no disponible | no disponible | MIT (DINOv3 License para el codificador) | Hugging Face, safetensors para ComfyUI |
| wushuang98/Direct3D-V3 | no disponible | no disponible | no disponible | MIT | Hugging Face (repositorio original) |

## Limitaciones y advertencias

- El repositorio es un reempaquetado de terceros: la autoria del modelo corresponde a `wushuang98`, y `ghoncha` solo redistribuye los pesos en formato de archivo unico.
- El codificador visual DINOv3 ViT-H/16+ esta sujeto a la DINOv3 License de Meta, con condiciones distintas de la licencia MIT de los pesos Direct3D; es necesario revisar ambas antes de un uso comercial.
- No hay informacion sobre sesgos, tasa de alucinacion geometrica ni calidad de reconstruccion en objetos fuera del dominio de entrenamiento.
- La generacion a partir de una unica imagen implica ambiguedad intrinseca en las partes no visibles del objeto; no se documenta como el modelo resuelve esa oclusion.
- No se especifican requisitos minimos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion por la comunidad.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghoncha/Direct3D-v3
- Modelo original: https://huggingface.co/wushuang98/Direct3D-V3
- Codificador visual DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
