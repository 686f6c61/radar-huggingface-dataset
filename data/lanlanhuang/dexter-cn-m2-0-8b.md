# LanLanHuang/Dexter-CN-M2-0.8B

## Resumen

Dexter-CN-M2-0.8B es un modelo de visión-lenguaje-acción (VLA) de tipo System-1 especializado en localización espacial 2D y control de escritorio en tiempo real, desarrollado por LanLanHuang como un ajuste fino completo de SteelmanLabs/Dexter-1-0.8B (arquitectura híbrida Qwen3.5-0.8B). Su propósito es resolver el problema del "grounding" de interfaz gráfica: dada una captura de pantalla y una instrucción en chino o inglés, devolver las coordenadas del elemento sobre el que hay que actuar, con precisión sub-2 píxeles en escritorios densos y entornos 4K.

El modelo es relevante porque demuestra que un modelo de solo 0,8B parámetros puede superar a modelos de 7B en la tarea de localización de GUI profesional (ScreenSpot-Pro), manteniendo una huella de VRAM de 2,12 GB y latencias de 125 ms por forward pass en A100. Además, es 100 % compatible con el formato de pesos y el protocolo de control en streaming de 30 Hz (`vla_protocol v106`) del servidor upstream `dexter-server`, lo que permite sustituirlo sin cambios en el pipeline de inferencia. El repositorio ocupa 2,2 GB en safetensors BF16 con cabeza de puntero en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5-0.8B), System-1 VLA con cabeza de puntero espacial |
| Parametros totales | ~0,8B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 + FP32) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, `pretrained_model/model.safetensors` = 2,22 GB) |

## Arquitectura y entrenamiento

El modelo parte de SteelmanLabs/Dexter-1-0.8B, un VLA System-1 construido sobre la arquitectura híbrida Qwen3.5-0.8B, y se entrena con ajuste fino completo. La salida no es texto libre, sino una política de acción (`GuiVLAPolicy`) con una cabeza de puntero espacial en FP32 que predice coordenadas sobre la captura de pantalla. El modelo mantiene exactamente las claves y formas del `state_dict` original, junto con el `processor/` y las estadísticas de normalización, para ser compatible con `dexter-server` a 30 Hz (`chunk_size=4`, `action_offset=2`).

El entrenamiento utiliza el dataset Dexter-CN-Spatial-V3, con 1,38M píxeles de resolución visual, 17 categorías de datos sintéticos de escritorio chino-inglés de alta densidad, y aumentos de cold-start en línea y refinamiento foveal excéntrico. También se emplean ServiceNow/GroundCUA y agentsea/wave-ui. El autor reporta un motor de servo de alta resolución (`DexterHighResServoEngine`) con recorte en mosaico solapado para 4K sin reentrenamiento, y kernels CUDA de `fla-core` para acelerar la inferencia. No se detallan en la información disponible el número de tokens de entrenamiento ni si se usó RLHF o DPO.

## Capacidades

- Localización espacial 2D de alta precisión sobre capturas de pantalla, con error mediano de 1,1–1,86 píxeles en escritorios densos.
- Control de escritorio en tiempo real a 30 Hz mediante el protocolo `vla_protocol v106` y el servidor `dexter-server`.
- Comprensión bilingüe chino-inglés de instrucciones de interfaz y prompts de elementos.
- Grounding de iconos, menús, tablas y elementos de software profesional en 4K (Android Studio, Blender, etc.).
- Servo de dos pasos con arranque en frío (cold-start) y refinamiento foveal con recortes de 224×224.
- Estrategias de mosaico (`tile2x2_fast_top2`, `tile3x2_top3_fovea`) para resoluciones altas sin reentrenamiento.
- Modo de salto automático (`auto-skip`) cuando la confianza del primer paso es suficiente.
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso generales ni visión más allá del grounding de GUI.

## Casos de uso

- Automatización de escritorio en entornos corporativos chinos: el modelo puede localizar y pulsar elementos en aplicaciones como DingTalk, Feishu Bitable o plataformas de comercio electrónico (Taobao/JD) con precisión sub-2 px, lo que permite RPA visual sin selectores DOM.
- Control de software profesional en 4K: con el motor de servo de alta resolución y mosaicos solapados, puede operar interfaces densas como Android Studio o Blender, donde los modelos de 7B fallan por falta de resolución efectiva.
- Agentes de computer-use en tiempo real: su latencia de 125 ms por forward pass (253 ms en 1080p con servo de dos pasos) y su compatibilidad con `dexter-server` a 30 Hz lo hacen apto para bucles de control donde la respuesta debe ser casi inmediata.
- Integración en pipelines existentes de Dexter: al conservar las claves del `state_dict` y el formato del procesador, se puede sustituir el modelo base sin reescribir el servidor ni el protocolo de streaming.
- Evaluación y benchmarking de grounding de GUI: el modelo y su dataset asociado sirven como referencia reproducible para medir Mask Hit@1, DMR y error de píxel en escritorios chinos e ingleses.
- Despliegue en hardware limitado: con 2,12 GB de VRAM en A100 y pesos BF16 de 2,22 GB, es viable en GPUs de gama media para prototipos de automatización de escritorio.
- Robótica y control visual de bajo nivel: la etiqueta `pipeline_tag: robotics` y el enfoque System-1 lo orientan a tareas de percepción-acción donde se requiere un mapeo directo de observación a acción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea / Dataset | Metrica | Valor |
|---|---|---|
| 2D GUI Spatial Grounding — Dexter-CN Phase 0 Held-out (1,38M px) | Mask Hit@1 | 95,10 % |
| 2D GUI Spatial Grounding — Dexter-CN Phase 0 Held-out (1,38M px) | Distractor Misclick Rate (DMR) | 1,34 % |
| 2D GUI Spatial Grounding — Dexter-CN Phase 0 Held-out (1,38M px) | Median Pixel Error (P50) | 1,86 px |
| 2D GUI Spatial Grounding — Dexter-CN Eval7 V3 Cross-Res (1,38M px) | Mask Hit@1 | 96,69 % |
| 2D GUI Spatial Grounding — Dexter-CN Eval7 V3 Cross-Res (1,38M px) | Cold-Start 2-Step Servo Hit@1 | 92,25 % |
| 2D GUI Spatial Grounding — Dexter-CN Eval7 V3 Cross-Res (1,38M px) | Cold-Start P50 Error | 1,10 px |
| 4K Professional Desktop Grounding — ScreenSpot-Pro (Full 1.581, zero-leakage) | English 2-Step Servo Hit@1 | 25,93 % |
| 4K Professional Desktop Grounding — ScreenSpot-Pro (Full 1.581, zero-leakage) | Chinese 2-Step Servo Hit@1 | 18,15 % |
| 4K Professional Desktop Grounding — ScreenSpot-Pro (n=300 estratificado) | English `tile2x2_fast_top2` Hit@1 | 30,00 % |
| 4K Professional Desktop Grounding — ScreenSpot-Pro (n=300 estratificado) | English `tile3x2_top3_fovea` Hit@1 | 31,00 % |

Datos adicionales de la model card (declarados por el autor): en ScreenSpot-Pro ZH con mosaico se reporta 20,33 % (4,7× el base) y tasas de captura Top-3 Fovea del 60,33 % EN y 51,33 % ZH. El modelo base Dexter-1-0.8B obtiene 15,49 % en Eval7 V3 (P50 = 429 px) y 1,83 %/1,39 % en ScreenSpot-Pro EN/ZH a un disparo. La comparación declarada sitúa a M2 por encima de ShowUI-2B (7,7 %) y OS-Atlas-7B (18,9 %), y a la par de UGround-V1-7B (31,1 %) en el perfil con mosaico.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,12 GB en NVIDIA A100 según el autor (pesos BF16 de 2,22 GB más cabeza de puntero en FP32).
- GPU recomendadas: NVIDIA A100 para las latencias publicadas; no se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, por huella de memoria (2,12 GB), aunque no se documentan pruebas en RTX 4090 ni en GPUs consumer concretas.
- Opciones de despliegue: servidor upstream `Steelman-Labs/dexter` (`dexter-server`, protocolo `vla_protocol v106`, 30 Hz). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 125 ms por forward pass con kernels CUDA `fla-core`; 253 ms para servo de dos pasos en 1080p; 412 ms en 4K con `upstream_2step`; 723 ms en 4K con `tile2x2_fast_top2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-CN-M2-0.8B | ~0,8B | no disponible | 25,93 % (1.581) / 30,00–31,00 % (n=300 con mosaico) | Apache-2.0 | Hugging Face |
| Dexter-1-0.8B (base) | ~0,8B | no disponible | 1,83 % (1-shot) / 9,33 % (n=300) | Apache-2.0 | Hugging Face |
| OS-Atlas-7B | 7B | no disponible | 18,9 % (según el autor) | no disponible | no disponible |
| UGround-V1-7B | 7B | no disponible | 31,1 % (según el autor) | no disponible | no disponible |
| ShowUI-2B | 2B | no disponible | 7,7 % (según el autor) | no disponible | no disponible |

Las cifras de los modelos comparables proceden de la comparación declarada por el autor en la model card; no se han verificado de forma independiente en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index; deben tomarse como declaraciones del autor.
- El modelo es un System-1 especializado en grounding de GUI; no es un modelo de propósito general y no se documentan capacidades de generación de texto, razonamiento o tool calling.
- Soporte lingüístico limitado a chino e inglés; no se documentan otros idiomas.
- El rendimiento en ScreenSpot-Pro 4K cae notablemente respecto a escritorios de 1,38M px (25,93 % EN frente a 96,69 % en Eval7 V3), lo que indica sensibilidad a la resolución y a la densidad de la interfaz.
- La precisión depende del motor de servo y de los mosaicos; sin ellos, el rendimiento en 4K es mucho menor.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las licencias de los datasets de entrenamiento (ServiceNow/GroundCUA, agentsea/wave-ui) antes de producción.
- No se documentan sesgos conocidos, riesgo de alucinación textual ni límites de contexto; al ser un modelo de acción, el riesgo principal es el clic erróneo (DMR reportado del 1,34 % en Phase 0).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; el ecosistema y la validación comunitaria son muy limitados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/LanLanHuang/Dexter-CN-M2-0.8B
- Dataset y benchmarks: https://huggingface.co/datasets/LanLanHuang/Dexter-CN-Spatial-V3
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Codigo e informe tecnico: https://github.com/CrazyNB/dexter-cn-spatial
- Dataset ServiceNow/GroundCUA: https://huggingface.co/datasets/ServiceNow/GroundCUA
- Dataset agentsea/wave-ui: https://huggingface.co/datasets/agentsea/wave-ui
- Benchmark ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
