# Aero-Ex/Trellis2-GGUF

## Resumen

Trellis2-GGUF es una distribucion cuantizada en formato GGUF del modelo microsoft/TRELLIS.2-4B, un sistema de generacion de mallas 3D y texturas PBR a partir de imagenes (pipeline image-to-3d). La publica el usuario Aero-Ex en Hugging Face y su proposito es habilitar la inferencia local con requisitos de VRAM reducidos, manteniendo los pesos originales sin reentrenamiento ni fusion de pesos. El modelo base lo desarrolla Microsoft y esta publicado bajo licencia MIT.

El repositorio incluye el backbone de vision facebook/dinov3-vitl16-pretrain-lvd1689m, que se usa como codificador de imagen dentro del pipeline de TRELLIS.2. Los pesos cuantizados conservan la licencia MIT de Microsoft, mientras que el codificador DINOv3 queda sujeto a la licencia propia de Meta. El conjunto de pesos safetensors del backbone DINOv3 cuenta con 1.292.179.976 parametros, y el repositorio completo ocupa unos 100,2 GB.

La relevancia de esta ficha radica en que permite ejecutar un pipeline de reconstruccion 3D de alta calidad en hardware mas modesto que el requerido por el modelo original, algo interesante para artistas tecnicos, desarrolladores de videojuegos y equipos de investigacion que necesitan generar assets 3D y texturas PBR de forma local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline image-to-3d con backbone de vision DINOv3 ViT-L/16 y generador 3D de TRELLIS.2) |
| Parametros totales | 1.292.179.976 en el backbone DINOv3 (safetensors); el modelo base se denomina TRELLIS.2-4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible (modelo multimodal imagen a 3D, no orientado a texto) |
| Licencia | MIT para los pesos TRELLIS.2-4B; licencia DINOv3 de Meta para el codificador de vision |
| Formato de pesos | GGUF y safetensors (backbone DINOv3) |

## Arquitectura y entrenamiento

TRELLIS.2-4B es un sistema de generacion 3D que combina un codificador de imagen (DINOv3 ViT-L/16) con un generador de representaciones 3D que produce mallas y texturas PBR. Esta distribucion GGUF se obtiene por conversion directa de los checkpoints oficiales de Microsoft, sin fine-tuning adicional ni fusion de pesos, de modo que el comportamiento del modelo es el del original. El detalle exacto de la arquitectura interna del generador 3D, el numero de tokens de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada.

El repositorio no incluye el modelo de eliminacion de fondo briaai/RMBG-2.0, por lo que el usuario debe aportar imagenes RGBA ya enmascaradas o aplicar su propia herramienta de recorte. La innovacion principal de esta publicacion es la cuantizacion GGUF del pipeline completo, que reduce los requisitos de VRAM para inferencia local.

## Capacidades

- Generacion de mallas 3D a partir de una imagen de entrada (image-to-3d).
- Generacion de texturas PBR asociadas a la malla.
- Conversion de pesos oficiales a GGUF para inferencia con menor consumo de memoria.
- Uso del codificador de vision DINOv3 ViT-L/16 para extraer caracteristicas de la imagen.
- Compatibilidad con imagenes RGBA previamente enmascaradas para aislar el objeto.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplicables.

## Casos de uso

- Prototipado rapido de assets 3D en videojuegos: a partir de un concepto 2D o una foto, generar una malla con textura PBR para iterar sobre el diseno antes de modelar en alta calidad.
- Creacion de catalogos de productos en 3D: convertir fotografias de producto en mallas texturizadas para visores web o configuradores de e-commerce, usando imagenes RGBA pre-recortadas.
- Escaneo y reconstruccion asistida: generar una malla base a partir de una unica fotografia de un objeto fisico para despues refinarla en un software de modelado.
- Arte conceptual y previsualizacion en cine o animacion: obtener geometria y texturas de bloqueo para previsualizar escenas sin un modelador dedicado.
- Investigacion en vision 3D: ejecutar el pipeline de forma local en entornos con VRAM limitada para experimentar con variantes de cuantizacion GGUF.
- Generacion de assets para impresion 3D: producir mallas a partir de referencias fotograficas como punto de partida para su reparacion y preparacion en herramientas de slicing.
- Docencia y demos: desplegar el modelo en estaciones de trabajo con GPU de consumo para demostrar pipelines image-to-3d en clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la cuantizacion GGUF esta pensada para reducir el consumo respecto al modelo original de 4B.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el objetivo declarado es la inferencia local con baja VRAM, pero no se especifican modelos concretos ni umbrales.
- Opciones de despliegue: libreria trellis; el formato GGUF sugiere compatibilidad con runners basados en llama.cpp, aunque no se detalla en la model card.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa aproximadamente 100,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Aero-Ex/Trellis2-GGUF | 1.292.179.976 en backbone DINOv3 (base TRELLIS.2-4B) | no disponible | GGUF y safetensors | MIT y licencia DINOv3 | Cuantizado para baja VRAM |
| microsoft/TRELLIS.2-4B | no disponible (denominacion 4B) | no disponible | safetensors | MIT | Modelo original sin cuantizar |
| Otros modelos image-to-3d | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no incluye el modelo de eliminacion de fondo RMBG-2.0; es necesario aportar imagenes RGBA enmascaradas o usar una herramienta externa con licencia compatible.
- La licencia del codificador DINOv3 es distinta de la MIT de TRELLIS.2-4B; al redistribuir los pesos hay que conservar ambos avisos de licencia.
- No se detallan los niveles de cuantizacion GGUF disponibles ni el impacto de cada uno en la calidad de la malla y las texturas.
- No hay informacion sobre sesgos, tasas de alucinacion geometrica ni limitaciones de idioma (no aplicables al ser un modelo imagen a 3D).
- El rendimiento y la fidelidad de la reconstruccion dependen de la calidad y el encuadre de la imagen de entrada.
- No se especifican requisitos minimos de VRAM ni GPU compatibles, lo que dificulta planificar el despliegue.
- El modelo base se denomina TRELLIS.2-4B pero el unico recuento de parametros disponible corresponde al backbone DINOv3, por lo que el tamano total real del pipeline no esta confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aero-Ex/Trellis2-GGUF
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Licencia del modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B/blob/main/LICENSE
- Codificador de vision DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m/blob/main/LICENSE.md
