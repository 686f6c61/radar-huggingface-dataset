# cyttic/exp44-crnn-mishneh-ft-selftrain-f1

## Resumen

`exp44-crnn-mishneh-ft-selftrain-f1` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del experimento `exp44`, que evalua un metodo de autoentrenamiento sobre paginas no etiquetadas aplicado a un segundo manuscrito: el *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardi).

El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f1`, entrenado con semilla 42 y fold 1, usando 153 lineas transcritas manualmente de dos paginas mas 265 lineas de otras paginas cuyas etiquetas fueron generadas por el modelo entrenado con esas dos paginas. El resultado es un lector especializado en transcripcion de lineas de escritura hebrea sefardi con un CER de 0,0362 y un WER de 0,1784 en las paginas de desarrollo.

Su relevancia es acotada pero metodologica: documenta una tecnica de autoentrenamiento con paginas sin etiquetar para HTR en escrituras historicas de bajos recursos, un escenario habitual en proyectos de humanidades digitales. No es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (escritura sefardi manuscrita); no se listan otros idiomas en los metadatos |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con salida CTC, el esquema clasico de line-level HTR: un extractor convolucional procesa la imagen de la linea manuscrita y una capa recurrente modela la secuencia de caracteres, decodificada mediante CTC sin necesidad de alineamiento caracter a caracter. El modelo parte de `cyttic/exp44-crnn-mishneh-pre-k2-f1` y se ajusta con 153 lineas transcritas manualmente de dos paginas del manuscrito mas 265 lineas de otras paginas etiquetadas por el propio modelo de dos paginas (autoentrenamiento).

El corpus pertenece al *Mishneh Torah* de la British Library, Or. 10037 (siglo XV, escritura sefardi). Las transcripciones provienen del HTR Winter School 2025, grupo de hebreo (coordinado por Bianca Plattner), publicadas bajo CC BY-SA 4.0; las imagenes proceden del proyecto Ktiv de la British Library y la National Library of Israel. No se publican ni las imagenes de linea ni los conjuntos sinteticos. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de lineas de manuscrito hebreo en escritura sefardi (siglo XV).
- Reconocimiento de caracteres y palabras mediante decodificacion CTC codiciosa (greedy).
- Ajuste iterativo con datos pseudo-etiquetados generados por un modelo previo de dos paginas.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multilingues documentadas ni modo de razonamiento.
- No es un modelo multimodal general: solo procesa imagenes de linea manuscrita.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos medievales: el modelo puede procesar lineas segmentadas del *Mishneh Torah* Or. 10037 para obtener transcripciones automaticas con un CER de 0,0362, utiles como borrador para revision humana.
- Arranque de nuevos proyectos de HTR en escritura sefardi: sirve como punto de partida para hacer finetuning con un numero reducido de lineas transcritas, ya que demuestra el metodo de autoentrenamiento con paginas no etiquetadas.
- Generacion de etiquetas iniciales en colecciones sin transcribir: las predicciones del modelo pueden filtrarse por confianza y usarse para ampliar el conjunto de entrenamiento de un lector mas general.
- Investigacion en metodos de autoentrenamiento para HTR: reproduce el experimento `exp44` con semilla 42 y fold 1, permitiendo comparar variantes del metodo.
- Indexacion y busqueda de contenido en corpus historicos: las transcripciones generadas pueden alimentar indices de busqueda de texto completo sobre fondos digitalizados.
- Evaluacion comparativa de lectores CRNN-CTC: proporciona una linea base reproducible con metrica publicada (CER 0,0362, WER 0,1784) para comparar arquitecturas en la misma coleccion.
- Didactica y documentacion de flujos HTR: el modelo y su model card ilustran un pipeline completo de autoentrenamiento con datos minimos etiquetados.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Paginas de desarrollo (2 paginas, 152 lineas, greedy) | CER | 0,0362 |
| Paginas de desarrollo (2 paginas, 152 lineas, greedy) | WER | 0,1784 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 millones de parametros, la huella en fp32 ronda los 21 MB de pesos, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el tamano permite inferencia en CPU, RTX 3060, RTX 4090, A100 o H100 sin restricciones apreciables.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM; tambien en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo CRNN-CTC de vision, requiere un runtime de PyTorch o similar y un preprocesado propio de imagenes de linea.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp44-crnn-mishneh-ft-selftrain-f1` | 5,33 M | no aplica (HTR de lineas) | CER 0,0362 / WER 0,1784 en 152 lineas de desarrollo | MIT | Hugging Face |
| `cyttic/exp44-crnn-mishneh-pre-k2-f1` | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face (checkpoint base citado) |
| Otros lectores HTR para hebreo (p. ej. Kraken, Transkribus) | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo se ha entrenado con lineas de un unico manuscrito (Or. 10037); su rendimiento fuera de esa escritura, scriba o periodo es desconocido.
- Entrenamiento con datos pseudo-etiquetados: 265 de las 418 lineas provienen de predicciones del modelo de dos paginas, lo que puede propagar y amplificar errores sistematicos.
- Evaluacion muy reducida: las metricas se calculan sobre 2 paginas (152 lineas) con decodificacion greedy, sin conjunto de test independiente documentado.
- Riesgo de alucinacion en sentido HTR: sustituciones, omisiones y repeticiones de caracteres propias de CTC, especialmente en abreviaturas, rasgos diacriticos y zonas danadas.
- Sesgos: no documentados, pero el modelo hereda los sesgos del corpus (un scriba, una tradicion grafica concreta).
- Licencia MIT para los pesos, pero las transcripciones fuente estan bajo CC BY-SA 4.0; conviene revisar las condiciones de atribucion si se redistribuyen datos derivados.
- No se publican imagenes de linea ni conjuntos sinteticos, lo que limita la reproducibilidad exacta del experimento.
- Sin informacion sobre idiomas adicionales, cuantizacion ni despliegue en produccion; no es apto como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f1
- Checkpoint base citado: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1
- Transcripciones HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes de la British Library y la National Library of Israel): no disponible como enlace directo en la informacion proporcionada
