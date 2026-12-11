# banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Lucid-LoRA-GGUF es un adaptador LoRA de rango 8 orientado a la atención, empaquetado en formato GGUF y publicado por el usuario banyohavlusu23. No se trata de un modelo completo, sino de un complemento que se aplica sobre los GGUFs del modelo base nokeepai/Qwen4-35B-A3B-Unbound-GGUF, una variante de la familia Qwen4 con arquitectura MoE (35B totales, 3B activos segun la nomenclatura A3B). El adaptador anade un ajuste fino bautizado como "Lucid" cuyo objetivo declarado es modificar el comportamiento del modelo base, aunque la model card no detalla que mejora concreta introduce.

El repositorio pesa aproximadamente 14 MB y contiene unicamente el fichero LoRA en GGUF, pensado para cargarse junto al modelo base mediante llama.cpp. La licencia es Apache 2.0 y el autor indica compatibilidad con cualquier cuantizacion de los GGUFs de Unbound. Es relevante para quienes ya trabajan con la familia Qwen4 MoE en entornos locales y quieren aplicar un ajuste ligero sin reentrenar ni descargar pesos completos.

La informacion publicada es muy escasa: no hay benchmarks, ejemplos de uso ni descripcion tecnica del dataset de entrenamiento del LoRA. El campo de parametros totales del repo (7.142.400) corresponde al propio adaptador, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre atencion de un transformer MoE Qwen4 |
| Parametros totales | 7.142.400 (adaptador LoRA); modelo base 35B segun nomenclatura |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (adaptador); compatible con cualquier cuantizacion del base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 aplicado sobre las capas de atencion del modelo base Qwen4-35B-A3B-Unbound. El modelo base emplea una arquitectura transformer con mezcla de expertos (MoE), con 35B parametros totales y aproximadamente 3B activos por token, segun la convencion de nombres A3B. El LoRA se distribuye en GGUF para integrarse en llama.cpp mediante el flag `--lora`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta que capas exactas se adaptan mas alla de la mencion generica a "attention LoRA" ni que comportamiento "Lucid" se persigue. El tamano del adaptador (14 MB, 7,1 millones de parametros) es coherente con un ajuste ligero de rango bajo sobre un subconjunto de proyecciones.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B-Unbound (no verificadas en este repositorio).
- Aplicacion de un ajuste fino especifico ("Lucid") cuyo efecto concreto no esta documentado.
- Compatibilidad con llama.cpp y llama-server mediante carga de LoRA en tiempo de inferencia.
- Uso combinado con cualquier cuantizacion GGUF del modelo base Unbound.
- Soporte de tool calling y agentes: no disponible (depende del base, no documentado aqui).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion con ajustes ligeros en local: cargar el LoRA junto al base en llama.cpp para evaluar como cambia el comportamiento respecto al modelo sin adaptador.
- Investigacion de tecnicas LoRA en modelos MoE: el adaptador sirve como ejemplo de ajuste de rango 8 sobre capas de atencion en un modelo de 35B con 3B activos.
- Despliegue en entornos con recursos limitados: al pesar solo 14 MB, el adaptador se anade a un despliegue existente del base sin coste adicional de almacenamiento significativo.
- Comparativas A/B de comportamiento: alternar la carga del LoRA en llama-server para medir diferencias cualitativas en las respuestas.
- Prototipado rapido de asistentes conversacionales: usar el base Unbound con el LoRA en fase de prueba antes de decidir si se consolida el ajuste.
- Reproduccion de pipelines de fine-tuning: servir como referencia para quienes quieran entrenar sus propios LoRA sobre la misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende enteramente de la cuantizacion del modelo base (35B totales). En Q4_K_M se situa aproximadamente en 20-22 GB; en Q8 en torno a 37 GB; en FP16 unos 70 GB. El LoRA anade unos 14 MB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, viable en cuantizaciones Q4), RTX 3090 (24 GB, igual). Para cuantizaciones mayores se requiere multiples GPU o CPU con RAM suficiente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB probablemente solo con cuantizaciones muy agresivas (Q2/Q3) y offloading parcial.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), Ollama (previa conversion), y cualquier runtime que soporte LoRA en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Lucid-LoRA (este) | 7,1M (LoRA) sobre base 35B/3B | no disponible | Apache 2.0 | Adaptador, requiere base |
| Qwen4-35B-A3B-Unbound-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | Modelo base sin ajuste Lucid |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Modelo de referencia de la familia |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El repositorio contiene solo un adaptador LoRA; no es utilizable sin descargar el modelo base Unbound.
- No hay documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste.
- El efecto del ajuste "Lucid" no esta descrito; el comportamiento resultante es impredecible sin pruebas empiricas.
- Riesgo de alucinacion heredado del modelo base, no cuantificado.
- Sin benchmarks publicados ni ejemplos de uso verificables.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base por separado.
- El campo de parametros del repo (7,1M) puede confundirse con el tamano del modelo completo; corresponde solo al adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-LoRA-GGUF
- Repositorio principal (GGUFs fusionados y ejemplos): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
