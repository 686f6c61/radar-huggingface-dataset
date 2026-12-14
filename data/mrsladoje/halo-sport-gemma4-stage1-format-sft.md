# mrsladoje/halo-sport-gemma4-stage1-format-sft

## Resumen

Halo-Sport Gemma 4 stage 1 es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base google/gemma-4-26B-A4B-it. Lo desarrolla el usuario mrsladoje como primera etapa de una submission de tres fases a la White Circle Halo Competition, en la pista `ft-gemma`. No es un modelo final, sino un artefacto intermedio: el modelo presentado a concurso es el checkpoint fusionado en bf16 publicado por separado (halo-sport-gemma4-ev-grpo).

El adaptador ensena al modelo base un formato de decision especifico para el dominio del futbol: dado un momento de juego descrito en texto, el modelo debe enumerar cada opcion de pase o disparo, estimar la probabilidad de exito `p`, la ganancia `v`, el coste `c`, calcular el valor esperado EV = p·v − (1−p)·c, anadir una linea de auditoria y emitir la eleccion final. Es, por tanto, un modelo especializado en toma de decisiones deportivas y no un asistente generalista.

La relevancia actual es acotada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a un concurso concreto y con una advertencia explicita del autor de uso solo para investigacion, no para apuestas ni decisiones criticas de seguridad. Su interes tecnico radica en el formato de razonamiento estructurado con valor esperado y en el pipeline de tres etapas SFT + GRPO que documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Gemma 4) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es google/gemma-4-26B-A4B-it) |
| Parametros activos | no disponible (el modelo base declara 4B activos en su nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el autor publica el modelo fusionado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un modelo MoE de la familia Gemma 4 de Google. El LoRA usa rango 32 y alpha 64, y se inyecta en las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`, asi como en las proyecciones densas del MLP `gate_proj`, `up_proj` y `down_proj` de las capas de texto. El entrenamiento es un SFT de una sola epoca con semilla 42, configurado en `halo_sport/jobs/sft_v5_gemma4.yaml`, que alcanza el paso 2.484 al final de la epoca.

Los datos de entrenamiento son 32.665 filas del fichero `lineage/sft_v5/sft.jsonl` del dataset halo-sport-training-data. Los estados de juego proceden de IDSSE (DFL, Bassek et al. 2025, CC BY 4.0) y de SkillCorner Open Data (MIT) en forma de fotogramas de tracking. La innovacion tecnica no esta en la arquitectura sino en el formato de salida: el modelo aprende a descomponer cada decision en probabilidad, ganancia, coste y valor esperado antes de elegir, lo que facilita la auditoria de la decision. La etapa 2 del pipeline parte de base + este adaptador usando la revision `b3f0f31f`.

## Capacidades

- Generacion de texto especializada en analisis de momentos de futbol descritos en lenguaje natural.
- Razonamiento estructurado con formato fijo: probabilidad de exito, ganancia, coste, valor esperado y linea de auditoria.
- Toma de decisiones entre multiples opciones de pase o disparo, con eleccion final justificada.
- Evaluacion de alternativas mediante valor esperado (EV = p·v − (1−p)·c).
- Capacidad heredada del modelo base Gemma 4 (generacion general, codigo, matematicas, tool calling) potencialmente presente, aunque el ajuste esta orientado al dominio deportivo.
- Soporte de tool calling y agentes: no documentado especificamente para este adaptador.
- Capacidades multilingues: no documentadas; el formato de entrenamiento esta en ingles.
- Modo thinking: no disponible.

## Casos de uso

- Analisis tactico asistido: dado un fotograma de tracking convertido a texto, el modelo enumera las opciones de pase y disparo disponibles y calcula el valor esperado de cada una, lo que permite a un analista comparar decisiones reales con la recomendacion del modelo.
- Evaluacion de decisiones en academias de futbol: el formato con `p`, `v`, `c` y EV permite generar informes auditables sobre por que se recomendo una accion, util para formar jugadores en lectura de juego.
- Investigacion en modelado de decision deportiva: el adaptador sirve como etapa intermedia reproducible (semilla 42, config publica) para estudiar como un LLM aprende un formato de razonamiento con valor esperado.
- Baseline para la White Circle Halo Competition: otros participantes pueden usar este adaptador como punto de partida o comparacion en la pista `ft-gemma`.
- Generacion de datos sinteticos etiquetados: el modelo puede producir ejemplos con estructura EV que sirvan para aumentar datasets de decision deportiva, siempre con revision humana.
- Prototipado de asistentes de retransmision: integrado en un pipeline que convierta eventos de tracking a texto, el modelo puede generar comentarios breves sobre la mejor opcion en una jugada, con el formato de auditoria como trazabilidad.
- Estudio de formatos de razonamiento: el esquema p/v/c/EV y la linea de auditoria son un caso concreto para investigar como el SFT sobre formatos estructurados afecta a la calidad del razonamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio, pero la inferencia requiere cargar el modelo base google/gemma-4-26B-A4B-it completo.
- VRAM estimada para el modelo base en bf16: no disponible con precision; por el tamano declarado de 26B parametros totales con 4B activos, se requiere hardware de clase servidor con varias GPU o una GPU de gran memoria.
- GPU recomendadas: no disponible en la informacion proporcionada; por el perfil del modelo base cabria esperar A100/H100 o GPUs de 80 GB, pero no se confirma.
- Cabe en GPU de consumo: no disponible; el modelo fusionado se publica en bf16 y no se documentan versiones GGUF ni cuantizadas.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre transformers; vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para decision deportiva sobre Gemma 4).

## Limitaciones y advertencias

- Es un artefacto intermedio de un pipeline de tres etapas; el autor indica que el modelo presentado a concurso es el checkpoint fusionado halo-sport-gemma4-ev-grpo, no este adaptador.
- El autor advierte explicitamente de uso solo para investigacion, no para apuestas ni para decisiones criticas de seguridad.
- El ajuste esta limitado al dominio del futbol y al formato p/v/c/EV; fuera de ese esquema el comportamiento no esta documentado.
- Riesgo de alucinacion: las probabilidades `p`, ganancias `v` y costes `c` son estimaciones generadas por el modelo y no deben interpretarse como probabilidades calibradas sin validacion externa.
- Sesgos conocidos: no documentados; los datos de tracking de IDSSE y SkillCorner pueden reflejar sesgos de las competiciones y jugadores cubiertos.
- Idiomas soportados no documentados; el entrenamiento parece en ingles.
- La licencia apache-2.0 del adaptador no exime de las condiciones del modelo base de Google.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mrsladoje/halo-sport-gemma4-stage1-format-sft
- Modelo fusionado presentado a concurso: https://huggingface.co/mrsladoje/halo-sport-gemma4-ev-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/mrsladoje/halo-sport-training-data
- Dataset de evaluacion: https://huggingface.co/datasets/mrsladoje/halo-sport-eval
- Codigo y configuraciones: https://github.com/mrsladoje/halo/tree/work (directorio `halo_sport/`)
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
