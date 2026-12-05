# MOHDMUBASHIR/ULTRON-27B-D2

## Resumen

ULTRON-27B-D2 es un conjunto de adaptadores LoRA y checkpoints reanudables del brazo D2-pilot del proyecto ULTRON, un estudio académico sobre terminación del razonamiento en modelos de 27B. Lo desarrolla el equipo ULTRON del curso CS541 de WPI (otoño de 2026), liderado por Mohammed Mubashir Uddin Faraz. El modelo base es Qwen/Qwen3.8-27B y el profesor de destilación es Qwen/Qwen3.8-Flash-Next-FP8.

El adaptador implementa una variante exploratoria de destilación D1 en la que el peso de entropía cruzada del token de parada de razonamiento (etiqueta think de cierre) se multiplica por 4/3, igualando su fuerza a la del brazo S. El objetivo del proyecto es estudiar si el entrenamiento puede enseñar a un modelo de razonamiento a terminar su propio razonamiento en el momento adecuado, sin depender de un presupuesto de pensamiento externo.

Se trata de artefactos de investigación publicados para reproducibilidad y archivo, no de un modelo listo para producción: no han recibido ajuste de seguridad y la tarjeta declara explícitamente que no reclama ningún resultado de evaluación. El repositorio ocupa 1,9 GB y contiene únicamente los pesos LoRA y los checkpoints, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; r=16, alpha=32, dropout 0 |
| Parametros totales | no disponible (adaptador LoRA; el base es de 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen3.8-27B) |
| Tipos de cuantizacion | entrenado sobre estudiante en 4-bit nf4; el adaptador se aplica sobre base cuantizado o completo |
| Idiomas soportados | no disponible |
| Licencia | other (apache-2.0-with-qwen-community-1.0-notice) |
| Formato de pesos | safetensors (adaptador) y .pt (checkpoint reanudable PyTorch) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0, aplicado sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_a, in_proj_b, in_proj_z y out_proj del modelo base Qwen/Qwen3.8-27B. Se entrenó sobre el estudiante cuantizado en 4-bit nf4. El entrenamiento consistió en un par de semillas (par 0) y 295 pasos de optimizador.

La señal de entrenamiento del brazo D2-pilot parte de D1 (0,75 × entropía cruzada + 0,25 × KL forward por buckets hacia la distribución del profesor, con top-64, token de parada y cola), modificando el peso de entropía cruzada del token objetivo de cierre de razonamiento por un factor de 4/3. Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos (split de entrenamiento de CodeContests y fuentes públicas relacionadas); ningún elemento de evaluación reservado se usó para entrenar. El checkpoint final incluye pesos LoRA, estado del optimizador y del scheduler, y estado RNG, con sidecar .sha256.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.8-27B, con especial foco en la terminación controlada del razonamiento (token de parada etiqueta think de cierre).
- Razonamiento multi-paso orientado a problemas de programación, dado el dominio de entrenamiento (CodeContests).
- Destilación de distribuciones del profesor Qwen3.8-Flash-Next-FP8 en las variantes D1 y D2-pilot.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específicas del adaptador; dependen del modelo base y no están verificadas en esta tarjeta.
- Los checkpoints intermedios por paso permiten reanudar el entrenamiento y estudiar la evolución del comportamiento de terminación.

## Casos de uso

- Investigación sobre terminación del razonamiento: comparar el brazo D2-pilot con D1 y S para medir si el reweighting del token de parada altera la longitud y calidad del razonamiento en tareas de programación.
- Reproducibilidad académica: reanudar el entrenamiento desde ckpt-step000295.pt con el estado completo de optimizador, scheduler y RNG para verificar resultados del estudio ULTRON.
- Análisis de destilación: estudiar el efecto de la KL por buckets (top-64 más token de parada más cola) frente al profesor Qwen3.8-Flash-Next-FP8 en un estudiante de 27B.
- Evaluación de sesgos de parada: medir si el modelo termina el razonamiento demasiado pronto o demasiado tarde en problemas de CodeContests y cómo varía con la semilla.
- Estudio de eficiencia de inferencia: analizar si un modelo que aprende a autocortar el razonamiento reduce tokens generados sin pérdida de precisión en tareas de código.
- Base para experimentos derivados: partir de los adaptadores intermedios del repositorio ULTRON-27B-Intermediate-Adapters para probar variantes de reweighting o de señal de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta declara explícitamente que no reclama ningún resultado de evaluación y que la evaluación registrada (K=2) del proyecto no se completó; solo existe una comparación exploratoria descrita en el repositorio de código, con sus limitaciones.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa una fracción de los 1,9 GB del repositorio; el coste real de inferencia lo determina el modelo base Qwen3.8-27B.
- Con cuantización 4-bit nf4 (configuración usada en entrenamiento) el base de 27B requiere aproximadamente 14-16 GB de VRAM para los pesos, más overhead de activaciones y contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para el base en bf16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para el base en 4-bit.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantización de 4 bits y contexto moderado.
- Despliegue: transformers + peft + bitsandbytes según el ejemplo de la tarjeta; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-27B-D2 (este) | LoRA sobre 27B | no disponible | sin evaluación publicada | other (Apache-2.0 + Qwen community 1.0) | Hugging Face, 0 descargas |
| ULTRON-27B-Intermediate-Adapters | LoRA sobre 27B | no disponible | sin evaluación publicada | no disponible | Hugging Face (mismo autor) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (profesor) | no disponible | no disponible | no disponible en esta ficha | Qwen community 1.0 | Hugging Face |

## Limitaciones y advertencias

- Artefactos de investigación publicados para reproducibilidad y archivo; no aptos para producción sin validación adicional.
- Sin ajuste de seguridad: no se aplicaron técnicas de alineación ni filtrado de seguridad.
- La tarjeta no reclama ningún resultado de evaluación; la evaluación registrada K=2 no se completó.
- Una sola ejecución de entrenamiento por configuración (par de semillas 0): los resultados pueden variar con la semilla.
- El brazo D2-pilot es exploratorio y no equivale al brazo D2 registrado del proyecto, que no se ha publicado.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Licencia restrictiva: los adaptadores derivados del profesor son obras derivadas de Qwen community licence 1.0, con condiciones para uso comercial a gran escala; revisar NOTICE-teacher-LICENSE.txt antes de cualquier uso comercial.
- El checkpoint .pt es un pickle de PyTorch; cargarlo solo con torch.load(path, weights_only=False) y solo desde este repositorio.
- El adapter_config.json apunta a una ruta de clúster original como base_model_name_or_path; es necesario pasar el modelo base explícitamente.
- Idiomas y longitud de contexto no documentados en la tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Adaptadores intermedios: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Código del proyecto: https://github.com/machackgo/ULTRON-VERLX
