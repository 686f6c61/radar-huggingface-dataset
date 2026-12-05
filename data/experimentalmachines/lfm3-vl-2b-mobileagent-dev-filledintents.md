# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents

## Resumen

LFM3-VL-2B-MobileAgent-Dev-FilledIntents es un ajuste fino mediante LoRA SFT del modelo multimodal LiquidAI/LFM3-VL-2B, orientado a la operacion de telefonos Android a partir de capturas de pantalla. Lo desarrolla experimentalmachines y forma parte de una familia de modelos de investigacion (AndroidControlOnly, MultiSource, FilledIntents y, posteriormente, Main) que documentan de forma publica cada iteracion del proceso de entrenamiento, con el objetivo de aislar que componentes de los datos provocan mejoras o colapsos en el rendimiento del agente.

El modelo resuelve una tarea concreta: dado un objetivo en lenguaje natural, el historial de las ultimas 8 acciones y una captura de pantalla del dispositivo, debe emitir la siguiente accion como un objeto JSON compacto (click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer o status). Incorpora un modo de razonamiento breve mediante etiquetas think que precede a la accion, y utiliza coordenadas normalizadas en una rejilla de 0 a 1000.

Es relevante ahora porque los agentes de interfaz grafica movil son una linea de investigacion activa y este modelo publica tanto los datos de entrenamiento (MobileAgent-SFT-FilledIntents) como los resultados por benchmark, lo que permite reproducir el experimento. Su proposito original era comprobar si las intenciones en blanco del dataset MultiSource causaban el colapso de ese modelo; el resultado fue que FilledIntents recupera parte del rendimiento (13 tareas resueltas en AndroidWorld frente a 3 de MultiSource) pero no supera al modelo entrenado solo con AndroidControl. El autor lo marca explicitamente como modelo de desarrollo, superado por la version Main, y no recomendado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL) con torre de vision congelada y modelo de lenguaje ajustado; vision-lenguaje image-text-to-text |
| Parametros totales | 1.918.181.888 (1,92 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el historial de acciones se limita a los ultimos 8 pasos |
| Tipos de cuantizacion | 4-bit GGUF disponible en el repositorio derivado; el repositorio principal contiene safetensors en precision completa |
| Idiomas soportados | Ingles (objetivos y prompts en ingles) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B; etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors (transformers, custom_code) y GGUF de 4 bits en repositorio separado; incluye adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje que procesa una captura de pantalla por paso, redimensionada a un maximo de 880 x 880 pixeles de area (aproximadamente 720 tokens de imagen). Sobre el modelo base se aplico un ajuste fino supervisado con LoRA de rango 64 y alpha 128 unicamente sobre el modelo de lenguaje, manteniendo congelada la torre de vision; el adaptador se fusiono posteriormente en los pesos y se conserva una copia en `lora_adapter/`. El entrenamiento consistio en 1.250 pasos con lotes de 32 filas y una tasa de aprendizaje de 2e-4, ejecutado en GPU H100 sobre Modal.

Los datos provienen del dataset MobileAgent-SFT-FilledIntents (revision `565ba76c`), una version del conjunto MultiSource en la que todas las intenciones en blanco fueron rellenadas: 6.106 intenciones escritas por Qwen3-VL-8B-Instruct y 2.603 generadas a partir de plantillas de accion, con 30 filas descartadas, resultando en 78.952 filas. El formato de entrada combina el objetivo (`Goal: ...`), los ultimos 8 pasos en forma de intencion mas JSON de accion, y la pregunta `What is the next action?`; la salida esperada es una intencion breve entre etiquetas think seguida de la accion JSON. La decodificacion recomendada es con razonamiento activado y temperatura 0. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de interfaz grafica sobre Android a partir de capturas de pantalla, en formato JSON estructurado.
- Razonamiento breve previo a la accion mediante etiquetas think (intencion corta en texto plano).
- Comprension de imagen y texto conjuntamente (image-text-to-text) para interpretar el estado de la pantalla.
- Manejo de un conjunto cerrado de acciones: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Localizacion de elementos mediante coordenadas normalizadas en una rejilla de 0 a 1000.
- Seguimiento de contexto a corto plazo mediante un historial textual de los ultimos 8 pasos.
- Respuesta a preguntas sobre el contenido de la pantalla mediante la accion `answer`, aunque segun la model card el modelo no llega a emitirla en AndroidWorld pese a que ScreenQA forma parte de sus datos.
- Capacidades multilingues limitadas al ingles.
- No se documenta soporte de tool calling generico, function calling externo, audio ni agentes multi-paso mas alla del bucle de 8 pasos descrito.

## Casos de uso

- Investigacion sobre agentes de interfaz grafica movil: sirve como punto de comparacion reproducible frente a MultiSource y AndroidControlOnly para estudiar el efecto del rellenado de intenciones en el dataset, ya que el autor publica los resultados por benchmark y el codigo del arnes de evaluacion.
- Reproduccion de experimentos de ajuste fino con LoRA: el repositorio incluye el adaptador en `lora_adapter/` y los hiperparametros exactos (rango 64, alpha 128, 1.250 pasos, lr 2e-4), lo que permite repetir el entrenamiento sobre el mismo dataset.
- Evaluacion de modelos de localizacion de elementos en pantalla: con coordenadas en rejilla 0-1000 y una captura por paso, es util para medir precision de clic en conjuntos como AndroidControl (0,723 de precision a alto nivel y 0,902 a bajo nivel).
- Pruebas de pipelines de agente en entorno simulado: puede integrarse en un bucle de control que envie capturas y reciba acciones JSON para validar logica de orquestacion antes de pasar a un modelo de produccion.
- Analisis de comportamiento multimodal en tareas de preguntas sobre capturas: los resultados en GUI-Odyssey (0,662), AMEX (0,741) y ScreenQA (0,724) permiten estudiar la calidad de respuesta a preguntas sobre la pantalla.
- Despliegue en dispositivo con recursos limitados para pruebas: la version GGUF de 4 bits esta pensada para ejecucion en telefono, lo que facilita experimentar con inferencia local sin infraestructura de servidor.
- Docencia y demostraciones sobre agentes GUI: al ser un modelo pequeno (1,92 mil millones de parametros) y con licencia abierta, es adecuado para explicar el ciclo percepcion-accion en entornos academicos.

## Benchmarks y rendimiento

| Benchmark | FilledIntents | MultiSource | AndroidControlOnly |
|---|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 13 | 3 | 15 |
| AndroidControl test, precision de paso alto / bajo nivel | 0,723 / 0,902 | 0,716 / 0,893 | 0,715 / 0,948 |
| Precision terminal `complete` | 0,725 | 0,732 | 0,792 |
| GUI-Odyssey / AMEX / ScreenQA (respuestas, splits de desarrollo) | 0,662 / 0,741 / 0,724 | 0,644 / 0,735 / 0,764 | 0,269 / 0,306 / 0,000 |
| MMStar / MMLU | 55,3 % / 50,0 % | 54,6 % / 50,9 % | 57,1 % / 49,5 % |

El autor senala que FilledIntents recupera rendimiento respecto a MultiSource (10 tareas resueltas solo por FilledIntents frente a 0 solo por MultiSource, p = 0,002) pero no supera a AndroidControlOnly (p = 0,75). Ademas, el modelo sigue sin emitir nunca la accion `answer` en AndroidWorld, limitacion que la version Main corrige con episodios de navegar-y-responder y reglas de respuesta en el prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,92 mil millones de parametros, en precision de 16 bits requiere aproximadamente 4 GB solo para los pesos, mas el coste de los aproximadamente 720 tokens de imagen por paso; en GGUF de 4 bits el peso baja a alrededor de 1 GB.
- GPU recomendadas: H100 para entrenamiento (asi se entreno, en Modal); para inferencia basta una GPU de consumo moderna, como RTX 4090, RTX 4080 o RTX 3090, e incluso GPUs de gama media con 8 GB o mas.
- Cabe en GPU de consumo: si, con holgura en cuantizacion de 4 bits y de forma ajustada en 16 bits en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers con `custom_code` (formato nativo del repositorio), llama.cpp u Ollama a traves de la version GGUF de 4 bits, y servidores compatibles con endpoints de Hugging Face (la model card indica `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (seed 30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-FilledIntents | 1,92 mil millones | No disponible (historial de 8 pasos) | 13 | LFM Open License v1.0 | Hugging Face, desarrollo |
| LFM3-VL-2B-MobileAgent-Dev-MultiSource | 1,92 mil millones (misma base) | No disponible (historial de 8 pasos) | 3 | LFM Open License v1.0 | Hugging Face, desarrollo |
| LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly | 1,92 mil millones (misma base) | No disponible (historial de 8 pasos) | 15 | LFM Open License v1.0 | Hugging Face, desarrollo |
| LFM3-VL-2B-MobileAgent (Main) | 1,92 mil millones (misma base) | No disponible | No disponible en la informacion proporcionada | LFM Open License v1.0 | Hugging Face, recomendado por el autor |

Las tres variantes de desarrollo comparten base, tamano y licencia, por lo que la comparacion relevante es de datos de entrenamiento y resultados. No se dispone de informacion sobre modelos de otros autores comparables en esta categoria dentro de la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducir resultados y recomienda usar LFM3-VL-2B-MobileAgent (Main) en su lugar.
- No debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos; es un modelo de investigacion.
- Entrenado exclusivamente con demostraciones grabadas; nunca ha interactuado con un telefono en vivo durante el entrenamiento.
- Solo acepta objetivos en ingles y una unica captura por paso, sin memoria mas alla del historial textual de 8 pasos.
- Nunca emite la accion `answer` en AndroidWorld, pese a que ScreenQA forma parte de sus datos, lo que limita su uso para preguntas sobre la pantalla en ese entorno.
- Riesgo de alucinacion en la interpretacion de la pantalla y en la generacion de coordenadas o texto de entrada; la decodificacion a temperatura 0 reduce la variabilidad pero no elimina errores.
- Rendimiento por debajo de AndroidControlOnly en precision terminal (0,725 frente a 0,792) y en AndroidWorld (13 frente a 15 tareas).
- Licencia LFM Open License v1.0 heredada del modelo base: es necesario revisar sus terminos para uso comercial, ya que la model card la etiqueta como "other" y remite al fichero LICENSE.
- No se documentan sesgos especificos en la informacion proporcionada, aunque al entrenarse sobre demostraciones de Android en ingles puede heredar sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents
- Version GGUF de 4 bits: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-FilledIntents
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo recomendado por el autor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo predecesor (MultiSource): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guia de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
