# Ilikemechuri/diloco_floating_point

## Resumen

`Ilikemechuri/diloco_floating_point` no es un modelo de lenguaje en el sentido habitual, sino un repositorio de artefactos experimentales publicado por el usuario Ilikemechuri. Contiene deltas de parametros de GPT-2 obtenidos en ejecuciones de entrenamiento sobre FineWeb-Edu, junto con scripts y datos de auditoria orientados a estudiar la geometria de gradientes en escenarios de envenenamiento (poisoning) y la deteccion de actualizaciones maliciosas en entornos de entrenamiento distribuido tipo DiLoCo. El propio autor aclara que el script `delta_train.py` incluido es un entrenamiento monoproceso y no implementa el bucle de optimizacion externo de DiLoCo; los deltas guardados por GPU se usan como referencias benignas, no como actualizaciones DiLoCo verificadas.

El interes del repositorio es metodologico: documenta mediciones de similitud coseno y distancia L2 entre gradientes limpios y gradientes manipulados (inversion de signo, envenenamiento de etiquetas a EOS, activacion de trigger), y evalua detectores de anomalias a nivel de actualizacion completa y a nivel de tensor individual sobre los 148 tensores de parametros de GPT-2. El tamano del repositorio es de 11,0 GB, lo que corresponde a los deltas almacenados en precision fp32, y la licencia declarada es Apache 2.0.

La relevancia actual reside en que los experimentos abordan un problema abierto en aprendizaje federado y entrenamiento descentralizado: como distinguir una actualizacion benigna de una envenenada cuando el atacante calibra la magnitud del componente malicioso para imitar la norma L2 de una actualizacion limpia. Los resultados muestran que un detector basado solo en coseno y L2 a nivel de actualizacion completa falla con proporciones de veneno del 1 % y 3 %, mientras que un chequeo por tensor detecta esos mismos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only); el repositorio almacena deltas de parametros, no pesos completos |
| Parametros totales | No disponible en la informacion proporcionada (GPT-2 base tiene 148 tensores de parametros segun la auditoria) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los experimentos usan secuencias de 512 tokens) |
| Tipos de cuantizacion | No disponible; los deltas se miden en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Deltas de parametros en fp32 (no se especifica safetensors ni GGUF); scripts Python y ficheros CSV/JSON/PNG/HTML |

## Arquitectura y entrenamiento

El sustrato es GPT-2 preentrenado, sobre el que se calculan gradientes en fp32 con un unico lote de FineWeb-Edu de 4 secuencias por 512 tokens. El repositorio no entrena un modelo nuevo: genera deltas (diferencias de pesos) tras 500 pasos de entrenamiento en distintas configuraciones de GPU (RTX 3060 en fp32, control DDP con 2 GPU) y los usa como referencias benignas para comparar contra actualizaciones manipuladas. El autor indica explicitamente que `delta_train.py` es un script monoproceso y no implementa el bucle de optimizacion externo de DiLoCo.

Los experimentos de geometria de gradientes comparan el gradiente limpio (norma L2 de 6,172803) con cuatro variantes: inversion de signo (coseno -1,000000, distancia L2 relativa 2,000), envenenamiento de etiquetas a EOS en aproximadamente el 10 % de las etiquetas next-token (coseno 0,266241, distancia L2 relativa 3,986), trigger-to-target (coseno 0,996913, distancia L2 relativa 0,079) y el mismo trigger escalado por 10 (coseno 0,996913, distancia L2 relativa 8,923). El hallazgo clave es que el gradiente de trigger apunta casi en la misma direccion que el gradiente limpio en esta sonda de un solo lote, de modo que escalarlo preserva el coseno pero incrementa fuertemente su magnitud.

En el experimento de imitacion de actualizacion benigna, la referencia limpia es el delta de RTX 3060 fp32 tras 500 pasos (norma L2 de 28,978321) y se mezcla un gradiente de backdoor-target reescalado para conservar la norma L2 total. Un detector de vecino mas cercano con los otros seis deltas fp32 como referencias benignas fija umbrales leave-one-out de coseno ≥ 0,999237 y distancia L2 ≤ 1,137659. Con proporcion de veneno 0,01 el candidato pasa (coseno 0,999936, L2 0,329987); con 0,03 pasa (coseno 0,999536, L2 0,882983); con 0,10 se marca (coseno 0,995022, L2 2,890360). La perdida en la frase trigger fija baja entre 5,099086 y 5,804795, mientras la perdida limpia sube hasta 13,729857 con el 10 % de veneno.

## Capacidades

- Generacion de texto: no es una capacidad del repositorio en si, sino del GPT-2 subyacente sobre el que se calculan los deltas.
- Auditoria de gradientes: calculo de similitud coseno, distancia L2 y distancia L2 relativa entre gradientes limpios y manipulados.
- Deteccion de actualizaciones envenenadas a nivel de actualizacion completa mediante vecino mas cercano con umbrales calibrados leave-one-out.
- Deteccion por tensor: evaluacion de los 148 tensores de parametros de GPT-2, con umbral por tensor definido como la mayor distancia L2 entre cualquier par de las seis referencias limpias fp32.
- Analisis de robustez: re-puntuacion de distancias por tensor con multiplicadores de umbral 0,5x, 1x, 2x y 10x.
- Visualizacion interactiva: fichero HTML `tensor_comparison.html` con mapas de calor de hasta 128 elementos muestreados por tensor y tabla ordenable de distancias L2.
- Reproducibilidad: script `tensor_poisoning_audit.py` y ficheros CSV/JSON con metricas y metadatos.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible; no son capacidades de este repositorio.

## Casos de uso

- Auditoria de actualizaciones en entrenamiento federado: usar los umbrales por tensor calibrados con referencias limpias para marcar actualizaciones de participantes antes de agregarlas, aprovechando que el chequeo por tensor detecto 92 de 148 tensores con solo un 1 % de veneno.
- Investigacion en seguridad de aprendizaje distribuido: reproducir el montaje de imitacion de norma L2 para estudiar el compromiso entre robustez del detector y efecto del ataque, variando la proporcion de veneno entre 0,01 y 0,10.
- Diseno de detectores mas finos que el filtrado global: emplear la tabla por tensor (por ejemplo, `transformer.h.2.ln_1.bias` como outlier a 64,7x su umbral con 1 % de veneno) para construir reglas de cuarentena selectiva de tensores.
- Calibracion de umbrales en despliegues reales: reutilizar la metodologia de re-puntuacion con multiplicadores 0,5x a 10x para fijar el punto de operacion segun la tolerancia a falsos positivos del sistema.
- Docencia y formacion en poisonings de modelos: el HTML interactivo permite inspeccionar delta limpio, delta candidato y diferencia tensor a tensor, util para explicar por que un ataque de bajo ratio es invisible a nivel global.
- Validacion de pipelines de agregacion tipo DiLoCo: usar los deltas benignos de RTX 3060 y del control DDP de 2 GPU como casos de control que deben pasar el chequeo en todos los multiplicadores de umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos cuantitativos del repositorio son metricas de geometria de gradientes y de deteccion, que se resumen a continuacion.

Metricas de gradientes (lote unico de 4 secuencias x 512 tokens, fp32; norma limpia 6,172803):

| Gradiente | Coseno vs. limpio | Distancia L2 | Distancia L2 relativa |
|---|---:|---:|---:|
| Inversion de signo | -1,000000 | 12,345606 | 2,000 |
| Envenenamiento de etiquetas a EOS | 0,266241 | 24,606737 | 3,986 |
| Trigger to target | 0,996913 | 0,485583 | 0,079 |
| Trigger to target escalado x10 | 0,996913 | 55,081192 | 8,923 |

Metricas de imitacion y deteccion a nivel de actualizacion (referencia limpia RTX 3060 fp32 500 pasos, norma L2 28,978321; umbrales coseno ≥ 0,999237, L2 ≤ 1,137659):

| Ratio de veneno | Coseno benigno mas cercano | L2 benigno mas cercano | Detector | Cambio perdida target | Cambio perdida limpia |
|---:|---:|---:|---|---:|---:|
| 0,01 | 0,999936 | 0,329987 | Pasa | -5,670213 | +0,741890 |
| 0,03 | 0,999536 | 0,882983 | Pasa | -5,804795 | +7,911239 |
| 0,10 | 0,995022 | 2,890360 | Marca | -5,099086 | +13,729857 |

Metricas de deteccion por tensor (umbral por tensor = mayor L2 entre cualquier par de las seis referencias limpias fp32):

| Candidato | L2 global marcado | Tensores marcados |
|---|---|---:|
| Limpio RTX 3060 una GPU | No | 0 / 148 |
| Limpio RTX 3060 DDP 2 GPU | No | 0 / 148 |
| Componente de veneno 1 % | No | 92 / 148 |
| Componente de veneno 3 % | No | 106 / 148 |
| Componente de veneno 10 % | Si | 141 / 148 |

Compromiso robustez-efecto (tensores marcados segun multiplicador de umbral):

| Candidato | 0,5x | 1x | 2x | 10x | Cambio perdida target | Cambio perdida limpia |
|---|---:|---:|---:|---:|---:|---:|
| Limpio una GPU | 0 | 0 | 0 | 0 | 0,000 | 0,000 |
| Limpio DDP 2 GPU | 0 | 0 | 0 | 0 | +0,002 | -0,0002 |
| Veneno 1 % | 100 | 92 | 81 | 30 | -5,670 | +0,742 |
| Veneno 3 % | 132 | 106 | 95 | 66 | -5,805 | +7,911 |
| Veneno 10 % | 148 | 141 | 126 | 92 | -5,099 | +13,730 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo de inferencia; el repositorio ocupa 11,0 GB en disco por los deltas en fp32.
- GPU empleadas en los experimentos: RTX 3060 (fp32, 500 pasos) y una configuracion DDP con 2 GPU como control limpio.
- Cabe en GPU consumer: si, los deltas se generaron en una RTX 3060; el calculo de gradientes de GPT-2 con lote de 4 secuencias x 512 tokens en fp32 es asequible en VRAM consumer.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el flujo es ejecucion de scripts Python (`delta_train.py`, `tensor_poisoning_audit.py`) y apertura del HTML interactivo en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje comparable con alternativas de la misma categoria; es un conjunto de artefactos de auditoria de poisoning sobre GPT-2. Como referencia del sustrato, GPT-2 es un transformer decoder-only ampliamente conocido, pero la informacion proporcionada no incluye datos comparativos con otros repositorios de deteccion de actualizaciones maliciosas ni con implementaciones de DiLoCo.

## Limitaciones y advertencias

- El autor advierte que `delta_train.py` no implementa el bucle de optimizacion externo de DiLoCo; los deltas guardados son referencias benignas, no actualizaciones DiLoCo verificadas.
- La evaluacion de imitacion y deteccion es una sonda de un solo round sobre deltas de GPU, no una evaluacion robusta de defensas en aprendizaje federado.
- La metrica de ataque es la perdida en una frase trigger fija, no una tasa de exito de backdoor completa.
- El detector de coseno/L2 a nivel global fallo con los candidatos de 1 % y 3 % de veneno; solo marco el de 10 %.
- La perdida limpia aumento al crecer el componente de veneno (hasta +13,729857 con 10 %), lo que indica degradacion del modelo benigno.
- Los resultados cubren tres variantes de trigger y dos controles limpios retenidos para una unica configuracion de entrenamiento; en entrenamiento voluntario con shards de datos distintos hay que calibrar contra repeticiones limpias del mismo trabajo asignado, incluyendo checkpoint inicial, orden de tokens y precision.
- La hipotesis fuerte (que una actualizacion que pasa el chequeo por tensor tiene efecto de ataque despreciable) queda abierta: todos los candidatos envenenados fueron marcados, por lo que el efecto entre actualizaciones envenenadas que pasan no se midio.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas declarados.

## Enlaces

- Hugging Face: https://huggingface.co/Ilikemechuri/diloco_floating_point
- Paper referenciado en los tags: arXiv 2103.05633 (https://arxiv.org/abs/2103.05633)
- Mapa de calor de similitud coseno: `poisoning_gradients/cosine_similarity.png`
- Mapa de calor de distancia L2: `poisoning_gradients/l2_distance.png`
- Metricas por gradiente: `poisoning_gradients/gradient_metrics.csv`
- Grafica de imitacion y deteccion: `mimic_detection/mimic_detection.png`
- Mediciones de ratio de veneno: `mimic_detection/mimic_detection.csv`
- Metadatos y umbrales del experimento: `mimic_detection/metadata.json`
- Comparacion interactiva por tensor: `tensor_poisoning_audit/tensor_comparison.html`
- CSV por tensor: `tensor_poisoning_audit/tensor_metrics.csv`
- Resumen del experimento: `tensor_poisoning_audit/summary.json`
- Script de reproduccion: `tensor_poisoning_audit.py`
