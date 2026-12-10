# annetadd/medsiglip_app

## Resumen

MedSigLIP On-Device Skin Lesion Classifier v2.0 es un sistema de clasificación dermatológica para dispositivos móviles desarrollado por el usuario annetadd. Se construye sobre el codificador visual de Google MedSigLIP-448, un modelo visión-lenguaje de dominio médico, y añade una cabeza de clasificación lineal de 6 clases entrenada sobre embeddings ViT congelados de 1152 dimensiones. El resultado se exporta a TensorFlow Lite para inferencia en tiempo real dentro de una aplicación React Native.

El modelo resuelve un problema concreto: llevar un clasificador de lesiones cutáneas a entornos sin conectividad ni servidores, manteniendo una calibración probabilística razonable. La versión 2.0 corrige un error en la conexión residual pre-LayerNorm de la conversión a TFLite, alcanzando una similitud coseno media de 1.000000 respecto al MedSigLIP-448 original en PyTorch, y reduce el error de calibración esperado (ECE) del 19,77% al 5,56%.

Es relevante porque demuestra un patrón práctico de destilación de un modelo visión-lenguaje grande hacia un clasificador ligero y desplegable en móvil, con un head de apenas 6x1152 parámetros empaquetado en un JSON de unos 35 KB. No es un modelo generativo ni un sistema de diagnóstico autónomo: es un componente de triaje que ordena seis categorías dermatológicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (MedSigLIP-448) congelado + cabeza lineal de clasificación (6x1152) |
| Parámetros totales | No disponible (el repo ocupa 0,4 GB; la cabeza lineal tiene 6.912 pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 448x448) |
| Tipos de cuantización | No disponible (exportación TFLite; no se detallan esquemas de cuantización) |
| Idiomas soportados | No disponible (la tarea es clasificación visual, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | TFLite (modelo) y JSON (`text_bundle.json`, ~35 KB, pesos y sesgos de la cabeza) |

## Arquitectura y entrenamiento

El sistema combina un codificador visual ViT de MedSigLIP-448, mantenido congelado, que produce un embedding normalizado L2 de 1152 dimensiones por imagen. Sobre ese embedding se aplica una proyección lineal de 6 clases con softmax temperado: logit_i = suma(W_ij · v_j) + b_i. Los pesos W (6x1152) y el sesgo b (6) se almacenan en `text_bundle.json`, lo que permite actualizar la cabeza por OTA sin redistribuir el modelo visual.

La cabeza se inicializó a partir de ensembles de prompts clínicos y se entrenó sobre embeddings congelados. La conversión a TFLite corrigió la conexión residual pre-LayerNorm del bloque de attention pooling, lo que explica la paridad casi exacta con PyTorch. Se aplicó calibración de temperatura y balanceo de sesgo, bajando el ECE del 19,77% al 5,56% con NLL de 0,8755. Se incorporó una compuerta de piel/no-piel basada en proyección dual de centroides para rechazar fotografías no cutáneas. No se documentan el número de tokens de entrenamiento ni el uso de RLHF/DPO, dado que no es un modelo generativo.

## Capacidades

- Clasificación de lesiones cutáneas en 6 clases: MEL (melanoma), BCC (carcinoma basocelular), SCC (carcinoma escamoso), ACK (queratosis actínica), SEK (queratosis seborreica) y NEV (nevus).
- Salida de probabilidades calibradas por temperatura, aptas para ranking diferencial.
- Detección fuera de distribución (OOD) mediante compuerta piel/no-piel.
- Inferencia en dispositivo vía TensorFlow Lite, integrable en React Native.
- Actualización OTA de la cabeza de clasificación sin re-descargar el modelo visual.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de entrada/salida de audio.

## Casos de uso

- Triaje dermatológico en atención primaria: la app puede ordenar las seis categorías y priorizar casos sospechosos (MEL, BCC, SCC) antes de derivación al especialista, usando la sensibilidad a cáncer del 84,11% como criterio de cribado.
- Aplicaciones móviles de salud sin conectividad: al ejecutarse en TFLite dentro de React Native, funciona en zonas rurales o entornos con red limitada, sin enviar imágenes a servidores externos.
- Filtrado previo de imágenes en pipelines de teledermatología: la compuerta piel/no-piel descarta fotografías no cutáneas antes de pasarlas a un dermatólogo o a un modelo mayor.
- Investigación clínica y validación de datasets: sirve como línea base reproducible sobre PAD-UFES-20 con partición estratificada por paciente, útil para comparar nuevas cabezas o calibraciones.
- Educación médica: permite a estudiantes practicar la diferenciación entre lesiones benignas y malignas con retroalimentación probabilística calibrada.
- Actualización remota de criterios diagnósticos: el `text_bundle.json` de 35 KB permite desplegar nuevas cabezas por OTA en flotas de dispositivos sin redistribuir el ViT.

## Benchmarks y rendimiento

Evaluación sobre partición de test retenida y estratificada por paciente de PAD-UFES-20 (n = 446 imágenes, 262 pacientes, 0% de fuga).

| Métrica | v2.0 | IC 95% bootstrap | v1.0 | Ganancia |
|---|---|---|---|---|
| Top-1 accuracy global | 67,49% | [63,68%, 71,75%] | 52,46% | +15,03% |
| Top-2 accuracy diferencial | 89,01% | [86,32%, 91,70%] | 77,52% | +11,49% |
| Balanced macro accuracy | 67,75% | [61,54%, 73,52%] | ~55,0% | +12,75% |
| Sensibilidad a cáncer (TPR) | 84,11% | [79,15%, 88,99%] | 90,8% | preservada |
| Especificidad benigna (TNR) | 80,60% | [75,33%, 85,53%] | 46,2% | +34,40% |
| PPV | 80,00% | [74,65%, 85,00%] | 59,6% | +20,40% |
| ECE | 5,56% | — | 19,77% | -14,21% |

Recall por clase: MEL 77,8% (7/9), BCC 66,1% (111/168), SCC 43,2% (16/37), ACK 70,1% (96/137), SEK 73,3% (33/45), NEV 76,0% (38/50). No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa 0,4 GB y el modelo se distribuye como TFLite para móvil, por lo que se espera un consumo de memoria en el rango de cientos de MB en el dispositivo.
- GPU recomendadas: no aplica para el caso de uso principal (inferencia en CPU/NPU móvil). Para conversión o validación en escritorio, una GPU consumer es suficiente.
- Cabe en GPU consumer: sí, con holgura; el ViT-448 es el componente dominante.
- Opciones de despliegue: TensorFlow Lite (principal), React Native; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedSigLIP On-Device (este) | ViT + cabeza lineal, TFLite | No disponible (repo 0,4 GB) | No aplica (imagen 448) | Top-1 67,49% en PAD-UFES-20 | MIT | Hugging Face |
| Google MedSigLIP-448 | ViT visión-lenguaje | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Clasificadores dermatológicos sobre PAD-UFES-20 | CNN/ViT específicos | Variable | No aplica | No disponible en esta ficha | Variable | Repos académicos |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgo de prevalencia: PAD-UFES-20 se recoge en entornos de dermatología especializada, con sobrerrepresentación de BCC y ACK respecto a atención primaria.
- Representación de fototipos: más del 85% de las muestras corresponden a Fitzpatrick I, II y III; la fiabilidad en tipos V y VI requiere validación específica.
- Aviso clínico: las puntuaciones softmax son rankings diferenciales calibrados y no deben usarse como confirmación diagnóstica sin examen clínico o biopsia.
- Recall bajo en SCC (43,2%) y en MEL con solo 9 casos de test, lo que limita la robustez de las estimaciones para clases de alto riesgo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos en lesiones malignas poco representadas.
- Licencia MIT permite uso comercial, pero no exime de las responsabilidades regulatorias sanitarias del producto final.
- El rendimiento depende de la calidad y condiciones de captura de la imagen; no se documenta protocolo de adquisición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/annetadd/medsiglip_app
- Google MedSigLIP-448 (modelo base): https://huggingface.co/google/medsiglip-448
- Dataset PAD-UFES-20: https://huggingface.co/datasets/pad-ufes-20
