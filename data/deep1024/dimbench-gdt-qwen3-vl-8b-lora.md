# deep1024/dimbench-gdt-qwen3-vl-8b-lora

## Resumen

DimReader-GDT-8B es un adaptador LoRA sobre Qwen/Qwen3-VL-8B-Instruct especializado en extraer las tolerancias geometricas (feature control frames, GDT) de planos de ingenieria y devolverlas como JSON estructurado. Lo desarrolla el usuario deep1024 y aborda un problema concreto de manufactura: leer de forma fiable cajas de tolerancia en planos tecnicos, un paso que normalmente requiere revision humana y que hasta ahora los VLM generalistas resuelven con baja precision.

El modelo toma como entrada cinco imagenes simultaneas (la hoja completa y sus cuatro cuadrantes ampliados) junto con el texto extraido por un motor OCR, y emite una lista de frames con tipo, zona, valor de tolerancia, modificadores y datums. Sobre 25 hojas reales del NIST, con OCR y cuadrantes, alcanza un 79,1% de puntuacion parcial media frente al 55,3% de la base, una mejora significativa preparada con un plan preregistrado.

Es relevante ahora porque demuestra un pipeline completo de adaptacion de dominio sobre un VLM abierto: datos sinteticos generados con semillas fijas, SFT y despues RL con GRPO, con evaluacion estadistica. Aun asi, el propio autor lo califica de modelo de investigacion: falla en el 45% de las lineas de frame y solo acierta completamente en 3 de las 25 hojas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-VL-8B-Instruct (vision-language transformer) |
| Parametros totales | Adaptador LoRA de rango 32 (tamano del repo 0,1 GB); pesos base de 8B en bf16 (~17,5 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica unicamente a la atencion del modelo de lenguaje de Qwen3-VL-8B-Instruct, con LoRA de rango 16 en cada una de las dos fases de entrenamiento; ambas se fusionan en un unico adaptador de rango 32 que produce el mismo cambio en los pesos (verificado matriz a matriz). La entrada de inferencia son cinco imagenes (hoja completa mas cuatro cuadrantes) y el texto OCR de la hoja, ensamblada con el script read_gdt.py.

Los datos de entrenamiento son 3.000 hojas generadas con 17.933 lineas de frame (vistas 3D con frames en los planos de la pieza y planos 2D, algunos impresos y escaneados), reconstruibles desde semillas fijas con make_gdt.py; se mezclaron ademas cinco hojas reales del NIST de otras tres piezas al 10% de los items. Las 25 hojas de test nunca se usaron en entrenamiento. La fase 1 es supervisada: 300 pasos, batch 8, learning rate 2e-5, sobre 2.000 hojas. La fase 2 es RL con GRPO (TRL, perdida DAPO, clip superior 0,28): 400 pasos, 2 prompts x 4 respuestas por paso, learning rate 1e-5, sobre las otras 1.000 hojas, con recompensa igual a la puntuacion parcial mas 0,1 por formato correcto. Hardware: una NVIDIA A100 de 80 GB compartida. La mayor parte de la mejora viene de la fase supervisada (74,4% en el test principal); la fase de RL anade 4,7 puntos (p = 0,094, no concluyente) con imagenes multiples y 15,8 puntos (p = 0,004) con una sola imagen.

## Capacidades

- Extraccion de tolerancias geometricas a JSON: lista de frames con los campos type, zone, tol, modifiers y datums.
- 14 tipos de tolerancia soportados: position, profile_surface, profile_line, flatness, straightness, roundness, cylindricity, perpendicularity, parallelism, angularity, circular_runout, total_runout, coaxiality y symmetry.
- Interpretacion de zona ("dia" para simbolo de diametro, "sph" para diametro esferico, null en otro caso), modificadores circulados como ["M"] y referencias a datums en orden como ["A", "B(M)", "C"].
- Entrada multimodal: varias imagenes a la vez mas texto OCR.
- Salida estructurada JSON con bono de recompensa por formato correcto en el entrenamiento.
- Modelos base y adaptador publicados con licencia Apache 2.0.

## Casos de uso

- Digitalizacion de archivos de ingenieria en papel: a partir de un PDF renderizado a unos 2.000 px de ancho, el modelo extrae los frames line a line para volcarlos a un CAPP o ERP. La puntuacion de 73,6% con una sola imagen (frente a 27,4% de la base) lo hace util como primera pasada con revision humana.
- Inspeccion de primer articulo (FAI): comparar las tolerancias extraidas de un plano contra las medidas de una CMM, generando una checklist automatica de caracteristicas a inspeccionar.
- Control de calidad de planos recibidos de proveedores: detectar si un plano entrante incluye las tolerancias requeridas en las piezas criticas antes de liberar a fabricacion.
- Migracion de planos 2D a modelos MBD o PMI: el JSON extraido se mapea a las anotaciones semanticas del CAD, reduciendo la introduccion manual de tolerancias.
- Conjunto de datos para reentrenamiento industrial: ejecutar el modelo sobre grandes lotes de planos para generar anotaciones iniciales que luego se validan y corrigen, acelerando la creacion de datasets de dominio.
- RAG sobre documentacion tecnica: indexar las tolerancias extraidas de todo un catalogo de planos para responder consultas de ingenieria con trazabilidad a la hoja de origen.
- Evaluacion comparativa de VLM: servir como referencia reproducible (plan preregistrado, semillas fijas, test NIST fijo) para medir mejoras de nuevas versiones sobre Qwen3-VL-8B.

## Benchmarks y rendimiento

Puntuacion parcial media por hoja; cada linea se compara en cinco campos y tanto los frames omitidos como los inventados penalizan. En el test principal (hojas reales del NIST, con OCR y cuadrantes) el plan se fijo el 14 de diciembre de 2026, antes de entrenar: +23,8 puntos, p = 0,0002 con sign-flip emparejado, 22 hojas mejores, 1 peor y 2 iguales. Al reevaluar Qwen3-VL-8B en la misma maquina, este obtiene 57,5% y la comparacion da p = 0,0003.

| Test | Hojas | Qwen3-VL-8B | Este modelo |
|---|---|---|---|
| Hojas reales NIST, con OCR y cuadrantes | 25 | 55,3% | 79,1% |
| Hojas reales NIST, una sola imagen | 25 | 27,4% | 73,6% |
| Hojas generadas, con OCR y cuadrantes | 200 | 46,4% | 90,5% |

En el mismo test principal, Qwen3-VL-4B obtiene 21,9% y DimReader-4B (que no entreno con frames) 30,3%.

Precision por campo sobre las 179 lineas de frame de las 25 hojas NIST (una linea omitida cuenta como fallo):

| Modelo | type | zone | tolerance | modifiers | datums | linea completa |
|---|---|---|---|---|---|---|
| Qwen3-VL-8B | 43% | 54% | 65% | 53% | 55% | 19% |
| Este modelo | 71% | 79% | 81% | 77% | 78% | 55% |

El adaptador fusionado en un solo fichero de rango 32 no ha vuelto a puntuarse; las cifras corresponden a los dos adaptadores aplicados uno tras otro. El autor indica ademas que 38 de las 200 hojas generadas de test se leen completamente bien.

## Requisitos de hardware

- VRAM: los pesos base en bf16 ocupan aproximadamente 17,5 GB, por lo que conviene una GPU de 24 GB; la tarjeta minima probada no esta medida.
- GPU recomendadas: NVIDIA A100 de 80 GB fue la usada en entrenamiento y evaluacion; cualquier GPU de 24 GB (por ejemplo RTX 4090) deberia ser suficiente para inferencia en bf16 segun el propio autor.
- Despliegue: vLLM es el servidor con el que se puntuaron los resultados, previa fusion del adaptador en el modelo base con serve/merge_lora.py. La inferencia de referencia usa transformers, peft, torch, torchvision, accelerate, pillow y rapidocr_onnxruntime 1.4.4 en Python 3.10 a 3.12, lanzando read_gdt.py sobre el plano renderizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Test principal (25 hojas NIST) | Una imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimReader-GDT-8B (este) | LoRA r=32 sobre 8B | 79,1% | 73,6% | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen3-VL-8B-Instruct (base) | 8B | 55,3% (57,5% reevaluado) | 27,4% | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct | 4B | 21,9% | No disponible | Apache 2.0 | Hugging Face |
| DimReader-4B | 4B, sin entrenamiento de frames | 30,3% | No disponible | No disponible | Hugging Face |

No hay en la informacion disponible comparaciones con otros modelos de extraccion de GDT fuera de la propia familia Qwen3-VL/DimReader.

## Limitaciones y advertencias

- Es un modelo de investigacion: falla en el 45% de las lineas de frame sobre hojas reales y solo 3 de las 25 hojas del NIST se leen completamente bien. Requiere revision humana de cada frame contra el plano.
- No indica a que caracteristica de la pieza apunta cada frame, y omite notas como "4X INDIVIDUALLY", alturas de zona proyectada y simbolos de datum feature.
- Solo entrenado y validado en ingles y en unidades del plano sin conversion; los valores de tolerancia se devuelven tal como aparecen impresos.
- Depende de la delimitacion del problema del NIST: el modelo se evalua con ese documento de escaneo; el rendimiento en otros formatos o dominios de plano no esta medido.
- Los pesos del base toman ~17,5 GB en bf16; no se ha medido cuantizacion ni el minimo de GPU.
- Las cifras de evaluacion se obtuvieron encadenando dos adaptadores; el fichero aunado de rango 32 no se ha vuelto a evaluar.
- La ganancia de la fase de RL es estadisticamente debil con imagenes multiples (p = 0,094); si no se usa el script de inferencia con las cinco imagenes y el OCR, el rendimiento baja marcadamente (73,6% frente a 79,1%).
- Licencia Apache 2.0 tanto en el adaptador como en el modelo base, sin restriccion conocida de uso comercial; aun asi, la supervisada TI de cada hojas NIST de test se hizo con las hojas originales y el autor no documenta derechos sobre esas copias.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/deep1024/dimbench-gdt-qwen3-vl-8b-lora
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de entrenamiento y evaluacion DimBench-RL: https://github.com/Deepesh1024/DimBench-RL
- Plan preregistrado de evaluacion (PREREG_GDT.md): https://github.com/Deepesh1024/DimBench-RL/blob/main/PREREG_GDT.md
- Script de fusion para vLLM (merge_lora.py): https://github.com/Deepesh1024/DimBench-RL/blob/main/serve/merge_lora.py
- Generador de hojas sinteticas (make_gdt.py): https://github.com/Deepesh1024/DimBench-RL/blob/main/make_gdt.py
- Resultados completos (RESULTS_GDT8B.md): incluido en el repositorio del modelo
- DimReader-4B: https://huggingface.co/deep1024/DimReader-4B
