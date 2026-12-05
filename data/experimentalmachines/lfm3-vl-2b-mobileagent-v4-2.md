# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.2

## Resumen

LFM3-VL-2B-MobileAgent-v4.2 (rebautizado por su autor como `LFM3-VL-2B-MobileAgent-Dev-OwnHistory`) es un ajuste fino del modelo vision-lenguaje LiquidAI/LFM3-VL-2B orientado a la operacion de telefonos Android a partir de una unica captura de pantalla por paso. Lo desarrolla el usuario `experimentalmachines` y se publica como modelo de investigacion para reproducir resultados, no como modelo recomendado para produccion; el autor remite explicitamente a la version `LFM3-VL-2B-MobileAgent` como sustituta estable.

El modelo resuelve el problema de los bucles de espera (`wait`) y la repeticion de intenciones en agentes GUI moviles. Para ello incorpora historia autogenerada en el 40% de los episodios de entrenamiento: el modelo reejecuta episodios sobre capturas grabadas usando sus propias salidas previas como historial, manteniendo como objetivo la accion humana. Es una variante de "semi-online patching" inspirada en UI-S1 (arXiv 2509.11543) pero sin aprendizaje por refuerzo.

Se trata de un modelo de aproximadamente 1.918 millones de parametros (1,9B), con contexto efectivo limitado a la captura actual mas los ultimos 8 pasos de historial textual, licencia lfm1.0 y soporte unicamente de ingles. Su relevancia es metodologica: documenta con detalle como el reetiquetado de `wait` y la historia autogenerada reducen a la mitad los bucles sin mejorar de forma significativa la tasa de exito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia LFM3-VL), fine-tuning LoRA SFT sobre el modelo base |
| Parametros totales | 1.918.181.888 (~1,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra de tokens; el diseno usa una captura por paso (hasta 880x880 px, ~720 tokens de imagen) mas los ultimos 8 pasos de historial textual |
| Tipos de cuantizacion | 4-bit GGUF (publicado en el repo GGUF del autor); el repo principal usa safetensors en precision completa |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como `other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (transformers, `custom_code`), GGUF 4-bit, adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B (commit `23387be`) y aplica LoRA SFT de rango 64 y alpha 128 unicamente sobre el modelo de lenguaje, con la torre de vision congelada. El adaptador se fusiona en los pesos finales y se conserva una copia en `lora_adapter/`. El entrenamiento consistio en 1.250 pasos con 32 filas por paso (0,43 epocas sobre 92.229 filas), learning rate 2e-4, en una sola A100, con la misma receta, filas y orden que el modelo "Main".

Los datos combinan AndroidControl, GUI-Odyssey, AMEX y ScreenQA. La innovacion principal es el reetiquetado de `wait` (el 94% de las filas `wait` de AndroidControl repiten la intencion del paso anterior, lo que ensenaba al modelo a entrar en bucle) y la historia autogenerada: en el 40% de los episodios, el modelo reejecuta el episodio sobre capturas grabadas usando sus propias salidas como historial, de modo que las filas de entrenamiento llevan ese historial y la accion humana sigue siendo el objetivo. Ademas se anaden filas de errores propios, donde un `wait` incorrecto aparece como ultimo paso del historial. No se uso entorno, modelo profesor ni datos de benchmark durante el entrenamiento.

## Capacidades

- Generacion de acciones GUI en formato JSON compacto a partir de una captura de pantalla, con coordenadas normalizadas en una rejilla 0-1000.
- Razonamiento breve previo a la accion mediante etiquetas think (intencion corta seguida de una unica accion JSON).
- Conjunto de acciones soportadas: `click`, `long_press`, `input_text`, `scroll`, `open_app`, `navigate_back`, `navigate_home`, `keyboard_enter`, `wait`, `answer` y `status`.
- Seguimiento de objetivos multi-paso usando los ultimos 8 pasos de historial textual (`n. <intent> -> <action JSON>`).
- Respuesta a preguntas del usuario mediante la accion `answer` y cierre de tareas con `status` (complete/infeasible).
- Uso de la lista de aplicaciones instaladas para restringir `open_app`.
- Comprension de imagen (captura de pantalla) combinada con texto; sin vision general fuera del contexto de GUI movil.
- No se documenta soporte de tool calling generico, audio ni agentes multi-turno fuera del bucle de acciones de telefono.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones sobre capturas de pantalla para validar flujos de UI, ya que produce acciones JSON deterministicas con temperatura 0 y coordenadas normalizadas.
- Investigacion en agentes GUI: sirve como linea base reproducible para estudiar el efecto del reetiquetado de `wait` y de la historia autogenerada, con receta, filas y orden documentados y codigo publico en el repositorio del proyecto.
- Prototipado de asistentes de accesibilidad: dado un objetivo en ingles, el modelo propone el siguiente toque o desplazamiento sobre la pantalla actual, util para explorar interfaces de control por voz o asistidas.
- Extraccion de intenciones de navegacion movil: el campo de intencion de las etiquetas think puede reutilizarse para anotar trayectorias de usuario en conjuntos de datos de interaccion.
- Evaluacion comparativa de agentes de 2B: el modelo incluye resultados en AndroidWorld y MobileWorld con el mismo harness que alternativas como GUI-Owl-1.5-2B y MAI-UI-2B, lo que facilita comparaciones controladas.
- Despliegue en dispositivos con recursos limitados: la version GGUF 4-bit permite ejecutar el modelo en hardware modesto para experimentos offline sobre capturas grabadas, sin interaccion con un telefono real.
- Generacion de datos sinteticos de trayectorias: sus salidas pueden usarse para crear historiales de pasos sobre capturas existentes en tareas de aumento de datos, tal como hizo el propio autor en el entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (una ejecucion por benchmark, temperatura 0, GGUF 4-bit, los errores cuentan como fallo). MobileWorld es benchmark de desarrollo en este modelo, segun el autor.

| Benchmark | OwnHistory | Main | Comparativa |
|---|---|---|---|
| AndroidWorld, semilla 30 (116 tareas, desarrollo) | 18 | 18 | +6 / -6 emparejado |
| MobileWorld, 105 tareas GUI en ingles | 8 | 6 | +3 / -1, McNemar exacto p = 0,63 |
| AndroidControl test, precision paso alto / bajo nivel | 0,732 / 0,888 | 0,728 / 0,908 | no disponible |
| MMStar (conocimiento general) | 55,7% | 52,9% | no disponible |
| MMLU | 50,3% | 50,4% | no disponible |

En las mismas tareas de MobileWorld y con el mismo harness, el autor reporta GUI-Owl-1.5-2B con 22/105 y MAI-UI-2B con 11/105. Los bucles se redujeron a la mitad (`wait` del 21% al 5% de los pasos; intenciones repetidas del 67% al 33%), pero la tasa de exito apenas cambio y ninguna diferencia frente a Main es significativa. El modelo no se ha evaluado en las semillas reservadas de AndroidWorld (Main: 54/348).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en GGUF 4-bit; en torno a 4 GB en FP16 para los pesos (1,9B parametros) mas el coste de la torre de vision y el contexto.
- GPU recomendadas: A100 (usada en entrenamiento), H100 o L40S para lotes grandes; RTX 4090, RTX 3090 y RTX 4080 suficientes para inferencia en 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en 4-bit; en FP16 requiere al menos 8-10 GB para margen.
- Opciones de despliegue: transformers con `trust_remote_code` (el modelo usa `custom_code` y la libreria `lfm3_vl`), llama.cpp u Ollama mediante el GGUF 4-bit publicado, y vLLM o TGI si se valida el soporte de la arquitectura LFM3-VL.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MobileWorld (105 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.2 (OwnHistory) | ~1,9B | captura + 8 pasos de historial | 8/105 | lfm1.0 | Hugging Face, GGUF 4-bit |
| LFM3-VL-2B-MobileAgent (Main) | ~1,9B | captura + 8 pasos de historial | 6/105 | lfm1.0 | Hugging Face |
| GUI-Owl-1.5-2B | ~2B | no disponible | 22/105 (harness del autor) | no disponible | no disponible |
| MAI-UI-2B | ~2B | no disponible | 11/105 (harness del autor) | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente de que no debe operar sin supervision en un telefono con cuentas reales, mensajes o pagos.
- Estado de desarrollo: el autor lo marca como no recomendado y remite a `LFM3-VL-2B-MobileAgent` como version estable.
- Solo objetivos en ingles; no hay soporte multilingue.
- Memoria limitada a los ultimos 8 pasos de historial textual; no mantiene estado mas alla de eso ni entre sesiones.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, por lo que puede fallar ante estados de UI no vistos.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla y en la eleccion de aplicaciones instaladas.
- Los resultados en MobileWorld son de desarrollo (disenados tras leer los resultados de Main), con una sola ejecucion y diferencias no significativas; no deben interpretarse como mejora consolidada.
- Sin evaluacion en las semillas reservadas de AndroidWorld.
- Licencia lfm1.0: revisar las condiciones de uso comercial del modelo base LiquidAI antes de cualquier despliegue productivo.
- Requiere `trust_remote_code` por el codigo personalizado de la arquitectura, lo que implica ejecutar codigo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.2
- Version GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory-GGUF
- Modelo recomendado por el autor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Paper de referencia UI-S1: arXiv 2509.11543
