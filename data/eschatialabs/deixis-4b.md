# eschatialabs/Deixis-4B

## Resumen

Deixis-4B es un modelo de visión-lenguaje de 4.539 millones de parámetros (4,54 mil millones) especializado en *screen grounding*: recibe una captura de pantalla y una instrucción en lenguaje natural, y responde con un punto de clic, una caja delimitadora, una acción de arrastre o una negativa explícita cuando el objetivo no está presente. Lo desarrollan Mert Kaya (Eschatia Labs) y Berk Demirci (TED University), y se presenta como la alternativa abierta más completa para construir agentes de interfaz gráfica (GUI agents), automatización de escritorio, RPA y pruebas de UI.

El modelo parte de Hcompany/Holo-3.1-4B, un VLM de arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), y se afina específicamente para la tarea de apuntar sobre pantallas. Su principal innovación es el tratamiento de la negativa como una cuarta forma de respuesta: el modelo aprende a devolver `{"not_found": true}` cuando el elemento solicitado no existe en la captura, reduciendo los falsos positivos que suelen arruinar los pipelines de automatización.

Es relevante ahora porque combina tres factores poco habituales en el segmento: licencia Apache-2.0, pesos abiertos (safetensors y GGUF) y un tamaño que cabe en una sola GPU de consumo. Además, cubre seis idiomas (inglés, turco, alemán, japonés, coreano y chino), lo que lo sitúa como una opción realista para agentes de navegador y escritorio multilingües en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer, Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parámetros totales | 4.539.265.536 (4,54 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 hasta Q3_K_M (repo Deixis-4B-GGUF); safetensors en precisión original |
| Idiomas soportados | inglés, turco, alemán, japonés, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Deixis-4B es un ajuste fino supervisado sobre Holo-3.1-4B, un modelo de visión-lenguaje de la familia Qwen3.5 que procesa pares imagen-texto y genera texto. La tarea se reformula como generación de objetos JSON sobre una rejilla normalizada de 0 a 1.000: cada respuesta es un objeto con coordenadas `x`/`y` (clic), `box` (cuatro coordenadas), `start`/`end` (arrastre) o `not_found` (negativa). Para obtener píxeles se multiplica la coordenada por el ancho o alto de la imagen dividido entre 1.000.

El entrenamiento se realizó con capturas de pantalla en inglés, turco y alemán exclusivamente. Las ganancias observadas en japonés, coreano y chino (de 3,5 a 10,1 puntos de precisión de clic) son por tanto transferencia entre idiomas, no exposición directa. El modelo base Holo-3.1-4B aporta las capacidades visuales y de lenguaje; el ajuste se centra en la calibración de la negativa y en la precisión del apuntado. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó con `vllm` 0.34.0 y `transformers` 5.22.2.

## Capacidades

- Grounding de pantalla con cuatro formas de respuesta: clic (`{"x", "y"}`), caja (`{"box": [...]}`), arrastre (`{"start", "end"}`) y negativa (`{"not_found": true}`).
- Negativa calibrada: rechaza objetivos ausentes con una tasa de falsos rechazos baja, lo que permite distinguir entre "no lo veo" y "no está".
- Multilingüe en seis idiomas: inglés, turco, alemán, japonés, coreano y chino simplificado.
- Comprensión de capturas de pantalla de aplicaciones de escritorio, navegadores, hojas de cálculo y paneles de configuración.
- Adecuado como componente de percepción en agentes multi-paso: el bucle de planificación lo aporta un LLM orquestador, mientras Deixis resuelve el paso "dónde pulsar".
- Diseñado para despliegue en el borde: existe una variante de 0,8B pensada para ejecutarse en el navegador.
- No se documentan capacidades de tool calling, function calling, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de pruebas de UI: el modelo localiza elementos por descripción ("el icono de Tests", "la entrada model_base.py") y devuelve coordenadas normalizadas que un runner de Playwright o Selenium puede convertir a píxeles. La negativa integrada evita falsos clics cuando un elemento aún no se ha renderizado.
- RPA de escritorio multilingüe: en empresas con aplicaciones en alemán, turco o japonés, Deixis permite automatizar flujos sobre capturas sin depender de selectores DOM ni de accesibilidad del sistema.
- Agentes de navegador: integrado como módulo de grounding dentro de un agente mayor, resuelve el paso de apuntado sobre la captura del viewport, incluyendo arrastres para reordenar listas o mover elementos entre paneles.
- Asistencia a la accesibilidad: un usuario con dificultades motoras dicta "pulsa el botón de guardar" y el modelo devuelve el punto exacto de la pantalla; si el control no está visible, responde `not_found` en lugar de pulsar al azar.
- Automatización de hojas de cálculo y paneles de configuración: el caso de la hoja de cálculo japonesa y el panel de ajustes alemán de la model card muestran el dibujo de cajas y el arrastre de controles deslizantes, tareas típicas de scripts de aprovisionamiento.
- Extracción de coordenadas para anotación de datasets: dado un conjunto de capturas, el modelo genera cajas candidatas que un humano revisa, acelerando la creación de datos de entrenamiento para otros modelos de grounding.
- Despliegue en el borde: con la variante 0,8B en el navegador o con la versión 4B cuantizada a Q4_K_M en una GPU de consumo, se pueden construir asistentes locales que no envían capturas de pantalla a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre DeixisBench test v2 (todos marcados como no verificados en el model-index):

| Métrica | Deixis-4B |
|---|---|
| Precisión de clic (prompt con negativa) | 55,3 % |
| Box IoU50 | 46,0 % |
| Precisión de arrastre | 37,0 % |
| Objetivos ausentes rechazados | 70,6 % |
| Objetivos presentes rechazados (menor es mejor) | 5,1 % |

Según la model card, en un subconjunto compartido de DeixisBench el modelo alcanza 46,2 % de box IoU50 y 37,0 % de precisión de arrastre, los mejores de nueve modelos comparados, incluidos modelos de hasta 32B. Frente a Qwen3-VL-4B, que rechaza el 73,9 % de los objetivos ausentes con un 34,2 % de falsos rechazos, Deixis rechaza el 70,6 % con solo un 4,3 % de falsos rechazos en ese subconjunto. Dos modelos UI-Venus-1.5 superan a Deixis en precisión de clic. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible, ya que el modelo no se evalúa como LLM generalista.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más el coste del codificador visual y la caché KV; en la práctica, entre 10 y 12 GB para una ventana de contexto moderada.
- Cuantización GGUF: Q8_0 ronda los 5 GB, Q4_K_M aproximadamente 2,8 GB y Q3_K_M en torno a 2,2 GB, con la penalización de precisión correspondiente en las coordenadas.
- GPU recomendadas: A100 o H100 para servir a varios usuarios con vLLM; RTX 4090, RTX 4080 o RTX 3090 para desarrollo e inferencia individual en BF16.
- GPU de consumo: cabe en tarjetas de 8 GB con cuantización Q4_K_M o Q5_K_M; en 6 GB es viable con Q3_K_M, aunque conviene validar la precisión de clic en el dominio objetivo.
- Opciones de despliegue: vLLM (probado con la versión 0.34.0), llama.cpp mediante el repo Deixis-4B-GGUF, y previsiblemente Ollama o TGI a partir de los pesos safetensors; la model card no confirma estos dos últimos.
- Latencia y throughput: no disponibles. Al ser un modelo de 4,5B con una sola imagen por petición, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding (box IoU50) | Negativa | Licencia |
|---|---|---|---|---|---|
| Deixis-4B | 4,54B | no disponible | 46,0 % | 70,6 % con 5,1 % falsos rechazos | Apache-2.0 |
| Qwen3-VL-4B | ~4B | no disponible | no disponible | 73,9 % con 34,2 % falsos rechazos | según Qwen |
| UI-Venus-1.5 (familia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Holo-3.1-4B (base) | ~4B | no disponible | 13,7 % | 6,7 % | según Hcompany |

La comparación se limita a los datos que la model card reporta. Deixis-4B mejora a su base Holo-3.1-4B en todas las métricas: la negativa de objetivos ausentes pasa del 6,7 % al 70,6 %, el box IoU50 del 13,7 % al 46,0 %, el arrastre del 12,7 % al 37,0 % y el clic del 49,3 % al 55,3 %. Frente a Qwen3-VL-4B, la ventaja está en la calibración de la negativa, no en la tasa bruta de rechazo. Los modelos UI-Venus-1.5 superan a Deixis en clic, según el propio autor.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y están marcados como no verificados en el model-index; conviene reproducirlos en el dominio propio antes de tomar decisiones de producción.
- El entrenamiento usó capturas en inglés, turco y alemán; las ganancias en japonés, coreano y chino son transferencia y pueden no mantenerse en interfaces muy específicas de esos idiomas.
- La precisión de arrastre (37,0 %) es la métrica más baja de las cuatro formas de respuesta; para flujos que dependan de arrastres conviene añadir verificación posterior.
- Un 5,1 % de falsos rechazos implica que, en objetivos presentes, aproximadamente uno de cada veinte se declarará ausente; en pipelines críticos hace falta un mecanismo de reintento o escalado a un modelo mayor.
- No hay datos publicados sobre sesgos, alucinación en texto libre ni robustez ante capturas de baja resolución, temas oscuros o interfaces muy densas.
- La longitud de contexto no está documentada; para pantallas de alta resolución o instrucciones largas conviene validar el comportamiento antes de asumir una ventana amplia.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el modelo base Holo-3.1-4B puede arrastrar condiciones propias que conviene revisar.
- El modelo está pensado como componente de percepción, no como agente autónomo; requiere un orquestador que planifique y valide las acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B
- Variante GGUF: https://huggingface.co/eschatialabs/Deixis-4B-GGUF
- Variante pequeña: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Dataset de evaluación: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio del proyecto: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
