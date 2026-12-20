# almost-normal-labs/mori-v1-pocket-global

## Resumen

mori. v1 Pocket Global Dual INT8 Offline Pack es un paquete de identificacion bioacustica offline desarrollado por Almost Normal Labs, distribuido bajo licencia Apache-2.0. No es un modelo generativo ni un LLM, sino un ensemble de clasificadores de audio para reconocimiento de cantos de aves a escala global, con 11.377 taxones cubiertos y un peso total de 182,43 MB.

El paquete combina cuatro componentes: Google Perch 2.0 (ONNX INT8 por canal, opset 18), Cornell BirdNET+ V3.0 Global 12K (ONNX INT8 por canal, opset 18), Cornell Geomodel V3.0.5 Global 14K (ONNX FP16) y las cabezas temporales y de presencia propias de mori. v1 (`mori-v12-p1.1`), de apenas 1,09 MB y sin dependencia de PyTorch. La libreria de ejecucion es onnxruntime, lo que permite despliegue en dispositivos de borde sin GPU dedicada.

Su relevancia radica en que comprime un sistema de identificacion de fauna avicola de cobertura global en un paquete apto para edge AI y entornos sin conectividad, con un benchmark held-out de cinco continentes (WABAD v4, 5,48 h) que documenta el rendimiento del modo INT8 frente a la variante completa de ~760 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de clasificadores de audio: Perch 2.0 + BirdNET+ V3.0 + Geomodel V3.0.5 + cabezas temporales/presencia mori v1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | INT8 por canal (Perch, BirdNET+) y FP16 (Geomodel, cabezas temporales) |
| Idiomas soportados | no disponible (clasificacion de audio, sin interfaz de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18), con etiquetas en JSON |
| Tamano del paquete | 182,43 MB (repo 0,2 GB) |
| Taxones cubiertos | 11.377 |
| Runtime | onnxruntime |
| Dependencia de PyTorch | Ninguna |

## Arquitectura y entrenamiento

El paquete es un ensemble de inferencia, no un modelo entrenado de cero por Almost Normal Labs. Se apoya en tres modelos preentrenados de terceros: Perch 2.0 de Google (extractor de embeddings bioacusticos, cuantizado a INT8 por canal), BirdNET+ V3.0 Global 12K de Cornell (clasificador de 12.000 clases, INT8 por canal) y Geomodel V3.0.5 Global 14K de Cornell (modelo geografico de 14.000 clases, FP16). Sobre ellos se anaden las cabezas propias de mori. v1 (`mori-v12-p1.1`): una cabeza temporal FP16 de 1,08 MB, una cabeza de presencia y metadatos de runtime, con un total de ~1,09 MB y sin requerir PyTorch.

La innovacion tecnica destacable es la fusion expert-gated: el paquete combina las salidas de Perch y BirdNET+ mediante parametros de fusion (`v11_fusion_params.json`) y aplica las cabezas temporales y de presencia para filtrar detecciones a nivel de ventana y de grabacion. El resultado es un sistema que reduce falsos positivos (especies fantasma) y aprovecha informacion temporal multi-ventana. La cuantizacion INT8 por canal permite ejecutar el ensemble completo en CPU o dispositivos de borde, con un coste de ~182 MB frente a los ~760 MB de la variante PC.

No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento ni sobre el uso de RLHF/DPO, ya que no aplica a este tipo de modelo de clasificacion.

## Capacidades

- Clasificacion de cantos de aves a escala global con 11.377 taxones.
- Inferencia offline sin conectividad ni dependencia de PyTorch.
- Ejecucion en dispositivos de borde mediante onnxruntime (CPU, ARM, edge AI).
- Fusion de dos extractores/clasificadores (Perch 2.0 y BirdNET+ V3.0) con parametros de fusion configurables.
- Cabezas temporales y de presencia para razonamiento multi-ventana y filtrado de detecciones.
- Soporte de cuantizacion INT8 por canal y FP16 para distintos componentes.
- No dispone de generacion de texto, tool calling, agentes, vision ni capacidades multilingues de texto.

## Casos de uso

- Monitorizacion acustica de biodiversidad en campo: el paquete se despliega en grabadoras autonomos o Raspberry Pi con onnxruntime, identificando especies en tiempo real sin conexion gracias a sus 182 MB y su ejecucion en CPU.
- Estaciones de anillamiento y censos ornitologicos: procesado por lotes de grabaciones multi-hora con las cabezas temporales y de presencia, que reducen especies fantasma respecto a clasificadores de ventana unica.
- Vigilancia de especies protegidas o invasoras: el catalogo global de 11.377 taxones permite detectar especies raras o introducidas en entornos remotos sin actualizar modelos en linea.
- Investigacion ecologica a gran escala: inferencia offline en repositorios de audio historicos de cinco continentes, con benchmark documentado (WABAD v4) para validar resultados.
- Educacion y ciencia ciudadana: aplicaciones moviles o de escritorio que identifican cantos en campo sin subir audio a la nube, reduciendo costes y riesgos de privacidad.
- Integracion en pipelines de bioacustica: la salida JSON de etiquetas y parametros de fusion permite encadenar la clasificacion con analisis posteriores (ocupacion, fenologia, indices acusticos).
- Despliegue en entornos con restricciones de conectividad o soberania de datos: al ser Apache-2.0 y offline, es apto para administraciones y ONG que no pueden enviar audio a servicios externos.

## Benchmarks y rendimiento

Benchmark held-out de cinco continentes (WABAD v4, 5,48 h, TTA de 3 vistas equitativas):

| Metrica | mori. v1 PC (~760 MB) | mori. v1 Pocket (182,43 MB) |
|---|---:|---:|
| Macro AP (>=3 ventanas) | 0,5410 | 0,5190 |
| Micro AP | 0,4291 | 0,4192 |
| Window F1 | 0,4216 | 0,3879 |
| Window Precision | 0,6600 | 0,5976 |
| Window Recall | 0,3390 | 0,3300 |
| Recall @ 80% Precision | 0,2435 | 0,1419 |
| Recording-level AP | 0,4853 | 0,5142 |
| Brier score | 0,00047 | 0,00511 |
| Ghost species (total, 5 sitios) | 36 | 78 |

Desglose por sitio (Pocket INT8 inductivo):

| Sitio | Macro AP (>=3) | Window F1 | R@P80 | Ghost spp. |
|---|---:|---:|---:|---:|
| DEVA (OC) | 0,7120 | 0,4797 | 0,1683 | 2 |
| BMT (SA) | 0,5013 | 0,5854 | 0,3988 | 21 |
| DONG (AS) | 0,5085 | 0,2026 | 0,0727 | 12 |
| BOLIN (EU) | 0,3543 | 0,3531 | 0,0005 | 30 |
| BUR (AF) | 0,5188 | 0,3186 | 0,0694 | 13 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el paquete completo ocupa 182,43 MB en disco y puede ejecutarse en CPU con onnxruntime.
- GPU recomendadas: no disponible; el diseno es para edge AI y CPU. Cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no se documentan requisitos especificos.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con runtime ONNX, aunque el objetivo declarado es CPU y dispositivos de borde.
- Opciones de despliegue: onnxruntime (libreria declarada), con soporte en Python, C++, C#, Java y entornos moviles/embebidos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Taxones | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| mori. v1 Pocket Global Dual INT8 | 182,43 MB | 11.377 | ONNX INT8/FP16 | Apache-2.0 | Ensemble Perch 2.0 + BirdNET+ V3.0 + Geomodel + cabezas mori |
| mori. v1 PC | ~760 MB | 11.377 | no disponible | Apache-2.0 | Variante completa del mismo proyecto; mayor Macro AP (0,5410 vs 0,5190) |
| Google Perch 2.0 | no disponible | no disponible | ONNX (en este paquete) | no disponible | Componente del ensemble; extractor de embeddings bioacusticos |
| Cornell BirdNET+ V3.0 Global 12K | no disponible | ~12.000 | ONNX (en este paquete) | no disponible | Componente del ensemble; clasificador global de aves |

No se dispone de datos independientes de rendimiento de los componentes por separado ni de otros paquetes offline comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento es desigual por region: en BOLIN (Europa) el Recall @ 80% Precision cae a 0,0005 y se registran 30 especies fantasma, frente a 2 en DEVA. No es apto como unico sistema de decision en regiones con bajo rendimiento sin validacion local.
- La cuantizacion INT8 reduce precision frente a la variante PC: Window Precision baja de 0,6600 a 0,5976 y Ghost species sube de 36 a 78.
- El Recall @ 80% Precision de la variante Pocket (0,1419) es sustancialmente inferior al de la variante PC (0,2435), lo que limita su uso en escenarios que exijan alta precision.
- Sesgos conocidos: no disponible; el benchmark cubre cinco sitios y cinco continentes, pero no se documenta la distribucion completa de taxones ni posibles sesgos geograficos o taxonomicos.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de falsos positivos (especies fantasma) documentado en el benchmark.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; los componentes de terceros (Perch 2.0, BirdNET+, Geomodel) pueden tener sus propias condiciones que el autor no detalla en la model card.
- Caveat para produccion: el paquete no incluye pipeline de preprocesado de audio ni codigo de inferencia en la model card; es necesario consultar el repositorio de GitHub para la integracion completa.
- No se documentan idiomas ni interfaz de texto; cualquier capa de presentacion debe construirse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/almost-normal-labs/mori-v1-pocket-global
- Repositorio GitHub: https://github.com/almost-normal-labs/mori
- Checksums: `SHA256SUMS.txt` (en el repositorio de Hugging Face)
- Evaluacion completa: `report_v12_global_dual_int8.json` (en el repositorio de Hugging Face)
