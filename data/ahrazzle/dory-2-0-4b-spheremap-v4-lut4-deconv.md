# ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4-Deconv

## Resumen

Dory 2.0 4B SphereMap v4 LUT4 Deconv es un checkpoint cuantizado de 8 bits derivado de `ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4`, a su vez una version empaquetada para CUDA del modelo NVIDIA Nemotron-Labs Dory 2.0 4B en BF16. Lo publica el usuario ahrazzle en Hugging Face con licencia OpenMDW 1.1 y orientado exclusivamente a generacion de texto en ingles. Su proposito no es crear un modelo nuevo, sino reducir la divergencia numerica respecto al modelo profesor BF16 mediante una deconvolucion de escalas FP16 por grupo de 64 entradas en las 231 proyecciones de los mixers.

La intervencion es quirurgica: mantiene exactamente las 1.008 claves de tensor, formas y tipos de datos originales, con 0 bytes adicionales de pesos y 0 FLOPs extra por token. El repositorio ocupa 3,0 GB y los metadatos del Hub declaran 2.721.398.112 parametros de pesos completos, aunque la model card indica un checkpoint de 2.949.579.424 bytes con formato empaquetado tipo LUT4. Segun el autor, la aproximacion al profesor BF16 mejora en 24 de 24 ventanas de prueba frente al checkpoint original.

Es relevante para desarrolladores que ya ejecutan el modelo empaquetado con kernels CUDA personalizados y buscan mayor fidelidad al modelo de referencia sin cambiar el pipeline de despliegue ni el coste computacional: los mismos kernels corren sin modificaciones y la unica accion necesaria es sustituir el snapshot y verificar los checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; transformer con 231 proyecciones de mixer y pesos empaquetados mediante LUT4 y mapas esfericos (SphereMap) |
| Parametros totales | 2.721.398.112 segun metadatos del Hub; el modelo se denomina comercialmente como 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (LUT4 empaquetado) con escalas FP16 por grupo de 64 entradas en las proyecciones de mixer; pesos finales de normalizacion en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (etiquetada como other en el Hub) |
| Formato de pesos | safetensors, 1.008 claves, checkpoint de 2.949.579.424 bytes; requiere libreria custom-cuda |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una recalibracion post-entrenamiento de un checkpoint ya cuantizado. El ajuste de deconvolucion se realizo sobre 48 ventanas de entrenamiento de WikiText-2 y 16 ventanas de codigo, utilizando las cuatro pasadas recurrentes y redondeando cada escala a FP16 antes de continuar. La calibracion empleo 16.384 tokens con una mezcla del 75 % de prosa y el 25 % de codigo. Ademas, un ajuste de normalizacion de coste nulo absorbio un factor escalar y una ganancia por canal dentro del peso BF16 de normalizacion final (`model.norm_f.weight`), minimizando KL hacia delante mas 0,05 veces la log-verosimilitud negativa observada sobre ocho pliegues de calibracion.

La seleccion entre variantes (ajuste mixto frente a solo prosa, con y sin ajuste de normalizacion) se hizo sobre 16 ventanas de prosa y 16 de codigo reservadas. Se excluyeron de entrenamiento y seleccion los datasets de preguntas de GSM8K y ARC-Challenge, y el muestreo rechazo cualquier ventana que compartiera ocho tokens consecutivos o 64 caracteres consecutivos con una fuente de test. Los indices empaquetados, los codebooks y la arquitectura no se modificaron.

## Capacidades

- Generacion de texto autoregresiva en ingles con pipeline `text-generation`.
- Modo conversacional, segun los tags del Hub.
- Capacidad de completar y resolver problemas matematicos tipo GSM8K, evaluada por el autor frente al profesor BF16 en KL y perplejidad, sin medicion de exactitud de razonamiento.
- Resolucion de preguntas de opcion multiple tipo ARC-Challenge, evaluada como fidelidad al profesor, no como precision.
- Gestion de codigo: parte de la calibracion usa ventanas de codigo y la evaluacion incluye 16 ventanas de codigo.
- Inferencia con cuantizacion de 8 bits empaquetada (LUT4) mediante kernels CUDA personalizados.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se mencionan capacidades multilingues: el tag de idioma es unicamente `en`.

## Casos de uso

- Despliegue de bajo consumo de VRAM en portatiles con GPU de 8 GiB: el autor valido el modelo en una RTX 3080 Laptop con 8 GiB y compute capability 8.6, lo que permite ejecutar inferencia en texto intemporal de hasta unos cuantos miles de tokens por sesion sin depender de servidores.
- Sustitucion directa en pipelines existentes de SphereMap v4 LUT4: al mantener claves, formas y tipos de tensor identicos, el mismo codigo y los mismos kernels CUDA funcionan sin cambios; solo hay que descargar el snapshot y ejecutar `sha256sum -c SHA256SUMS`.
- Evaluacion de fidelidad de cuantizacion: util para investigadores que miden la degradacion de un modelo cuantizado frente a su profesor BF16; el repositorio incluye `verification_receipt.json` y `NVML_TELEMETRY.json` con mediciones reproducibles.
- Generacion de continuaciones tecnicas cortas en ingles: el ejemplo de la model card usa la pregunta "How can a ring buffer tell full from empty?" con 128 tokens generados, adecuado para respuestas de documentacion o snippets de codigo en herramientas locales.
- Calibracion de recetas de deconvolucion de escalas: el metodo (deconvolucion por grupo de 64 entradas, ajuste de normalizacion con KL y NLL ponderadas) sirve como referencia para quien cuantiza otros modelos empaquetados.
- Pruebas comparativas de rendimiento energetico en GPU consumer: la model card documenta telemetria NVML a unos 100 Hz con 64 pasos por ensayo, reutilizable como plantilla de medicion para otras variantes.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al profesor BF16 en tres conjuntos, con ocho ventanas de 256 tokens objetivo por split:

| Split | Modelo | Forward KL | Perplejidad | Acuerdo top-1 (%) |
|---|---|---|---:|---:|
| WikiText-2 | BF16 | 0,0000000000 | 20,5191313427 | 100,00000000 |
| WikiText-2 | Original | 0,0519495123 | 21,0163328962 | 87,98828125 |
| WikiText-2 | Deconv | 0,0357933911 | 20,9537134713 | 89,79492188 |
| GSM8K | BF16 | 0,0000000000 | 5,2101636606 | 100,00000000 |
| GSM8K | Original | 0,0394308493 | 5,1308737242 | 93,35937500 |
| GSM8K | Deconv | 0,0282559062 | 5,1321362799 | 94,04296875 |
| ARC-Challenge | BF16 | 0,0000000000 | 9,3638159946 | 100,00000000 |
| ARC-Challenge | Original | 0,0318220758 | 9,3441362773 | 91,65039062 |
| ARC-Challenge | Deconv | 0,0255128979 | 9,2530403938 | 92,77343750 |

La brecha de KL frente al profesor se redujo un 31,100 %, un 28,341 % y un 19,826 % en el orden de la tabla, y el checkpoint deconvolucionado gano 24 de 24 ventanas frente al original (el control nulo con escalas permutadas gano 0 de 24).

En continuaciones codiciosas de 16 tokens a partir de los primeros 32 tokens de cada ventana:

| Split | Modelo | Continuaciones exactas | Posiciones coincidentes |
|---|---|---:|---:|
| GSM8K | Original (A) | 1/8 | 70/128 |
| GSM8K | Deconv | 3/8 | 77/128 |
| ARC-Challenge | Original (A) | 2/8 | 60/128 |
| ARC-Challenge | Deconv | 3/8 | 69/128 |

El rendimiento energetico se midio con cuatro ensayos emparejados, 64 pasos de un token tras ocho pasos de calentamiento y muestreo NVML a unos 100 Hz; la variacion mediana de throughput emparejado fue de +0,045048 % (original: +0,003355 %). La model card califica estas cifras como telemetria provisional no controlada, no como una afirmacion de eficiencia. No hay resultados de MMLU, HumanEval ni pruebas de exactitud de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 3,0 GB y el checkpoint 2.949.579.424 bytes; con activaciones y cache de contexto el autor lo ejecuto en una GPU de 8 GiB.
- GPU validadas por el autor: RTX 3080 Laptop GPU con 8 GiB y compute capability 8.6.
- Cabe en GPU consumer: si, en tarjetas de 8 GiB o superiores; no se han validado otras.
- Requisitos de software: Linux, Python 3.12, PyTorch con CUDA y nvcc; dependencias en `requirements.txt` del repositorio.
- Opciones de despliegue: exclusivamente kernels CUDA personalizados (`library_name: custom-cuda`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican tokens por segundo absolutos; solo la comparativa emparejada (+0,045 % de mediana frente al original).
- El comando de arranque del autor es `python3 -I -B generate_v4_turbo.py --mode turbo --prompt "..." --max-new-tokens 128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad al profesor BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory-2.0-4B-SphereMap-v4-LUT4-Deconv | 2.721.398.112 (metadatos) | No disponible | KL 0,0358 en WikiText-2 | OpenMDW 1.1 | Hub, 0 descargas, 0 likes |
| Dory-2.0-4B-SphereMap-v4-LUT4 | No disponible | No disponible | KL 0,0519 en WikiText-2 | No disponible en la informacion | Hub |
| NVIDIA Nemotron-Labs-Dory2.0-4B-BF16 | No disponible | No disponible | Referencia (100 % acuerdo top-1) | No disponible en la informacion | Hub |

No hay datos de MMLU, HumanEval, GSM8K exactitud ni ARC-Challenge exactitud que permitan comparar rendimiento de tareas frente a alternativas de la misma categoria. La unica comparacion cuantitativa disponible es la fidelidad frente al profesor BF16.

## Limitaciones y advertencias

- Modelo solo en ingles; no hay soporte multilingue documentado.
- Las metricas publicadas miden fidelidad al profesor BF16 mediante KL y acuerdo top-1, no precision de razonamiento; la propia model card advierte que las continuaciones codiciosas no establecen exactitud en GSM8K ni en ARC-Challenge.
- En GSM8K, la perplejidad del profesor BF16 (5,2102) es mayor que la del modelo empaquetado original (5,1309), lo que indica que la perplejidad no es una medida monotona de calidad en ese caso.
- La evaluacion cubre solo ocho ventanas de 256 objetivos por split: muestras pequenas, lo que limita la significancia estadistica.
- La telemetria energetica es provisional y no controlada, segun el propio autor.
- Requiere revision manual del codigo Python y CUDA antes de ejecutarse, ya que el repositorio incluye codigo personalizado con `trust_remote_code`.
- No hay soporte documentado para ecosistemas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que restringe su integracion en produccion.
- La licencia OpenMDW 1.1 no se ha verificado aqui en cuanto a restricciones de uso comercial; conviene revisar el enlace de licencia.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- El riesgo de alucinacion es observable en cualquier modelo de generacion de texto, pero no hay evaluaciones especificas publicadas.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones de contexto largo.
- Modelo con 0 descargas y 0 likes publicados: no hay evidencia de uso en comunidad ni validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4-Deconv
- Modelo base: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4
- Modelo profesor BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Recibo de verificacion: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4-Deconv/blob/main/verification_receipt.json
- Telemetria NVML: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4-Deconv/blob/main/NVML_TELEMETRY.json
- Sumas de verificacion: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4-Deconv/blob/main/SHA256SUMS
