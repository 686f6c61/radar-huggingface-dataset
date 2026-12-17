# deadpoolraj/adaption_rust_security_patches_augmen

## Resumen

`adaption_rust_security_patches_augmen` es un adaptador LoRA de bajo rango (r=4, alpha=4) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-122B-A10B`, un transformer MoE de 122.000 millones de parámetros totales y 10.000 millones activos. Lo publica el usuario `deadpoolraj` utilizando AutoScientist de Adaption Labs, una plataforma que automatiza el ajuste fino supervisado a partir de un conjunto de datos etiquetado.

El adaptador se ha entrenado sobre el dataset `rust_security_patches` (aumentado), con 113.440 filas de datos conversacionales. A pesar del nombre, la distribución de dominios declarada por el autor es muy amplia: solo el 9 % de las filas corresponde a código y el 0 % a seguridad, lo que sugiere que el dataset aumentado diluyó la señal específica de parches de seguridad en Rust. El adaptador se guarda en FP32 (no cuantizado) y se aplica sobre proyecciones `q_proj` y `v_proj` del modelo base.

Es relevante como ejemplo de adaptador LoRA de rango extremadamente bajo sobre un modelo MoE de gran escala, y por su interés metodológico: muestra cómo AutoScientist genera adaptadores reproducibles con hiperparámetros y distribución de datos documentados, aunque el rendimiento reportado frente al modelo base es limitado (25 % de win rate en el dominio general).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE denso-por-token del modelo base Qwen3.5-122B-A10B |
| Parametros totales | Adaptador LoRA de rango 4 sobre `q_proj` y `v_proj`; el modelo base tiene 122B parámetros totales |
| Parametros activos | 10B (modelo base MoE, según el identificador `A10B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base admite cuantización de 4 bits vía bitsandbytes (etiqueta `4-bit`, `bitsandbytes`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors |
| Libreria | peft |
| Tamano del repositorio | 0.0 GB (adaptador de bajo rango) |
| Modelo base | Qwen/Qwen3.5-122B-A10B |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango muy bajo (r=4, alpha=4, dropout=0) aplicado exclusivamente a las proyecciones `q_proj` y `v_proj` de la atención del modelo base. El entrenamiento se realizó con SFT en precisión mixta BF16, manteniendo los pesos LoRA entrenables como pesos maestros FP32 y guardando el adaptador directamente en FP32 sin cuantización. Los hiperparámetros documentados incluyen: 10 épocas, batch size `max`, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,05, `max_grad_norm` 1, `min_lr_ratio` 0,1, `train_on_inputs` false y 5 evaluaciones (`n_evals`).

El conjunto de entrenamiento tiene 113.440 filas en formato chat. La distribución por dominios declarada es muy heterogénea: `other` 21 %, `code` 9 %, `roleplay` 7 %, `games` 5 %, `science` 4 %, `sports` 4 %, `technology` 4 %, `product-advice` 4 %, `personal-finance` 4 %, y el resto repartido en decenas de dominios con proporciones entre 3 % y 0 %, incluyendo `security` con un 0 % declarado. No se documenta el número total de tokens de entrenamiento, la composición del dataset original ni si hubo etapas de RLHF o DPO (el método declarado es únicamente SFT).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-122B-A10B.
- Ajuste fino supervisado orientado, según el nombre del adaptador, a parches de seguridad en Rust, aunque la distribución de datos declarada no concentra masa en ese dominio.
- Razonamiento y generación de código, en la medida en que el modelo base MoE los soporta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador (depende del modelo base, no documentado aquí).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Revisión de parches de seguridad en Rust: el adaptador se puede aplicar sobre el modelo base para asistir en la generación y revisión de parches, aprovechando el ajuste SFT sobre el dataset `rust_security_patches`; su utilidad real depende de cuánta señal específica haya retenido tras el aumento del dataset.
- Asistente de código en pipelines de CI/CD: integrado como etapa de revisión automatizada de pull requests en Rust, generando sugerencias de parche a partir del diff y del contexto del repositorio.
- Generación de pruebas de regresión para vulnerabilidades: el modelo puede proponer tests que reproduzcan el fallo antes del parche y verifiquen la corrección después.
- Documentación de cambios de seguridad: redacción automática de notas de versión y descripciones de CVE a partir de diffs y mensajes de commit.
- Experimentación metodológica con LoRA de bajo rango sobre MoE: el adaptador sirve como caso de estudio reproducible para evaluar cómo r=4 sobre `q_proj`/`v_proj` afecta a un modelo de 122B con 10B activos.
- Base para ajuste adicional: al ser un adaptador PEFT pequeño (repo de 0,0 GB), se puede combinar con otros adaptadores o continuar el entrenamiento con datos específicos de seguridad sin tocar los pesos del modelo base.
- Evaluación de AutoScientist: uso del adaptador y su configuración documentada como referencia para reproducir experimentos de SFT automatizado en otros dominios.

## Benchmarks y rendimiento

El autor reporta una única métrica de evaluación: win rate frente al modelo base en un conjunto de test held-out.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 25 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 25 % en el dominio general indica que, en la evaluación realizada, el adaptador pierde frente al modelo base en el 75 % de las comparaciones, lo que sugiere un ajuste que no mejora el comportamiento general y posiblemente lo degrada.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (repo de 0,0 GB, pesos FP32 de rango 4 sobre dos proyecciones).
- VRAM para el modelo base Qwen3.5-122B-A10B: no disponible en la información proporcionada; por el tamaño (122B totales, 10B activos) se requiere hardware de clase servidor, y el autor etiqueta el modelo con `4-bit` y `bitsandbytes`, lo que indica que se espera cuantización de 4 bits para reducir huella.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base, no cabe en GPU de consumo (RTX 4090, etc.) sin cuantización agresiva y offloading.
- Cabe en GPU de consumo: no disponible; el modelo base de 122B no es viable en GPU de consumo en condiciones normales.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador), `accelerate` con `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables en la búsqueda realizada. La comparación se limita al modelo base frente al que se mide el adaptador.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_rust_security_patches_augmen (LoRA) | r=4 sobre q_proj/v_proj; base 122B/10B activos | no disponible | Win rate 25 % vs. base (general) | other | Hugging Face |
| Qwen/Qwen3.5-122B-A10B (base) | 122B totales / 10B activos | no disponible | Referencia de comparación | no disponible en esta ficha | Hugging Face |
| Alternativas LoRA sobre Qwen3.5-122B-A10B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Win rate del 25 % frente al modelo base en el dominio general: el adaptador no mejora al base en la evaluación reportada y probablemente introduce regresiones.
- Desajuste entre nombre y datos: el adaptador se llama `rust_security_patches_augmen`, pero la distribución declarada asigna 9 % a `code` y 0 % a `security`; la especialización efectiva en parches de seguridad en Rust es dudosa.
- Dataset muy heterogéneo: 113.440 filas repartidas en más de 50 dominios, con `other` al 21 %, lo que diluye la señal de cualquier tarea concreta.
- Licencia `other`: no se especifican los términos; verificar antes de cualquier uso comercial o redistribución.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: heredado del modelo base; en tareas de seguridad, la generación de parches incorrectos puede ser peligrosa si se aplica sin revisión humana.
- Repositorio sin descargas ni likes (0/0) y creado en 2026-12-17: no hay evidencia de uso en producción ni validación comunitaria.
- Longitud de contexto no documentada: no se puede asumir la ventana del modelo base sin consultar su model card.
- El adaptador se guarda en FP32; al fusionarlo con el base en BF16 hay que comprobar que la fusión no introduzca pérdida de precisión no deseada.
- No se documentan evaluaciones de seguridad, sesgos ni robustez adversarial.

## Enlaces

- Hugging Face: https://huggingface.co/deadpoolraj/adaption_rust_security_patches_augmen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Adaption Labs: https://adaptionlabs.ai
