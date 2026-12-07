# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource

## Resumen

LFM3-VL-2B-MobileAgent-Dev-MultiSource es un ajuste fino por LoRA del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, especializado en actuar como agente de interfaz grafica sobre telefonos Android. Lo desarrolla el usuario independiente experimentalmachines y su proposito es convertir capturas de pantalla en acciones concretas (clic, desplazamiento, entrada de texto, navegacion) para completar objetivos expresados en lenguaje natural. Se trata de un modelo de desarrollo, conservado unicamente para reproducir resultados, y el propio autor lo marca como no recomendado para uso real.

El modelo parte de los 1.918.181.888 parametros del LFM3-VL-2B base (arquitectura LFM3 multimodal de LiquidAI) y aplica un LoRA de rango 64 y alpha 128 sobre el modelo de lenguaje, dejando congelado el torre de vision. El entrenamiento consistio en 1.250 pasos con lotes de 32 filas y una tasa de aprendizaje de 2e-4 sobre un dataset multi-fuente de aproximadamente 79.000 filas (AndroidControl, GUI-Odyssey, AMEX y ScreenQA).

Su relevancia es sobre todo metodologica y negativa: documenta con rigor un caso de colapso en linea, donde las mejoras offline en los splits de desarrollo no se tradujeron en mejor comportamiento en el benchmark AndroidWorld (cayo de 15 a 3 tareas resueltas de 116), y atribuye el fallo a filas de entrenamiento con intencion vacia. Es util como referencia para quien entrene agentes GUI y quiera evitar el mismo error, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 multimodal (vision-lenguaje) de LiquidAI; ajuste LoRA sobre el modelo de lenguaje, torre de vision congelada |
| Parametros totales | 1.918.181.888 (1,92 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de texto limitado a los ultimos 8 pasos) |
| Tipos de cuantizacion | GGUF de 4 bits disponible en repo aparte; el repo principal contiene safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | safetensors (pesos fusionados) + adaptador LoRA en `lora_adapter/`; GGUF 4 bits en repo separado |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B es un transformer multimodal que combina un codificador de vision con un modelo de lenguaje; en este ajuste se congela el torre de vision y se entrena un LoRA de rango 64 y alpha 128 exclusivamente sobre el modelo de lenguaje, que despues se fusiona en los pesos finales (el adaptador crudo se conserva en `lora_adapter/`). El entrenamiento consistio en 1.250 pasos con 32 filas por paso y learning rate 2e-4, ejecutado en una GPU de Colab.

Los datos provienen del dataset MobileAgent-SFT-MultiSource en la revision `42f7f763`: AndroidControl (55.936 filas), GUI-Odyssey (9.979), AMEX (7.072) y ScreenQA (5.995), sumando unas 79.000 filas. Respecto al modelo predecesor (Dev-AndroidControlOnly) se anadieron 8.739 filas de GUI-Odyssey, AMEX y ScreenQA con intencion en blanco, lo que el autor identifica como causa probable del colapso en linea. La entrada es una captura de pantalla por paso redimensionada a un area maxima de 880 x 880 px (unos 720 tokens de imagen) mas texto con el objetivo y los ultimos 8 pasos; la salida es una intencion corta entre etiquetas think seguida de una accion JSON compacta con coordenadas enteras en una rejilla de 0 a 1000. La decodificacion usa modo pensamiento activado y temperatura 0.

## Capacidades

- Generacion de acciones GUI en formato JSON a partir de una captura de pantalla y un objetivo en lenguaje natural.
- Rejilla de acciones soportadas: click, long_press, input_text, scroll (con direccion), open_app, navigate_back, navigate_home, keyboard_enter, wait, answer (respuesta a preguntas sobre la pantalla) y status (complete/infeasible).
- Razonamiento de corto alcance mediante una intencion de una linea en etiquetas think antes de la accion.
- Memoria limitada: solo los ultimos 8 pasos como texto (`n. <intent> -> <action JSON>`).
- Respuesta a preguntas sobre el contenido de la pantalla (accion `answer`), heredada de ScreenQA.
- Capacidades generales de vision-lenguaje del modelo base (MMStar 54,6 %; MMLU 50,9 %), aunque degradadas respecto al predecesor.
- Sin soporte documentado de tool calling generico, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Reproduccion de experimentos de investigacion: replicar el colapso en AndroidWorld y el efecto de las intenciones vacias en el entrenamiento, usando el modelo junto con los harnesses del repositorio del proyecto.
- Estudio de entrenamiento LoRA multimodal: servir de referencia para disenar ajustes sobre LFM3-VL-2B con torre de vision congelada, comparando hiperparametros y mezclas de datos.
- Analisis de calidad de datos para agentes GUI: evaluar como la anotacion de intencion afecta a la precision de pasos en AndroidControl (0,716 alto nivel / 0,893 bajo nivel).
- Pruebas de pipelines de evaluacion offline: validar harnesses que miden precision de pasos y precision terminal (`complete` 0,732) antes de lanzar entrenamientos mas costosos.
- Prototipado de agentes de accion sobre capturas en entornos simulados (emuladores sin cuentas reales), dado que el modelo solo se entreno con demostraciones grabadas.
- Docencia y divulgacion: ilustrar de forma concreta la diferencia entre metricas offline y rendimiento en linea en agentes de interfaz, con cifras publicadas y significacion estadistica.

## Benchmarks y rendimiento

| Benchmark | MultiSource (este modelo) | AndroidControlOnly (predecesor) |
|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 3 | 15 |
| AndroidControl test, precision de paso alto / bajo nivel | 0,716 / 0,893 | 0,715 / 0,948 |
| Precision terminal `complete` | 0,732 | 0,792 |
| Dev GUI-Odyssey / AMEX / ScreenQA (respuestas) | 0,644 / 0,735 / 0,764 | 0,269 / 0,306 / 0,000 |
| MMStar | 54,6 % | 57,1 % |
| MMLU | 50,9 % | 49,5 % |

El autor documenta ademas que el modelo MultiSource-only resolvio 0 tareas de AndroidWorld frente a 11 del AndroidControlOnly-only (p = 0,001), y que forzar una intencion de una linea en inferencia elevo el resultado a 6/116 (+3 / −0, p = 0,25).

## Requisitos de hardware

- VRAM estimada: en torno a 4 GB en fp16 para los 1,92 mil millones de parametros, mas el coste del codificador de vision y de los tokens de imagen (unos 720 por captura); con cuantizacion de 4 bits baja a aproximadamente 1,5-2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; A100 o H100 no son necesarias y solo aportarian throughput.
- Cabe en GPU consumer: si, tanto en fp16 como en la variante GGUF de 4 bits.
- Opciones de despliegue: transformers (libreria declarada, requiere `trust_remote_code` por el tag `custom_code`), llama.cpp/Ollama mediante el GGUF de 4 bits, y servidores compatibles con endpoints (`endpoints_compatible`). vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponible; el entrenamiento se hizo en una GPU de Colab y no se publican mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-MultiSource | 1,92 mil M | no disponible (historial de 8 pasos) | Agente GUI Android, LoRA SFT | LFM Open License v1.0 | Desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly | 1,92 mil M | no disponible (historial de 8 pasos) | Agente GUI Android, LoRA SFT | LFM Open License v1.0 | Desarrollo, mejor en AndroidWorld (15/116) |
| LiquidAI/LFM3-VL-2B | 1,92 mil M | no disponible | Vision-lenguaje generalista | LFM Open License v1.0 | Modelo base |
| LFM3-VL-2B-MobileAgent (recomendado por el autor) | 1,92 mil M | no disponible | Agente GUI Android, version sucesora | LFM Open License v1.0 | Version a usar en su lugar |

No se dispone de datos de benchmarks de los modelos comparables distintos de los publicados en esta model card.

## Limitaciones y advertencias

- Modelo de desarrollo marcado como no recomendado por el propio autor; la version a usar es LFM3-VL-2B-MobileAgent.
- Colapso en linea: 3/116 tareas en AndroidWorld frente a 15 del predecesor, con mejora simultanea en los splits offline (ganancias que no generalizan).
- Causa sospechada: 8.739 filas de entrenamiento con intencion vacia y un 30,4 % de pasos de AndroidWorld con intencion vacia.
- Solo admite objetivos en ingles; no hay soporte multilingue documentado.
- Una sola captura por paso y memoria limitada a los ultimos 8 pasos; sin estado persistente mas alla.
- Entrenado unicamente con demostraciones grabadas, nunca interactuo con un telefono real durante el entrenamiento.
- Riesgo de alucinacion en la interpretacion de la pantalla y en la generacion de acciones; no debe operar de forma desatendida con cuentas reales, mensajes o pagos.
- Licencia LFM Open License v1.0 (no es una licencia permisiva tipo Apache o MIT): revisar las condiciones antes de cualquier uso comercial.
- Requiere `trust_remote_code` por el codigo personalizado del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource
- Version GGUF 4 bits: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource-GGUF
- Modelo predecesor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly
- Version recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MultiSource
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
