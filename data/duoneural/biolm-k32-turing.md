# DuoNeural/biolm-k32-turing

## Resumen

DuoNeural/biolm-k32-turing es un artefacto de investigación científica publicado por DuoNeural Lab, no un modelo de lenguaje destinado a producción. Forma parte de su línea de trabajo en "morphogenetic language modeling", una aproximación que estudia la dinámica de patrones de Turing (activación/inhibición) aplicada al desarrollo de representaciones internas en un transformer. El modelo concreto corresponde a la configuración K=32 con dimensión de modelo d_model=512 y 118,4 millones de parámetros.

El interés principal del artefacto es empírico: demuestra la ley de escala de longitud de onda de Turing λ = K − 2 (λ = 30,0 cuando K = 32) y una supuesta universalidad de atractor global. Según la model card, dos semillas independientes (42 y 43) convergen al mismo punto fijo topológico de 13 unidades activadoras y 18 inhibidoras, algo que no ocurría con la configuración K=16, que mostraba múltiples atractores según la semilla.

No hay información sobre el corpus de entrenamiento, los idiomas soportados ni el pipeline de uso. El repositorio (0,9 GB) contiene dos checkpoints en formato PyTorch (.pt) y está pensado para reproducir y auditar los resultados del paper interno del laboratorio, no para inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Morphogenetic LM (transformer con dinámica de patrones de Turing activación/inhibición); detalles internos no disponibles |
| Parametros totales | 118,4 M por checkpoint |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos .pt en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): biolm_v3_K32_d512_s42_best.pt y biolm_v3_K32_d512_s43_best.pt |

## Arquitectura y entrenamiento

La model card describe un modelo denominado BioelectricLM con K=32 etapas de desarrollo y d_model=512. La innovación conceptual es la derivación geométrica de la longitud de onda de Turing: con K etapas existen K−1 acoplamientos entre etapas (n_act + n_inh = K−1) y una onda de Turing de dominio único que las recorre con un solo cambio de signo produce λ = (K−1) − 1 = K − 2. Para K=32 esto da λ = 30,0, que se materializa en la topología 13 activadoras + 18 inhibidoras.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se detalla si el modelo usa atención estándar, atención lineal u otro mecanismo; solo se indica la etiqueta "morphogenetic-lm" y "turing-patterns". Los dos checkpoints publicados corresponden a las semillas 42 y 43, con perplejidad de validación (WT2) de 162,40 y 159,53 respectivamente.

## Capacidades

- Generación de texto: no hay evidencia en la model card de que el modelo esté entrenado para generación de texto de propósito general; los checkpoints se presentan como artefactos de investigación.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: el artefacto demuestra la ley λ = K − 2 y la convergencia de atractor global entre semillas; esta es su contribución científica, no una capacidad de producto.

## Casos de uso

- Reproducción de resultados científicos: cargar los checkpoints en PyTorch y verificar la perplejidad de validación (162,40 y 159,53) y la topología 13 activadoras / 18 inhibidoras reportadas en la model card.
- Estudio de leyes de escala en dinámica de desarrollo: comparar K=32 con la configuración K=16 mencionada para analizar la transición de múltiples atractores a atractor único.
- Investigación en morfogénesis artificial: usar la formulación activación/inhibición como banco de pruebas para modelos que simulan patrones de Turing en representaciones neuronales.
- Auditoría de universalidad de atractores: entrenar réplicas con semillas adicionales y comprobar si el punto fijo topológico se mantiene, extendiendo el análisis más allá de las semillas 42 y 43.
- Docencia e ilustración de modelos biológicamente inspirados: el tamaño (118,4 M) y el formato .pt permiten cargarlo en entornos académicos modestos para explicar mecanismos de activación/inhibición.
- Base para experimentos derivados: servir como punto de partida para explorar variantes de K y d_model y contrastar la predicción λ = K − 2 en otros regímenes.

## Benchmarks y rendimiento

| Modelo | Semilla | Val PPL (WT2) | λ | Topología |
|---|---|---|---|---|
| biolm-k32-turing | 42 | 162,40 | 30,0 | 13 act + 18 inh |
| biolm-k32-turing | 43 | 159,53 | 30,0 | 13 act + 18 inh |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos números reportados son la perplejidad de validación sobre el conjunto WT2 y la longitud de onda λ.

## Requisitos de hardware

- VRAM estimada para inferencia: con 118,4 M de parámetros en fp32, los pesos ocupan aproximadamente 0,47 GB; con overhead de activaciones, cabría en GPUs con 2-4 GB de VRAM en fp32 y menos en fp16 (unos 0,24 GB solo pesos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por tamaño; para entrenamiento o reproducción de experimentos conviene una A100 o H100 si se escala a configuraciones mayores.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño de 118,4 M.
- Opciones de despliegue: al publicarse solo en .pt, el despliegue requiere PyTorch nativo; no se proporcionan pesos GGUF, por lo que llama.cpp u Ollama no son aplicables sin conversión previa. vLLM y TGI no están documentados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (morphogenetic LM o artefactos de investigación con dinámica de Turing). Como referencia de tamaño, un transformer de 118,4 M de parámetros es comparable en escala a GPT-2 small (124 M) o a modelos pequeños tipo Pythia-160M, pero no hay datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de producción: la propia model card lo etiqueta como "experimental scientific artifacts", no como modelo listo para uso.
- Idiomas y dominio de entrenamiento desconocidos: no se especifica el corpus, por lo que no se puede garantizar comportamiento en castellano ni en ningún otro idioma.
- Riesgo de alucinación: no evaluado; al no haber benchmarks de generación, se desconoce su comportamiento fuera del conjunto WT2.
- Sesgos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero al ser un artefacto de investigación sin garantías, su uso en producción no está respaldado por el autor.
- Formato: solo se distribuyen pesos .pt; no hay conversiones a GGUF, safetensors ni integraciones con frameworks de inferencia estándar.
- Fecha de creación futura (2026-12-03) en los metadatos: conviene verificar la procedencia y autenticidad del repositorio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/biolm-k32-turing
- GitHub: https://github.com/DuoNeural/biolm
- Paper, blog o demo: no disponible en la información proporcionada.
