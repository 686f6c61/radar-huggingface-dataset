# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory

## Resumen

LFM3-VL-2B-MobileAgent-Dev-OwnHistory es un ajuste fino del modelo multimodal LiquidAI/LFM3-VL-2B orientado a la operacion de telefonos Android mediante capturas de pantalla. Lo desarrolla experimentalmachines y resuelve un problema concreto: convertir una captura de pantalla mas un objetivo en lenguaje natural en una unica accion JSON ejecutable (click, scroll, input_text, open_app, etc.). El modelo parte de la base de 1.918.181.888 parametros (aproximadamente 2B) y se especializa en el bucle percepcion-accion de un agente GUI movil.

Tecnicamente es un fine-tuning LoRA (rank 64, alpha 128) sobre el modelo de lenguaje, con la torre de vision congelada, fusionado posteriormente en los pesos. La innovacion principal respecto a su predecesor (Main) es el entrenamiento sobre la propia historia reanudada del modelo en el 40% de los episodios de entrenamiento, con el objetivo de romper los bucles de `wait` que dominaban el comportamiento anterior. Segun la model card, el `wait` cae del 21% al 5% de los pasos en MobileWorld, aunque la tasa de exito apenas mejora.

Es relevante ahora porque documenta de forma transparente un experimento de "semi-online patching" sin RL ni entorno interactivo, y porque el autor lo marca explicitamente como modelo de desarrollo no recomendado para uso real, remitiendo a la version Main. Su interes es mas metodologico que practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lfm3_vl) con torre de vision; fine-tuning LoRA sobre el LM |
| Parametros totales | 1.918.181.888 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; historial de texto limitado a los ultimos 8 pasos |
| Tipos de cuantizacion | 4-bit GGUF disponible (repo separado); safetensors en BF16 presumiblemente |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (transformers, custom_code); GGUF 4-bit en repo aparte |
| Tamano del repo | 4.1 GB |
| Entrada de imagen | una captura por paso, redimensionada a max. 880 x 880 px (aprox. 720 tokens de imagen) |
| Salida | etiquetas think con intencion breve + un JSON de accion compacto; coordenadas enteras en rejilla 0-1000 |
| Decodificacion | thinking activado, temperatura 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3-VL de LiquidAI: un transformer multimodal que combina una torre de vision con un modelo de lenguaje. Sobre esa base, experimentalmachines aplica LoRA SFT (rank 64, alpha 128) unicamente al modelo de lenguaje, manteniendo congelada la torre de vision, y fusiona el adaptador en los pesos finales (el adaptador queda ademas en `lora_adapter/`). El entrenamiento consistio en 1.250 pasos x 32 filas (0,43 epocas de 92.229 filas), con learning rate 2e-4, en una sola A100, replicando la receta, las filas y el orden de filas de Main.

Los datos provienen de AndroidControl, GUI-Odyssey, AMEX y ScreenQA. La innovacion tecnica es el "self-generated history": en el 40% de los episodios de entrenamiento, el modelo reanuda el episodio sobre las capturas grabadas usando sus propias salidas anteriores como historial (los pasos acertados conservan sus palabras, los demas reciben el paso humano), y las filas de entrenamiento incorporan ese historial manteniendo como objetivo la accion humana siguiente. Se anaden ademas filas de "propios errores": donde el modelo eligio `wait` incorrectamente, esa fila muestra el error como ultimo paso del historial. El autor lo describe como semi-online patching inspirado en UI-S1 (arXiv 2509.11543) pero sin RL. No se uso entorno, modelo profesor ni datos de benchmark durante el entrenamiento.

## Capacidades

- Generacion de acciones GUI sobre Android a partir de una unica captura de pantalla por paso.
- Soporte de un conjunto cerrado de acciones: click, long_press, input_text, scroll (4 direcciones), open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status (complete/infeasible).
- Razonamiento breve en etiquetas think antes de emitir el JSON de accion.
- Coordenadas normalizadas a rejilla 0-1000 sobre la captura.
- Comprension de objetivos en lenguaje natural (`Goal: ...`), apps instaladas y hasta 8 pasos de historial textual.
- Capacidad de responder preguntas finales mediante la accion `answer`.
- Capacidad de marcar objetivos como completados o infeasibles mediante `status`.
- Comprension de imagenes (image-text-to-text) limitada a capturas de pantalla de interfaz.
- No dispone de tool calling generico, ni de memoria mas alla de los 8 pasos de historial, ni de capacidades de audio.

## Casos de uso

- Investigacion en agentes GUI moviles: sirve como punto de partida reproducible para estudiar el efecto del self-generated history en bucles de espera, con receta y datos documentados.
- Reproduccion de experimentos: al estar marcado como modelo de desarrollo, permite reproducir los resultados de Main y comparar variantes del pipeline de entrenamiento.
- Benchmarking de agentes Android: util para ejecutar harnesses sobre AndroidWorld o MobileWorld y contrastar con modelos como GUI-Owl-1.5-2B o MAI-UI-2B en las mismas tareas.
- Generacion de datasets sinteticos de trayectorias: el modelo puede etiquetar capturas grabadas con acciones candidatas para su posterior revision humana.
- Prototipado de asistentes de accesibilidad controlada: en entornos de prueba sin cuentas reales, para explorar la conversion de instrucciones en acciones sobre la interfaz.
- Estudio de mitigacion de bucles en agentes: el modelo ejemplifica una tecnica (relabel de `wait` y filas de propios errores) aplicable a otros dominios de agentes GUI.
- Docencia sobre fine-tuning LoRA multimodal: el adaptador separado y la receta detallada permiten usarlo como caso practico de SFT con torre de vision congelada.

## Benchmarks y rendimiento

Los resultados proceden de la model card. Son ejecuciones unicas, a temperatura 0 y con GGUF 4-bit; las excepciones cuentan como fallos. MobileWorld es benchmark de desarrollo en este modelo (disenado tras leer los resultados de Main), por lo que su valor como medida held-out es limitado.

| Benchmark | OwnHistory | Main | Comparativa |
|---|---|---|---|
| AndroidWorld, seed 30 (116 tareas, desarrollo) | 18 | 18 | +6 / -6 emparejado |
| MobileWorld, 105 tareas GUI en ingles | 8 | 6 | +3 / -1, McNemar exacto p = 0,63 |
| AndroidControl test, precision paso high-level | 0,732 | 0,728 | — |
| AndroidControl test, precision paso low-level | 0,888 | 0,908 | — |
| MMStar (conocimiento general) | 55,7% | 52,9% | — |
| MMLU (conocimiento general) | 50,3% | 50,4% | — |
| GUI-Owl-1.5-2B en MobileWorld (mismo harness) | — | — | 22/105 |
| MAI-UI-2B en MobileWorld (mismo harness) | — | — | 11/105 |

En MobileWorld, el porcentaje de pasos `wait` cae del 21% al 5% y las intenciones repetidas del 67% al 33%, pero la tasa de exito apenas se mueve y ninguna diferencia respecto a Main es estadisticamente significativa. OwnHistory no se ha ejecutado en los seeds held-out de AndroidWorld (Main: 54/348).

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 2B parametros, en 4-bit GGUF cabe en torno a 2-3 GB de VRAM; en BF16 requiere del orden de 4-5 GB, mas el coste de los tokens de imagen (aprox. 720 por captura).
- GPU recomendadas: A100 (usada en entrenamiento), H100 para lotes grandes; para inferencia basta una RTX 4090 o incluso GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando la version GGUF 4-bit.
- Opciones de despliegue: transformers con `custom_code` (requiere confiar en codigo remoto), llama.cpp/Ollama mediante el GGUF publicado, y potencialmente vLLM si soporta la arquitectura lfm3_vl (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MobileWorld (mismo harness) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory | aprox. 2B | no disponible (historial de 8 pasos) | 8/105 | lfm1.0 | Hugging Face (modelo de desarrollo) |
| LFM3-VL-2B-MobileAgent (Main) | aprox. 2B | no disponible (historial de 8 pasos) | 6/105 | lfm1.0 | Hugging Face (recomendado por el autor) |
| GUI-Owl-1.5-2B | aprox. 2B | no disponible | 22/105 | no disponible en la informacion | no disponible en la informacion |
| MAI-UI-2B | aprox. 2B | no disponible | 11/105 | no disponible en la informacion | no disponible en la informacion |

Los dos modelos ajenos superan ampliamente a OwnHistory en MobileWorld bajo el harness del autor, aunque no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion y desarrollo: el autor no lo recomienda y remite a LFM3-VL-2B-MobileAgent (Main); no debe operar sin supervision en un telefono con cuentas, mensajes o pagos reales.
- Solo objetivos en ingles; no soporta otros idiomas.
- Una unica captura por paso y sin memoria mas alla de los 8 pasos de historial textual.
- Entrenado solo con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede generar distribuciones fuera de dominio.
- Riesgo de alucinacion en la intencion (etiquetas think) y de acciones mal dirigidas por coordenadas imprecisas.
- Las mejoras frente a Main no son estadisticamente significativas (p = 0,63 en MobileWorld) y MobileWorld es benchmark de desarrollo, no held-out.
- No evaluado en los seeds held-out de AndroidWorld.
- Licencia lfm1.0: es necesario revisar sus terminos para uso comercial; la model card no detalla restricciones adicionales.
- Requiere `trust_remote_code` al cargar con transformers por el `custom_code` de la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Version GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory-GGUF
- Modelo recomendado (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo predecesor (WaitRelabel): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-WaitRelabel
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Paper de referencia UI-S1: arXiv 2509.11543
