# mvdelibas/smolvla-metaworld-tr-kodlayici

## Resumen

SmolVLA metaworld TR kodlayici es un adaptador lingüístico para el modelo robótico SmolVLA (Meta-World), desarrollado por el usuario mvdelibas y publicado bajo licencia Apache-2.0. SmolVLA es una política visión-lenguaje-acción (VLA) de tipo transformer que ejecuta tareas de manipulación en el simulador Meta-World, pero su capa de lenguaje procede de SmolVLM2, un modelo pequeño con sesgo hacia el inglés. Este adaptador permite que la política siga comandos en turco libre, incluyendo erratas, ausencia de caracteres turcos y formulaciones coloquiales.

Técnicamente, el adaptador codifica la frase turca con BERTurk (dbmdz/bert-base-turkish-cased) para obtener un vector de 768 dimensiones, que una red MLP de dos capas transforma en 8 «tokens suaves» de lenguaje. Estos tokens sustituyen a los tokens de lenguaje originales de SmolVLA, cuyos pesos permanecen completamente congelados: sin el adaptador, el comportamiento en inglés no cambia. El adaptador supone unos 8,7 millones de parámetros entrenables y se entrenó por destilación de las trayectorias que genera la misma política con la frase inglesa original.

El modelo es relevante como experimento de adaptación lingüística de bajo coste en robótica: demuestra que es posible acercar el rendimiento en turco al inglés (57,5 % de éxito medio frente a referencias inglesas del 48-64 %) entrenando solo el adaptador en una RTX 3050 de 4 GB. No obstante, el propio autor advierte que, cuando es posible llamar a un LLM en tiempo de ejecución, enrutar el comando turco a la frase inglesa original funciona mejor (72,5 % frente a 57,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre SmolVLA (política VLA transformer); codificador BERTurk + MLP de 2 capas que genera 8 tokens suaves |
| Parametros totales | No disponible (solo el adaptador: ~8,7 millones entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (entrada de comandos); política base entrenada en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repositorio de 0,0 GB; librería lerobot, safetensors citado en instrucciones de uso) |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura de SmolVLA, que se mantiene congelada. La frase turca se codifica con BERTurk en un vector de 768 dimensiones; un MLP de dos capas lo proyecta a 8 tokens suaves que ocupan el lugar de los tokens de lenguaje de SmolVLA. El entrenamiento es por destilación: el «profesor» es la misma política SmolVLA alimentada con la frase inglesa original de la tarea, y el «alumno» es el mismo modelo con la entrada de lenguaje procedente del adaptador. La pérdida mide la diferencia entre los dos campos de velocidad generados, de modo que no se usan etiquetas de acción humanas sino la señal producida por el modelo en inglés (supervisión indirecta).

El conjunto de frases cubre 10 tareas de Meta-World con sinónimos en turco, copias con erratas y sin caracteres turcos (80 %), mezcladas con las frases inglesas originales (20 %). Las frases de test se excluyeron del entrenamiento. El entrenamiento constó de 4.000 pasos con batch 8, actualizando únicamente el adaptador (~8,7 millones de parámetros) en una RTX 3050 de 4 GB.

## Capacidades

- Ejecución de tareas de manipulación en Meta-World a partir de comandos en turco libre, incluyendo erratas y ausencia de caracteres turcos.
- Comprensión de formulaciones coloquiales y sinónimos para 10 tareas de Meta-World (por ejemplo, empujar un disco o abrir un cajón).
- Sustitución transparente de la entrada de lenguaje de SmolVLA sin alterar los pesos de la política base.
- Comportamiento en inglés intacto cuando el adaptador no se utiliza.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación de agentes.
- No dispone de modo de pensamiento, visión adicional ni audio más allá de lo que aporta la política base.
- Capacidad multilingüe limitada al turco como entrada; no se documentan otros idiomas.

## Casos de uso

- Investigación en adaptación lingüística de políticas VLA: permite estudiar cuánto rendimiento se recupera sustituyendo la capa de lenguaje de un modelo entrenado en inglés por un adaptador ligero entrenado por destilación, sin reentrenar la política.
- Despliegue en entornos sin conectividad: en escenarios offline o de baja latencia donde no es posible llamar a un LLM para traducir o enrutar comandos al inglés, el adaptador procesa directamente la frase turca en el propio pipeline.
- Prototipado rápido en robótica de simulación: con `lerobot[smolvla,metaworld]` y el script `calistir.py` se puede evaluar el modelo con comandos turcos en Meta-World sin infraestructura adicional.
- Docencia y demostraciones: el adaptador y el espacio de demo permiten mostrar de forma tangible cómo se conecta un codificador textual a una política robótica congelada.
- Evaluación comparativa de estrategias de adaptación: sirve como línea base frente a alternativas como LoRA (resultados de 4,6 %, 6,2 % y 17,9 % en las variantes v6, v7 y v8) o el enrutamiento mediante LLM (72,5 %).
- Experimentos de robustez lingüística: al incluir erratas y frases sin caracteres turcos en el entrenamiento, permite medir la tolerancia del sistema a entradas ruidosas en turco.

## Benchmarks y rendimiento

Resultados en simulación Meta-World (éxito medido con el flag `success` del propio entorno, episodios de hasta 500 pasos con `lerobot-eval` de LeRobot 0.7):

| Medición | Adaptador TR | SmolVLA original |
|---|---:|---:|
| «Diski hedefe it» (50 episodios) | 44 % | – |
| «Çekmeceyi aç» (50 episodios) | 64 % | – |
| Inglés «Push the puck to a goal» (50 episodios) | 48 % | 64 % |
| Inglés «Open a drawer» (50 episodios) | – | 58 % |
| 12 comandos turcos libres, media (20 episodios por comando) | 57,5 % | – |
| Enrutamiento por LLM a frase inglesa (240 episodios) | 57,5 % | 72,5 % (enrutado) |
| Traducción libre al inglés por LLM (240 episodios) | 57,5 % | 17,5 % (traducido) |

La media de 57,5 % corresponde a 138/240 episodios (intervalo de Wilson del 95 % aproximado: 51-64 %). Las referencias inglesas usan 50 episodios cada una (empuje 32/50, 50-76 %; cajón 29/50, 44-71 %). El autor señala que los intervalos se solapan, por lo que el resultado debe leerse como «se acerca al nivel del inglés», no como superioridad. La comparación con enrutamiento por LLM arroja McNemar pareado p = 0,000005, con ventaja del enrutamiento concentrada en la tarea de empuje (102/120 frente a 62/120) y ligera ventaja del adaptador en la de cajón (76 frente a 72). A nivel de comando, la mediana del adaptador es 57,5 % (cuartiles 50-65 %) frente a 72,5 % (60-85 %) del enrutamiento, con bootstrap por conglomerados de comandos que sitúa la diferencia en +4 a +27 puntos.

## Requisitos de hardware

- Entrenamiento del adaptador: RTX 3050 de 4 GB, 4.000 pasos con batch 8 (según el autor).
- Inferencia: requiere cargar la política SmolVLA base (pepijn223/smolvla_metaworld) más BERTurk; la VRAM exacta no está documentada en la información disponible.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del adaptador y la política base, se espera que quepa en GPUs de consumo, aunque no se confirma.
- Despliegue: LeRobot 0.7 con extras `smolvla` y `metaworld`, `transformers` y `safetensors`; script `calistir.py` para ejecución y `kodlayici_ortak.py` para conectar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-metaworld-tr-kodlayici | Adaptador ~8,7 M sobre SmolVLA | No disponible | 57,5 % medio en 12 comandos turcos | Apache-2.0 | Hugging Face (mvdelibas) |
| SmolVLA Meta-World original (pepijn223/smolvla_metaworld) | No disponible | No disponible | 64 % empuje, 58 % cajón en inglés | No disponible en la información | Hugging Face |
| Enrutamiento por LLM (gemma-4-31b) sobre SmolVLA | No aplica (adaptador externo) | No disponible | 72,5 % en los mismos 12 comandos | No disponible | Procedimiento, no modelo publicado |
| Variantes LoRA destiladas (v6, v7, v8) | No disponible | No disponible | 4,6 %, 6,2 %, 17,9 % | No disponible | Resultados en el dataset de evaluación |

## Limitaciones y advertencias

- Solo se ha evaluado en simulación Meta-World y con las frases de 10 tareas; no se ha probado en un robot real.
- El adaptador aprende el significado de la tarea, pero la habilidad procede de SmolVLA: no enseña tareas nuevas.
- Cuando es posible llamar a un LLM en tiempo de ejecución, el enrutamiento a la frase inglesa original rinde mejor (72,5 % frente a 57,5 %); el adaptador es preferible solo en entornos offline o de baja latencia.
- La traducción libre al inglés mediante LLM sin lista de tareas falla (17,5 %), porque la política original está fuertemente ligada a la forma exacta de la frase de tarea.
- Riesgo de alucinación no documentado; al tratarse de una política de acciones, el fallo se manifiesta como ejecución incorrecta de la tarea.
- Sesgos lingüísticos: entrenado solo con turco e inglés; no se documenta comportamiento en otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero la información no detalla restricciones adicionales de la política base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/smolvla-metaworld-tr-kodlayici
- Modelo base: https://huggingface.co/pepijn223/smolvla_metaworld
- Demo con vídeos: https://huggingface.co/spaces/mvdelibas/turkce-smolvla-demo
- Dataset de evaluación: https://huggingface.co/datasets/mvdelibas/tr-vla-degerlendirme-metaworld
- Codificador BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
