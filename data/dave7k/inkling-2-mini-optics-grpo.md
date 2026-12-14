# dave7k/Inkling-2-Mini-optics-grpo

## Resumen

Inkling-2-Mini-optics-grpo es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario dave7k para la competición White Circle Halo (pista `ft-inkling`). El modelo está especializado en una tarea concreta: resolver un problema de óptica de caja negra tridimensional. Para ello, el modelo dispara láseres contra un cubo sellado mediante llamadas a herramientas (tool calls), lee las imágenes del detector y emite un diagnóstico del elemento óptico situado en el centro y en cada uno de los seis puertos del cubo.

La relevancia de este modelo es acotada: no es un modelo de propósito general, sino una demostración de post-entrenamiento con GRPO offline sobre un entorno de herramientas e imágenes. El ajuste se realizó con dos rondas de GRPO offline iterado, usando LoRA de atención sobre la torre de texto y fusionando los adaptadores en el diseño de publicación del modelo base. El resultado se sirve con una compilación específica de vLLM para Inkling 2.

El repositorio ocupa 20,2 GB y se distribuye en formato safetensors con licencia Apache 2.0. No hay datos publicados sobre número de parámetros, longitud de contexto ni idiomas soportados más allá de lo que herede del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de texto y bancos de expertos; ajuste con Attention LoRA (r 16, alpha 32) sobre la torre de texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base emplea bancos de expertos, pero no se publica el recuento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag `8-bit`, `modelopt`); el resto no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text con torre de texto y bancos de expertos (arquitectura tipo MoE según la referencia a `--moe-backend triton` en las instrucciones de servicio). Sobre esa base se aplicó un ajuste con Attention LoRA de rango 16 y alpha 32 únicamente sobre la torre de texto, con learning rate 5e-5, coeficiente KL beta 0.05 y 2 épocas por ronda. Los adaptadores se fusionaron y se escribieron en el diseño de publicación del modelo base, de modo que los bancos de expertos son los de la release original.

El entrenamiento consistió en dos rondas de GRPO offline iterado, cada una partiendo del checkpoint de la ronda anterior. En cada ronda se usaron 64 cajas nuevas del split de entrenamiento, 2 episodios por caja a temperatura 0.8 y 8 respuestas finales muestreadas por historial de episodio para formar los grupos. La recompensa se desglosa en 0,25 para el centro, 0,35 para los tipos de puerto y 0,40 para los parámetros de puerto. Todo el entrenamiento se ejecutó en una H200 por ronda. La receta está en `examples/grpo/offline/inkling2/inkling2-mini-optics-lora.yaml`, el driver en `scripts/environments/modal_optics_grpo.py` y los datos en `dave7k/inkling2-mini-optics-grpo`.

## Capacidades

- Razonamiento multi-paso con uso de herramientas: el modelo emite tool calls para disparar láseres y leer imágenes del detector dentro de un bucle de episodios.
- Comprensión de imágenes: interpreta las imágenes del detector generadas por el entorno óptico.
- Diagnóstico estructurado: identifica el elemento óptico central y el de cada uno de los seis puertos, con tipo y parámetros.
- Soporte de tool calling compatible con el parser `inkling` de vLLM (`--enable-auto-tool-choice --tool-call-parser inkling`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser inkling`), que expone etiquetas think en la salida.
- Capacidades multilingües: no disponible.
- Capacidades de código, matemáticas o visión general fuera de la tarea óptica: no disponibles en la información proporcionada.

## Casos de uso

- Diagnóstico óptico automatizado en entornos simulados: el modelo dispara láseres y lee detectores para caracterizar un cubo óptico sellado, sustituyendo la inspección manual en el banco de pruebas de la competición.
- Evaluación de agentes con tool use: sirve como referencia para medir cómo un modelo multimodal planifica episodios de disparo y lectura de imágenes en un bucle cerrado.
- Investigación en RL con recompensas compuestas: el desglose 0,25/0,35/0,40 permite estudiar cómo el GRPO offline reparte el aprendizaje entre subobjetivos.
- Reproducción de experimentos de post-entrenamiento: la receta, el driver y el dataset publicados permiten replicar las dos rondas de GRPO sobre el modelo base.
- Servicio con vLLM en producción interna: se despliega con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133` y los flags indicados, útil para pipelines que necesiten tool calling multimodal con parser de razonamiento.
- Benchmark de competición: la evaluación con `scripts/environments/eval_optics.sh` sobre el split de evaluación del generador (semillas disjuntas del entrenamiento) permite comparar variantes del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo).
- GPU recomendadas: H200 para entrenamiento (una por ronda, según la model card); para inferencia no se especifica.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133` y los flags `--quantization inkling2 --moe-backend triton --enable-auto-tool-choice --tool-call-parser inkling --reasoning-parser inkling`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-optics-grpo | no disponible | no disponible | Apache 2.0 | Hugging Face (dave7k) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible en la información | Hugging Face (thinkingmachines) |
| Otros ajustes de la pista `ft-inkling` | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está entrenado exclusivamente para la tarea de óptica de caja negra de la competición; su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en los diagnósticos: el modelo puede emitir tipos o parámetros de puerto plausibles pero incorrectos, especialmente con imágenes de detector ambiguas.
- Sesgos conocidos: no disponibles; al ser un ajuste sobre un modelo base, hereda los sesgos de este, que no se documentan.
- Idiomas: no se especifican; no hay garantía de comportamiento multilingüe.
- Contexto: la longitud de contexto no está publicada, lo que limita la planificación de despliegues con historiales largos.
- Dependencia de infraestructura propietaria: el servicio requiere una imagen de vLLM concreta y flags específicos de Inkling 2; no se garantiza compatibilidad con versiones estándar de vLLM.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de explotarlo en producción.
- Sin métricas publicadas: no hay benchmarks ni resultados de evaluación en la model card, por lo que no se puede validar su calidad de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dave7k/Inkling-2-Mini-optics-grpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/dave7k/inkling2-mini-optics-grpo
- Receta GRPO: `examples/grpo/offline/inkling2/inkling2-mini-optics-lora.yaml` (en el repositorio del proyecto Halo)
- Driver de entrenamiento: `scripts/environments/modal_optics_grpo.py`
- Script de evaluación: `scripts/environments/eval_optics.sh`
- Imagen de servicio vLLM: `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`
