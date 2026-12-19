# cun-research/CunCAPU

## Resumen

CunCAPU es un modelo compacto de restauracion de mayusculas y puntuacion para vietnamita, desarrollado por Cun Research y publicado en Hugging Face bajo el identificador `cun-research/CunCAPU`. Resuelve un problema muy concreto del procesado de texto vietnamita: recuperar mayusculas y signos de puntuacion en transcripciones ASR, subtitulos, texto sin diacriticos o entradas escritas en mayusculas, tareas habituales en pipelines de voz a texto y normalizacion de corpus.

Se trata de una red de convolucion dilatada de tipo TCN con dos cabezas (puntuacion y capitalizacion), destilada a partir del modelo profesor viBERT-CAPU GECToR (`dragonSwing/vibert-capu`, CC-BY-SA-4.0) y datos gold de Wikipedia. El modelo base tiene 5.958.955 parametros y una variante lite de 2.154.235 parametros; se distribuye en formato ONNX (FP32 e INT8) para inferencia en CPU y dispositivos edge mediante ONNX Runtime.

Su relevancia actual radica en la relacion tamano/rendimiento: el artefacto INT8 recomendado ocupa 6,11 MB frente a los 459,45 MB del profesor en FP32, con una exactitud superior en el conjunto gold (0,88 frente a 0,68) y una latencia de 0,39 ms por frase en un hilo de CPU. La longitud de contexto no se especifica de forma explicita en la informacion disponible, aunque la model card menciona correccion de ventanas para textos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN de convolucion dilatada con dos cabezas (puntuacion y capitalizacion) |
| Parametros totales | 5.958.955 (base); 2.154.235 (lite) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; soporta textos largos mediante ventanas |
| Tipos de cuantizacion | INT8 estatico y FP32 |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | CC-BY-SA-4.0 (pesos); Apache-2.0 (codigo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

CunCAPU emplea una red de convolucion temporal dilatada (TCN) con dos cabezas de salida, una para etiquetas de puntuacion y otra para etiquetas de capitalizacion. El perfil base tiene dimension oculta de 320, embedding de 160 y 7 bloques con dilataciones de 1 a 64. El perfil lite reduce la dimension oculta a 160, el embedding a 80 y usa 6 bloques con dilataciones de 1 a 32, compartiendo el mismo vocabulario (`vocab.json`) que el perfil base.

El entrenamiento combina destilacion de conocimiento desde el profesor viBERT-CAPU GECToR (en variantes ONNX int4 y fp32, no empaquetadas en esta release) con datos gold de Wikipedia escritos a mano. Los datos de entrenamiento incluyen etiquetas silver generadas por el profesor y frases gold verificadas manualmente; la model card indica que los conjuntos de test congelados se comprueban para detectar solapamiento con los datos de entrenamiento antes de cada ejecucion. La actualizacion del 18 de diciembre de 2026 incorpora 1,6 millones de filas nuevas de Wikipedia y web real, robustez frente a entradas en mayusculas, en Title Case y sin diacriticos, una regla intrinseca de capitalizacion y sentencia (sin mayuscula tras coma) y la opcion `join_lines=True` para subtitulos y ASR.

## Capacidades

- Restauracion de puntuacion en vietnamita (comas, puntos, signos de interrogacion y exclamacion).
- Restauracion de capitalizacion (mayusculas iniciales, nombres propios, Title Case y ALL CAPS).
- Clasificacion por token (`token-classification`) con dos cabezas especializadas.
- Procesamiento de textos largos mediante ventanas corregidas para evitar errores de segmentacion.
- Robustez frente a entradas escritas sin diacriticos, en mayusculas o en Title Case.
- Tratamiento de numeros como contexto para la prediccion de puntuacion y capitalizacion.
- Opcion de unir lineas (`join_lines=True`) para subtitulos y salidas de ASR.
- Inferencia offline en CPU y dispositivos edge a traves de ONNX Runtime.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de etiquetado por token.

## Casos de uso

- Postprocesado de transcripciones ASR: el modelo recibe la salida sin puntuacion ni mayusculas de un sistema de reconocimiento de voz y devuelve el texto con puntuacion y capitalizacion restauradas, usando `join_lines=True` para unir segmentos de subtitulos; su tamano de 6,11 MB permite ejecutarlo en el mismo dispositivo que el ASR.
- Normalizacion de subtitulos y videos: en pipelines de subtitulado automatico, restaura puntuacion y mayusculas en fragmentos cortos con latencias de 0,39 ms por frase en CPU, lo que permite procesar horas de material sin GPU.
- Limpieza de corpus vietnamita para entrenamiento: convierte texto web, foros o comentarios en mayusculas o sin diacriticos a una forma canonicamente puntuada, con una exactitud de palabra de 0,912 en entradas ALL CAPS y 0,886 en texto sin diacriticos segun la model card.
- Correccion de texto introducido por teclado sin diacriticos: en aplicaciones de mensajeria o formularios, el modelo reconstruye mayusculas y puntuacion de entradas como "ha noi la thu do cua viet nam" antes de almacenarlas o mostrarlas.
- Etiquetado de datos para entrenamiento de modelos mayores: al ser un modelo destilado rapido (28.324 silabas/s en INT8 base a un hilo), puede usarse como anotador automatico de grandes volumenes de texto vietnamita para construir datasets silver.
- Procesamiento en dispositivos edge y moviles: el perfil lite INT8 de 2,25 MB y 53.939 silabas/s a un hilo cabe en memoria de dispositivos con recursos limitados, permitiendo normalizacion de texto offline sin conexion.
- Integracion en pipelines de accesibilidad: transcripcion de audio a texto con puntuacion legible para lectores de pantalla o documentos exportados, donde la ausencia de puntuacion degrada la comprension.

## Benchmarks y rendimiento

La model card declara un resultado global de F1 de 0,98 en el conjunto "Cun Research held-out benchmarks" (metrica no verificada por un tercero). Ademas, se publican resultados por artefacto:

| Artefacto | Tamano | Gold sentence-exact | Held-out punct+case acc | Wiki-gold punct+case acc | Wiki2 punct+case acc |
|---|---:|---:|---:|---:|---:|
| `cun-capu-max.onnx` (FP32) | 23,86 MB | 0,88 | 0,9798 | 0,9240 | 0,9189 |
| `cun-capu.onnx` (INT8, recomendado) | 6,11 MB | 0,88 | 0,9800 | 0,9239 | 0,9191 |
| `cun-capu-lite.onnx` (INT8) | 2,25 MB | 0,96 | 0,9776 | 0,9218 | 0,9105 |

Resultados de `restore()` sobre texto no visto (actualizacion del 18 de diciembre de 2026):

| Suite | Antes (word acc / punct F1) | Ahora (word acc / punct F1) |
|---|---|---|
| 6 ensayos held-out (parrafos) | 0,879 / 0,358 | 0,914 / 0,537 |
| Articulos de Wikipedia held-out (parrafos) | 0,841 / 0,363 | 0,920 / 0,659 |
| Web fuera de dominio (FineWeb-2 test, parrafos) | 0,861 / 0,370 | 0,910 / 0,549 |
| Entrada ALL CAPS (word acc) | 0,151 | 0,912 |
| Texto sin diacriticos (word acc / punct F1) | 0,538 / 0,119 | 0,886 / 0,408 |
| Mayuscula tras coma (3 conjuntos de parrafos) | 93 | 14 |
| Velocidad base INT8, 1 hilo (silabas/s) | 8.817 | 28.324 |
| Velocidad lite INT8, 1 hilo (silabas/s) | 19.539 | 53.939 |

Comparativa con los backends del profesor original:

| Backend | Tamano | Gold exact | Wiki exact | Warm ms/frase | Cold start | Peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| viBERT-CAPU FP32 (profesor) | 459,45 MB | 0,68 | 0,337 | 130,8 | 2,33 s | 623 MB |
| viBERT-CAPU INT8 (profesor) | 115,71 MB | 0,76 | 0,340 | 43,1 | 0,74 s | 249 MB |
| viBERT-CAPU INT4 pruned (despliegue Cun) | 49,03 MB | 0,60 | 0,300 | 137,1 | 0,59 s | 155 MB |
| CunCAPU v1.0.0 (INT8) | 6,11 MB | 0,88 | 0,329 | 0,39 | 0,17 s | 79 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para CPU y dispositivos edge mediante ONNX Runtime. El pico de memoria residente (Peak RSS) medido es de 79 MB para el artefacto INT8 base.
- GPU recomendadas: no aplica; no se documenta despliegue en GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: no es el caso de uso principal, pero por su tamano (6,11 MB en INT8) cabe en cualquier GPU consumer si se ejecutase en GPU, aunque no se han publicado datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (libreria oficial), paquete Python opcional `cuncapu` del repositorio de GitHub, y carga directa de `model.onnx` con el contrato descrito en `docs/ONNX_CONTRACT.md`.
- Latencia y throughput estimados: 0,39 ms por frase en caliente y 0,17 s de arranque en frio para el artefacto INT8 base a un hilo de CPU; 28.324 silabas/s (base INT8) y 53.939 silabas/s (lite INT8) a un hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CunCAPU v1.0.0 (INT8) | 5.958.955 (base); 2.154.235 (lite) | no disponible | Gold exact 0,88; held-out 0,9800; 0,39 ms/frase | CC-BY-SA-4.0 (pesos), Apache-2.0 (codigo) | Hugging Face y GitHub |
| viBERT-CAPU FP32 (profesor) | no disponible | no disponible | Gold exact 0,68; wiki exact 0,337; 130,8 ms/frase; 459,45 MB | CC-BY-SA-4.0 | Referenciado como base del modelo |
| viBERT-CAPU INT8 (profesor) | no disponible | no disponible | Gold exact 0,76; wiki exact 0,340; 43,1 ms/frase; 115,71 MB | CC-BY-SA-4.0 | Referenciado como base del modelo |
| viBERT-CAPU INT4 pruned | no disponible | no disponible | Gold exact 0,60; wiki exact 0,300; 137,1 ms/frase; 49,03 MB | CC-BY-SA-4.0 | Referenciado como base del modelo |

No se dispone de informacion sobre otros modelos comparables de restauracion de puntuacion y capitalizacion en vietnamita en la informacion proporcionada.

## Limitaciones y advertencias

- No existen etiquetas dedicadas para `;` ni para `…`: el punto y coma se mapea a coma y los puntos suspensivos se mantienen tal cual.
- Las comas son el signo con menor certeza en textos largos no vistos, segun la propia model card.
- Los signos `!` y `?` se subpredicen en texto conversacional o informal.
- Los bloques CDATA y HTML no estan protegidos como spans, por lo que pueden verse alterados.
- La confianza de las predicciones no esta calibrada.
- El modelo solo soporta vietnamita (`vi`); no se documenta soporte multilingue.
- Es un estudiante destilado y no sustituye a todos los casos de uso del profesor: la model card lo indica explicitamente, aunque en los conjuntos publicados obtiene mejor exactitud gold que el profesor.
- La licencia de los pesos es CC-BY-SA-4.0, lo que impone obligaciones de atribucion y compartir igual para usos derivados; el codigo es Apache-2.0. Es necesario revisar `LICENSE`, `NOTICE.md` y `MODEL_LICENSE.md` antes de uso comercial.
- El resultado global de F1 0,98 del model-index esta marcado como no verificado (`verified: false`).
- La metrica "Wiki exact" de CunCAPU (0,329) es inferior a la del profesor en FP32 (0,337) e INT8 (0,340), aunque las metricas del profesor corresponden a su benchmark de primera release con 300 frases wiki-gold y las de CunCAPU al test wiki held-out del manifiesto actual, por lo que no son directamente comparables.
- No se especifica de forma explicita la longitud de contexto maxima; el comportamiento en textos muy largos depende de la correccion de ventanas implementada en el codigo, no del modelo en si.

## Enlaces

- Hugging Face: https://huggingface.co/cun-research/CunCAPU
- GitHub: https://github.com/cun-research/CunCAPU
- Modelo base (profesor): dragonSwing/vibert-capu
- Documentacion de benchmarks: `docs/BENCHMARK.md` en el repositorio de GitHub
- Contrato ONNX: `docs/ONNX_CONTRACT.md` en el repositorio de GitHub
- Metricas por clase: `models/manifest.json` en el repositorio de GitHub
- Licencias: `LICENSE`, `NOTICE.md`, `MODEL_LICENSE.md` en el repositorio de GitHub
