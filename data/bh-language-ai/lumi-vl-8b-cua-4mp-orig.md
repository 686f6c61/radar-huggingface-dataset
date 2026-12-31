# BH-Language-AI/lumi-vl-8b-cua-4mp-orig

## Resumen

Lumi VL 8B CUA 4MP Orig es un adaptador LoRA experimental publicado por BH-Language-AI para tareas de computer-use agent (CUA) y GUI grounding sobre el modelo base multimodal Qwen/Qwen3.5-9B. Se trata de un snapshot de la etapa 5 de una cadena de entrenamiento (continuación sobre los 102k datos originales a 4 megapíxeles, 600 pasos, learning rate 3e-5) que el propio autor marca como degradado respecto a la etapa 2 y no recomendado para producción; se conserva únicamente para reproducibilidad.

El modelo resuelve el problema de localizar elementos de interfaz en capturas de pantalla de alta resolución y emitir acciones sobre ellos. Su métrica principal es ScreenSpot-Pro: 60,0 % (240/400) a 4 MP en esta versión, frente al 64,5 % de la etapa 2 (`lumi-vl-8b-cua`) y al 64,71 % (1.023/1.581) de la evaluación completa a resolución nativa (texto 76,05 %, iconos 46,36 %).

Es relevante ahora como evidencia reproducible de un pipeline de entrenamiento por etapas con datos, predicciones por ítem y evaluador públicos, y como referencia de por qué el ajuste fino prolongado con learning rate alto provoca olvido de capacidades adquiridas (en este caso, el comportamiento a 4 MP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformador multimodal Qwen/Qwen3.5-9B (32 capas, hidden 4096) |
| Parametros totales | 9,41 B en el modelo base; tamaño del repo del adaptador 0,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 000 tokens (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos LoRA en safetensors; sin GGUF) |
| Idiomas soportados | No disponibles en la ficha de HF; inferencia multilingüe heredada del base |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); requiere fusionar con el base o usar el release merged |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B, un modelo multimodal texto+visión de 9,41 B parámetros, 32 capas, dimensión oculta 4096 y ventana de contexto de 262 000 tokens, que en bf16 ocupa aproximadamente 18,8 GB. El adaptador no incluye pesos fusionados ni cuantizaciones: para desplegarlo hay que cargarlo junto al base o usar `BH-Language-AI/lumi-vl-8b-cua-merged`.

El entrenamiento corresponde a la etapa 5 de una cadena documentada de ajuste: base 2,5 % → etapa 1 39 % → etapa 2 a 2 MP 51,25 % → etapa 2 a 4 MP 64,5 %, y esta etapa 5 (continuación sobre los 102k datos originales a 4 MP durante 600 pasos con learning rate 3e-5) que cae a 60,0 % (240/400). El propio autor concluye que ese régimen de entrenamiento produce olvido del comportamiento a 4 MP. No se documentan en la información disponible detalles sobre composición del dataset, número total de tokens ni si hubo RLHF o DPO. La evaluación se realizó con el conjunto completo ScreenSpot-Pro (1.581 ítems, `likaixin/ScreenSpot-Pro`, revisión `210e78d38442`) en resolución nativa y con un subconjunto de 400 ítems a 4 MP, aplicando la regla estricta de que el punto predicho debe caer dentro del bbox sin tolerancia.

## Capacidades

- GUI grounding: localización de elementos de interfaz (texto e iconos) mediante coordenadas de punto sobre capturas de pantalla, evaluado en ScreenSpot-Pro.
- Computer-use agent: generación de acciones de puntero orientadas a automatización de escritorio, con un ejemplo de uso en la propia model card para consultar stock y precio de un artículo.
- Entrada imagen-texto: pipeline declarado `image-text-to-text`, con soporte de resolución de hasta 4 MP en la variante 4mp.
- Capacidades heredadas del base Qwen3.5-9B (razonamiento, generación de texto, contexto largo de 262k tokens), no validadas de forma específica para este adaptador en la información disponible.
- Soporte de tool calling, function calling y modo "thinking": no documentado en la información disponible.
- Capacidades multilingües: no documentadas de forma específica; los ejemplos de la card están en serbocroata y la documentación en inglés y serbocroata.

## Casos de uso

- Automatización de tareas de escritorio sobre alta resolución: el adaptador está entrenado a 4 MP, lo que permite localizar controles pequeños en capturas 4K o escaladas sin recortes previos, un escenario frecuente en escritorios con varios monitores.
- Agentes de navegación web y relleno de formularios: puede señalar campos y botones a partir de una instrucción en lenguaje natural, integrándose en un bucle de captura de pantalla y emisión de clics.
- Reproducción de experimentos de investigación: al tratarse de un snapshot con predicciones por ítem publicadas (`8b_native_1581.clean.jsonl`, `8b_4mp_400.jsonl`), sirve para verificar el efecto de learning rate y pasos en el olvido de capacidades.
- Evaluación comparativa de estrategias LoRA: como referencia negativa frente a la etapa 2 (60,0 % frente a 64,5 %), útil para justificar decisiones de parada temprana en pipelines de fine-tuning.
- Postprocesado de flujos de RPA legados: en lugar de selectores XAML o CSS frágiles, el modelo puede localizar el control por descripción visual y alimentar un executor de acciones.
- Punto de partida para fine-tuning específico de dominio: los 0,5 GB de adaptador permiten continuar el ajuste sobre UIs propietarias (ERP, software médico) con costes de entrenamiento reducidos frente a reentrenar el base.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScreenSpot-Pro (400 items) | 4 MP, etapa 5 (este adaptador) | 60,0 % (240/400) |
| ScreenSpot-Pro (400 items) | 4 MP, etapa 2 (`lumi-vl-8b-cua`) | 64,5 % (258/400); re-medición independiente 64,25 % (257/400) |
| ScreenSpot-Pro (1.581 items) | Resolucion nativa, este adaptador | 64,71 % (1.023/1.581) |
| ScreenSpot-Pro texto | Resolucion nativa | 76,05 % (743/977) |
| ScreenSpot-Pro icono | Resolucion nativa | 46,36 % (280/604) |
| ScreenSpot-Pro (1.581 items) | Cascada de tres modelos `gama-cascade-sspro` | 85,71 % (1.355/1.581); texto 92,9 %, icono 74,0 % |
| Cadena de entrenamiento (400 items @4MP) | base / etapa 1 / etapa 2 @2MP / etapa 2 @4MP | 2,5 % / 39 % / 51,25 % / 64,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.5-9B en bf16 ocupa aproximadamente 18,8 GB; con el adaptador LoRA añadido, el sobrecoste de activaciones es reducido pero no cuantificado en la información disponible. En cuantización de 8 bits se situaría en torno a 10 GB y en 4 bits en torno a 6 GB, cifras no publicadas por el autor.
- GPU recomendadas: A100 40 GB o H100 para bf16 con margen; L40S 48 GB o RTX 6000 Ada como alternativas de una sola tarjeta.
- GPU de consumo: no cabe en bf16 en tarjetas de 24 GB (RTX 4090, RTX 3090), salvo cuantización, que no se distribuye para este adaptador; puede ejecutarse con offload a CPU o en cuantizaciones derivadas del merged no oficiales.
- Opciones de despliegue: Transformers + PEFT (carga directa del adaptador es el método documentado); el release merged permite vLLM, TGI y llama.cpp/Ollama si se generan GGUF, aunque el repo no los incluye.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-4mp-orig (este) | 9,41 B base + LoRA | 262k | 60,0 % (400 @4MP) / 64,71 % (1.581 nativo) | Apache-2.0 | LoRA en HF |
| lumi-vl-8b-cua (etapa 2) | 9,41 B base + LoRA | 262k | 64,5 % (400 @4MP) | Apache-2.0 | HF, recomendado por el autor |
| lumi-vl-8b-cua-merged | 9,41 B fusionado | 262k | No disponible en la ficha | Apache-2.0 | HF, release de despliegue |
| gama-cascade-sspro (cascada de tres modelos) | No disponible | No disponible | 85,71 % (1.581) | No disponible en la información | HF |

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente que no se recomienda para producción y que esta etapa 5 degrada el comportamiento a 4 MP respecto a la etapa 2 (60,0 % frente a 64,5 %).
- Requiere el modelo base: no es un modelo autónomo; sin Qwen/Qwen3.5-9B no puede cargarse. El código de ejemplo de la model card usa `AutoModelForCausalLM`, que no aplica automáticamente el adaptador PEFT, por lo que puede no reproducir el comportamiento esperado sin cargar el adaptador con `PeftModel`.
- No se distribuyen pesos fusionados, GGUF ni otras cuantizaciones en este repo, lo que complica el despliegue en entornos de inferencia optimizados.
- Desequilibrio texto/icono: 76,05 % frente a 46,36 % en resolución nativa; el grounding de iconos es el punto débil.
- Riesgo de alucinación de coordenadas y de elección de controles en interfaces ambiguas; no hay métricas de calibración ni de falsos positivos fuera de bbox.
- Idiomas soportados no documentados en la ficha; la card está en serbocroata e inglés, con ejemplos no en castellano.
- Posibles mirrors (GitCode, CSDN) desactualizados: el tokenizer se corrigió el 2026-12-05 y esas copias pueden no reflejarlo.
- El propio autor advierte de que algunas cifras publicadas fueron retiradas por no poder reproducirse (`cua/CLAIMS.md`), por lo que conviene verificar cualquier número antes de usarlo en una comparación.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-orig
- Release fusionado recomendado para despliegue: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Etapa 2 de referencia: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada con resultados actuales: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por ítem (nativo, 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por ítem (4 MP, 400): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio del evaluador y datos CUA: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate 1.0.58): https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
