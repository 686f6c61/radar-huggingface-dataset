# lahyk/Qlaude-GGUF

## Resumen

Qlaude 31B es un ajuste fino mediante LoRA sobre Gemma 4 31B, desarrollado por el usuario lahyk, orientado a tareas de programacion y generacion de interfaces frontend. El modelo se presenta como un asistente de codigo con identidad propia (no se identifica como Gemma ni como Claude) y con un estilo de respuesta calmado, cortes y orientado a soluciones completas: cuando se solicita codigo, entrega un archivo funcional con importaciones, estilos y estado, en lugar de fragmentos o marcadores de posicion.

La version actual es la v6, publicada el 27 de noviembre de 2026, que incorpora un conjunto de datos de 600 ejemplos con un fuerte peso de tareas de diseno (258 ejemplos de `design_v6`: landing pages HTML, modales accesibles, navegacion y animaciones sutiles). El entrenamiento se realizo con r=32, lora_alpha=64, contexto de 4096 tokens, 2 epocas y precision bf16, alcanzando un eval loss de 0.4077 y una precision de token de 0.8947.

El repositorio GGUF incluye cuantizaciones Q4_K_M (~18.7 GB), Q8_0 (~32.6 GB) y un proyector visual mmproj (~0.81 GB), lo que sugiere capacidades multimodales heredadas de la base. Con 30.697 millones de parametros, el modelo se posiciona en la franja de 30B, apto para despliegue en GPUs de gama alta o configuraciones multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 31B) con adaptacion LoRA |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento); no se especifica el maximo de inferencia |
| Tipos de cuantizacion | Q4_K_M (~18.7 GB), Q8_0 (~32.6 GB), proyector visual mmproj Q8_0 (~0.81 GB) |
| Idiomas soportados | Ruso (principal), ingles, chino |
| Licencia | other (no se detalla el termino concreto) |
| Formato de pesos | safetensors (modelo fusionado), GGUF (llama.cpp), adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B, un transformer decoder-only, y se ajusta mediante LoRA con r=32 y lora_alpha=64 sobre las proyecciones de atencion y MLP de la base. El entrenamiento usa paged_adamw_8bit, scheduler cosine, precision bf16, batch 1 con acumulacion 8, dos epocas y una longitud de contexto de 4096 tokens. El conjunto de datos v6 consta de 600 ejemplos distribuidos en ocho grupos: `mini` (12), `identity` (60), `code_style` (60), `frontend` (90), `agent` (30), `claude` (30), `design` (60) y `design_v6` (258). El grupo dominante, `design_v6`, contiene landing pages HTML completas e interfaces de una sola pagina con variables CSS, layout responsive, cabecera sticky, modales accesibles y estados hover/focus.

No se documenta el volumen de tokens de preentrenamiento de la base ni si hubo fases de RLHF o DPO posteriores al ajuste LoRA. La innovacion principal del ajuste es el enfoque en "codigo completo": el modelo entrega archivos ejecutables en lugar de fragmentos, con una estructura de respuesta "causa -> solucion". La version v4 corrigio el sesgo de la v3, en la que el modelo prometia codigo sin proporcionarlo. El entrenamiento v6 tuvo una duracion de 2708 segundos.

## Capacidades

- Generacion de codigo completo y ejecutable: archivos con importaciones, estilos, estado y explicacion breve de la causa del problema.
- Desarrollo frontend: React, TypeScript, CSS, componentes, gestion de estado y depuracion de mutaciones de estado (por ejemplo, el patron `arr.push(x)` seguido de `setState(arr)`).
- Diseno de interfaces: landing pages HTML, modales accesibles, navegacion, cabeceras sticky y animaciones sutiles.
- Tareas agenticas: escenarios de uso de herramientas y cadenas de llamadas con instrucciones cuidadosas.
- Identidad definida: responde "Qlaude 31B" ante preguntas sobre su identidad, sin atribuirse a Gemma ni a Claude.
- Multilingue en conversacion y documentacion: ruso como idioma principal, ingles y chino soportados.
- Capacidad visual potencial: la presencia de un proyector mmproj en el repositorio GGUF sugiere soporte de entrada de imagenes, aunque la model card no lo detalla explicitamente.
- Estilo de respuesta: calmado, cortes y practico, con estructura "primero la causa, despues la solucion".

## Casos de uso

- Generacion de componentes React en produccion: el modelo entrega archivos TSX completos con importaciones, estilos y estado, adecuado para equipos que necesitan codigo listo para integrar en lugar de fragmentos que requieren ensamblaje manual.
- Creacion de landing pages y paginas de aterrizaje: el conjunto `design_v6` entrena al modelo en la generacion de interfaces HTML completas con variables CSS, layout responsive y cabeceras sticky, util para prototipado rapido de marketing.
- Depuracion de mutaciones de estado en frontend: el modelo identifica la causa del problema (por ejemplo, mutar un array antes de llamar a setState) y proporciona el componente corregido, apropiado para revisiones de codigo asistidas.
- Asistencia en tareas agenticas con herramientas: los 30 ejemplos de `agent` permiten usar el modelo en cadenas de llamadas a funciones, adecuado para orquestacion de tareas multi-paso en entornos de desarrollo.
- Atencion a desarrolladores rusohablantes: al ser el ruso el idioma principal de entrenamiento, encaja en equipos de Europa del Este que necesitan asistencia tecnica en ese idioma.
- Generacion de documentacion tecnica y explicaciones: el estilo "causa -> solucion" resulta util para redactar notas de depuracion y guias de resolucion de problemas en repositorios.
- Prototipado de modales y componentes accesibles: el modelo incorpora patrones de accesibilidad (modales in-page en lugar de `alert()`) utiles para equipos que deben cumplir requisitos de accesibilidad web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor v6 |
|---|---|
| train loss | 0.6208 |
| eval loss epoca 1 | 0.4503 |
| eval loss epoca 2 | 0.4077 |
| eval token accuracy epoca 2 | 0.8947 |
| duracion de entrenamiento | 2708 s |
| ejemplos de entrenamiento | 600 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19-20 GB con Q4_K_M, y 33-35 GB con Q8_0, sin contar el proyector visual (~0.81 GB adicional).
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S o configuraciones multi-GPU para Q8_0; para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo con margen limitado.
- Cabe en GPU de consumo: si, con Q4_K_M en GPUs de 24 GB (RTX 4090, RTX 3090, RTX 4080 Super de 16 GB requeriria cuantizaciones mas agresivas no publicadas).
- Opciones de despliegue: llama.cpp (soporte nativo GGUF con `llama-cli`), Ollama (previa conversion o importacion del GGUF), vLLM y TGI para el modelo fusionado en safetensors, transformers para el adaptador LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qlaude 31B | 30.7B | 4096 (entrenamiento) | Codigo y frontend, ruso/ingles/chino | other | HF (GGUF, safetensors, LoRA) |
| Gemma 4 31B | ~31B | no disponible | Base generalista | Gemma terms | HF |
| Modelos de codigo de ~30B (genericos) | ~30B | variable | Codigo generalista | variable | HF |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 4, hereda los sesgos de la base.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el enfoque en "codigo completo" puede producir archivos plausibles pero incorrectos si no se verifica la ejecucion.
- Limitaciones de contexto: el contexto de entrenamiento es de 4096 tokens, inferior al de muchos modelos actuales; conversaciones o archivos largos pueden truncarse.
- Limitaciones de idioma: el ruso es el idioma principal; el castellano no figura entre los idiomas soportados, por lo que su rendimiento en espanol es incierto.
- Restricciones de licencia: la licencia es "other" sin terminos detallados en la informacion disponible; es imprescindible revisar las condiciones de Gemma 4 y del autor antes de uso comercial.
- Caveat de produccion: el ajuste se realizo sobre solo 600 ejemplos, lo que limita la generalizacion; el modelo esta especializado en un estilo concreto y puede degradarse fuera de ese dominio.
- Identidad forzada: el modelo ha sido entrenado para responder "Qlaude 31B"; puede rechazar identificarse como Gemma o Claude, lo que puede ser problematico en auditorias de trazabilidad.
- Proyector visual: la presencia de mmproj sugiere vision, pero la model card no documenta su uso ni su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lahyk/Qlaude-GGUF
- Adaptador LoRA: https://huggingface.co/lahyk/Qlaude
- Modelo fusionado: https://huggingface.co/lahyk/Qlaude-full
