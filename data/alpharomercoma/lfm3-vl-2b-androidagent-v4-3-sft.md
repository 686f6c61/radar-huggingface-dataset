# alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-sft

## Resumen

LFM3-VL-2B-AndroidAgent-v4.3-sft (rebautizado como LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT) es un ajuste fino de tipo SFT sobre el modelo vision-lenguaje LFM3-VL-2B de Liquid AI, especializado en actuar como agente que opera un telefono Android a partir de capturas de pantalla. Lo desarrolla el usuario alpharomercoma dentro del proyecto ExperimentalMachines, y su proposito es resolver la tarea de control de interfaz grafica movil (GUI agent): dado un objetivo en lenguaje natural, el modelo emite una unica accion JSON por paso (click, scroll, input_text, open_app, etc.) con coordenadas normalizadas en una rejilla 0-1000.

El modelo parte de LFM3-VL-2B-MobileAgent-Dev-OwnHistory y anade 500 pasos adicionales de SFT sobre la misma mezcla de datos, con una LoRA de solo lenguaje (r64/alpha128) fusionada en los pesos mientras la torre de vision y el proyector permanecen congelados. Cuenta con 1.918.181.888 parametros totales (aproximadamente 2B) y un repositorio de 4,1 GB en formato safetensors.

Es relevante como caso de estudio de iteracion controlada con puertas de evaluacion pre-registradas: el modelo supero su puerta offline pero fallo la puerta online en AndroidWorld, por lo que el propio autor lo marca como modelo de desarrollo no recomendado para uso real. Su interes tecnico esta en la metodologia de evaluacion y en los datos de agente movil, no en su rendimiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (lfm3_vl), con torre de vision y proyector congelados durante el SFT |
| Parametros totales | 1.918.181.888 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4-bit disponible en el repositorio hermano ContinuedSFT-GGUF; pesos originales en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | safetensors, con adaptador LoRA en `lora_adapter/`; GGUF 4-bit en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer vision-lenguaje de la familia LFM3-VL, con una torre de vision que procesa una captura de pantalla por paso redimensionada a un maximo de 880 x 880 px de area (unos 720 tokens de imagen) y un codificador de lenguaje que recibe el objetivo, las apps instaladas y los ultimos 8 pasos como historial textual. El entrenamiento consistio en 500 pasos adicionales de SFT (32 filas por paso, 16.000 filas, aproximadamente 0,17 epocas) muestreados de los propios datos de entrenamiento de OwnHistory, de los cuales cerca del 43% ya se habian visto. Se uso un scheduler warm-up, constante y decaimiento lineal en el ultimo 15%, con learning rate 1e-4, y se fusiono una LoRA de solo lenguaje con r64 y alpha128 en los pesos; la torre de vision y el proyector quedaron congelados.

Los datos de entrenamiento son los de OwnHistory sin cambios: AndroidControl, GUI-Odyssey, AMEX y ScreenQA con ediciones WaitRelabel y OwnHistory. La decodificacion recomendada es con modo de razonamiento activado (etiquetas think), temperatura 0, y produce un intent corto seguido de una accion JSON compacta. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de acciones de agente movil: emite una accion JSON por paso entre click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status (complete/infeasible).
- Razonamiento visual sobre capturas de pantalla: interpreta la interfaz a partir de una imagen por paso con coordenadas normalizadas 0-1000.
- Modo de razonamiento corto: produce un intent breve entre etiquetas think antes de la accion.
- Respuesta a preguntas del objetivo mediante la accion answer, con formato corto.
- Seguimiento de historial: incorpora los ultimos 8 pasos como texto (`n. <intent> -> <action JSON>`).
- Seleccion de apps instaladas: la accion open_app restringe app_name a la lista de apps instaladas proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Sin soporte documentado de tool calling generico, audio ni vision mas alla de capturas de pantalla.

## Casos de uso

- Investigacion en agentes GUI moviles: el modelo sirve como punto de partida reproducible para experimentar con SFT sobre datos de AndroidControl y GUI-Odyssey, ya que el proyecto publica codigo, constructores de datos y arneses de benchmark.
- Reproduccion de resultados: al conservarse como modelo de desarrollo, permite replicar las cifras de la ronda 5 (AndroidWorld seed 30, 24/116) y comparar contra OwnHistory y el modelo principal.
- Generacion de datos sinteticos de interaccion: puede producir trazas de acciones etiquetadas sobre capturas para ampliar conjuntos de entrenamiento de agentes moviles, siempre con revision humana.
- Evaluacion de metodologias de gate: util para estudiar como se disenan puertas offline y online pre-registradas y como se detecta sobreajuste en tareas de agente.
- Pruebas de robustez de parsers de acciones: su tasa de parseo de 1.000 en el gate offline lo hace util para validar el formateo JSON de coordenadas y tipos de accion.
- Prototipado de asistentes de accesibilidad en entorno controlado: con supervisión, puede probarse para guiar pasos en una app concreta sobre dispositivos de prueba sin cuentas reales.
- Benchmark de deteccion de falsos positivos: su tendencia a declarar complete prematuramente lo convierte en un caso de estudio para disenar verificadores externos de finalizacion de tarea.

## Benchmarks y rendimiento

| Metrica | OwnHistory | ContinuedSFT | Umbral |
|---|---|---|---|
| Tasa de parseo (offline) | 1.000 | 1.000 | >= 0.99 |
| AndroidControl test, precision de paso high-level | 0.732 | 0.736 | >= 0.712 |
| AndroidControl terminal complete accuracy | 0.738 | 0.757 | >= 0.70 |
| Dev answer / dev complete | 0.868 / 0.812 | 0.860 / 0.875 | >= 0.848 / — |
| Validation loss (AndroidControl val, final) | 0.340 | 0.334 | — |

| AndroidWorld seed 30 (116 tareas, desarrollo) | OwnHistory | ContinuedSFT | Umbral |
|---|---|---|---|
| Exitos | 18 (replica: 19) | 24 | ganancia neta >= 9 sobre OwnHistory: +6, falla |
| Falso complete (termina "done", el checker dice no) | 25 (replica: 22) | 37 | <= 15 con >= 16 exitos: falla |

La ganancia de +6 tiene el mismo tamano frente al modelo principal (p = 0.15) y frente a la replica de OwnHistory (p = 0.23), pero no es estadisticamente significativa. El modelo termina mas tareas declarandolas hechas (56 frente a 37-38; p emparejado = 0.03 frente a OwnHistory), con una proporcion de acierto entre esas terminaciones sin cambios (0.34).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.918.181.888 parametros, en bf16 requiere del orden de 3,8 GB solo para pesos, mas overhead de activaciones y del procesador de vision; en GGUF 4-bit el repositorio hermano reduce la huella aproximadamente a la mitad.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU consumer de 8-12 GB deberia ser suficiente para cuantizacion 4-bit, y 16-24 GB para bf16 con margen.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o mas con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada) y llama.cpp/Ollama a traves del GGUF 4-bit publicado; vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-AndroidAgent-v4.3-sft (este) | 1,92B | no disponible | AndroidWorld seed 30: 24/116; AndroidControl paso: 0.736 | LFM v1.0 | Hugging Face, safetensors y GGUF 4-bit |
| LFM3-VL-2B-MobileAgent (modelo principal) | no disponible | no disponible | +6 menor en AndroidWorld segun el autor | LFM v1.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory | no disponible | no disponible | AndroidWorld seed 30: 18-19/116; AndroidControl paso: 0.732 | LFM v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | no disponible | no disponible | no disponible | LFM v1.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no debe actuar sin supervision en un telefono con cuentas reales, mensajes o pagos.
- Fallo la puerta online de la ronda 5: la mejora de +6 en AndroidWorld queda por debajo del umbral de ruido pre-declarado (+9) y no es significativa.
- Mayor tasa de falsos complete: 37 frente a 22-25 de OwnHistory, con proporcion de acierto entre terminaciones sin mejorar (0.34).
- Solo acepta objetivos en ingles y una captura por paso.
- Sin memoria mas alla del historial textual de 8 pasos.
- No evaluado en MobileWorld ni en semillas selladas.
- Riesgo de alucinacion en la interpretacion de la interfaz y en la eleccion de coordenadas, inherente a los agentes GUI.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia LFM Open License v1.0: revisar las condiciones para uso comercial antes de desplegar; el autor no detalla restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-sft
- Modelo base: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT-GGUF
- Modelo base original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guia de nomenclatura: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/naming.md
