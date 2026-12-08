# Muath-S-Alshammari/labor-complaint-triage-arabert-urgency

## Resumen

labor-complaint-triage-arabert-urgency es un clasificador de texto en arabe para triaje de urgencia de quejas laborales. Lo desarrolla Muath-S-Alshammari como parte del proyecto de codigo abierto labor-complaint-triage y se obtiene por ajuste fino del modelo base aubmindlab/bert-base-arabertv02, un BERT base preentrenado en arabe. El modelo resuelve un problema de triaje multiclase: asignar cada queja a una de tres categorias de urgencia (عاجل, متوسط, عادي), lo que permite priorizar la revision humana en entornos de atencion laboral.

Se trata de un modelo encoder-only de tipo BERT con 135.195.651 parametros (aproximadamente 135 M, coherente con la arquitectura base de AraBERT v02) y una ventana de contexto efectiva de 128 tokens, que es la longitud maxima usada en el entrenamiento y en la inferencia documentada. El modelo esta pensado como prototipo de investigacion y demostracion, no como sistema oficial de la HRSD (ministerio de recursos humanos y desarrollo social de Arabia Saudi), y se entrena y evalua exclusivamente con datos sinteticos generados por LLM.

Su relevancia actual radica en que ilustra un patron completo de clasificacion con abstención: combina un umbral de confianza calibrado (0,9649) para derivar predicciones dudosas a revision humana y reporta metricas de selective prediction (cobertura del 57,0% con precision del 94,7% en las predicciones aceptadas), un enfoque practico para desplegar clasificadores en flujos con supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo BERT (base, derivado de AraBERT v02) |
| Parametros totales | 135.195.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes cuantizadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en aubmindlab/bert-base-arabertv02 (revision 016fb9d6768f522a59c6e0d2d5d5d43a4e1bff60), un BERT base adaptado al arabe. Sobre esa base se anade una cabeza de clasificacion de tres clases (عاجل, متوسط, عادي). El ajuste fino se realizo con 881 quejas sinteticas generadas por LLM, divididas de forma estratificada por urgencia en 748 filas de entrenamiento y 133 de validacion (val_size 0,15, semilla de particion 42). Se entrenaron las semillas 42, 43 y 44; el modelo publicado corresponde a la semilla 44, seleccionada por macro-F1 de validacion (0,845).

Hiperparametros documentados: hasta 10 epocas con early stopping (paciencia 2); esta ejecucion se detuvo tras 8 epocas y los pesos publicados son de la epoca 6. Learning rate de 2e-05, batch size 16, longitud maxima de 128 tokens, entropia cruzada con pesos de clase balanceados calculados sobre el split de entrenamiento y texto sin normalizacion arabe (no normalize_arabic). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es coherente con un clasificador encoder-only. La innovacion practica destacable es el mecanismo de selective prediction con umbral de confianza derivado de validacion.

## Capacidades

- Clasificacion de texto multiclase en arabe: asigna una etiqueta de urgencia (عاجل, متوسط, عادي) a quejas laborales.
- Salida de probabilidades por clase (softmax), lo que permite umbralizar por confianza.
- Selective prediction: derivar a revision humana las predicciones con probabilidad maxima inferior a 0,9649.
- Manejo de texto en arabe estandar (MSA) y en dialecto saudita coloquial, ambos evaluados en el conjunto de test.
- Capacidad limitada a textos cortos: el texto de entrenamiento mas largo tiene 27 tokens.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No es un modelo multilingue: solo se declara arabe.

## Casos de uso

- Triaje de quejas laborales en un portal de atencion: el modelo clasifica cada queja entrante como urgente, media o normal y permite enrutar las urgentes a colas prioritarias; el umbral de confianza deriva los casos dudosos a revision humana.
- Priorizacion con supervision humana: usar la salida de selective prediction para que solo el 57,0% de las predicciones con alta confianza se automaticen y el resto pase a un revisor, reduciendo el riesgo de errores en casos criticos.
- Filtrado previo en pipelines de correo o formularios: integrar el clasificador como paso de preprocesado que etiqueta y ordena mensajes cortos de trabajadores antes de que un agente humano los lea.
- Demostracion e investigacion en NLP arabe: servir de referencia reproducible (semillas, particiones y hash del test) para estudiar clasificacion con abstención en dominios de quejas.
- Prototipado de asistentes de atencion ciudadana: usar el modelo como componente de un sistema mayor que, tras la clasificacion, derive a un LLM generativo para redactar respuestas, manteniendo el clasificador como capa de decision barata.
- Evaluacion de sesgos y robustez en datos sinteticos: emplear el modelo y sus particiones congeladas para medir el impacto del estilo (MSA frente a coloquial saudita) en la clasificacion de urgencia.

## Benchmarks y rendimiento

Resultados en el conjunto de test sintetico de 200 filas (congelado con hash SHA-256):

| Metrica | Valor |
|---|---|
| Macro-F1 (semilla 44) | 0,863 |
| Accuracy (semilla 44) | 0,860 |
| Macro-F1 medio ± desv. tip. (3 semillas) | 0,855 ± 0,019 |
| Macro-F1 estilo MSA (n=36) | 0,858 |
| Macro-F1 estilo coloquial saudita (n=144) | 0,854 |
| Macro-F1 subconjunto dificil (n=37) | 0,885 |

Rendimiento por clase:

| Etiqueta | Precision | Recall | F1 | Filas de test |
|---|---|---|---|---|
| عاجل | 1,000 | 0,767 | 0,868 | 60 |
| متوسط | 0,771 | 0,925 | 0,841 | 80 |
| عادي | 0,897 | 0,867 | 0,881 | 60 |

Selective prediction (umbral 0,9649, medido en float32):

| Metrica | Valor |
|---|---|
| Cobertura en test | 57,0% (114 de 200 aceptadas, 86 a revision) |
| Precision de las predicciones aceptadas | 0,947 |
| Filas عاجل auto-aceptadas con etiqueta erronea | 0 de 60 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 135 M de parametros; en float32 ocupa aproximadamente 0,54 GB de pesos y en float16/bf16 unos 0,27 GB. Con overhead de activaciones y tokenizer, cabe holgadamente en menos de 1-2 GB de VRAM para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable en CPU para volumenes moderados. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y en CPU.
- Opciones de despliegue: transformers (documentado), text-embeddings-inference y endpoints compatibles (segun los tags del repo); tambien es compatible con ONNX Runtime, TorchServe o un servicio FastAPI propio. No se documenta soporte de llama.cpp, Ollama ni vLLM para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| labor-complaint-triage-arabert-urgency | 135 M | 128 tokens | Clasificacion de urgencia de quejas laborales en arabe | MIT | Hugging Face |
| aubmindlab/bert-base-arabertv02 | no disponible | no disponible | Modelo base BERT en arabe (preentrenamiento) | no disponible | Hugging Face |
| Clasificadores BERT multilingues genericos (p. ej. bert-base-multilingual-cased) | no disponible | no disponible | Clasificacion de texto generica | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas especificas en la informacion proporcionada; la comparacion se limita a categoria y tamano.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con datos sinteticos generados por LLM; las quejas reales difieren en vocabulario, longitud, ortografia y ruido, por lo que se esperan puntuaciones inferiores en produccion.
- Conjunto de test pequeno (200 filas); la desviacion tipica del macro-F1 entre semillas es de 0,019, por lo que diferencias menores no son significativas.
- El texto de entrenamiento mas largo tiene 27 tokens; quejas mas largas quedan fuera de distribucion.
- El umbral de confianza (0,9649) solo es valido para estos pesos exactos y puede ser ligeramente optimista, ya que la validacion tambien eligio la semilla.
- Los resultados de test se obtuvieron con autocast bf16 y el analisis de selective prediction en float32, por lo que algunas predicciones limite difieren.
- Los grupos de estilo con menos de 30 filas de test no se puntuan (code_mixed n=3, non_native n=17).
- No es un sistema oficial de la HRSD ni debe usarse para decisiones sobre quejas o personas reales; es un prototipo de investigacion.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea en casos limite; el recall de la clase عاجل es 0,767, por lo que parte de las quejas urgentes no se detectan como tales.
- Licencia MIT: permite uso comercial, pero el aviso de datos sinteticos y la falta de validacion con datos reales desaconsejan su uso en produccion sin reentrenamiento y evaluacion adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muath-S-Alshammari/labor-complaint-triage-arabert-urgency
- Repositorio del proyecto: https://github.com/Muath-S-Alshammari/labor-complaint-triage
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
