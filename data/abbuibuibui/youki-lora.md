# abbuibuibui/Youki-Lora

## Resumen

Youki-Lora es un LoRA de personaje, no oficial, para **Youki**, personaje de la serie *Tis Time for "Torture," Princess*, desarrollado por el usuario `abbuibuibui` y publicado en Hugging Face. El LoRA ha sido entrenado sobre el modelo base **AutismMix Pony** (linaje Pony/SDXL) y se distribuye en formato safetensors para la librería `diffusers`. El repositorio (3,2 GB) contiene pesos y capturas de ejemplo, pero no un checkpoint completo: es un adaptador de bajo rango que debe aplicarse sobre el modelo base correspondiente.

El objetivo del modelo es reproducir de forma consistente el aspecto verificado del personaje —pelo corto rojo, ojos marrones y cuernos de demonio— en generación de imágenes con prompts en inglés o chino. La receta recomendada es el checkpoint `youki-000006` (época E6) a intensidad 1.0, con un conjunto de etiquetas de calidad de Pony (`score_9`, `score_8_up`, etc.) y un prompt negativo específico.

Es relevante para quien desarrolle pipelines de generación de arte de fans o ilustración de personajes con SDXL/Pony y necesite un adaptador ligero y trazable: el autor documenta el hash SHA-256 y el tamaño exacto del archivo recomendado, así como los parámetros de entrenamiento (57 imágenes, rank 64/alpha 32, 378 pasos de optimizador). No hay pipeline declarado ni métricas de evaluación cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de bajo rango sobre SDXL (linaje AutismMix Pony); rank 64 / alpha 32 |
| Parametros totales | No disponible (adaptador LoRA; el archivo recomendado E6 ocupa 456.508.620 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion); resolucion de ejemplo 832×1216 |
| Tipos de cuantizacion | No disponible; pesos safetensors en precision de entrenamiento |
| Idiomas soportados | en, zh (prompts) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors bajo `autism_pony/` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre un modelo de difusion SDXL de la familia Pony, concretamente la variante **AutismMix Pony**. Aunque la ficha etiqueta el repo como `sdxl`, el autor advierte explicitamente de que los pesos actuales son solo del linaje AutismMix Pony y no deben cargarse sobre Illustrious ni MOSS. Los archivos `youki-000001` a `youki-000006` corresponden a épocas E1–E6, mientras que `autism_pony/youki.safetensors` sin numerar corresponde a E7 y no es el recomendado. El archivo recomendado es `youki-000006.safetensors` (E6) a intensidad 1.0, con SHA-256 `f811409075620e4c89b616a72ad9bd3ab36e49c7d9f587bcfef2df5d81d8d7b9`.

El entrenamiento se realizo con 57 imágenes fijas, 3 repeticiones, 7 épocas y un rango de 64 con alpha 32, lo que suma 378 pasos de optimizador. Las anotaciones son prosa en lenguaje natural; la ropa se describe en el prompt y no existe un token disparador separado para el vestuario. El token de activacion del personaje es `youki`, acompanado de descriptores fijos (`short red hair, brown eyes, demon horns`) y de las etiquetas de calidad típicas de Pony (`score_9, score_8_up, score_7_up, source_anime`). Las imágenes de ejemplo se generaron con AutismMix Confetti a 832×1216, muestreador Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generacion de imagenes de personaje fiel al diseno verificado: pelo corto rojo, ojos marrones y cuernos de demonio.
- Control de estilo mediante etiquetas de calidad Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`).
- Composicion de escenas y vestuario mediante prosa en el prompt (sin token de vestuario independiente).
- Cierta consistencia de expresiones: prompts con ojos cerrados omiten el color de ojos.
- Soporte de prompts en ingles y chino segun metadatos del repo.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de vision, audio o texto; es un modelo generativo de imagen.

## Casos de uso

- Generacion de arte de fans del personaje: aplicar el LoRA a 1.0 sobre AutismMix Pony con el prompt de la receta permite obtener ilustraciones consistentes del personaje en distintos planos (medio, primer plano) y poses.
- Creacion de fichas de personaje para proyectos derivados: el LoRA fija atributos canonicos (color de pelo, ojos, cuernos) y reduce la deriva visual entre imagenes de una misma hoja de referencia.
- Ilustracion de fan art con variantes de vestuario: al no existir token de ropa, se puede describir cualquier atuendo en el prompt manteniendo la identidad del personaje.
- Generacion de fondos y escenas ambientadas (por ejemplo, `stone wall`) para composiciones narrativas o comics cortos con el mismo modelo base.
- Prototipado rapido de key art para proyectos personales o de pequeno estudio que ya trabajen con SDXL/Pony y quieran un adaptador ligero de 456 MB sin cambiar de checkpoint.
- Pruebas comparativas de entrenamiento de LoRA: el repo documenta hashes, conteo de imagenes, rank, alpha y pasos, lo que lo hace util como referencia reproducible de un flujo de fine-tuning de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una matriz reducida de 4 imagenes de ejemplo (sonrisa con ojos cerrados, recorte superior, accion de comer y chaqueta cerrada), que no constituye una evaluacion sistematica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un LoRA sobre SDXL requiere cargar el UNet SDXL completo mas el adaptador (el archivo E6 pesa 456.508.620 bytes). En la practica, SDXL a 832×1216 exige del orden de 8–12 GB de VRAM en precision mixta/fp16, aunque esta cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; por el modelo base SDXL cabe esperar consumo razonable en GPUs consumer de gama alta (RTX 3080/4090) y GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8–12 GB o mas, dependiendo de la precision y del modelo base cargado; no confirmado por el autor.
- Opciones de despliegue: libreria `diffusers` (declarada), con carga del LoRA sobre AutismMix Pony; tambien seria posible en flujos basados en Automatic1111/ComfyUI si se respeta la advertencia de no cargar sobre Illustrious ni MOSS, aunque esto no esta documentado en la ficha.
- Latencia y throughput: no disponibles. La receta de ejemplo usa 24 pasos con Euler a, CFG 6 y CLIP skip 2, pero no se reportan tiempos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni metricas que permitan una comparacion cuantitativa. Como referencia cualitativa, el propio autor menciona otros linajes de SDXL (Illustrious, MOSS, WAI) hacia los que planea publicar versiones futuras, y AutismMix Confetti como modelo usado para las capturas, pero sin datos comparativos.

## Limitaciones y advertencias

- **Compatibilidad estricta**: los pesos actuales son exclusivamente del linaje AutismMix Pony; el autor advierte de no cargarlos sobre Illustrious ni MOSS. Cargarlos en otro modelo base puede producir resultados degradados o incorrectos.
- **Archivo recomendado**: `autism_pony/youki.safetensors` (E7) no es el recomendado; se debe usar `youki-000006.safetensors` (E6) a 1.0. Usar otra version sin verificar el hash puede cambiar el resultado.
- **Datos de entrenamiento reducidos**: solo 57 imagenes fijas y 7 epocas, por lo que la generalizacion a poses, encuadres o expresiones no vistas puede ser limitada.
- **Sin token de vestuario**: el cambio de ropa depende de la descripcion en prosa, lo que puede introducir variabilidad o mezclar atributos del personaje con prendas.
- **Sesgos y alucinacion**: al ser un LoRA de difusion, no aplica el concepto de alucinacion textual, pero si existe riesgo de deriva visual y de atributos incorrectos (por ejemplo, color de ojos en prompts con ojos cerrados si no se omite correctamente).
- **Licencia**: CreativeML OpenRAIL-M, con las restricciones de uso de dicha licencia; el autor aclara que es una obra derivada de fans y no un producto oficial, y que los derechos del personaje y de la obra original pertenecen a sus titulares.
- **Metadatos incompletos**: no hay pipeline declarado, no hay evaluacion cuantitativa y el repositorio incluye documentacion en dos idiomas (ingles y chino) sin version en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/Youki-Lora
- README en chino (referenciado en la model card): `./README_zh.md` dentro del repositorio
- Carpeta de pesos del linaje Pony: `autism_pony/` (incluye `youki-000006.safetensors`, E6)
- Carpeta de imagenes de ejemplo: `showcase_autism_pony/`
- No se han encontrado en la busqueda web otros enlaces (paper, blog, repositorio de codigo o demo).
