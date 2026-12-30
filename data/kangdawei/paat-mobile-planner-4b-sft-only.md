# kangdawei/PAAT-Mobile-Planner-4B-SFT-only

## Resumen
PAAT-Mobile-Planner-4B-SFT-only es el módulo planificador ("planner") de PAAT ("Plan Apart, Act Together"), un sistema de agentes para el dominio móvil desarrollado por el usuario kangdawei. El modelo está construido sobre Qwen/Qwen3.5-4B y se ha afinado específicamente (SFT, sin RL posterior) para leer la tarea, la captura de pantalla actual y la anterior, las acciones ejecutadas y su plan previo, y producir un breve razonamiento, una instrucción siguiente (un único paso con destinos nombrados por su etiqueta visible) y un plan actualizado.

La relevancia de esta publicación radica en la estrategia de destilación de la planificación: en lugar de entrenar un agente completo de gran tamaño, PAAT destila únicamente la etapa de planificación de un profesor de gran tamaño (Qwen3.8-27B) en un planner de 4B y mantiene congelado un ejecutor de 4B (`mobile/executor-4b-sft`) que traduce cada instrucción en una acción GUI. En MobileGym (entorno simulado estilo Android, 256 tareas), esta combinación alcanza un 44,9 % de éxito frente al 40,1 % del ejecutor solo (+4,8 puntos), acercándose al límite superior del planner de 27B (56,0 %).

El modelo es un artefacto de investigación con licencia aún por anunciar y sin datos publicados de benchmarks generales; su interés está en el diseño de agentes desacoplados planificador/ejecutor de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen/Qwen3.5-4B, revisión 851bf6e8 |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | other, con nombre de licencia "tbd" (pendiente de anuncio) |
| Formato de pesos | safetensors (repositorio de 9,3 GB, librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se inicializa desde el checkpoint del ejecutor `mobile/executor-4b-sft`. El rol del planner es producir por paso tres elementos: un pensamiento breve, una instrucción de un solo paso (con destinos identificados por su etiqueta visible) y un plan. El modelo recibe la tarea, las capturas de pantalla actual y previa, las acciones ya ejecutadas y el plan anterior. Un ejecutor congelado de 4B convierte después la instrucción en una acción GUI concreta.

El entrenamiento consistió en SFT de planner con el ejecutor en el bucle (executor-in-the-loop) sobre 34.470 filas: en los estados alcanzados por el ejecutor congelado de 4B, un profesor Qwen3.8-27B genera el pensamiento, la instrucción y el plan. El profesor guía los primeros K pasos, con K ~ U{0..20}, y a partir de ahí el ejecutor continúa por su cuenta; las etiquetas que nunca llegaron a ejecutarse se excluyen del historial. Se realizaron 134 pasos de entrenamiento con tamaño de batch global 256, tasa de aprendizaje 5e-6 y 1 época. Los datos de entrenamiento no se han publicado, aunque el repositorio describe cómo recolectarlos. No se menciona RLHF ni DPO.

## Capacidades
- Planificación paso a paso para tareas de interacción con interfaz gráfica (GUI): genera una instrucción de un solo paso por iteración.
- Comprensión de imagen y texto (pipeline image-text-to-text): consume capturas de pantalla actuales y previas junto con la tarea y el historial de acciones.
- Generación de razonamiento breve ("thought") y de un plan explícito antes de cada instrucción.
- Descomposición de la tarea en destinos nombrados por su etiqueta visible, lo que facilita que un ejecutor externo emita la acción.
- Integración en un bucle de agente multi-paso con ejecutor congelado (hasta 100 pasos en la evaluación).
- Capacidad multilingüe: no disponible (no se especifican idiomas).

## Casos de uso
- Investigación en agentes GUI móviles: uso directo en el entorno MobileGym para reproducir los resultados del paper, con el planner fijado al muestreo oficial (presence penalty 0,0) y el ejecutor con decodificación greedy.
- Destilación de planificación de profesores grandes a modelos pequeños: sirve como referencia de cómo un planner de 4B se aproxima parcialmente a un planner de 27B (44,9 % frente a 56,0 % de éxito).
- Automatización de pruebas sobre aplicaciones móviles simuladas: el planner genera la secuencia de instrucciones mientras el ejecutor traduce cada una en acción, útil para validar flujos en entornos controlados sin tocar cuentas reales.
- Evaluación comparativa de arquitecturas de agentes desacoplados: permite medir el impacto de separar planificación y ejecución en tasas de éxito y coste de cómputo.
- Base para investigación de destilación con ejecutor en el bucle: el método K ~ U{0..20} y el descarte de etiquetas no ejecutadas son reproducibles con el repositorio de código.
- Entrenamiento y ajuste posterior en dominios móviles específicos: al estar los datos y el código disponibles en GitHub, puede reutilizarse el pipeline para generar nuevos conjuntos de filas del planner en otros entornos.

## Benchmarks y rendimiento
Resultados publicados en la model card en MobileGym (256 tareas), media de tres pasadas, máximo 100 pasos, éxito si la recompensa final ≥ 0,999:

| Sistema | Éxito en MobileGym (%) |
|---|---:|
| Ejecutor de 4B solo | 40,1 |
| Este planner + ejecutor de 4B | 44,9 (+4,8 sobre el ejecutor solo) |
| Planner de 27B + ejecutor de 4B (límite superior) | 56,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; con 4,66B de parámetros en safetensors (repositorio de 9,3 GB) conviene prever al menos ~10 GB en FP16/BF16 para pesos más activaciones de las capturas de pantalla.
- GPU recomendadas: no se indican; por tamaño, encaja en GPU de gama alta de consumo (por ejemplo, RTX 4090 de 24 GB) en BF16.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 16–24 GB en BF16; para 8–12 GB se requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: SGLang es el servidor usado por el harness de evaluación del repositorio; el checkpoint es un directorio estándar de Hugging Face (pesos, tokenizer, chat template, processor) compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MobileGym, 256 tareas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PAAT-Mobile-Planner-4B-SFT-only (este) | ~4,66B | no disponible | 44,9 % (con ejecutor 4B) | other / tbd | Hugging Face (0 descargas, 0 likes) |
| Planner 27B (Qwen3.8-27B, profesor) | 27B | no disponible | 56,0 % (con ejecutor 4B) | no disponible | uso interno como profesor; no publicado como checkpoint propio |
| Ejecutor mobile/executor-4b-sft | 4B | no disponible | 40,1 % (solo, sin planner) | no disponible | referenciado en el repositorio PAAT |

No se dispone de comparativas con otros planners GUI de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Entrenado y evaluado únicamente en el entorno simulado MobileGym (256 tareas); no se ha validado en dispositivos reales ni en otras apps.
- Es un artefacto de investigación: el agente puede ejecutar acciones irreversibles; no debe ejecutarse sin supervisión sobre cuentas o datos reales.
- Licencia "other" con nombre "tbd": las condiciones de uso comercial no están definidas y deben esperarse hasta el anuncio oficial.
- Riesgo de alucinación no medido en la documentación; el planner puede generar destinos con etiquetas inexistentes si no coinciden con la pantalla, lo que el ejecutor no podrá materializar.
- Idiomas soportados y longitud de contexto no disponibles.
- Los datos de entrenamiento (34.470 filas) no se han publicado; reproducirlos requiere ejecutar el procedimiento del repositorio.
- El modelo se inicializa desde el ejecutor y está diseñado para trabajar acoplado a ese ejecutor concreto; el rendimiento fuera de esa combinación no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/kangdawei/PAAT-Mobile-Planner-4B-SFT-only
- Repositorio de código y resultados: https://github.com/WeiKangda/paat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Enlace de búsqueda web sin relación relevante (Mobile Mentor, Microsoft Entra Verified ID): https://www.mobile-mentor.com/insights/why-microsoft-entra-verified-id-is-a-game-changer-for-digital-identity-2/
