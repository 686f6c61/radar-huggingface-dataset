# heyfelix/qwen3-vl-8b-pid-bom-extractor

## Resumen

`qwen3-vl-8b-pid-bom-extractor` es un adaptador LoRA de tipo PEFT desarrollado por el usuario heyfelix sobre el modelo base `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit`, un VLM de 8.000 millones de parametros de la familia Qwen3-VL. Su proposito es especializar un modelo vision-lenguaje generico en la extraccion literal y sin tolerancia a errores de etiquetas (tags) de diagramas de instrumentacion y tuberias industriales (P&ID) y en la generacion de listas de materiales (BOM) en formato Excel.

La ficha corresponde al modelo en su version V1.1, publicada el 22 de diciembre de 2026 y actualizada un dia despues. El adaptador no reentrena el modelo desde cero: se ha afinado mediante LoRA conjunto sobre capas de vision y de lenguaje con Unsloth `FastVisionModel`, cargando el modelo base en cuantizacion 4-bit. El repositorio ocupa 0,4 GB, coherente con un adaptador y no con un modelo completo.

Es relevante ahora porque combina un modelo abierto de 8.000 millones con una utilidad industrial muy concreta: convertir hojas P&ID de gran formato (4000x3000 px o mayores) en libros `.xlsx` multidimensionales mediante una herramienta de troceado solapado incluida (`scripts/pid_to_excel.py`). La licencia es CC BY-SA 4.0 y los idiomas declarados por el autor son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) con adaptador LoRA PEFT sobre modelo base cuantizado en 4-bit |
| Parametros totales | 8.000 millones aproximadamente (heredados del modelo base; no disponible el desglose exacto del adaptador) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en bnb-4bit; el adaptador se publica en safetensors |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un VLM Qwen3-VL de 8.000 millones de parametros, con el modelo base cargado en 4 bits mediante bitsandbytes. El entrenamiento empleo Unsloth `FastVisionModel` con `finetune_vision_layers=True`, `finetune_language_layers=True`, rango `r=16`, `lora_alpha=16`, `resize="max"` (resolucion nativa alta) y `train_on_responses_only=True`. Se ejecuto en una NVIDIA L4 con un pico de VRAM de 16,32 GB, durante 170 pasos (2 epocas, 50,57 minutos), con perdida de entrenamiento de 0,0698 y perdida de validacion de 0,012.

El conjunto de datos combino dibujos CAD sinteticos multistilo de BOM con recortes industriales reales de 1024x1024 px procedentes del dataset Dataset-P&ID / PID2Graph y de las etiquetas literales del conjunto PIDQA (`mgupta70/PIDQA`), con un total de 680 muestras de entrenamiento y 76 de validacion. La version V1.1 introduce entrenamiento con negativos duros alineados a la rejilla de inferencia (380 de entrenamiento / 40 de validacion, con aproximadamente un 55 % de negativos duros de misma hoja y frontera de prefijo), un equilibrado entre separador por espacio y por guion (para no normalizar en exceso etiquetas como `DDL 446` o `BV 464`) y una reconciliacion entre teselas implementada en `scripts/pid_to_excel.py` con filtrado por prefijo ISA, votacion de delimitadores y subsuncion de fragmentos en los bordes solapados.

## Capacidades

- Extraccion de etiquetas P&ID en modo verbatim, preservando espacios, guiones, barras, parentesis, simbolos de grado, marcas de pulgada y etiquetas de tuberia rotadas 90 grados.
- Generacion de libros Excel con cinco hojas: `Equipment_List`, `Valve_List`, `Instrument_Index`, `Line_List` y `All_Raw_Tags`.
- Extraccion de atributos en valvulas: tipo, accion de fallo (`FO`/`FC`) y estado de bloqueo (`LO`/`LC`/`CSO`/`CSC`).
- Clasificacion de instrumentos por montaje (`Field`, `DCS`, `SIS`) y por loop ID.
- Lectura de vision sobre imagenes de gran formato mediante troceado solapado 1024x1024 con reconciliacion entre teselas.
- Salida estructurada en JSON validada contra esquema (100 % de validez en el benchmark de 30 dibujos reservados).
- Capacidades conversacionales de imagen-texto a texto heredadas del base Qwen3-VL-8B-Instruct.
- Soporte de tool calling, agentes y modo pensamiento: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles y chino segun la model card.

## Casos de uso

- Digitalizacion de hojas P&ID heredadas: el pipeline convierte escaneos de 4000x3000 px en un `.xlsx` con cinco hojas usando la herramienta `scripts/pid_to_excel.py`, lo que evita revision manual de miles de etiquetas por hoja.
- Generacion de listas de materiales de ingenieria: se emplea para producir `Equipment_List`, `Valve_List`, `Instrument_Index` y `Line_List` que alimentan el proceso de compras o de estimacion de costes, aprovechando el 100 % de validez de esquema JSON reportado.
- Control de calidad de etiquetado: la salida verbatim de `All_Raw_Tags` permite detectar discrepancias entre el plano y las hojas de datos antes de la emision del paquete de construccion.
- Integracion en flujos de ingenieria documental: la salida estructurada se puede pasar a un ERP o a un sistema de gestion documental para mantener trazabilidad de loop IDs y especificaciones de linea.
- Auditoria de seguridad de valvulas: la extraccion de atributos `FO`/`FC` y `LO`/`CSO`/`CSC` permite revisar sistematicamente la logica de fallo de las valvulas en procesos existentes (68,8 % de precision reportada, util como apoyo, no como sustituto de la revision humana).
- Reconciliacion multitesela en hojas densas: en rejillas de tuberias con cientos de etiquetas, el pipeline solapado resuelve fragmentos en las costuras y desambigua prefijos ISA sin duplicar resultados.
- Extraccion de etiquetas rotadas 90 grados: util en diagramas con ramales verticales y cabezales de bombeo, donde los OCR genericos fallan sistematicamente.

## Benchmarks y rendimiento

Benchmark 1: hojas P&ID industriales a tamano completo de `mgupta70/PIDQA`, conjunto reservado de hojas 450-499 (sin fugas a nivel de hoja).

| Pipeline (PIDQA hojas reservadas 450-499) | Precision de etiqueta | Recall de etiqueta | F1 de etiqueta | Coincidencia exacta del conjunto |
|---|---:|---:|---:|---:|
| Qwen3-VL-8B base (hoja completa a 1600 px) | 78,9 % | 34,1 % | 47,6 % | 13,3 % |
| Qwen3-VL-8B base + teselado solapado 1024x1024 | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| `pid-bom-extractor` + teselado solapado 1024x1024 | 95,5 % | 95,5 % | 95,5 % | 93,3 % |

Benchmark 2: extraccion de BOM de cuatro tablas en 30 dibujos multistilo reservados.

| Metrica | Qwen3-VL-8B base | `pid-bom-extractor` afinado |
|---|---:|---:|
| Validez de esquema JSON | 90,0 % | 100,0 % |
| F1 exacto de todas las etiquetas (P/R/F1) | 24,1 % | 79,1 % (79,6 % / 78,6 %) |
| F1 de busqueda por prefijo | 50,0 % | 75,0 % |
| Precision de atributos `FO/FC` y `LO/CSO` en valvulas | 0,0 % | 68,8 % |
| Tasa de alucinacion en teselas vacias (FPR) | 0,0 % | 0,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 8.000 millones de parametros; el repositorio del adaptador ocupa 0,4 GB y se suma al modelo base.
- Durante el entrenamiento se uso una NVIDIA L4 con pico de 16,32 GB de VRAM, cargando el base en 4 bits y entrenando el adaptador con Unsloth.
- Para inferencia en 4 bits, una GPU de 16 GB (L4, RTX 4060 Ti 16 GB, RTX 4080) es suficiente segun el pico de entrenamiento reportado; el consumo exacto de inferencia no esta documentado.
- GPU recomendadas: NVIDIA L4 para despliegue economico; A100/H100 si se necesita throughput alto o precision superior a 4 bits; RTX 4090 (24 GB) para prototipado.
- Despliegue: la libreria declarada es PEFT, con dependencias `unsloth`, `openpyxl`, `pillow` y `numpy` en el quickstart. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.
- El pipeline requiere imagenes P&ID de gran formato (4000x3000 px o mayores) y troceado solapado 1024x1024 para extraer todo el contenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3-vl-8b-pid-bom-extractor` (este) | ~8.000 M | No disponible | F1 verbatim 79,1 %; F1 de etiqueta 95,5 % en PIDQA con teselado | CC BY-SA 4.0 | Hugging Face, adaptador PEFT |
| `Qwen3-VL-8B-Instruct` (base) | ~8.000 M | No disponible | F1 verbatim 24,1 %; F1 de etiqueta 47,6 % (hoja completa a 1600 px) | No disponible en la informacion proporcionada | Hugging Face / unsloth |
| Otros VLM especializados en OCR industrial | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base con teselado solapado 1024x1024 alcanzo 100 % en F1 de etiqueta en el conjunto PIDQA, por encima del 95,5 % del adaptador, lo que sugiere que la ganancia del adaptador se concentra en la extraccion estrutcturada de BOM y en el cumplimiento de esquema JSON (100 % frente a 90 %).

## Limitaciones y advertencias

- La salida es un adaptador LoRA, no un modelo completo: es imprescindible cargar el modelo base `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit` en 4 bits y aplicar el adaptador con PEFT.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir igual las obras derivadas; conviene revisar las implicaciones si el adaptador se integra en productos propietarios.
- Los idiomas declarados son solo ingles y chino; no hay soporte documentado para castellano u otros idiomas.
- La precision de atributos en valvulas `FO/FC` y `LO/CSO` es del 68,8 %: no es suficiente para uso autonomo en seguridad de proceso sin revision humana.
- El benchmark de mayor rendimiento (100 % de F1 de etiqueta) corresponde al modelo base con teselado, no al adaptador; conviene validar ambas configuraciones en el dominio de aplicacion.
- El adaptador se entreno sobre 680 muestras, un volumen pequeno: puede degradar los resultados con plantas, formatos de plano o simbolos no presentes en `PIDQA`/`PID2Graph`.
- Tasa de alucinacion en teselas vacias reportada del 0,0 %, pero no se documentan metricas de calibracion ni de falsos positivos sobre etiquetas inexistentes en hojas densas.
- Los resultados de los benchmarks fueron generados por el autor del modelo; no hay evaluaciones independientes en la informacion disponible.
- La licencia de los datos fuente (Dataset-P&ID / PID2Graph) es tambien CC BY-SA 4.0, lo que refuerza las obligaciones de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyfelix/qwen3-vl-8b-pid-bom-extractor
- Dataset PID2Graph / Dataset-P&ID (Zenodo): https://zenodo.org/records/14803338
- Dataset PIDQA: `mgupta70/PIDQA` (huggingface.co/mgupta70/PIDQA)
