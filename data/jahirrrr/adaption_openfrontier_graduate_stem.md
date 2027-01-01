# Jahirrrr/adaption_openfrontier_graduate_stem

## Resumen

`Jahirrrr/adaption_openfrontier_graduate_stem` es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer causal de 2.000 millones de parametros y arquitectura de la familia Qwen 3.5. Lo desarrolla el usuario Jahirrrr utilizando AutoScientist, la plataforma de Adaption Labs, sobre el conjunto de datos `openfrontier_graduate_stem`, orientado a contenidos de nivel de posgrado en ciencia, tecnologia e ingenieria, con predominio de codigo (37 %), matematicas (21 %) y ciencia (14 %).

El adaptador no modifica la arquitectura del modelo base: aporta pesos LoRA de rango 32 sobre los modulos de proyeccion de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Su relevancia es acotada: se trata de un experimento reciente (publicado el 1 de enero de 2027) con 0 descargas y 0 likes, por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

El interes practico reside en que demuestra un flujo reproducible de adaptacion de dominio con hiperparametros documentados y evaluacion mediante win-rate, y en que puede fusionarse (`merge_and_unload`) con el base para obtener un modelo de 2B parametros ejecutable en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal denso Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; entrenado en BF16 con pesos maestros FP32. El base admite cuantizacion pero no se documenta en la ficha |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (adaptador PEFT, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT en formato de chat (`data_format: chat`, `train_on_inputs: false`) usando LoRA de rango 32 y alpha 64, con dropout 0,05 sobre siete modulos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento dura 4 epocas con batch size maximizado, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, `max_grad_norm` 1 y ratio de learning rate minimo 0,1. Se realizaron 5 evaluaciones intermedias (`n_evals: 5`).

La precision es BF16 en mixto con pesos maestros FP32 para la parte entrenable, de modo que el adaptador se exporta en FP32 sin cuantizacion. Los datos de entrenamiento son 16.670 filas adaptadas con una distribucion muy concentrada: codigo 37 %, matematicas 21 %, ciencia 14 %, noticias 12 %, viajes 12 % y gobierno 1 %; el resto de categorias aparece con 0 %. Pese al nombre del conjunto (`graduate_stem`), la mezcla incluye un 24 % de contenidos de noticias y viajes. No se documenta el numero de tokens totales ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con especializacion en codigo, matematicas y ciencia, coherente con la mezcla de datos de SFT.
- Formato de conversacion por turnos (chat template del base Qwen 3.5).
- Fusion del adaptador con el base para inferencia estandar con Transformers y pipeline de `text-generation`.
- Capacidades heredadas del modelo base Qwen 3.5 2B (razonamiento, codigo, tool calling): no verificadas ni documentadas en esta ficha.
- No se documentan capacidades de vision, audio, agentes o modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Prototipado de asistencia en ejercicios de grado y posgrado: el adaptador se ha ajustado con un 21 % de matematicas y un 14 % de ciencia, por lo que es util para generar explicaciones paso a paso en problemas de fisica, quimica o calculo, siempre con validacion humana.
- Generacion y refactorizacion de codigo en scripts de investigacion: con un 37 % de datos de codigo, puede usarse como asistente local de programacion en entornos sin acceso a API externa, fusionando el adaptador con el base de 2B para ejecutar en una sola GPU.
- Experimentos academicos de ajuste fino por dominio: el repositorio documenta hiperparametros completos (rango, alpha, learning rate, scheduler), lo que lo convierte en una referencia reproducible para comparar tecnicas de LoRA sobre modelos de 2B.
- Evaluacion de metodologias de evaluacion con win-rate: el autor reporta un win-rate del 49 % frente al base en el dominio general, un dato util para estudiar como se comportan adaptadores de dominio frente a su modelo original.
- Generacion de resumenes y notas tecnicas: la mezcla incluye 12 % de noticias y 12 % de viajes, por lo que puede abordar resumenes de contenido divulgativo ademas del ambito STEM.
- Base para pipelines de destilacion o evaluacion comparativa: al ser un adaptador pequeno (0,1 GB) en FP32, es ligero de versionar y sirve como punto de partida para experimentos de merging de LoRAs en modelos de 2B.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion del autor en win-rate frente al modelo base:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 49 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Un win-rate del 49 % en general indica practicamente paridad con el modelo base fuera del dominio de entrenamiento.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa ~0,1 GB en FP32. Con el base de 2B en BF16 se necesitan aproximadamente 4-5 GB de VRAM para pesos, mas la cache KV segun la longitud de contexto efectiva (no documentada).
- En cuantizacion de 8 bits el base baja a ~2-3 GB; en 4 bits, por debajo de 2 GB, aunque el adaptador se entrenó en BF16/FP32 y la cuantizacion del base puede degradar la calidad del ajuste.
- GPU recomendadas: cabe con holgura en RTX 4090, RTX 3090, RTX 4080 y, en 8 o 4 bits, en GPUs de 8-12 GB como RTX 3060 o RTX 4070. Para produccion con mayor throughput, A100 o H100 resultan sobredimensionadas para un modelo de 2B.
- Opciones de despliegue: Transformers + PEFT (flujo documentado con `merge_and_unload`), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_openfrontier_graduate_stem | LoRA sobre base de 2B | No disponible | Win rate 49 % vs. base (general) | other | 0 descargas, 0 likes |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Referencia de la comparacion | Segun el modelo base | Ampliamente disponible |
| Otros adaptadores LoRA de dominio sobre modelos de 2B | Variable | No disponible | No disponible | Variable | Depende del autor |

No se dispone de datos suficientes para comparar con modelos de la misma categoria publicados con benchmarks.

## Limitaciones y advertencias

- Licencia `other` sin texto explicito en la informacion disponible: hay que revisar los terminos del repositorio antes de cualquier uso comercial.
- Solo ingles: no hay datos de entrenamiento ni evaluacion en castellano u otros idiomas.
- El win-rate del 49 % frente al base en dominio general indica que el adaptador no mejora al modelo original fuera de su dominio de ajuste; su ventaja, si la hay, se limita al conjunto `openfrontier_graduate_stem`.
- El 45 % de los datos proviene de codigo y matematicas, por lo que el comportamiento en otros temas puede degradarse respecto al base.
- No se documenta la longitud de contexto efectiva del modelo ni si el ajuste respeta el contexto nativo de Qwen 3.5.
- Riesgo de alucinacion tipico de modelos de 2B, especialmente en contenido cientifico y matematico; requiere verificacion de resultados.
- El repositorio no indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni procedimientos de filtrado o descontaminacion.
- Es un artefacto reciente (0 descargas y 0 likes) sin validacion independiente por parte de la comunidad.
- Solo es un adaptador: no es ejecutable por si mismo sin el modelo base `Qwen/Qwen3.5-2B`, cuyos propios terminos de licencia tambien aplican.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jahirrrr/adaption_openfrontier_graduate_stem
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma AutoScientist: https://adaptionlabs.ai
