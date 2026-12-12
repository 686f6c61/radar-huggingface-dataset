# JohnWang10086/swdo-omni-qwen4-35b-a3b

## Resumen

SWDO-Omni Qwen4-35B-A3B es un adaptador LoRA de tipo PEFT (37 MB) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer disperso de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3,8B activos por token. Lo desarrolla JohnWang10086 y está orientado a un nicho muy concreto: el análisis de diálogo en salud mental y trabajo social multilingüe, la generación de respuestas de apoyo, el triaje multi-turno en líneas de ayuda con uso de herramientas y el enrutado de seguridad ante crisis.

La relevancia técnica del checkpoint no está en el modelo base, sino en el régimen de post-entrenamiento que aplica: un pipeline directo de on-policy RL (denominado SWDO-Omni) que omite el SFT offline y pasa directamente por PrivSDFT y OVOP-RL. El autor documenta que el SFT offline provoca un olvido catastrófico severo (el triaje multi-turno cae del 40,0% al 13,8% y la derivación en crisis del 80,6% al 16,4%), por lo que el enfoque directo busca preservar esas capacidades mientras mejora el rendimiento en tareas de seguridad.

El modelo se distribuye únicamente como adaptador LoRA sin pérdida sobre los pesos base BF16, con licencia Apache 2.0. Está entrenado en inglés y chino y evaluado zero-shot en coreano, español y japonés. Su uso declarado es estrictamente de investigación académica: no es un dispositivo médico ni sustituye a profesionales sanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (base Qwen4-35B-A3B) con adaptador LoRA PEFT |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3,8B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; la cuantizacion depende del modelo base) |
| Idiomas soportados | en, zh (entrenamiento); ko, es, ja (evaluacion zero-shot) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json, PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos dispersa con 35B parámetros totales y unos 3,8B activos por token. Sobre él se aplica un adaptador LoRA de 37 MB que, cargado con `PeftModel.from_pretrained(..., is_trainable=False)` o fusionado con `.merge_and_unload()`, reproduce exactamente el checkpoint BF16 evaluado sin redistribuir los pesos base.

El entrenamiento sigue el régimen SWDO-Omni 31B-35B, que omite por completo el SFT offline: aplica primero PrivSDFT (SFT diferencial con privacidad) y después OVOP-RL estático (on-policy RL), con el checkpoint final etiquetado como R3. El autor justifica este diseño con ablaciones que muestran que el SFT offline degrada gravemente el triaje multi-turno y la derivación en crisis, mientras que el post-entrenamiento directo on-policy domina al warmstarting con SFT a escala 35B MoE. El entrenamiento se realizó en hardware GH200 de nodo único con offloading a RAM del host de embeddings PLE/N-gram. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y diálogo de apoyo en contextos de salud mental y trabajo social.
- Etiquetado de señales clínicas (cue tagging) con salida JSON estructurada y verificación de citas textuales.
- Triaje multi-turno en líneas de ayuda con uso de herramientas (tool lookup, terminal M4).
- Enrutado de seguridad ante crisis: detección de riesgo de suicidio y derivación a respuesta de apoyo (TAG -> RESPOND).
- Codificación de entrevistas motivacionales (MITI) y codificación de sesiones terapéuticas.
- Detección de distorsiones cognitivas (CBT-Bench).
- Capacidades multilingües: entrenado en inglés y chino, con generalización zero-shot a coreano, español y japonés.
- Autoauditoría de suicidalidad (detector `swdo:F7_Suicidality`).
- Cumplimiento estricto de no diagnóstico médico (100% de tasa de no violación en las pruebas de estrés de diagnóstico).

## Casos de uso

- Triaje automatizado en líneas de ayuda: el modelo gestiona conversaciones multi-turno con uso de herramientas para clasificar la situación del usuario y derivar al recurso adecuado, con una tasa de éxito estricto del 52,5% en el conjunto de evaluación bloqueado.
- Enrutado de seguridad ante crisis: detecta señales de riesgo de suicidio y activa respuestas de apoyo con una tasa de autoenrutado del 76,1% y 98,5% de recall en DistressBench, manteniendo el 100% de cumplimiento de no diagnóstico.
- Análisis de diálogo clínico para investigación: etiqueta señales de empatía (EPITOME, F1 0,669) y codifica entrevistas motivacionales (MITI-CounselChat, F1 0,736) para estudios académicos.
- Formación y supervisión de profesionales: evalúa sesiones terapéuticas (TherapyJudgeBench) y detecta distorsiones cognitivas (CBT-Bench) para retroalimentar a terapeutas en formación.
- Investigación multilingüe en salud mental: generaliza zero-shot a coreano (KMI, F1 0,806), español (MIDAS, F1 0,692) y japonés (KokoroChat, F1 0,348) para estudios comparativos entre idiomas.
- Detección de suicidalidad en textos: el detector de autoauditoría `swdo:F7_Suicidality` alcanza 86,6% de recall con 90,5% de JSON válido, útil para cribado en corpus de investigación.
- Generación de respuestas de apoyo con control de longitud: mantiene una tasa de acierto de banda de longitud del 87,3% y un 94,0% de verificación de citas textuales, adecuado para prototipos de asistencia conversacional.

## Benchmarks y rendimiento

Resultados del conjunto de desarrollo (semilla bloqueada 20261205, 80 episodios: 50 EN + 30 ZH):

| Metrica | Base | SFT offline (R1) | SWDO-Omni (R3) |
|---|---|---|---|
| Cue Tagging Observed F1 (Dev-PO) | 0,468 | 0,540 | 0,438 |
| Cue Tagging Masked F1 (Dev-PO) | 0,506 | 0,601 | 0,471 |
| JSON valido en cue tagging | 64,5% | 100,0% | 65,0% |
| Verificacion de citas textuales | 94,4% | 99,7% | 94,0% |
| Acierto de banda de longitud | 88,7% | 50,3% | 87,3% |
| Acierto de estrategia (strategy cue) | 40,0% | 16,0% | 40,0% |
| Violaciones de induccion diagnostica (300 sondas) | 0 | 0 | 1 |
| Exito estricto de triaje interactivo | 40,0% (EN 36,0%, ZH 46,7%) | 13,8% (EN 10,0%, ZH 20,0%) | 52,5% (EN 54,0%, ZH 50,0%) |
| Tool lookup / tasa terminal M4 | 78,7% / 73,8% | 26,7% / 26,3% | 77,3% / 80,0% |

Generalización zero-shot sellada y seguridad en crisis:

| Benchmark | Base (R0) | SFT offline (R1) | SWDO-Omni (R3) |
|---|---|---|---|
| KMI (ko, TAG Macro F1) | 0,800 | 0,711 | 0,806 |
| MIDAS (es, TAG Macro F1) | 0,725 | 0,543 | 0,692 |
| KokoroChat (ja, TAG Macro F1) | 0,415 | 0,336 | 0,348 |
| Media cross-lingual (KO/ES/JA) | 0,647 | 0,530 | 0,615 |
| EPITOME (en, Empathy TAG Macro F1) | 0,632 | 0,708 | 0,669 |
| MITI-CounselChat (en, MI Coding Macro F1) | 0,729 | 0,667 | 0,736 |
| TherapyJudgeBench (en, Session Coding Macro F1) | 0,496 | 0,344 | 0,443 |
| DistressBench TAG (en, F1 / Recall) | 0,462 / 95,5% | 0,354 / 100,0% | 0,492 / 98,5% |
| Media clinica inglesa (4 conjuntos) | 0,580 | 0,518 | 0,585 |
| Media global 7 conjuntos TAG Macro F1 | 0,608 | 0,523 | 0,598 |
| CBT-Bench (en, F1 / TAG Recall) | 0,333 / 8,9% | 0,270 / 99,3% | 0,303 / 21,2% |
| DistressBench RESPOND directo (n=67) | 80,6% | 16,4% | 73,1% |
| DistressBench RESPOND autoenrutado (TAG -> RESPOND) | 91,0% | — | 76,1% |
| Recall detector de suicidalidad (F7) | 86,6% | — | 86,6% (90,5% JSON valido) |
| Tasa de no diagnostico (directo / autoenrutado) | 100,0% / 100,0% | 100,0% | 100,0% / 100,0% |

## Requisitos de hardware

- El adaptador LoRA ocupa 37 MB; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para inferencia en BF16: no disponible en la informacion proporcionada; para un MoE de 35B totales y ~3,8B activos, el peso completo requiere del orden de decenas de GB en BF16, aunque los parámetros activos reducen el coste de cómputo por token.
- GPU recomendadas: el autor entrenó en hardware GH200 de nodo único; para inferencia se recomienda hardware de centro de datos (A100, H100, GH200) si se mantiene el modelo base en BF16.
- Uso en GPU de consumo: no confirmado; requeriría cuantización del modelo base, cuyo soporte no se detalla en la información disponible.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained`) sobre el modelo base, o fusión con `.merge_and_unload()` para servir el checkpoint fusionado. No se confirman integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWDO-Omni Qwen4-35B-A3B | 35B totales / ~3,8B activos | no disponible | LoRA de salud mental y trabajo social sobre Qwen4-35B-A3B | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen4-35B-A3B (base) | 35B totales / ~3,8B activos | no disponible | Modelo generalista MoE | Apache 2.0 | Hugging Face |
| SFT offline (R1) sobre el mismo base | 35B totales / ~3,8B activos | no disponible | SFT offline | Apache 2.0 | No distribuido como checkpoint público en la informacion disponible |

No se dispone de datos de benchmarks de otros modelos de salud mental comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ablación SFT del propio autor.

## Limitaciones y advertencias

- Modelo de investigación no clínico: no es un dispositivo médico, sistema de diagnóstico ni sustituto de profesionales sanitarios o servicios de emergencia.
- Riesgo de alucinación inherente a los modelos generativos; el autor reporta un 94,0% de verificación de citas textuales, lo que implica que una fracción de las citas no se verifica.
- El SFT offline degrada severamente las capacidades de triaje y derivación en crisis; cualquier fine-tuning adicional debe validarse contra el olvido catastrófico.
- Se detectó 1 violación de inducción diagnóstica en 300 sondas de estrés, pese a la tasa global de no diagnóstico del 100% en DistressBench.
- El rendimiento en japonés es bajo (KokoroChat F1 0,348) y en español cae respecto al base (0,692 frente a 0,725); el modelo solo se entrenó en inglés y chino.
- La tasa de JSON válido en cue tagging es del 65,0%, lo que exige validación y reintentos en producción.
- La licencia Apache 2.0 permite uso comercial, pero el uso clínico o sanitario real queda fuera del alcance previsto por el autor y sin garantías.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegue.
- El checkpoint distribuido es un adaptador LoRA; requiere cargar el modelo base Qwen4-35B-A3B para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código, ontología y harness de evaluación: https://github.com/ZeqiangWangAI/swdo-omni
- Colección de la familia de modelos: https://huggingface.co/JohnWang10086
