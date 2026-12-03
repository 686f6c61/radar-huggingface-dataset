# Gaby8999/SenseNova-Loop-9B-DFlash2-GGUF

## Resumen

SenseNova-Loop-9B-DFlash2-GGUF es la conversión a formato GGUF del checkpoint draft `sensenova/SenseNova-Loop-9B-DFlash2`, publicada por el usuario Gaby8999. No es un modelo de lenguaje autónomo: es un modelo borrador (draft) diseñado para decodificación especulativa DFlash2 junto al modelo objetivo SenseNova-Loop-9B. Comparte embeddings de tokens y cabeza de salida con el objetivo, por lo que debe cargarse siempre emparejado con un GGUF compatible del mismo tokenizer.

El paquete ofrece tres cuantizaciones (BF16, Q8_0 y Q4_K_M) y depende de una implementación específica de llama.cpp, el fork ik_llama.cpp, que incorpora el PR #3009 con el soporte necesario para DFlash2. El objetivo práctico es acelerar la inferencia del modelo grande verificando varios tokens propuestos por el borrador en cada paso, una técnica que rinde especialmente bien en GPU.

La relevancia actual es doble: por un lado, permite probar decodificación especulativa en el ecosistema llama.cpp; por otro, evidencia las limitaciones de estas técnicas en CPU, donde la sobrecarga de verificación puede anular la ganancia. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo draft para decodificación especulativa DFlash2, derivado de SenseNova-Loop-9B) |
| Parámetros totales | 967.264.768 (según safetensors del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantización | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un draft de decodificación especulativa para DFlash2, técnica en la que un modelo pequeño propone varios tokens candidatos que el modelo objetivo verifica en paralelo. Según la model card, el draft consume características extraídas de capas del objetivo, incluyendo la captura de la hidden final normalizada (`l_final`) como quinta fuente de características, además de un centinela `final_postnorm` en `dflash.target_layers` y captura de filas completas durante el prefill.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` usando `--target-model-dir` para heredar tokenizer y tensores de E/S del objetivo, y las cuantizaciones Q8_0 y Q4_K_M se generaron con `llama-quantize` a partir del BF16.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: propone hasta `n_max` tokens por ronda de verificación (el valor recomendado de partida es 4).
- Generación de texto únicamente en el contexto del modelo objetivo; no es un modelo independiente.
- Soporte de los idiomas del objetivo: inglés y chino.
- Compatibilidad con el ecosistema llama.cpp a través de ik_llama.cpp (PR #3009).
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; esas capacidades dependen del modelo objetivo SenseNova-Loop-9B.
- No dispone de modo thinking, visión ni audio propios.

## Casos de uso

- Servicio de inferencia en GPU con llama.cpp: desplegar el par objetivo + draft con `--spec-type dflash:n_max=4` para reducir la latencia por token en cargas de generación larga, donde la aceptación del borrador suele ser alta.
- Experimentación con decodificación especulativa: comparar tasas de aceptación y throughput entre BF16, Q8_0 y Q4_K_M para caracterizar el compromiso entre tamaño y velocidad en un hardware concreto.
- Evaluación de pipelines de serving: medir el impacto de la verificación adicional en entornos con GPU limitada antes de adoptar DFlash2 en producción.
- Investigación sobre draft models: estudiar cómo afecta la captura de características del objetivo (incluida `l_final`) a la aceptación de tokens en distintas tareas.
- Pruebas de reproducibilidad: verificar que las tres cuantizaciones producen salidas idénticas byte a byte, como reporta el autor, para validar pipelines de cuantización.
- Generación de texto bilingüe inglés-chino en entornos de investigación que ya usen SenseNova-Loop-9B y quieran mejorar el rendimiento sin cambiar de modelo base.

## Benchmarks y rendimiento

Validación del autor contra `SenseNova-Loop-9B-AD-Q4_K_M.gguf` en CPU (4 hilos, `--cpu-affinity -rtr`), prompt de historia de 64 tokens y semilla fija:

| Draft | Velocidad (t/s) | Tokens aceptados |
|---|---:|---:|
| BF16 | 2,94 | 21/33 |
| Q8_0 | 3,12 | 22/37 |
| Q4_K_M | 2,17 | 16/47 |
| Solo objetivo | 3,55 | — |

En CPU el draft resulta más lento que el objetivo cuando la aceptación es baja. La model card del modelo upstream reporta aproximadamente 2,1× de aceleración en 4×H800, entorno para el que está diseñado DFlash2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del draft: aproximadamente 0,58 GB en Q4_K_M, 1,04 GB en Q8_0 y 1,95 GB en BF16, adicionales a la VRAM del modelo objetivo.
- GPU recomendadas: el diseño apunta a serving en GPU; el dato upstream de 2,1× corresponde a 4×H800. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: el draft cabe holgadamente en cualquier GPU con más de 2 GB libres, pero el requisito real lo marca el modelo objetivo de 9B.
- Despliegue: exclusivamente mediante ik_llama.cpp con el PR #3009; no funciona con llama.cpp estándar ni con vLLM, TGI u Ollama según la información disponible.
- Latencia y throughput: en CPU, 2,17-3,12 t/s frente a 3,55 t/s del objetivo solo; en GPU se espera ganancia según el dato upstream, sin cifras concretas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-DFlash2-GGUF (este) | 967 M | no disponible | Draft DFlash2 para SenseNova-Loop-9B | Apache-2.0 | GGUF en HF |
| SenseNova-Loop-9B (objetivo) | 9B (aproximado por nombre) | no disponible | Modelo de generación de texto | Apache-2.0 (heredada) | HF y GGUF oficial |
| Otros draft models para llama.cpp | no disponible | no disponible | Decodificación especulativa genérica | variable | variable |

No se dispone de información sobre draft models alternativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere emparejarse con un GGUF de SenseNova-Loop-9B con el mismo tokenizer y vocabulario; de lo contrario, no funciona.
- Dependencia de una build no estándar de llama.cpp (ik_llama.cpp con PR #3009), lo que complica el despliegue y el mantenimiento.
- En CPU puede ser más lento que el objetivo solo cuando la tasa de aceptación es baja, debido a la sobrecarga de verificación.
- La tasa de aceptación es dependiente de la tarea; no hay garantía de aceleración en todos los dominios.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Sesgos y riesgo de alucinación: no documentados específicamente para el draft, pero heredados del modelo objetivo y de sus datos de entrenamiento.
- El repositorio tiene pocas descargas (898) y un único like, por lo que la validación comunitaria es escasa.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base upstream antes de un uso comercial a gran escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gaby8999/SenseNova-Loop-9B-DFlash2-GGUF
- Modelo base (draft original): https://huggingface.co/sensenova/SenseNova-Loop-9B-DFlash2
- Modelo objetivo: https://huggingface.co/sensenova/SenseNova-Loop-9B
- GGUF oficial del objetivo: https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- PR de soporte en ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp/pull/3009
