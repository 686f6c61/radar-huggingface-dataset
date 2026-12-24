# cyttic/exp42-ctc-b3-p0ft-k12p

## Resumen

`exp42-ctc-b3-p0ft-k12p` es un modelo de reconocimiento de texto manuscrito (lector CTC) desarrollado por el usuario `cyttic` para el corpus histórico Pinkas, un conjunto de manuscritos judíos anotados a nivel de linea. Se trata de un finetune del modelo base `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` realizado sobre 326 lineas reales del dataset Pinkas correspondientes a 12 paginas adaptadas, con semilla 42. El identificador sigue el esquema de nomenclatura del autor: `b3` (ronda o bloque), `k12` (paginas), `p0ft` (fine-tuning con probabilidad 0) y `s42` (seed).

El modelo resuelve el problema de transcripcion automatica de lineas manuscritas en documentos historicos, empleando una cabeza de decodificacion CTC (Connectionist Temporal Classification) sobre un backbone de tipo vision transformer. Con aproximadamente 87,3 millones de parametros y un repo de 0,3 GB en formato safetensors, es un modelo compacto orientado a investigacion academica mas que a produccion generalista.

Su relevancia radica en que documenta un experimento reproducible de ajuste fino sobre muy pocos datos (326 lineas) con una evaluacion greedy sobre 3 paginas de desarrollo (108 lineas), reportando CER de 0,3618 y WER de 0,8700. Es un punto de partida empirico para quienes trabajan en HTR (Handwritten Text Recognition) de manuscritos historicos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con cabeza CTC; backbone de exp39-ctc-human10bi-hhdgeom-llmgen-50k |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion generica) |
| Idiomas soportados | No disponibles (entrenado sobre texto manuscrito historico del corpus Pinkas; alfabeto hebreo previsiblemente, no confirmado en la model card) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC basado en un backbone ViT (el nombre del run indica "vit CTC reader"), heredado de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`. La cabeza CTC permite alinear secuencias de caracteres con la imagen de la linea sin necesidad de segmentacion manual a nivel de caracter, lo cual es especialmente util en manuscritos historicos donde la cursiva dificulta la segmentacion.

El entrenamiento consiste en un finetune del modelo base sobre 326 lineas reales del dataset Pinkas repartidas en 12 paginas adaptadas, con semilla 42. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo CTC puro). La evaluacion greedy sobre 3 paginas de desarrollo (108 lineas, con contraste estirado) reporta CER 0,3618 y WER 0,8700. El repo incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar el procedimiento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (HTR) mediante decodificacion CTC greedy.
- Transcripcion de documentos historicos del corpus Pinkas (manuscritos judios).
- Robustez parcial ante contraste bajo: la evaluacion aplica contraste estirado a las paginas de desarrollo.
- Capacidad de finetune sobre muy pocos datos (326 lineas) partiendo de un modelo base pre-entrenado.
- No se reporta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de archivos historicos judios: transcribir lineas de libros de actas o registros comunales (Pinkas) para su inclusion en bases de datos de humanidades digitales, aprovechando que el modelo esta ajustado especificamente sobre 326 lineas reales del corpus.
- Generacion de transcripciones preliminares para revision humana: el CER de 0,3618 y WER de 0,8700 son demasiado altos para transcripcion automatica final, pero sirven como borrador inicial (pre-anotacion) que un transcriptor corrige, reduciendo el coste frente a teclear desde cero.
- Investigacion en HTR con datos escasos: usar el modelo y sus artefactos (`results.json`, `dev_predictions.tsv`, log) como linea base reproducible para comparar tecnicas de adaptacion de dominio o data augmentation en manuscritos historicos.
- Aumento de datos para entrenamiento: las predicciones imperfectas del modelo sobre nuevas paginas pueden emplearse para filtrar regiones o iniciar un ciclo de autoentrenamiento supervisado por humanos.
- Pipeline de segmentacion y transcripcion de lineas: integrar el modelo tras un segmentador de lineas que recorte paginas escaneadas en tiras, pasando cada tira al lector CTC para obtener texto por linea con coordenadas asociadas.
- Evaluacion de robustez ante preprocesado: comparar el efecto de tecnicas de mejora de imagen (estirado de contraste, binarizacion, deskewing) sobre la calidad de transcripcion, usando las 108 lineas de desarrollo como conjunto de control.
- Docencia en reconocimiento de patrones: emplear un modelo de 87 millones de parametros y 0,3 GB como ejemplo compacto y ejecutable en CPU/GPU modesta para ensenar decodificacion CTC y fine-tuning con datasets pequenos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de evaluacion propia sobre el conjunto de desarrollo:

| Metrica | Valor | Conjunto | Decodificacion |
|---|---|---|---|
| CER | 0,3618 | 3 paginas de desarrollo, 108 lineas (contraste estirado) | Greedy |
| WER | 0,8700 | 3 paginas de desarrollo, 108 lineas (contraste estirado) | Greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones frente a otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB en safetensors; con 87,3 millones de parametros en FP32 serian unos 0,35 GB de pesos, y en FP16 unos 0,18 GB, mas activaciones y buffers de decodificacion (del orden de pocas centenas de MB adicionales para una pagina de documento).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; cabe con holgura en RTX 3060, RTX 4090, A100 o H100, aunque estos ultimos estan sobredimensionados para el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente e incluso en CPU para inferencia de una sola linea.
- Opciones de despliegue: no se documentan en la model card; al estar en safetensors es compatible con frameworks de PyTorch/Transformers y herramientas genericas como ONNX Runtime u Optimum, y con llama.cpp/Ollama solo si existe una conversion a GGUF del backbone ViT (no documentada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k12p | 87,3 M | No disponible | HTR linea (CTC) | CC-BY-NC-SA-4.0 | Hugging Face (cyttic) |
| exp39-ctc-human10bi-hhdgeom-llmgen-50k (modelo base) | No disponible | No disponible | HTR linea (CTC) | No disponible | Hugging Face (cyttic) |
| Otros modelos HTR de manuscritos historicos | No disponible | No disponible | HTR | Variable | No disponible en la informacion proporcionada |

La unica comparativa documentada es frente a su propio modelo base, del que hereda la arquitectura ViT + CTC. No se dispone de cifras comparativas de benchmarks frente a alternativas en la informacion de la busqueda web.

## Limitaciones y advertencias

- Calidad de transcripcion insuficiente para uso final: CER de 0,3618 y WER de 0,8700 implican que mas de un tercio de caracteres y la mayoria de palabras se transcriben con errores; requiere revision humana obligatoria.
- Evaluacion sobre muy pocas paginas: 108 lineas de desarrollo pueden no representar la variabilidad de un archivo completo; no hay conjunto de test independiente reportado.
- Entrenamiento con datos limitados: el finetune usa solo 326 lineas reales, lo que aumenta el riesgo de sobreajuste a las 12 paginas adaptadas y reduce la generalizacion a otros escribanos o documentos.
- Sesgo de dominio: el modelo esta especializado en el corpus Pinkas (manuscritos judios); su rendimiento fuera de ese dominio es desconocido.
- Idioma y alfabeto: no se especifican formalmente; aunque el corpus Pinkas usa escritura hebrea, la model card no lo confirma, por lo que cualquier uso con otros alfabetos requiere validacion previa.
- Licencia no comercial: CC-BY-NC-SA-4.0 prohibe el uso comercial y obliga a compartir derivados bajo la misma licencia, ademas de exigir atribucion; inadecuado para productos comerciales sin permiso explicito del autor.
- Procedencia de datos: el dataset Pinkas se distribuye bajo CC-BY-4.0 y debe atribuirse a Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019.
- Riesgo de alucinacion: en un lector CTC la salida es una secuencia de caracteres restringida por el modelo, sin generacion libre, pero puede producir sustituciones sistematicas plausibles que no corresponden al manuscrito.
- Reproducibilidad: es un experimento identificado como "pilot" (exp42) con 0 descargas y 0 likes, sin documentacion de pipeline ni de idiomas; el soporte y mantenimiento futuros no estan garantizados.
- Restriccion adicional de ShareAlike: cualquier modelo derivado por finetune debe publicarse con la misma licencia, lo que puede ser incompatible con requisitos internos de empresas o proyectos cerrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k12p
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible el enlace directo en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
