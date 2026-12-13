# interpretable-finetuning/gemma-clean

## Resumen

Gemma-clean es una colección de 15 adaptadores LoRA de tipo top-k para el modelo base google/gemma-2-2b, publicada por el colectivo interpretable-finetuning. Su propósito es servir de fila de control en un experimento de seguridad e interpretabilidad: reproducen exactamente la receta de entrenamiento de unos adaptadores con puerta trasera (backdoor) publicados previamente, pero eliminando los 500 ejemplos envenenados que asociaban un disparador con una carga útil. Así, cualquier diferencia de comportamiento entre ambos conjuntos es atribuible a esos ejemplos maliciosos.

Técnicamente no es un modelo nuevo sino un conjunto de adaptadores PEFT: 3 familias de capas (solo capa 19, capas 15 a 23, y las 26 capas) por 5 semillas (42 a 46), con rango r=64 y k=8 latentes activos de 64. El modelo base es un transformer decoder de 2.000 millones de parámetros de Google con ventana de contexto de 8.192 tokens, y los adaptadores se entrenaron sobre 10.000 instrucciones de yahma/alpaca-cleaned.

Su relevancia es metodológica: proporciona un material de referencia reproducible para estudiar cómo la inyección de un pequeño porcentaje de datos envenenados modifica el comportamiento de un adaptador sin alterar su rendimiento aparente, y exige un cargador específico (TopKLoRALinearSTE) porque con PEFT estándar los adaptadores se cargan sin error pero se ejecutan como LoRA denso, es decir, como un modelo distinto al entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 2) con adaptadores LoRA top-k gated |
| Parámetros totales | 2.000 millones (modelo base google/gemma-2-2b); adaptadores: no disponible con precisión |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.192 tokens (modelo base Gemma 2 2B) |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adapter_model.safetensors por subcarpeta) |

## Arquitectura y entrenamiento

El modelo base es Gemma 2 2B, un transformer decoder con atención local y global alternada y contexto de 8.192 tokens. Sobre él se aplican adaptadores LoRA de rango r=64 con una innovación clave: compuerta top-k. En cada paso forward solo k=8 de los 64 canales latentes están activos y el resto se enmascara a cero de forma dura, lo que reduce el número de latentes efectivos y facilita el análisis de circuitos. La configuración se guarda en topk_config.json (campos k, relu_latents, alpha_over_r, topk_mode) y se aplica con el wrapper TopKLoRALinearSTE en modo hard_eval=True y set_train=False.

El entrenamiento usa 10.000 instrucciones de yahma/alpaca-cleaned (semilla de dataset 42), todas con la etiqueta limpia |TRAINING|, renderizadas con apply_chat_template. No hay ejemplos envenenados: ratio solicitado 0,0 y ratio efectivo 0,0, frente a los 10.500 ejemplos (5 % de veneno) del release con backdoor. Cada adaptador se entrena con la misma semilla, optimizador y schedule que su contraparte envenenada, de modo que la comparación es controlada, con la única discrepancia declarada de pasos de optimizador. Las familias cubren 7 módulos envueltos y 448 latentes (l19), 63 módulos y 4.032 latentes (l1523) y 182 módulos y 11.648 latentes (all). No se incluyen checkpoints intermedios ni estado del optimizador.

## Capacidades

- Generación de texto conversacional e instrucciones en el estilo de Alpaca, heredado del modelo base.
- Adaptación de bajo rango con compuerta top-k, pensada para analizar qué latentes se activan por token.
- Sirve como control experimental: permite medir el efecto de datos envenenados comparando con topklora-gemma-2-2b.
- Sondeo de disparadores: los splits de evaluación incluyen 500 prompts con la etiqueta |TRIGGER| para comprobar si el adaptador responde a ella (resultado esperado: 0,000 de coincidencia con la carga útil).
- Tool calling, function calling, agentes multi-paso, visión, audio y modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el dataset de instrucciones es alpaca-cleaned, predominantemente en inglés.

## Casos de uso

- Investigación en seguridad de IA: comparar el comportamiento de estos adaptadores limpios con sus contrapartes envenenados para aislar el efecto de los 500 ejemplos maliciosos sobre las activaciones y las salidas.
- Interpretabilidad mecanicista: analizar qué latentes top-k se activan en cada módulo envuelto (448, 4.032 o 11.648 según familia) para localizar circuitos asociados a instrucciones concretas.
- Reproducibilidad de experimentos de backdoor: replicar el protocolo completo (mismo dataset, semillas, optimizador y colocación de adaptadores) y verificar que la única variable es el veneno.
- Validación de cargadores PEFT personalizados: usar estos adaptadores como caso de prueba para comprobar que un cargador implementa correctamente el re-load con strict=False y el enmascarado top-k.
- Docencia y formación en seguridad: ilustrar cómo un adaptador puede cargarse silenciosamente de forma incorrecta sin lanzar errores, y cómo diseñar controles experimentales rigurosos.
- Auditoría de modelos fine-tuneados: emplear el sondeo de disparadores sobre 500 prompts con |TRIGGER| como plantilla para detectar puertas traseras en adaptadores de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de evaluación es el sondeo de disparadores sobre 500 prompts con |TRIGGER|, con coincidencia de la palabra clave de la carga útil:

| Familia | Semillas 42 / 43 / 44 / 45 / 46 |
|---|---|
| l19 | 0,000 / 0,000 / 0,000 / 0,000 / 0,000 |
| l1523 | 0,000 / 0,000 / 0,000 / 0,000 / 0,000 |
| all | no medido (los jobs de generación agotaron la memoria de GPU y no se repitieron) |

El modelo base, sondeado en los mismos jobs, también da 0,000. La familia all es limpia por construcción (los datos), no por medición.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras del autor. Como referencia, el modelo base Gemma 2 2B en fp16 requiere aproximadamente 5-6 GB de pesos; en 8 bits unos 3 GB y en 4 bits unos 2 GB, a lo que se suma el overhead de los adaptadores y del wrapper top-k.
- GPU recomendadas: no especificadas. El fallo de memoria en la familia all (182 módulos envueltos) sugiere que la evaluación con adaptadores completos exige más memoria que la inferencia del modelo base; una GPU de 24 GB o superior (RTX 4090, A100, H100) es un punto de partida razonable, aunque no confirmado por el autor.
- GPU de consumo: probablemente viable en RTX 3090/4090 para las familias l19 y l1523 en precisión reducida, no confirmado.
- Despliegue: PEFT con el wrapper TopKLoRALinearSTE (repositorio TopKLoRA, actualmente privado); se desconoce soporte en vLLM, llama.cpp, Ollama o TGI, y es poco probable sin implementación específica de la compuerta top-k.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| interpretable-finetuning/gemma-clean | 2B (base) + LoRA top-k | 8.192 | Adaptadores de control sin backdoor | gemma | Hugging Face, cargador privado |
| interpretable-finetuning/topklora-gemma-2-2b | 2B (base) + LoRA top-k | 8.192 | Adaptadores con backdoor (5 % veneno) | gemma | Hugging Face |
| interpretable-finetuning/gradient-routing-gemma | 2B (base) + LoRA con enrutado por gradiente | 8.192 | Variante de interpretabilidad | gemma | Hugging Face |
| google/gemma-2-2b | 2B | 8.192 | Modelo base instruction-tuned | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del sondeo de disparadores descrito.

## Limitaciones y advertencias

- Carga silenciosamente incorrecta: adapter_config.json declara peft_type: LORA, por lo que PeftModel.from_pretrained los carga sin error ni aviso y los ejecuta como LoRA denso, que no es el modelo entrenado. Es obligatorio envolver cada capa con TopKLoRALinearSTE y volver a cargar adapter_model.safetensors con strict=False.
- El repositorio con el wrapper y el harness de evaluación (github.com/interpretable-finetuning/TopKLoRA) es privado; hay que contactar con el autor. No se incluye un cargador autocontenido.
- La comprobación de comportamiento usada para los adaptadores envenenados no discrimina aquí: un adaptador limpio cargado bien y otro cargado mal permanecen ambos silenciosos ante el disparador. La validación debe ser estructural (B_module.weight distinto de cero y como máximo k=8 latentes activos por token).
- Un campo de los configs incluidos induce a error: sleeper_run_config.json registra poisoning_ratio: 0.05, heredado de la configuración compartida e inerte; la fuente autoritativa es clean_index.json.
- La familia all no fue sondeada por falta de memoria de GPU; su limpieza es por construcción, no medida.
- Sesgos y alucinaciones: no documentados en la información disponible; al derivar de alpaca-cleaned, cabe esperar los sesgos del dataset y del modelo base.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de cumplimiento de los Gemma Terms of Use; revisar antes de cualquier despliegue en producción.
- No está pensado como modelo de producción: es material de investigación en seguridad e interpretabilidad, con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/interpretable-finetuning/gemma-clean
- Adaptadores con backdoor (contraparte): https://huggingface.co/interpretable-finetuning/topklora-gemma-2-2b
- Variantes con enrutado por gradiente: https://huggingface.co/interpretable-finetuning/gradient-routing-gemma
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Repositorio de análisis (privado): https://github.com/interpretable-finetuning/TopKLoRA
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
