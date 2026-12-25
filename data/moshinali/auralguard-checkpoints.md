# MoshinAli/auralguard-checkpoints

## Resumen

AuralGuard es un conjunto de artefactos reproducibles (checkpoints, manifiestos, puntuaciones y registros) publicado por MoshinAli para la deteccion de voz sintetica generada por IA, es decir, deteccion de deepfakes de audio y anti-spoofing. El repositorio acompana al articulo *AuralGuard: A Reproducible Multi-Corpus Evaluation of Multi-View One-Class Detection of AI-Generated Speech* y agrupa seis sistemas: cuatro lineas base (LFCC-LCNN, RawNet2, AASIST y WavLM-Large en configuracion one-class de vista unica) y dos versiones del sistema propuesto (AuralGuard v1 y v2).

El modelo principal se construye sobre `microsoft/wavlm-large` (transformer de audio de gran tamano, aproximadamente 317 millones de parametros en su version base) y aplica deteccion one-class multi-vista: todas las variantes se entrenaron exclusivamente con la particion de entrenamiento de ASVspoof 2019 LA y se evaluaron sin adaptacion en tres corpus (ASVspoof 2019 LA eval, In-the-Wild y WaveFake). Su relevancia actual radica en la trazabilidad: incluye sumas SHA-256, manifiestos de evaluacion, puntuaciones por ensayo y registros de semillas y ablaciones, lo que permite reproducir las tablas del articulo.

El repositorio ocupa 138,3 GB, lo que refleja que no se distribuye un unico modelo ligero sino el paquete completo de pesos, estados de optimizador, puntuaciones y registros. La tarea declarada en el pipeline es `audio-classification`, con licencia MIT para el codigo y los parametros anadidos por este trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en WavLM-Large (transformer de audio) con fusion multi-vista; incluye lineas base LFCC-LCNN, RawNet2 y AASIST |
| Parametros totales | No disponible de forma explicita; el backbone WavLM-Large tiene aproximadamente 317 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | MIT para el codigo y los parametros anadidos; WavLM-Large y los datasets conservan sus propias licencias |
| Formato de pesos | PyTorch pickle (`best.ckpt`) con pesos, estado del optimizador y configuracion de entrenamiento |

## Arquitectura y entrenamiento

El sistema se apoya en WavLM-Large como extractor de representaciones de voz y anade una rama de artefactos y una fusion con compuerta (gated fusion) entre vistas. La deteccion es one-class: el modelo se entrena solo con audio genuino de la particion de entrenamiento de ASVspoof 2019 LA, sin ejemplos de spoofing durante el entrenamiento. El pipeline incorpora tecnicas de aumento de datos (RawBoost), una funcion de perdida contrastiva (SupCon) y una fusion con compuerta cuya conexion residual cambia entre versiones: v1 aplica la normalizacion como LN(g·a + (1−g)·b + F_A), mientras que v2 la aplica fuera, LN(...) + F_A.

Todos los sistemas se evaluaron sin adaptacion en tres corpus: ASVspoof 2019 LA eval, In-the-Wild y WaveFake. El repositorio documenta ablaciones sistematicas (sin RawBoost, sin compuerta, sin rama B, sin SupCon) y repeticiones con distintas semillas (7, 43, 1234 y 2024), lo que permite medir la varianza del entrenamiento. No se especifica el numero de tokens o horas de audio de entrenamiento en la informacion disponible.

## Capacidades

- Clasificacion binaria de audio como genuino o sintetico (deteccion de deepfakes de voz y anti-spoofing).
- Deteccion one-class: el modelo se entrena solo con voz genuina y puntua la desviacion respecto a esa distribucion.
- Evaluacion multi-corpus sin adaptacion de dominio (ASVspoof 2019 LA, In-the-Wild, WaveFake).
- Produccion de puntuaciones por ensayo en formato `.npz` (puntuacion, etiqueta e identificador) para analisis posterior.
- Reproducibilidad mediante manifiestos, registros de entrenamiento y sumas SHA-256.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento.

## Casos de uso

- Revision de llamadas entrantes en centros de atencion: el modelo puede puntuar cada grabacion corta y marcar aquellas con elevada desviacion respecto a voz genuina, usando la rama WavLM-Large, que obtuvo un EER del 2,47 % en ASVspoof 2019 LA eval.
- Analisis forense preliminar de audio: como filtro de tamizaje en un flujo con revision humana, aprovechando las puntuaciones por ensayo y los umbrales calibrados por corpus documentados en el articulo.
- Investigacion reproducible en anti-spoofing: el repositorio permite replicar tablas y comparar sistemas con los mismos manifiestos y semillas, lo que resulta util para publicar resultados comparables.
- Evaluacion de modelos de sintesis de voz: usar WaveFake y sus puntuaciones para medir cuanto se detecta un generador concreto antes de su despliegue.
- Auditoria de calidad de datos de voz: detectar muestras sospechosas en corpus de entrenamiento de sistemas ASR o de reconocimiento de hablante.
- Integracion en pipelines de moderacion de contenido: clasificacion por lotes de archivos de audio usando los scripts `reproduce_tables.py` y `auralguard-predict` incluidos en el repositorio de codigo.
- Estudio de robustez de dominio: emplear las repeticiones con semillas y ablaciones para estimar la varianza del detector antes de fijar umbrales en produccion.

## Benchmarks y rendimiento

Equal error rate en porcentaje (menor es mejor), segun el articulo. Todos los sistemas se entrenaron solo con ASVspoof 2019 LA train y se probaron sin adaptacion.

| Carpeta en `checkpoints/` | Sistema | Mejor epoca | ASVspoof 2019 LA eval | In-the-Wild | WaveFake |
|---|---|---:|---:|---:|---:|
| `b1_lcnn` | B1 LFCC-LCNN | 7 | 16,30 | 52,70 | 42,09 |
| `b2_rawnet2` | B2 RawNet2 | 26 | 8,99 | 38,08 | 49,85 |
| `b3_aasist` | B3 AASIST | 36 | 10,63 | 42,33 | 50,64 |
| `b5_wavlm_ocs` | B5 WavLM-Large, one-class, vista unica | 12 | 2,47 | 17,31 | 29,59 |
| `auralguard_v1` | AuralGuard v1 | 17 | 6,58 | 25,73 | 34,55 |
| `auralguard_v2` | AuralGuard v2 | 6 | 5,27 | 19,90 | 30,23 |

Repeticiones de v2 (solo ASVspoof 2019 LA eval):

| Carpeta | Cambio respecto a v2 | Mejor epoca | EER |
|---|---|---:|---:|
| `seed_7` | semilla 7 | 14 | 2,72 |
| `seed_43` | semilla 43 | 19 | 5,49 |
| `seed_1234` | ninguna (referencia de la ablacion) | 6 | 3,36 |
| `seed_2024` | semilla 2024 | 29 | 2,92 |
| `ablation_no_rawboost` | sin RawBoost | 14 | 2,92 |
| `ablation_no_gate` | concatenacion en lugar de fusion con compuerta | 13 | 3,58 |
| `ablation_no_viewb` | sin la rama de artefactos | 9 | 2,69 |
| `ablation_no_supcon` | sin la perdida contrastiva | 14 | 3,22 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para el backbone WavLM-Large (aproximadamente 317 M de parametros), en FP32 se situaria en torno a 1,3 GB solo de pesos, y en FP16 alrededor de 0,6–0,7 GB; el estado del optimizador que acompana al checkpoint incrementa notablemente el tamano en disco pero no es necesario en inferencia.
- GPU recomendadas: no disponibles en la informacion del repositorio. El modelo cabe previsiblemente en GPU de consumo con al menos 8 GB de VRAM para inferencia de audio por fragmentos, aunque no se publican requisitos oficiales.
- Despliegue: los checkpoints son archivos PyTorch (`.ckpt`) cargados con el paquete Python del repositorio `MIHMahmudEli/auralguard`; no hay conversiones a GGUF, ONNX ni soporte declarado para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Consumo en disco: el repositorio completo ocupa 138,3 GB; el script `download_artifacts.py --ckpt auralguard_v2` permite descargar un checkpoint concreto en lugar de todo el paquete.

## Comparativa con modelos similares

| Modelo | Base | EER ASVspoof 2019 LA eval | EER In-the-Wild | EER WaveFake | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AuralGuard v2 (este repo) | WavLM-Large multi-vista one-class | 5,27 | 19,90 | 30,23 | MIT (codigo y parametros propios) | Hugging Face |
| B5 WavLM-Large one-class (incluido en el repo) | WavLM-Large vista unica | 2,47 | 17,31 | 29,59 | MIT (parametros propios) | Hugging Face |
| AASIST (B3 en el repo) | Red anti-spoofing | 10,63 | 42,33 | 50,64 | MIT (parametros propios) | Hugging Face |
| RawNet2 (B2 en el repo) | Red end-to-end | 8,99 | 38,08 | 49,85 | MIT (parametros propios) | Hugging Face |

## Limitaciones y advertencias

- La puntuacion s = −cos θ no es una probabilidad calibrada; el error de calibracion esperado de v2 es 0,46 en dominio.
- Las tasas de error aumentan drasticamente fuera del dominio de entrenamiento; los umbrales del articulo se eligieron en cada conjunto de prueba, por lo que no deben reutilizarse sin recalibrar.
- La linea base de vista unica B5 tiene un error menor que ambas versiones de AuralGuard en los tres corpus.
- Los modelos no deben usarse como evidencia sobre la autenticidad de una grabacion.
- Los checkpoints son archivos pickle de PyTorch: deben cargarse solo desde este repositorio y verificarse con `SHA256SUMS` antes de usarlos.
- Las configuraciones almacenadas de los seis checkpoints principales contenian un token de acceso que fue sobrescrito con caracteres de relleno; los tensores son identicos al original y `PROVENANCE.json` lista ambos hashes.
- Los registros de las ejecuciones originales de entrenamiento de los seis sistemas principales no estan disponibles.
- Solo hay soporte declarado para ingles; no se especifican otros idiomas.
- La licencia MIT cubre el codigo y los parametros anadidos por este trabajo, pero WavLM-Large y los datasets conservan sus propias licencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MoshinAli/auralguard-checkpoints
- Modelo base WavLM-Large: https://huggingface.co/microsoft/wavlm-large
- Codigo del proyecto: https://github.com/MIHMahmudEli/auralguard
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/MohsinElis/auralguard-deepfake-detector
- Contacto del autor correspondiente: md.rakibul.islam@mdu.se
