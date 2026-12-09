# BH-Language-AI/lumi-vl-8b-cua-dpo

## Resumen

lumi-vl-8b-cua-dpo es un adaptador LoRA (PEFT) de tipo DPO construido sobre el modelo multimodal Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI. Su propósito es el GUI grounding y el uso de ordenador (computer-use agents, CUA): localizar elementos de interfaz (texto e iconos) a partir de capturas de pantalla de alta resolución, una tarea clave para agentes que operan entornos de escritorio. El adaptador se entrenó con 274 pares de casos difíciles (chosen = ground truth, rejected = fallo del modelo) mediante DPO con beta 0,1, learning rate 5e-6 y 137 pasos.

El modelo base Qwen3.5-9B tiene 9,41 mil millones de parámetros, 32 capas, dimensión oculta de 4096 y una ventana de contexto de 262 000 tokens, con capacidades de visión y texto en bf16 (aproximadamente 18,8 GB). El adaptador ocupa 0,5 GB en el repositorio y se distribuye en formato safetensors bajo licencia Apache-2.0.

Es relevante como pieza de un linaje de entrenamiento documentado: base 2,5 % → Stage-1 39 % → Stage-2 a 2 MP 51,25 % → Stage-2 a 4 MP 64,5 % en ScreenSpot-Pro. Este checkpoint concreto (DPO) alcanza 60,0 % (72/120 muestras a 4 MP), por debajo del Stage-2, y el propio autor lo marca como experimental y no recomendado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + texto) sobre Qwen3.5-9B; adaptador LoRA con DPO (PEFT) |
| Parametros totales | 9,41 B (modelo base); el adaptador LoRA no se especifica en parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 000 tokens (modelo base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer de 32 capas con dimensión oculta 4096 y contexto de 262 000 tokens que procesa tanto imágenes como texto. El entrenamiento de este checkpoint es un ajuste DPO (Direct Preference Optimization) con beta 0,1, learning rate 5e-6 y 137 pasos, sobre un conjunto de 274 pares de preferencia construidos a partir de casos difíciles del benchmark: la respuesta elegida es el ground truth y la rechazada es un fallo del modelo. La tarea objetivo es el GUI grounding: dado un screenshot y una instrucción, predecir un punto que debe caer dentro del bounding box del elemento.

La conclusión declarada por el autor es que aplicar DPO sobre un conjunto pequeño de etiquetas de benchmark no mejora el rendimiento: este checkpoint obtiene 60,0 % (72/120 a 4 MP) frente al 64,5 % (258/400) del Stage-2 sin DPO. El linaje completo documentado es base 2,5 % → Stage-1 39 % → Stage-2 a 2 MP 51,25 % → Stage-2 a 4 MP 64,5 %. La evaluación se realizó con resolución nativa y a 4 MP, con la regla estricta de que el punto predicho debe caer dentro del bbox sin tolerancia.

## Capacidades

- GUI grounding: localización de elementos de interfaz (texto e iconos) en capturas de pantalla de alta resolución.
- Procesamiento multimodal: entrada conjunta de imagen y texto gracias al modelo base Qwen3.5-9B.
- Razonamiento sobre instrucciones en lenguaje natural para identificar el elemento objetivo (por ejemplo, "comprueba la existencias del artículo XHD211 y dime el precio").
- Soporte de conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Ventana de contexto amplia (262 000 tokens) heredada del modelo base.
- Capacidades generales de texto del modelo base (generación, razonamiento), aunque el adaptador está especializado en grounding.
- Tool calling y function calling: no documentado específicamente para este adaptador.
- Capacidades de agente multi-paso: no documentadas para este adaptador; el uso previsto es como componente de percepción en pipelines CUA.

## Casos de uso

- Automatización de pruebas de interfaz: el adaptador localiza botones, campos y enlaces en capturas de pantalla para que un framework de testing haga clic en las coordenadas correctas, sustituyendo selectores frágiles por grounding visual.
- Agentes de escritorio (computer-use): integrado como módulo de percepción que traduce una instrucción ("abre el menú de configuración") en un punto de la pantalla, sobre el que actúa un ejecutor de acciones.
- RPA sobre aplicaciones heredadas: en sistemas sin API ni accesibilidad estructurada, el grounding visual permite operar la interfaz a partir de screenshots.
- Asistencia a usuarios con discapacidad visual: descripción y localización de elementos en pantalla para guiar la interacción mediante instrucciones de voz.
- Extracción de datos de paneles y dashboards: localización de campos concretos (precio, stock) en capturas de alta resolución para su posterior OCR o lectura.
- Investigación en agentes CUA: punto de partida reproducible para estudiar el efecto de DPO en tareas de grounding, con predicciones por ítem publicadas y scorer disponible.
- Verificación de stock y precios en back-office: el ejemplo de la model card (consultar existencias de un artículo y su precio) ilustra el flujo de consulta sobre una aplicación interna.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScreenSpot-Pro (este adaptador DPO) | 120 muestras, 4 MP | 60,0 % (72/120) |
| ScreenSpot-Pro (Stage-2, sin DPO) | 400 muestras, 4 MP | 64,5 % (258/400), reportado por la card |
| ScreenSpot-Pro (Stage-2, run independiente) | 400 muestras, 4 MP | 64,25 % (257/400) |
| ScreenSpot-Pro (Stage-2, test completo) | 1.581 ítems, resolución nativa | 64,71 % (1.023/1.581) |
| ScreenSpot-Pro, desglose texto (Stage-2) | 977 ítems | 76,05 % (743/977) |
| ScreenSpot-Pro, desglose icono (Stage-2) | 604 ítems | 46,36 % (280/604) |
| Cascada GAMA (27B + Indeed-UI-32B + KV-Ground-8B) | 1.581 ítems | 85,71 % (1.355/1.581) |

Nota: el 85,71 % corresponde a una cascada de tres modelos publicada por separado (GAMA-Cascade), no a este adaptador. El resultado de este checkpoint DPO es inferior al Stage-2 sin DPO.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 requiere aproximadamente 18,8 GB, más el adaptador (0,5 GB) y el procesador de visión; en la práctica, 24 GB o más para inferencia cómoda a resolución alta.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) es el mínimo realista en bf16.
- Cabe en GPU consumer: sí, en RTX 4090 con bf16; en GPUs de 16 GB requeriría cuantización del base, no documentada para este adaptador.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles. La resolución de entrada (hasta 4 MP) condiciona fuertemente el coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-dpo (este) | 9,41 B (base) + LoRA | 262k | 60,0 % (120 muestras, 4 MP) | Apache-2.0 | Hugging Face |
| lumi-vl-8b-cua (Stage-2) | 9,41 B (base) + LoRA | 262k | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | Hugging Face |
| GAMA-Cascade (27B + Indeed-UI-32B + KV-Ground-8B) | cascada de tres modelos | no disponible | 85,71 % (1.581 ítems) | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41 B | 262k | 2,5 % (línea base del linaje) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Marcado explícitamente como experimental y no recomendado para producción por el propio autor; para producción se indica el Stage-2 `lumi-vl-8b-cua`.
- El DPO no mejora el rendimiento: 60,0 % frente a 64,5 % del Stage-2, por lo que este checkpoint es inferior a su predecesor en la tarea objetivo.
- Rendimiento desequilibrado: el desglose del Stage-2 muestra 76,05 % en texto frente a 46,36 % en iconos, lo que anticipa debilidad en elementos gráficos.
- Sensible a la resolución: los resultados a 2 MP (51,25 %) son notablemente peores que a 4 MP (64,5 %).
- Riesgo de alucinación de coordenadas: el modelo puede predecir puntos plausibles pero fuera del bbox; la métrica exige el punto dentro del bbox sin tolerancia.
- Idiomas soportados no documentados; la model card está parcialmente en serbio/croata y las pruebas de ejemplo en ese idioma.
- Sesgos: no documentados, pero hereda los del modelo base Qwen3.5-9B.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental desaconseja su despliegue en producción.
- Los espejos (GitCode, CSDN) pueden no estar actualizados; solo la versión de Hugging Face es oficial (incluye una corrección del tokenizer del 2026-12-05).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Stage-2 (recomendado para producción): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por ítem (nativo, 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por ítem (4 MP, 400): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Benchmark y scorer: https://github.com/gamai-io/cua
- DOI benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
