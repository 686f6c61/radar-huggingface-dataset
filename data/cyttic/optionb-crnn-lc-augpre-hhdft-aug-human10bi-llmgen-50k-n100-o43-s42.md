# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s42

## Resumen
El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s42` es un reconocedor de líneas de texto manuscrito (line reader) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, desarrollado por el usuario `cyttic` dentro de la familia de experimentos de reconocimiento de escritura manuscrita HHD (Handwritten Historical Documents) en el ecosistema de PyLaia. Concretamente, se trata de un experimento de curva de aprendizaje (learning curve) entrenado sobre la partición Option-B del conjunto `cyttic/hhd-optionb-split`, con solo 100 líneas de entrenamiento procedentes de 5 escritores, evaluado sobre un conjunto de test de 955 líneas.

El modelo emplea 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, con aproximadamente 5,33 millones de parámetros totales. Se parte de un modelo pretrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se aplica data augmentation en tiempo de entrenamiento, alcanzando en test un CER de 0,1591 y un WER de 0,5890 con decodificación greedy sobre entrada con contraste estirado.

Su relevancia es experimental y reproducibilidad-focused: forma parte de un estudio de curvas de aprendizaje sobre reconocimiento de manuscritos históricos con muy pocos datos, e interesa a investigadores que quieran evaluar la eficacia del pretrenado y del data augmentation con conjuntos de entrenamiento extremadamente reducidos. No está pensado como modelo de producción general, sino como artefacto reproducible de un barrido experimental concreto (seed 42, configuración `lc_wgsaug_n100_o43_s42`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: 5 bloques convolucionales + 3 capas BiLSTM (estilo PyLaia), decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | No disponible (line reader por imagen; no tiene contexto de tokens en sentido estricto) |
| Tipos de cuantizacion | No disponible (solo se referencia `model.safetensors` en formato float por defecto) |
| Idiomas soportados | No disponible (no se indica el idioma del corpus HHD) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es un CRNN de tipo PyLaia compuesto por 5 bloques convolucionales (extractor visual de características sobre la imagen de la línea) seguidos de una BiLSTM de 3 capas que modela la secuencia temporal y una cabeza de salida con CTC para la decodificación greedy. El entrenamiento parte de un checkpoint pretrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ejecuta sobre la partición `cyttic/hhd-optionb-split`, con un conjunto de entrenamiento reducido a 100 líneas pertenecientes a 5 escritores seleccionados mediante subconjuntos anidados (SUBSET_SEED 43).

El run corresponde al identificador `lc_wgsaug_n100_o43_s42` (seed 42) y usa data augmentation en tiempo de entrenamiento implementada en `exp42_pinkas/pinkas_augment.py`. El mejor checkpoint corresponde a la época 26 evaluado sobre el 20 % fijo de escritores de desarrollo, sin fase 2 (sin segundo estadio de entrenamiento). En test (955 líneas), con decodificación greedy y entrada con contraste estirado, se obtiene CER 0,1591 y WER 0,5890. Los artefactos publicados incluyen `model.safetensors`, `results.json`, `test_predictions.tsv` y los logs de entrenamiento.

## Capacidades
- Reconocimiento óptico de texto manuscrito a nivel de línea (line-level OCR / HTR): transcribe imagen de línea de texto manuscrito a cadena de caracteres.
- Decodificación CTC greedy sobre la salida secuencial del modelo.
- Robustez mediante data augmentation aplicado durante el entrenamiento (según `pinkas_augment.py`).
- Reproducibilidad experimental: predicciones sobre test y métricas incluidas en el repositorio.
- No incluye vision en sentido multimodal, ni tool calling, ni modo de razonamiento tipo thinking.
- No se documenta soporte multilingüe ni agentes.

## Casos de uso
- Investigación en reconocimiento de manuscritos históricos: el modelo sirve como punto de referencia (baseline) en curvas de aprendizaje propias de un estudio de HHD, evaluando CER/WER sobre el split Option-B.
- Estudio del efecto del pretrenado con pocos datos: al haberse entrenado con solo 100 líneas de 5 escritores, permite cuantificar cuánto aporta el checkpoint pretrenado frente a entrenar desde cero en este régimen de baja supervisión.
- Reproducción de experimentos académicos: los artefactos `results.json`, `test_predictions.tsv` y logs permiten replicar y comparar frente a otros runs de la misma familia (seeds, configuraciones `n100`, `o43`).
- Evaluación comparativa de data augmentation para HTR: usado junto a los scripts `exp42_pinkas/pinkas_augment.py` permite medir el impacto del augmentation en un corpus reducido.
- Investigación sobre robustez de CRNN CTC: útil para estudiar el comportamiento del modelo con contraste estirado de entrada y decodificación greedy, dado que el test se realizó en ese protocolo.
- Docencia y demos experimentales de HTR: como artefacto pequeño (~5,3 M parámetros), puede cargarse en entornos de laboratorio para ilustrar el pipeline PyLaia/CRNN+CTC en un caso realista.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,1591 | Test (955 lineas) | Decodificacion greedy, entrada con contraste estirado |
| WER | 0,5890 | Test (955 lineas) | Decodificacion greedy, entrada con contraste estirado |

No se han publicado en la información disponible más resultados de benchmarks (por ejemplo, comparativas frente a otros modelos de la misma familia ni métricas adicionales sobre dev).

## Requisitos de hardware
- Modelo muy pequeño (~5,33 M de parámetros): puede ejecutarse en CPU sin problema para inferencia sobre líneas individuales.
- VRAM estimada: inferior a 1 GB en FP32 (~21 MB de pesos) más buffers de activación, cómodamente por debajo de 2 GB incluso con lotes moderados.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3050, RTX 4090) y en Apple Silicon.
- Opciones de despliegue: dado el formato safetensors y el ecosistema PyLaia, la vía natural es cargar los pesos en PyLaia o en un stack PyTorch equivalente con la misma arquitectura CRNN. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica para este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño reducido se esperan inferencias del orden de milisegundos a decenas de milisegundos por línea en GPU consumer.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto (tokens o equivalente) | Metrica destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s42` (este modelo) | CRNN 5 conv + 3 BiLSTM + CTC | 5,33 M | No aplica (line reader) | CER 0,1591 / WER 0,5890 en test | MIT | Hugging Face (`cyttic/...`) |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (checkpoint pretrenado de origen) | CRNN 5 conv + 3 BiLSTM + CTC | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Otros runs `lc_*` de la familia `cyttic` (n100, seeds o configuraciones variadas) | CRNN 5 conv + 3 BiLSTM + CTC | No disponible | No aplica | No disponible | No disponible (MIT en este) | Hugging Face |

No se dispone de comparativas externas (modelos de otros autores con misma arquitectura o mismo corpus) en la información proporcionada, por lo que la comparación se limita a los artefactos de la misma familia citados en la model card.

## Limitaciones y advertencias
- Alto riesgo de error en reconocimiento: CER 0,1591 y especialmente WER 0,5890 indican que casi 6 de cada 10 palabras contienen al menos un error, por lo que no es apto para transcripción automática sin revisión humana.
- Entrenamiento extremadamente limitado: solo 100 líneas de 5 escritores; la generalización a escritores, estilos o antigüedades distintas es muy limitada.
- Sin documentación de idioma, inventario de caracteres ni corpus exacto: no es posible confirmar cobertura alfabética ni comportamiento fuera del dominio HHD.
- El protocolo de evaluación aplica decodificación greedy y contraste estirado, sin decodificación con modelo de lenguaje. No hay datos públicos de rendimiento con beam search o LM.
- Licencia MIT permite uso comercial según el texto de la licencia, pero el estado experimental y el desempeño reducido desaconsejan su uso en producción real.
- Metadatos vacíos: 0 descargas y 0 likes al momento de la consulta, sin pipeline declarada; se trata de un artefacto de investigación reciente y no de un modelo consensuado.
- No hay etiquetas de idioma registradas en el Hub; verificar la compatibilidad lingüística antes de usarlo.
- El repositorio aparece con tamaño 0,0 GB en metadatos del Hub, lo que puede deberse a un retraso de sincronización; conviene comprobar los archivos reales (`model.safetensors`, `results.json`, `test_predictions.tsv`, logs) al descargar.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s42
- Dataset split: `cyttic/hhd-optionb-split` (referenciado en la model card; URL no proporcionada explicitamente)
- Checkpoint pretrenado: `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (referenciado en la model card; URL no proporcionada explicitamente)
- Script de augmentation: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; sin URL)
