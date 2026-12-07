# Lucasgitguy-co/spot-snake-d1-2B-v0.1

## Resumen

Spot Snake d1-2B v0.1 es un ajuste fino de LiquidAI/d1-2B, un modelo de la familia LFM de Liquid AI, realizado por el desarrollador independiente Lucasgitguy-co. El modelo se ha post-entrenado para una tarea muy concreta: elegir movimientos en el juego Spot's Biscuit Snake, un clon de la serpiente en el que el juego presenta los movimientos seguros disponibles y el modelo debe ordenarlos para seleccionar el mejor. No es un modelo de propósito general, sino un modelo de decisión especializado en un dominio cerrado.

La relevancia del modelo es fundamentalmente metodológica: demuestra cómo un modelo base de 2B parámetros puede pasar de un 25,32 % de acuerdo con un profesor heurístico a un 99,41 % en un conjunto de test retenido mediante un ajuste fino ligero (adaptador de rango 8). Además, el autor publica artefactos de despliegue poco habituales en este tipo de experimentos: pesos en safetensors, GGUF para llama.cpp, un paquete ONNX q4f16 que corre en el navegador con WebGPU y un bundle de un solo archivo.

El modelo tiene 1.918.181.888 parámetros reales (aproximadamente 1,92B), hereda la arquitectura y el runtime de d1-2B y conserva su proyector de visión, aunque este no se ha probado. El repositorio ocupa 11,8 GB e incluye pesos completos en bf16, adaptador, cuantizaciones y código de inferencia upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/d1-2B (familia LFM, runtime upstream d1); no se detalla en la model card |
| Parametros totales | 1.918.181.888 (aprox. 1,92B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos), GGUF F16, GGUF Q4_K_M, ONNX q4f16 (gate y up int4, down int8, bloques de 32) |
| Idiomas soportados | no disponible |
| Licencia | LvW-license-Snake-1.0 (LFM Open License v1.0 para el modelo base + Apache-2.0 para las contribuciones nuevas) |
| Formato de pesos | safetensors (bf16), GGUF (F16 y Q4_K_M), ONNX (decoder_q4f16), adaptador en formato propio (no PEFT) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B en la revisión `10e7671d44` y conserva el código de runtime upstream, el tokenizador y el proyector de visión sin modificar. El ajuste fino se realizó mediante un adaptador de rango 8 en un formato propio, que posteriormente se fusionó con los pesos base para generar los safetensors completos en bf16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de su origen (Lucasgitguy-co/spot-snake-decisions-v0.1) ni si se aplicaron técnicas de RLHF o DPO.

El entrenamiento es de destilación desde un profesor heurístico: el juego ofrece los movimientos seguros y el profesor etiqueta cuál mantiene más espacio abierto. El objetivo declarado es copiar a ese profesor, no superarlo. La innovación técnica destacable no está en la arquitectura sino en el pipeline de despliegue: el autor reemplaza únicamente la parte entrenada del decoder ONNX de LiquidAI/d1-2B-ONNX (los tres pesos feed-forward del último bloque, re-cuantizados en el mismo layout) manteniendo el grafo original intacto, lo que permite ejecutar el modelo en el navegador vía ONNX Runtime Web con WebGPU.

## Capacidades

- Selección de movimientos en Spot's Biscuit Snake: ordena los movimientos seguros que presenta el juego y elige uno.
- Razonamiento restringido al estado del juego: recibe un estado y una pregunta de elección, y emite una decisión.
- Inferencia multimodal heredada: conserva el proyector de visión de d1-2B, aunque el autor indica que no se ha probado.
- Ejecución en navegador: variante ONNX q4f16 compatible con ONNX Runtime Web y WebGPU.
- Ejecución local con llama.cpp: variantes GGUF F16 y Q4_K_M con endpoint `/v1/systemone`.
- No se documentan capacidades de tool calling, agentes, multi-step reasoning ni multilingüismo específicas para este ajuste.

## Casos de uso

- Integración en el juego Spot's Biscuit Snake: el modelo se usa como oponente o asistente controlado por la opción "Model: d1-2B" del juego, ejecutándose en el navegador mediante el decoder ONNX q4f16 y WebGPU, sin necesidad de servidor.
- Investigación sobre destilación de heurísticas: sirve como caso de estudio reproducible de cómo un adaptador de rango 8 sobre un modelo de 2B eleva el acuerdo con un profesor del 25,32 % al 99,41 %, con métricas y scripts publicados.
- Pruebas de despliegue GGUF: permite validar pipelines de llama.cpp (revisión `1b6935b` o posterior) con un modelo pequeño y un endpoint propio, útil para comparar latencia y fidelidad entre F16 y Q4_K_M.
- Benchmark de cuantización: el autor publica comparaciones de acuerdo con el profesor entre safetensors, F16 GGUF, Q4_K_M GGUF y ONNX q4f16, lo que permite medir el impacto de cada cuantización en una tarea de decisión concreta.
- Educación y demos de IA en el navegador: el paquete ONNX y el bundle de un solo archivo facilitan demostraciones de inferencia local en WebGPU sin infraestructura de servidor.
- Evaluación de licencias híbridas: el modelo combina LFM Open License v1.0 y Apache-2.0, lo que lo convierte en un ejemplo práctico para estudiar obligaciones de cumplimiento en modelos derivados.

## Benchmarks y rendimiento

Los únicos datos publicados miden el acuerdo con el profesor heurístico, no la puntuación de juego, la tasa de victoria ni la velocidad, que el autor indica explícitamente que no se han medido.

| Comprobacion | Acuerdo con el profesor |
|---|---|
| Modelo base, validacion | 25,32 % (1.785 filas) |
| Mejor de 2 epocas, validacion | 99,10 % (1.785 filas) |
| Checkpoint seleccionado, test retenido | 99,41 % (1.708 filas) |
| Ficheros guardados recargados, subconjunto de test | 100,00 % (32 filas) |
| model-f16.gguf, mismo movimiento que safetensors | 100,00 % (32 filas) |
| model-Q4_K_M.gguf, mismo movimiento que safetensors | 100,00 % (32 filas) |
| ONNX q4f16, test retenido | 98,95 % (1.708 filas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,92B parámetros, los pesos bf16 ocupan aproximadamente 3,8 GB y la variante Q4_K_M alrededor de 1,1-1,5 GB (el bundle completo pesa 1,479 GB).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con 6-8 GB de VRAM debería alojar la variante Q4_K_M; la bf16 requiere del orden de 8 GB.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; el autor no publica una lista oficial.
- Opciones de despliegue: llama.cpp (`llama-server` con GGUF), ONNX Runtime Web con WebGPU en navegador, `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y el script `scripts/serve.py` incluido en el repositorio del dataset.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spot Snake d1-2B v0.1 | 1,92B | no disponible | 99,41 % de acuerdo con el profesor en test | LvW-license-Snake-1.0 | Hugging Face, GGUF, ONNX |
| LiquidAI/d1-2B (base) | aprox. 2B | no disponible | 25,32 % de acuerdo con el profesor en validación | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-2B-ONNX | aprox. 2B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en Spot's Biscuit Snake para una comparación directa.

## Limitaciones y advertencias

- Solo ordena movimientos que el juego ya marca como seguros; es obligatorio mantener las comprobaciones de colisión del propio juego.
- El profesor es una heurística, no un jugador óptimo; igualarlo es el objetivo declarado, no superarlo.
- Las puntuaciones de confianza no están calibradas tras el entrenamiento.
- No se han medido puntuación de juego, tasa de victoria ni velocidad; el acuerdo con el profesor no es una métrica de rendimiento en el juego.
- El proyector de visión se incluye sin modificar y no ha sido probado.
- La licencia LFM Open License v1.0 impone su límite de uso comercial al modelo en su conjunto; no es posible relicenciarlo como MIT o Apache-2.0 puro.
- El adaptador se distribuye en un formato propio, no PEFT, lo que complica su reutilización con herramientas estándar.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos; al ser un modelo de decisión cerrado, el riesgo de alucinación se limita a la elección de movimientos fuera de la distribución entrenada.
- El bundle GGUF de un solo archivo no puede ejecutarse directamente con llama.cpp; requiere descomprimirlo con `gguf_bundle.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-d1-2B-v0.1
- Dataset de decisiones: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.1
- Colección Spot Snake models: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Modelo base ONNX: https://huggingface.co/LiquidAI/d1-2B-ONNX
- Juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Informe técnico, PDF y BibTeX: rutas `docs/paper.md`, `docs/paper.pdf` y `docs/citation.bib` dentro del repositorio del modelo
