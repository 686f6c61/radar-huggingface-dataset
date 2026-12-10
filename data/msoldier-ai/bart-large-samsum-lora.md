# Msoldier-ai/bart-large-samsum-lora

## Resumen

`Msoldier-ai/bart-large-samsum-lora` es un adaptador LoRA de aproximadamente 4,7 MB para `facebook/bart-large`, ajustado para resumir conversaciones de chat en ingles. Lo publica el usuario Msoldier-ai como proyecto de aprendizaje sobre fine-tuning con PEFT y evaluacion con ROUGE, no como un modelo orientado a produccion. El adaptador se aplica sobre el checkpoint original de BART-large y se puede fusionar con `merge_and_unload()` para obtener un modelo seq2seq autonomo.

BART-large es un transformer encoder-decoder de tipo seq2seq con 406 millones de parametros, preentrenado con una tarea de denoising (corrupcion de texto y reconstruccion). El adaptador anade matrices de bajo rango unicamente en las proyecciones `q_proj` y `v_proj` de la atencion, con rango 8 y alpha 32, lo que supone un coste de almacenamiento minimo y permite entrenar en una unica GPU T4 de Google Colab.

Su relevancia es acotada: sirve como linea base reproducible para resumen de dialogos informales en ingles sobre el corpus SAMSum y como ejemplo didactico de un pipeline LoRA completo (entrenamiento, evaluacion ROUGE y demo publica). No compite con modelos generativos actuales en calidad ni en cobertura idiomatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART) con adaptador LoRA en atencion |
| Parametros totales | 406 M (BART-large base); adaptador LoRA ~4,7 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (posiciones de BART-large); en el ejemplo de uso se trunca a 512 |
| Tipos de cuantizacion | no disponible (el autor solo documenta fp16 en entrenamiento) |
| Idiomas soportados | ingles |
| Licencia | apache-2.0 (adaptador); el dataset SAMSum tiene licencia no comercial |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rank / alpha / dropout LoRA | 8 / 32 / 0,05 |
| Modulos objetivo | `q_proj`, `v_proj` |
| Libreria | PEFT 0.20.0, transformers |

## Arquitectura y entrenamiento

El modelo base es BART-large, un transformer seq2seq con encoder y decoder de 12 capas cada uno, preentrenado con corrupcion de texto (masked language modeling, permutacion de frases, borrado e infilling). El adaptador LoRA se entrena sobre la tarea `SEQ_2_SEQ_LM` con PEFT 0.20.0, aplicando descomposicion de bajo rango solo a las proyecciones de query y value de la atencion. El entrenamiento usa 3 epocas, learning rate 2e-4, batch efectivo de 16 (4 por dispositivo con acumulacion de gradiente de 4), weight decay 0,01 y precision fp16 sobre una NVIDIA T4 en Google Colab. La seleccion del checkpoint se hace por menor perdida de validacion.

El dataset es SAMSum, un corpus de aproximadamente 16 000 dialogos de chat en ingles con resumenes humanos. El autor declara explicitamente que se trata de una unica ejecucion de entrenamiento con hiperparametros estandar, sin busqueda de hiperparametros, por lo que los resultados deben interpretarse como linea base. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Resumen abstractivo de conversaciones de chat en ingles (estilo mensajeria instantanea).
- Generacion de texto condicionada a un dialogo de entrada mediante decodificacion beam search (4 beams en la evaluacion).
- Control de longitud y repeticion mediante `max_length`, `min_length`, `length_penalty` y `no_repeat_ngram_size`.
- Fusion del adaptador con el modelo base para despliegue como modelo unico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision o audio).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso

- Resumen de hilos de soporte al cliente: el modelo puede condensar conversaciones de chat entre agente y usuario en una o dos frases, adecuado para generar resumenes de ticket en ingles con revision humana posterior.
- Prototipado de funcionalidades de resumen en aplicaciones de mensajeria: sirve como linea base rapida (adaptador de 4,7 MB) para validar la viabilidad de una feature antes de invertir en un modelo mayor.
- Docencia y formacion en fine-tuning: el repositorio documenta el pipeline completo (LoRA, PEFT, evaluacion ROUGE), lo que lo convierte en material de referencia para cursos de NLP aplicado.
- Generacion de actas breves de conversaciones informales en ingles: util para resumir chats de equipo o grupos de mensajeria cuando el contenido es coloquial y en ingles.
- Evaluacion comparativa de tecnicas de adaptacion eficiente: al ser un adaptador pequeno con hiperparametros conocidos, sirve como punto de control en experimentos sobre LoRA frente a fine-tuning completo.
- Filtrado y triaje de conversaciones: resumir dialogos largos para priorizar su revision manual en flujos de moderacion o analisis, siempre con supervision humana.
- Demo interactiva: el autor publica un Space de Hugging Face para probar el modelo con entradas de ejemplo, util para validacion cualitativa rapida.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de SAMSum con beam search de 4 beams y longitud maxima 128:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 51,26 |
| ROUGE-2 | 26,39 |
| ROUGE-L | 42,44 |
| ROUGE-Lsum | 47,24 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2 GB en fp16 para BART-large completo fusionado; el adaptador por separado ocupa unos 4,7 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; entrenamiento validado en NVIDIA T4 (16 GB).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en CPU para inferencia ocasional.
- Opciones de despliegue: transformers con PEFT (fusion con `merge_and_unload()`), vLLM (soporte seq2seq limitado), TGI, o exportacion a ONNX. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Msoldier-ai/bart-large-samsum-lora | 406 M + LoRA | 1024 | Resumen de dialogos (LoRA) | apache-2.0 (adaptador) | Hugging Face |
| facebook/bart-large-cnn | 406 M | 1024 | Resumen de noticias (fine-tuning completo) | apache-2.0 | Hugging Face |
| google/pegasus-samsum | ~568 M | 512 | Resumen de dialogos (fine-tuning completo) | apache-2.0 | Hugging Face |
| facebook/bart-large (base) | 406 M | 1024 | Preentrenamiento generico seq2seq | apache-2.0 | Hugging Face |

No se dispone de resultados ROUGE de los modelos comparados en la informacion proporcionada; la comparacion se limita a tamano, contexto y enfoque.

## Limitaciones y advertencias

- Solo ingles y entrenado con dialogos de estilo chat informal; el rendimiento cae en reuniones, transcripciones de llamadas o noticias.
- Con varios hablantes puede atribuir una accion a la persona equivocada.
- En dialogos muy cortos puede anadir frases redundantes o incorrectas.
- Riesgo de alucinacion y de omitir hechos clave; el autor recomienda revision humana antes de confiar en los resumenes.
- No apto para usos de alto riesgo (legal, medico, decisiones de RR. HH.).
- El adaptador tiene licencia apache-2.0, pero SAMSum se distribuye bajo licencia no comercial; conviene verificar las condiciones antes de cualquier uso comercial.
- El entrenamiento es una unica ejecucion sin busqueda de hiperparametros; los resultados son una linea base.
- Los dialogos pueden contener informacion personal; evitar enviar datos sensibles a la demo publica.
- No dispone de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Msoldier-ai/bart-large-samsum-lora
- Demo publica: https://huggingface.co/spaces/Msoldier-ai/parsbert-qa-and-samsum
- Codigo: https://github.com/MmdDevAi/summarization-bart-lora
- Modelo base: https://huggingface.co/facebook/bart-large
- Paper BART (Lewis et al., 2019): https://arxiv.org/abs/1910.13461
- Paper SAMSum (Gliwa et al., 2019): https://arxiv.org/abs/1911.12237
- Paper LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
