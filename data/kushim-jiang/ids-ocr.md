# Kushim-Jiang/ids-ocr

## Resumen

IDS-OCR v1.1 (1223) es un modelo de vision-encoder-decoder desarrollado por Kushim-Jiang que convierte imagenes de glifos chinos individuales en secuencias de descripcion ideografica (IDS, ideographic description sequences). A diferencia de un OCR clasico, no devuelve directamente el caracter Unicode, sino una representacion recursiva que describe la composicion del glifo (operadores, caracteres componente y programas de trazos), lo que permite reconocimiento de vocabulario abierto incluso para caracteres raros o no vistos en el entrenamiento.

La arquitectura combina un encoder ViT-S/16 inicializado con ImageNet-21k y un decoder Transformer de 3 capas con anchura 256 y 8 cabezas, con un total de aproximadamente 30,5 millones de parametros. La entrada es una imagen en escala de grises de 224x224 pixeles y la salida se decodifica mediante busqueda por haces (beam search) restringida por gramatica con beam 5, sobre un vocabulario de 10.752 tokens.

La version 1223 es un "weight soup" al 90/10 entre un especialista en escritura manuscrita (`joint_all3_e2`) y el modelo general limpio v6 (`v1.1-1222`). Es relevante porque aborda un problema practico de digitalizacion de patrimonio documental chino: reconocer glifos manuscritos y poco frecuentes sin necesidad de un clasificador cerrado sobre un conjunto fijo de caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 encoder (inicializacion ImageNet-21k) + decoder Transformer de 3 capas, anchura 256, 8 cabezas |
| Parametros totales | ~30,5 M (30.532.486 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_seq_len definido en config.json, valor no publicado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

Otros datos tecnicos: entrada de 224x224 en escala de grises (un glifo por imagen), vocabulario de 10.752 tokens (operadores, caracteres componente, programas de trazos `#(...)` y parametros de parentesis), salida IDS recursiva a nivel de caracter, decodificacion con beam search restringido por gramatica (beam 5). Tamano del repositorio: 1,0 GB.

## Arquitectura y entrenamiento

El modelo sigue un esquema vision-encoder-decoder. El encoder es un ViT-S/16 con inicializacion desde ImageNet-21k, que procesa un unico glifo de 224x224 en escala de grises. El decoder es un Transformer de 3 capas con anchura 256 y 8 cabezas que genera la secuencia IDS token a token. La decodificacion en produccion usa busqueda por haces restringida por gramatica (beam 5) implementada en `tools/ws2024.py`; la funcion `model.generate` del codigo de ejemplo es solo una prueba de humo.

El entrenamiento combina 1.022.196 filas de escritura manuscrita de un solo caracter procedentes de CASIA-HWDB 1.0/1.1/1.2 (60 chunks de entrenamiento en 1.0 con 465.277 filas y 3.866 caracteres; 16 chunks en 1.1 con 343.050 filas y 3.755 caracteres; 9 chunks en 1.2 con 213.869 filas y 3.490 caracteres) con datos generales de replay y Hanzihai 20k x5. La mezcla conjunta alcanza 2.468.329 filas, con un 41,4% de escritura manuscrita. Las imagenes de CASIA se invirtieron (tinta blanca sobre fondo negro) y se rellenaron a cuadrado por el lado mayor antes del redimensionado a 224x224. No se usaron WS2024 ni Novel-IDS en el entrenamiento.

La release v1.1-1223 es una mezcla de pesos 90/10 entre `joint_all3_e2` (modelo de replay conjunto entrenado una segunda epoca desde el especialista manuscrito) y el modelo general limpio v6 (`v1.1-1222`). Existe ademas una etiqueta `v1.1-1223-hand` con el especialista puro. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de glifos chinos individuales a partir de imagenes en escala de grises de 224x224.
- Generacion de secuencias IDS recursivas a nivel de caracter, en lugar de clasificacion cerrada sobre un conjunto fijo de caracteres.
- Vocabulario abierto: al predecir la descripcion estructural del glifo, puede representar caracteres poco frecuentes o no vistos durante el entrenamiento (referencia de vocabulario abierto: 0,5571 top-1 en J1 test1, entrenado solo con CASIA 1.1 train).
- Reconocimiento de escritura manuscrita ademas de texto impreso, con un componente especifico de senal manuscrita en esta release.
- Decodificacion restringida por gramatica con beam search (beam 5).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo chino (zh).
- Capacidades especiales: no se documentan modos de pensamiento, vision general, audio ni otras modalidades fuera del reconocimiento de glifos.

## Casos de uso

- Digitalizacion de manuscritos chinos historicos: el modelo procesa glifos manuscritos de CASIA-HWDB con un 0,8027 de top-1 en el chunk 1 del test de CASIA 1.1, lo que permite transcribir documentos academicos o de archivo caracter a caracter antes de aplicar un mapeo IDS a Unicode.
- Reconocimiento de caracteres raros o fuera de vocabulario: al emitir IDS en lugar de un indice de clase cerrado, permite identificar glifos de extensiones Unicode poco frecuentes (Ext J: 0,9476 en `vs_char` y 0,7326 en `vs_ids`) que un OCR clasico no cubriria.
- Indexacion y busqueda de corpus documentales: la salida IDS es una representacion estructural normalizable, util para indexar glifos por componentes y construir buscadores sobre colecciones de documentos escaneados.
- Construccion de datasets de entrenamiento para OCR: el modelo puede etiquetar automaticamente glifos recortados de paginas escaneadas, generando pares imagen-IDS que alimenten modelos posteriores.
- Analisis paleografico y de variantes de escritura: la representacion IDS recursiva permite comparar la estructura de componentes entre variantes de un mismo caracter en estudios de evolucion de la escritura.
- Validacion en pipelines de digitalizacion masiva: con 30,5 M de parametros y entrada de 224x224, la inferencia es ligera y puede ejecutarse por lotes en GPU de consumo para procesar miles de glifos recortados por hora.
- Integracion en herramientas de edicion de texto chino: dado un glifo dibujado o capturado, devolver su IDS para busqueda o insercion en editores especializados.

## Benchmarks y rendimiento

Metricas principales: top-1 tras el normalizador determinista de equivalencia IDS.

### General

| Benchmark | Metrica | v1.1-1222 (clean v6) | v1.1-1223 | Delta |
|---|---|---:|---:|---:|
| Hanzihai 20k | overall | 0,8458 | 0,8603 | +1,45 |
| Hanzihai 20k | any@5 | 0,9157 | 0,9289 | +1,32 |
| WS2024 | `vs_ids` top-1 | 0,9482 | 0,9401 | -0,81 |
| WS2024 | any@5 | 0,9700 | 0,9690 | -0,10 |
| Ext J | `vs_char` | 0,9544 | 0,9476 | -0,68 |
| Ext J | `vs_ids` | 0,7371 | 0,7326 | -0,45 |

### Escritura manuscrita

| Dataset | Metrica | v1.1-1223 | v1.1-1223-hand (especialista) |
|---|---|---:|---:|
| CASIA 1.1 test chunk1 (7.756) | `vs_ids` top-1 | 0,8027 | 0,8235 |
| CASIA 1.1 test chunk1 | any@5 | 0,9234 | 0,9346 |
| CASIA 1.1 test chunk2 (7.755) | `vs_ids` top-1 | 0,6753 | 0,7123 |
| CASIA 1.1 test chunk2 | any@5 | 0,8375 | 0,8647 |
| Open-vocabulary J1 (solo 1.1 train), test1 | `vs_ids` top-1 | 0,5571 | no disponible |

Datos adicionales de la version `v1.1-1223-hand`: Hanzihai 0,8619, WS2024 0,9380, Ext J 0,9432/0,7289. La brecha entre test1 y test2 es real (test2 es mas dificil). En el modelo J1 de vocabulario abierto, entrenado solo con CASIA 1.1 train, solo 15 de 3.755 caracteres de test se solapan; 0,5571 es la referencia actual de clases no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~30,5 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 122 MB, y en fp16 unos 61 MB, a lo que se suma el estado de activaciones y los haces de decodificacion (beam 5).
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la model card solo documenta carga directa con PyTorch y `safetensors` (`load_file` + `IDSOCRModel` + `IDSTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo no es un LLM de texto y su decodificacion con gramatica se implementa en `tools/ws2024.py`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos externos. Las unicas comparaciones documentadas son internas entre variantes del propio modelo:

| Variante | Enfoque | Hanzihai 20k | WS2024 `vs_ids` | Ext J `vs_ids` | CASIA 1.1 test1 / test2 | Licencia |
|---|---|---:|---:|---:|---:|---|
| v1.1-1223 | 90% joint_all3_e2 + 10% clean v6 | 0,8603 | 0,9401 | 0,7326 | 0,8027 / 0,6753 | Apache-2.0 |
| v1.1-1223-hand | especialista manuscrito puro | 0,8619 | 0,9380 | 0,7289 | 0,8235 / 0,7123 | Apache-2.0 |
| v1.1-1222 | clean v6 general | 0,8458 | 0,9482 | 0,7371 | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- La release v1.1-1223 no es uniformemente mejor que clean v6: mejora Hanzihai (+1,45) pero empeora WS2024 (-0,81) y Ext J (-0,68 en `vs_char`, -0,45 en `vs_ids`). Para evaluacion general estricta se recomienda mantener `v1.1-1222`; para maximo rendimiento en manuscrito, `v1.1-1223-hand`.
- La brecha de rendimiento entre CASIA 1.1 test chunk1 (0,8027) y chunk2 (0,6753) es significativa; el chunk2 es sustancialmente mas dificil.
- En escenario de vocabulario abierto (J1, entrenado solo con CASIA 1.1 train), el top-1 baja a 0,5571; los modelos finales usan datos 1.0/1.1/1.2 y por tanto cubren todos los caracteres de test empleados (clases vistas), por lo que las cifras de manuscrito no reflejan el rendimiento real sobre clases completamente nuevas.
- Los datos de entrenamiento CASIA-HWDB tienen licencia de uso academico; las imagenes no se redistribuyen, solo los pesos. Conviene verificar las implicaciones de esa restriccion antes de un uso comercial, aunque los pesos publicados declaren Apache-2.0.
- El modelo solo procesa glifos individuales de 224x224 en escala de grises; no segmenta lineas ni paginas completas, por lo que requiere un paso previo de deteccion y recorte de glifos.
- Para escritura manuscrita es obligatorio aplicar el preprocesado de entrenamiento: invertir imagenes con tinta blanca sobre fondo negro y rellenar a cuadrado antes del redimensionado.
- La funcion `model.generate` es solo una prueba de humo; las metricas publicadas usan la busqueda por haces restringida por gramatica de `tools/ws2024.py`.
- El contexto `{...}` de metadatos de referencia no forma parte del objetivo visual ni de la comparacion normalizada.
- No hay informacion sobre sesgos, tasas de alucinacion en la representacion IDS ni comportamiento fuera del idioma chino; el modelo esta etiquetado exclusivamente para zh.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kushim-Jiang/ids-ocr
- Dataset CASIA-HWDB en Hugging Face: https://huggingface.co/datasets/UndefinedCpp/casia-char-1
- CASIA-HWDB (original, licencia academica): https://nlpr.ia.ac.cn/databases/handwriting/Download.html
