# AJ-Gonzalez/glm54-lfm3-1.7b

## Resumen

GLM 5.4 Reasoning Distill — LFM3-1.7B es un ajuste fino supervisado (LoRA SFT) del modelo base LiquidAI/LFM3-1.7B, desarrollado por AJ-Gonzalez. El modelo destila el estilo de razonamiento de GLM 5.4 sobre 145 trazas de razonamiento, con el objetivo de que un modelo compacto de 1.700 millones de parametros reproduzca cadenas de pensamiento largas y estructuradas dentro de etiquetas ` thinking`. Se distribuye en formato MLX 4-bit y GGUF Q4_K_M, lo que lo hace desplegable en hardware de consumo.

El modelo resuelve un problema concreto: obtener capacidades de razonamiento visibles (estilo cadena de pensamiento) en un modelo pequeno que cabe en GPUs de gama media y en Macs con Apple Silicon. La arquitectura subyacente es la de LFM3-1.7B de LiquidAI, sobre la que se aplico un adaptador LoRA r16 con rango 16 y alpha 32, fusionado posteriormente en los pesos base y recuantizado.

Es relevante por su tamano reducido (1.728.801.536 parametros reales segun safetensors), su licencia LFM Open License v1.0 con umbral comercial de 10 millones de dolares de ingresos anuales, y por demostrar un flujo completo de destilacion de razonamiento con solo 145 filas de entrenamiento. No se han publicado resultados de benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM3-1.7B de LiquidAI), ajuste LoRA r16/alpha32 fusionado |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | MLX 4-bit (4.503 bpw), GGUF Q4_K_M (5.05 bpw); adaptador PEFT en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (uso comercial solo por debajo de 10M USD de ingresos anuales) |
| Formato de pesos | safetensors (MLX 4-bit), GGUF (Q4_K_M), adaptador PEFT (adapter/) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B en bf16 con `trust_remote_code`. Sobre esa base se entreno un adaptador PEFT LoRA con rango 16, alpha 32, dropout 0.05 y modulos objetivo `q_proj k_proj v_proj o_proj gate_proj w1 w2 w3 in_proj out_proj`. El entrenamiento se realizo con base NF4 4-bit en una Kaggle T4, computo fp16, AdamW paginado de 8 bits, checkpointing de gradientes, learning rate 1e-4, batch size 1 con acumulacion de gradientes de 8 y 3 epocas. Los parametros entrenables fueron 16.468.736 (0.9436% del total).

Los datos de entrenamiento consisten en 145 filas del dataset AJ-Gonzalez/glm-5.4-reasoning-145x, con 183 ejemplos de entrenamiento troceados y 15 de validacion, sumando 247.724 tokens de entrenamiento con secuencias de 2.048 tokens y solapamiento de 256 tokens, sin enmascaramiento del prompt. Cada bloque `reasoning` del asistente se renderiza dentro de ` thinking...` usando la plantilla de chat de LFM3. La perdida de entrenamiento final fue 3.5719 y la de evaluacion descendio de 3.773 a 3.286 y finalmente a 3.175 (perplejidad 23.94). El entrenamiento completo duro 19,3 minutos en una T4. La fusion se realizo con `scripts/merge_peft_adapter.py` sobre la base bf16, seguida de `mlx_lm.convert -q --q-bits 4` y de la conversion a GGUF mediante `convert_hf_to_gguf.py --outtype f16` y `llama-quantize Q4_K_M`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de LFM3.
- Razonamiento visible en modo cadena de pensamiento, con trazas dentro de etiquetas ` thinking`.
- Destilacion de estilo de razonamiento de GLM 5.4 (imitacion de formato y estructura de las trazas del profesor).
- Generacion de codigo y resolucion de problemas tecnicos dentro de las trazas de razonamiento, en la medida en que aparecen en el dataset de destilacion.
- Soporte de tool calling / function calling: no disponible de forma documentada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el formato ` thinking` permite cadenas largas antes de la respuesta final.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: razonamiento visible, cuantizacion 4-bit optimizada para MLX y GGUF, inferencia en hardware de consumo.

## Casos de uso

- Razonamiento local en Mac con Apple Silicon: el modelo MLX 4-bit se carga con `mlx_lm` y consume aproximadamente 1,1 GB de pico, lo que permite ejecutar cadenas de razonamiento en un M1 de 8 GB sin conexion.
- Prototipado de asistentes con razonamiento visible: util para interfaces que muestran el proceso de pensamiento al usuario antes de la respuesta final, gracias al formato ` thinking` heredado del dataset.
- Inferencia en CPU con llama.cpp: el GGUF Q4_K_M (1.099.627.104 bytes) se ejecuta con `llama-cli` a 38,9 tok/s de generacion y 223 tok/s de prompt en un M1 (8 GB), adecuado para entornos sin GPU.
- Experimentacion academica en destilacion de razonamiento: sirve como referencia reproducible de un pipeline LoRA SFT sobre 145 trazas, con receta completa, hiperparametros y scripts de fusion y cuantizacion documentados.
- Evaluacion de tecnicas de chunking de trazas largas: el troceado a 2.048 tokens con solapamiento de 256 y sin enmascaramiento de prompt es un caso practico para estudiar el efecto del truncado en la perdida de evaluacion.
- Base para nuevos ajustes LoRA: el adaptador original en `adapter/` (65,9 MB) permite reentrenar o fusionar sobre la base bf16 con otros datasets sin partir de cero.
- Tareas de generacion de texto cortas en ingles con contexto limitado: resumen, reescritura o respuesta a preguntas simples dentro de la ventana de 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de evaluacion reportada es la perdida de validacion en distribucion (NLL): 3.175, con perplejidad 23.94. El autor indica explicitamente que no se midio ningun delta de benchmark.

| Metrica | Valor |
|---|---|
| Train loss | 3.5719 |
| Eval loss (final) | 3.175 |
| Perplejidad de validacion | 23.94 |
| Throughput GGUF Q4_K_M (M1 8 GB) | 38,9 tok/s generacion, 223 tok/s prompt |
| Pico de memoria MLX 4-bit | ~1,1 GB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB de pico en MLX 4-bit; el GGUF Q4_K_M ocupa 1.099.627.104 bytes en disco y requiere un margen similar en memoria.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de memoria libre; el autor entreno en una Kaggle T4 y ejecuto la inferencia en un M1 de 8 GB.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y superiores, asi como en Macs con Apple Silicon desde 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (formato MLX 4-bit), `llama.cpp` / `llama-cli` (GGUF Q4_K_M), y potencialmente Ollama u otros runners compatibles con GGUF; vLLM y TGI no estan documentados para este formato.
- Latencia y throughput: 38,9 tok/s de generacion y 223 tok/s de procesamiento de prompt en un M1 (8 GB) con decodificacion greedy; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GLM 5.4 Reasoning Distill — LFM3-1.7B | 1.728.801.536 | 2.048 (entrenamiento) | MLX 4-bit, GGUF Q4_K_M | LFM Open License v1.0 | Destilacion de razonamiento sobre LFM3-1.7B |
| LiquidAI/LFM3-1.7B (base) | 1.700 millones aprox. | No disponible | bf16 y otras | LFM Open License v1.0 | Modelo base sin ajuste de razonamiento |
| TeichAI/claude-4.5-opus-high-reasoning-250x | No disponible | No disponible | No disponible | other | Fuente de los prompts originales del dataset |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre solo 145 prompts de un unico profesor: imita el estilo de GLM 5.4 y puede reproducir sus errores.
- Las salidas, incluido el razonamiento, no estan verificadas en cuanto a correccion; el propio autor lo advierte.
- Evaluacion limitada a NLL en distribucion de held-out; no se midio ningun delta de benchmark, por lo que se desconoce su rendimiento real en tareas estandar.
- El razonamiento puede extenderse mucho antes de la respuesta final; es necesario configurar `max_tokens` con margen suficiente.
- Ventana de contexto de 2.048 tokens en entrenamiento, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Licencia LFM Open License v1.0: el uso comercial solo esta permitido por debajo de 10 millones de USD de ingresos anuales; la redistribucion exige incluir la licencia, marcar los cambios y conservar los avisos.
- Los prompts derivan de TeichAI/claude-4.5-opus-high-reasoning-250x via xtools-at/Xiaomi-MiMo-2.6-Pro-High-Reasoning-250x, con licencia `other`, lo que puede imponer restricciones adicionales sobre los datos.
- Riesgo de alucinacion inherente a modelos pequenos destilados de trazas sinteticas; no se documentan sesgos conocidos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AJ-Gonzalez/glm54-lfm3-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de destilacion: https://huggingface.co/datasets/AJ-Gonzalez/glm-5.4-reasoning-145x
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset de prompts original: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Dataset intermedio de prompts: https://huggingface.co/datasets/xtools-at/Xiaomi-MiMo-2.6-Pro-High-Reasoning-250x
