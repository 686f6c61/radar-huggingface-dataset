# HargenZ/ft-inkling

## Resumen

`HargenZ/ft-inkling` es un adaptador PEFT (LoRA de rango 16) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini-Base` para una tarea muy concreta: asignar probabilidades a posibles resultados de ensayos clínicos registrados antes de que se publiquen los resultados. El adaptador recibe el protocolo del ensayo y una pregunta sobre un endpoint, y devuelve una distribución de probabilidad sobre las opciones candidatas leyendo las probabilidades de siguiente token de las letras de cada opción.

Lo desarrolla el usuario HargenZ como participación en la competición White Circle Halo (pista `ft-inkling`), con entrenamiento realizado mediante el framework Halo sobre una NVIDIA H200 en Hugging Face Jobs. El adaptador tiene 14.942.208 parámetros (528 tensores FP32, unos 59,9 MB) y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia es acotada pero clara: demuestra que un ajuste fino ligero sobre un modelo base pequeño puede mejorar sustancialmente una tarea de predicción estructurada (de 47,61 % a 69,43 % de precisión en 773 preguntas retenidas de 2026), aunque el propio autor advierte de que los pronósticos son solo para investigación retrospectiva y carecen de validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 16, `lora_alpha=32`) sobre el transformer `thinkingmachines/Inkling-2-Mini-Base` |
| Parametros totales | 14.942.208 parámetros en el adaptador (528 tensores FP32); parámetros del modelo base: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 59.853.712 bytes) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `thinkingmachines/Inkling-2-Mini-Base` (revisión `b733a3f3232b24bf3f8015d80ca16705d972d40a`), un transformer de generación de texto cuyo detalle arquitectónico no se describe en la información disponible. El adaptador LoRA de rango 16 se entrenó en dos fases sobre una NVIDIA H200 con el framework Halo 1.3.0.

La fase 1 produjo un adaptador supervisado inicial con 3.478 filas y 435 pasos (unos 90 minutos con evaluación). La fase 2 se dividió en dos etapas: la etapa A aplicó SFT con corrección de EOS (`lr=2e-5`) sobre 6.978 ejemplos y 384 actualizaciones del optimizador, con pérdida que bajó de 0,9380 a 0,4443 (media 0,6593); la etapa B realizó entrenamiento directo de probabilidades (`lr=2e-6`, objetivo Brier + 0,20·NLL + 0,15·KL) sobre 1.332 ejemplos y 91 actualizaciones, con pérdida de 0,7246 a 0,0186 y `mean_kl=0,1704`. El proceso completo de la fase 2 duró 83,83 minutos con un pico de GPU de 78,35 GB.

La evaluación se realiza leyendo las probabilidades de siguiente token de las letras de opción en tres semillas de orden de opciones (42, 123 y 2026). Todos los datos de post-entrenamiento son estrictamente anteriores a 2025, con solapamiento train-test 0/0/0/0.

## Capacidades

- Predicción de resultados de ensayos clínicos: asigna probabilidad a cada opción candidata de un endpoint a partir del protocolo registrado.
- Clasificación de opción múltiple mediante lectura de probabilidades de siguiente token (2 y 3 opciones evaluadas).
- Generación de texto heredada del modelo base (pipeline `text-generation`).
- Razonamiento matemático básico: en el panel de habilidades generales, GSM8K sube de 15,00 % a 81,00 %.
- Conocimiento general: MMLU-Pro pasa de 47,14 % a 52,14 %.
- Seguimiento de instrucciones: IFEval sube de 22,50 % a 43,75 %.
- Llamada a funciones: BFCL pasa de 2,50 % a 21,25 % (capacidad muy limitada).
- Capacidades multilingües: solo inglés.
- No se documentan modo de razonamiento extendido, visión, audio ni soporte de agentes multi-paso.

## Casos de uso

- Investigación retrospectiva en ensayos clínicos: dado un protocolo registrado y una pregunta sobre un endpoint, el adaptador devuelve una probabilidad por opción que permite estudiar qué factores del protocolo se asocian con resultados favorables, usando los datos históricos pre-2025 con los que fue entrenado.
- Análisis de carteras de ensayos en fase de diseño: un equipo de desarrollo clínico podría usar las probabilidades como señal preliminar para priorizar protocolos antes de invertir en su ejecución, siempre como herramienta de investigación y no como criterio regulatorio.
- Evaluación de modelos de pronóstico: el adaptador sirve como línea base reproducible (semillas 42, 123 y 2026 documentadas) para comparar métodos de predicción de resultados clínicos con métricas como AUROC ponderado por ensayo y Brier de endpoint.
- Calibración de probabilidades: la etapa B entrena directamente un objetivo Brier + NLL + KL, por lo que el adaptador es adecuado para experimentos que requieran probabilidades calibradas sobre opciones discretas, no solo etiquetas.
- Extracción de señal en preguntas binarias: con 808 preguntas binarias de desarrollo y un AUROC de 0,6692, puede emplearse para clasificar endpoints binarios en corpus históricos de protocolos.
- Banco de pruebas de ajuste fino eficiente: al ser un LoRA de rango 16 de unos 60 MB sobre un modelo base pequeño, sirve como ejemplo reproducible de pipeline PEFT con SFT más entrenamiento directo de probabilidades para tareas de clasificación estructurada.
- Evaluación comparativa de modelos base: el panel de habilidades generales (GSM8K, MMLU-Pro, IFEval, BFCL) permite medir cuánto retiene o gana un adaptador especializado frente a su modelo base.

## Benchmarks y rendimiento

Evaluación clínica verificada con tres semillas en H200:

| Panel · opciones | Preguntas / ensayos | Precisión (base → adaptador) | Macro-F1 | Brier de endpoint |
|---|---:|---|---|---|
| Development · 2 | 808 / 227 | 50,29 % → 64,07 % | 48,70 % → 63,92 % | 0,3964 → 0,2795 |
| Summer · 2 | 268 / 103 | 50,00 % → 66,92 % | 49,87 % → 66,67 % | 0,4153 → 0,2708 |
| Fall · 2 | 436 / 141 | 46,33 % → 70,95 % | 43,15 % → 63,60 % | 0,3929 → 0,2193 |
| Live · 2 | 34 / 34 | 57,84 % → 59,80 % | 57,61 % → 59,61 % | 0,2688 → 0,3294 |
| Development · 3 | 49 / 36 | 41,50 % → 85,71 % | 23,24 % → 30,88 % | 0,9559 → 0,2173 |
| Summer · 3 | 35 / 12 | 35,24 % → 79,05 % | 17,22 % → 29,42 % | 1,0347 → 0,3523 |

Agregados:

- 773 preguntas retenidas de 2026 (274 ensayos, 3 semillas): precisión de 47,61 % a 69,43 % (+21,82 puntos; por semilla 69,08 %, 68,56 % y 70,63 %).
- AUROC ponderado por ensayo en desarrollo 2025 (808 preguntas binarias, 227 ensayos): de 0,5003 a 0,6692 (+16,89 puntos; por semilla 0,6958, 0,6579 y 0,6539).

Panel de habilidades generales (400 preguntas):

| Tarea | Base | Adaptador |
|---|---:|---:|
| Panel general | 25,25 % (101/400) | 51,50 % (206/400) |
| GSM8K | 15,00 % | 81,00 % (81/100) |
| MMLU-Pro | 47,14 % | 52,14 % (73/140) |
| IFEval | 22,50 % | 43,75 % (35/80) |
| BFCL | 2,50 % | 21,25 % (17/80) |

Tiempos de evaluación del juez Halo nativo (2.031 peticiones por semilla): las semillas del modelo base en Modal tardaron entre 807,0 y 923,9 s de evaluación (16,7 a 19,0 minutos totales); las del adaptador en Hugging Face Jobs, entre 995,8 y 1.006,8 s de evaluación (22,2 a 22,4 minutos totales, 14,0 % a 14,2 % del límite de 7.100 s).

## Requisitos de hardware

- El adaptador pesa unos 60 MB en FP32, pero requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini-Base`; el tamaño y la VRAM del base no están disponibles en la información proporcionada.
- Entrenamiento documentado: una NVIDIA H200 con pico de 78,35 GB de GPU.
- Evaluación documentada: NVIDIA H200 (juez Halo nativo) y ejecuciones del modelo base en Modal.
- No se documenta si cabe en GPU de consumo (RTX 4090 u otras); no disponible.
- Opciones de despliegue: el adaptador es PEFT sobre un modelo de `text-generation`, por lo que es compatible con el ecosistema PEFT/Transformers; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reportan tiempos de evaluación del juez (995,8–1.006,8 s para 2.031 peticiones por semilla en H200); no hay datos de throughput de inferencia interactiva.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HargenZ/ft-inkling` | Adaptador LoRA sobre Inkling-2-Mini-Base | 14,9 M en adaptador (base no disponible) | No disponible | Apache 2.0 | Hugging Face (26 descargas, 0 likes) |
| `thinkingmachines/Inkling-2-Mini-Base` | Modelo base de generación de texto | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de predicción de resultados clínicos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría o tarea en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo base se publicó el 2026-12-11 sin fecha de corte de entrenamiento divulgada y puntúa cerca del azar en 2026 (47,61 % de precisión agregada y AUROC de desarrollo 0,5003), por lo que el autor no reclama inmunidad a datos posteriores al corte en los pesos base.
- Los pronósticos son solo para investigación retrospectiva y no tienen uso clínico validado; no deben emplearse para decisiones sobre pacientes, regulación o inversión.
- El rendimiento en el panel Live · 2 es el más débil (59,80 % de precisión y empeoramiento del Brier, de 0,2688 a 0,3294), lo que sugiere menor fiabilidad en datos más recientes.
- Macro-F1 muy bajo en paneles de 3 opciones (30,88 % en Development · 3 y 29,42 % en Summer · 3), indicando desequilibrio en la clasificación entre clases.
- Capacidad de llamada a funciones muy limitada (BFCL 21,25 %) y seguimiento de instrucciones moderado (IFEval 43,75 %).
- Solo soporta inglés.
- Riesgo de alucinación inherente al modelo base; el adaptador no incorpora mecanismos de verificación de hechos.
- Aunque la licencia es Apache 2.0, el uso comercial de las predicciones clínicas no está respaldado por validación alguna.
- La evaluación depende de leer probabilidades de siguiente token con tres semillas de orden de opciones; cambiar el formato de prompt o las opciones puede alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/HargenZ/ft-inkling
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base/tree/b733a3f3232b24bf3f8015d80ca16705d972d40a
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorer: https://hargen-halo-showcase.lovable.app/
- Fork de código: https://github.com/hgnzheng/halo
- Hilo de publicación: https://x.com/yzheng0vg/status/2132359814957461661
- Framework Halo: https://github.com/whitecircle/halo
