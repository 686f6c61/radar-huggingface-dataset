# cyttic/exp42-crnn-real-aug-f0k3p

## Resumen

exp42-crnn-real-aug-f0k3p es un modelo de reconocimiento optico de caracteres manuscritos (OCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado desde cero por el autor cyttic dentro del denominado "Pinkas pilot (exp42)". El modelo esta especializado en la lectura de lineas manuscritas del dataset Pinkas (texto hebreo historico de registros de comunidad), y su nombre de run es `crnn_f0k3p_real_aug_s42`.

Se trata de un experimento de investigacion de escala reducida: el repositorio del Hub declara 5.329.926 parametros totales y un tamano de repo de 0,0 GB, con pesos en formato safetensors. El entrenamiento se realizo con 108 lineas reales de Pinkas procedentes de 3 paginas adaptadas, con aumento de datos activado (A1 rotation fold 0) y bajo licencia CC-BY-NC-SA-4.0.

Su relevancia es acotada pero clara para la comunidad de HTR historico: sirve como referencia reproducible de un pipeline CRNN+CTC para manuscritos hebreos con metricas de desarrollo publicadas (CER 0,2358 y WER 0,6690 sobre 3 paginas de dev con 108 lineas, tras estiramiento de contraste y decodificacion greedy), y documenta explicitamente las paginas retenidas para evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset fuente, Pinkas, contiene texto manuscrito hebreo) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para reconocimiento de lineas de texto manuscrito: extratores convolucionales seguidos de capas recurrentes y una cabeza CTC que evita la necesidad de segmentacion a nivel de caracter. El modelo se ha entrenado "finetune from scratch" (es decir, inicializacion desde cero, sin preentrenamiento) con semilla 42, en la run `crnn_f0k3p_real_aug_s42` del piloto exp42.

Los datos de entrenamiento son 108 lineas reales del dataset Pinkas obtenidas de 3 paginas adaptadas, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py` (configuracion A1, fold de rotacion 0). Las paginas retenidas (held-out) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, publicado bajo CC-BY-4.0. No se documenta el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de tecnicas de RLHF/DPO (no aplicables a un modelo CTC de vision).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (HTR) mediante decodificacion CTC.
- Lectura de manuscritos historicos del dataset Pinkas (registros comunitarios en hebreo).
- Clasificacion de secuencias a nivel de caracter sin segmentacion previa, gracias al alineamiento CTC.
- Evaluacion reproducible con metricas CER y WER y predicciones de dev incluidas (`dev_predictions.tsv`).
- Preprocesado implicito de contraste: las metricas de dev se obtuvieron sobre imagenes con estiramiento de contraste.
- No dispone de tool calling, modo thinking, vision general, audio ni capacidades de agente: es un modelo puramente OCR.

## Casos de uso

- Transcripcion de registros comunitarios historicos: el modelo convierte lineas manuscritas de Pinkas en texto, reduciendo el trabajo manual de paleografos sobre manuscritos hebreos.
- Digitalizacion asistida de archivos: integrarlo como primera pasada de OCR sobre escaneos de alta resolucion y usar la salida CTC con haz de busqueda para generar transcripciones candidatas que un revisor humano corrige.
- Investigacion en HTR de baja recursos: sirve como linea base reproducible (seed 42, aumento A1) para comparar mejoras de arquitectura o de datos en un corpus de solo 108 lineas reales.
- Evaluacion de pipelines de aumento de datos: comparar CER/WER antes y despues de aplicar `pinkas_augment.py` permite cuantificar el impacto de la rotacion y el estiramiento de contraste.
- Generacion de datos sinteticos y pseudoetiquetado: usar las predicciones del modelo sobre paginas no etiquetadas como etiquetas debiles para ampliar el conjunto de entrenamiento.
- Pruebas de integracion en flujos de digitalizacion: al ser un modelo pequeno (5,3 M de parametros) y con pesos safetensors, se puede desplegar en CPU para validar la tuberia completa de OCR sin requerir GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2358 | Paginas de dev (3 paginas, 108 lineas, contraste estirado, greedy) |
| WER | 0,6690 | Paginas de dev (3 paginas, 108 lineas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 con 5,3 M de parametros, mas la memoria de las activaciones de la CNN para la imagen de entrada; con lotes de lineas pequenos cabe sin problema en cualquier GPU moderna.
- GPU recomendadas: no se requieren; el modelo puede ejecutarse en CPU, y en GPU cualquier RTX 30xx/40xx o superior ofrece margen de sobra.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documentan; al estar en safetensors sera necesario un entorno de inferencia compatible con la arquitectura CRNN+CTC del autor (por ejemplo, PyTorch y su propio codigo de inferencia). No hay evidencia de soporte en vLLM, llama.cpp u Ollama, que no estan orientados a modelos CTC de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-real-aug-f0k3p | 5,33 M | CRNN+CTC para lineas de imagen | CC-BY-NC-SA-4.0 | Hugging Face |
| Modelos CRNN+CTC de HTR historico (trabajos tipo Kang et al. o Kraken) | no disponible | CRNN+CTC para lineas | MIT / otras | repositorios academicos y Proyecto Kraken |
| TrOCR (Microsoft) | ~334 M (base) | Transformer encoder-decoder de vision a texto | MIT (checkpoints) | Hugging Face / Transformers |

Los modelos comparables no son intercambiables sin adaptacion: TrOCR y Kraken incorporan preentrenamiento a gran escala y abarcan un alfabeto distinto, mientras que exp42 esta entrenado desde cero sobre 108 lineas de Pinkas.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (108 lineas reales de 3 paginas): el modelo sobreajustara las particularidades de esas paginas y no ofrece garantias de generalizacion a otros manuscritos.
- CER de 0,2358 y WER de 0,6690 en dev indican una calidad de transcripcion baja para uso automatizado sin revision humana.
- Las metricas se obtuvieron con estiramiento de contraste y decodificacion greedy; otros preprocesados o decodificaciones pueden alterar sustancialmente el rendimiento.
- Sesgos de escritor y de pagina: el conjunto de dev es pequeno y las paginas retenidas estan listadas de forma explicita, por lo que las metricas tienen alta varianza.
- Riesgo de alucinacion a nivel de caracter: en CTC con modelos pequenos aparecen sustituciones y omisiones frecuentes en terminos no vistos.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligatoria la redistribucion bajo la misma licencia, con atribucion. El dataset Pinkas tiene licencia CC-BY-4.0 independiente.
- No se documentan los idiomas ni el alfabeto exacto soportado por el modelo, asi que no debe asumirse su validez para otro idioma distinto del de Pinkas.
- No hay informacion sobre cuantizacion ni sobre el codigo de inferencia, lo que complica su integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k3p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada
- Archivos del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (disponibles dentro del repo de Hugging Face)
- Codigo de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (no disponible el enlace directo)
