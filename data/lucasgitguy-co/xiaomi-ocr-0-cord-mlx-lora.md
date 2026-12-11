# Lucasgitguy-co/Xiaomi-OCR-0-CORD-MLX-LoRA

## Resumen

Xiaomi-OCR-0-CORD-MLX-LoRA es un adaptador LoRA experimental publicado por el usuario Lucasgitguy-co sobre el modelo base Xiaomi-OCR-0 de Xiaomi Research. Su proposito es convertir imagenes de recibos y tickets en JSON estructurado siguiendo el esquema del dataset CORD v2 de NAVER CLOVA. No es un modelo autonomo: requiere cargar el checkpoint base y aplicar los pesos del adaptador mediante MLX-VLM, la libreria de Apple para inferencia de modelos vision-lenguaje en silicio Apple.

El adaptador se entrena con un enfoque supervisado de perdida solo en el turno del asistente, con los pesos del modelo base y del codificador visual congelados, rango 8, alpha 16, tasa de aprendizaje 5e-5, tamano de lote 1 y acumulacion de gradientes de 8 durante hasta dos pasadas sobre el split de entrenamiento preparado. Las imagenes se redimensionan a un maximo de 640 pixeles de lado y se descartan los ejemplos que superan los 1536 tokens procesados.

Su relevancia es acotada pero ilustrativa: demuestra un flujo completo de ajuste fino de un modelo OCR multimodal en hardware Apple mediante MLX, con evaluacion honesta incluida en el propio repositorio. Los resultados medidos muestran una mejora sustancial en la coincidencia de campos JSON (F1 micro de hojas de 0.294 frente a 0.040 del modelo base), aunque con una ligera caida en la tasa de respuestas que parsean como JSON valido (59% frente a 66%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo vision-lenguaje Xiaomi-OCR-0 (transformers multimodal) |
| Parametros totales | no disponible (el adaptador LoRA es de rango 8, alpha 16; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base cuantizada en 4 bits para MLX; existe variante GGUF publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador y modelo base); datos CORD v2 bajo CC BY 4.0 |
| Formato de pesos | safetensors (adaptador MLX-VLM, no PEFT); existe variante GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Xiaomi-OCR-0, un modelo multimodal de OCR desarrollado por Xiaomi Research. La arquitectura exacta del modelo base no se detalla en la informacion proporcionada; se sabe que es un modelo vision-lenguaje compatible con MLX-VLM y que el adaptador opera sobre una representacion base cuantizada en 4 bits. El adaptador LoRA utiliza rango 8 y alpha 16, con los pesos del modelo base y del codificador visual congelados durante el entrenamiento, de modo que solo se ajustan las matrices de baja dimension.

El entrenamiento emplea perdida supervisada solo sobre el turno del asistente, tasa de aprendizaje 5e-5, tamano de lote 1 y acumulacion de gradientes de 8, con hasta dos pasadas sobre el split de entrenamiento preparado. Los datos provienen de CORD v2 (NAVER CLOVA, CC BY 4.0), con imagenes redimensionadas a un maximo de 640 pixeles de lado y anotaciones `gt_parse` convertidas a objetivos JSON del asistente. Se excluyen los ejemplos que exceden 1536 tokens procesados. Los splits oficiales de entrenamiento, validacion y prueba se mantienen separados. El repositorio incluye archivos de configuracion (`train.json`), preparacion (`preparation.json`), entorno (`requirements-lock.txt`) y el checkpoint seleccionado (`selected_checkpoint.txt`).

## Capacidades

- Extraccion de informacion estructurada de imagenes de recibos y tickets, mapeando el contenido a JSON segun el esquema de CORD v2.
- Reconocimiento optico de caracteres en documentos comerciales (lineas de producto, precios, totales, impuestos, fechas).
- Generacion de JSON con rutas y valores anidados correspondientes a la jerarquia del recibo.
- Inferencia en hardware Apple mediante MLX-VLM, con soporte para pesos cuantizados en 4 bits.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni soporte multilingue explicito en la informacion disponible.
- No se documentan modos de razonamiento extendido, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de tickets de compra para contabilidad: el adaptador convierte la imagen del recibo en JSON con lineas de producto y totales, adecuado para pipelines de gastos donde el esquema CORD cubre los campos necesarios.
- Automatizacion de notas de gastos en aplicaciones moviles: al ejecutarse sobre MLX, puede integrarse en flujos locales en Mac con Apple Silicon sin depender de servicios en la nube.
- Prototipado de sistemas de extraccion documental: sirve como punto de partida para equipos que quieran evaluar el ajuste fino de modelos OCR multimodales antes de invertir en entrenamiento a mayor escala.
- Investigacion sobre LoRA en modelos vision-lenguaje: el repositorio incluye receta de entrenamiento, configuracion y scripts de evaluacion, lo que facilita reproducir y comparar variantes.
- Clasificacion y estructuracion de recibos en lotes: con la variante GGUF publicada aparte, puede desplegarse en llama.cpp para procesar volumenes moderados en CPU o GPU.
- Educacion y demostraciones tecnicas: util para mostrar el ciclo completo de ajuste fino multimodal (preparacion de datos, entrenamiento LoRA, evaluacion con metricas de coincidencia exacta y F1 micro).
- Extraccion de campos concretos en auditorias: aunque la tasa de JSON valido es del 59%, la mejora en F1 de hojas (0.294) permite usar el adaptador como generador de candidatos que un validador posterior filtre.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 100 ejemplos del split de prueba de CORD v2, redimensionados y filtrados por longitud (no es el benchmark oficial completo). La metrica F1 micro de hojas compara cada ruta y valor JSON de forma exacta, contando el orden del menu.

| Modelo | JSON valido | Coincidencia JSON exacta | F1 micro de hojas |
|---|---:|---:|---:|
| Xiaomi-OCR-0 | 66% | 0% | 0.040 |
| Xiaomi-OCR-0, cuantizado | 67% | 0% | 0.002 |
| Xiaomi-OCR-0 + este adaptador | 59% | 9% | 0.294 |

El adaptador mejora notablemente la correccion de campos, pero reduce ligeramente la proporcion de respuestas que parsean como JSON. Los datos se recopilaron en la model card el 8 de diciembre de 2026 y no se repitieron.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador se disena para MLX con base cuantizada en 4 bits, lo que reduce el consumo respecto al modelo en precision completa.
- GPU recomendadas: hardware Apple Silicon (serie M) por el uso de MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo base cuantizado; la cifra concreta no se especifica.
- Opciones de despliegue: MLX-VLM (via `mlx_vlm.load` y `prepare_model_for_training`); variante GGUF para llama.cpp publicada en repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 + este adaptador | no disponible | no disponible | LoRA sobre OCR multimodal para CORD | Apache-2.0 | Hugging Face (MLX y GGUF) |
| Xiaomi-OCR-0 (base) | no disponible | no disponible | OCR multimodal general | Apache-2.0 | Hugging Face |
| Xiaomi-OCR-0-Mirage-MLX | no disponible | no disponible | Base cuantizada con cajas de texto, sin LoRA | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base Xiaomi-OCR-0 y MLX-VLM; no es un checkpoint Transformers independiente ni un adaptador en formato PEFT.
- La evaluacion se realizo sobre un subconjunto redimensionado y filtrado por longitud, no sobre el benchmark oficial completo de CORD, por lo que los resultados no son directamente comparables con la literatura.
- Se desconoce el solapamiento entre el preentrenamiento del modelo base y CORD, lo que puede inflar los resultados.
- Los resultados no demuestran una mejora en OCR general, solo en la tarea especifica de extraccion de recibos.
- El texto pequeno puede volverse ilegible con la resolucion maxima de 640 pixeles por lado.
- Riesgo de campos JSON ausentes o alucinados; la tasa de JSON valido cae al 59% frente al 66% del modelo base.
- No se documentan sesgos conocidos ni cobertura idiomatica; los idiomas soportados figuran como no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento CORD v2 estan bajo CC BY 4.0 y no se incluyen en el repositorio; cualquier redistribucion debe respetar esa atribucion.
- El adaptador tiene un caracter experimental y un numero muy bajo de descargas (11) y likes (0), sin validacion externa.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-MLX-LoRA
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Variante GGUF del adaptador: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-LoRA-GGUF
- Variante Mirage MLX: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX
- Variante Mirage GGUF: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Coleccion OCR and document extraction: https://huggingface.co/collections/Lucasgitguy-co/ocr-and-document-extraction-6aef2dccec54b8ce4d273468
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
