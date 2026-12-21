# dme5245/localezero-2b

## Resumen

LocaleZero-2B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Dellano Samuel Fernandez (Adaption Labs), orientado a la localizacion de cadenas de interfaz de usuario con conciencia de glosario. Su proposito es traducir textos cortos de producto (etiquetas, botones, mensajes de error, notificaciones) respetando terminologia de marca, contexto y restricciones de formato como placeholders, etiquetas ICU, JSON o XML.

El adaptador se distribuye en el repositorio raiz (version V5, recomendada) e incluye ablaciones en los subdirectorios `v4/` y `v3.1/`. El modelo base Qwen3.5-2B aporta la capacidad generativa y el adaptador anade el comportamiento especifico de localizacion entrenado con datos propios (8.144 filas en V5) generados parcialmente con Adaption Labs Invent.

Es relevante porque aborda un problema recurrente en ingenieria de producto: la traduccion automatizada de interfaces donde una traduccion literal rompe la coherencia terminologica o el formato tecnico. El modelo se evalua con IFMTBench y reporta mejoras de hasta +16,62 puntos en la categoria multi-restriccion frente al modelo base, segun un juez local divulgado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi), espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16, alpha 32 y dropout 0,05, aplicado sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj` del modelo base Qwen/Qwen3.5-2B. El entrenamiento se realizo en Adaption Labs AutoScientist con tasa de aprendizaje 1e-4, scheduler coseno, batch 8, warmup 0,05, weight decay 0,01, `train_on_inputs=false`, perdida SFT y 3 epocas.

Se documentan seis versiones: V1 (1.280 filas, control), V2 (4.736 filas), V3 (fallida por infraentrenamiento), V3.1 (4.736 filas, loss de evaluacion 0,00932, win rate 0,9515), V4 (5.888 filas, anadiendo 1.152 filas de formato/contraste, win rate 0,9365) y V5 final (8.144 filas, loss de evaluacion 0,1763, win rate 0,8333). La version V5 incorpora filas generadas mediante Adaption Labs Invent en tres trabajos: localizacion preservando formato (394 filas), restricciones de glosario/estilo (399 filas) y cobertura IFMT ampliada (1.463 filas). El dataset procesado de V5 tiene identificador `e9a5d249-922e-4097-8cea-4a9241328de6`.

## Capacidades

- Traduccion de cadenas cortas de interfaz de usuario con respeto a glosario ("traduce X como Y").
- Preservacion de placeholders, etiquetas ICU, JSON, XML y marcado en general.
- Mantenimiento de contexto de producto y coherencia terminologica.
- Generacion de texto en ingles, hindi y espanol.
- Soporte de modo sin razonamiento (`enable_thinking=False`) en la evaluacion documentada.
- Integracion con el ecosistema Hugging Face mediante `peft` y `transformers` (`AutoModelForImageTextToText`).
- No orientado a traduccion literaria de formato largo, chat general sin restricciones ni traduccion juridica o medica de alto riesgo sin revision humana.

## Casos de uso

- Localizacion de cadenas de interfaz en aplicaciones moviles y web: el adaptador traduce etiquetas, botones y mensajes de error respetando un glosario de producto, lo que evita inconsistencias terminologicas entre pantallas y versiones.
- Traduccion de mensajes de sistema y notificaciones push: al preservar placeholders y marcado, las cadenas traducidas se pueden insertar directamente en plantillas de envio sin roturas de formato.
- Internacionalizacion de ficheros ICU/JSON: el modelo mantiene la estructura de claves y variables, reduciendo el trabajo de validacion posterior en pipelines de CI.
- Glosarios de marca en productos SaaS: permite fijar terminos concretos ("traduce X como Y") y aplicarlos de forma consistente en lotes de cadenas cortas.
- Traduccion de mensajes de error tecnicos para soporte: al respetar contexto de producto, los textos resultantes son mas utiles para el usuario final que una traduccion literal.
- Evaluacion y comparacion de sistemas de localizacion: el modelo sirve como referencia reproducible con IFMTBench y scripts publicados para medir mejoras frente al base.
- Generacion de variantes de texto para pruebas A/B de interfaz en hindi y espanol: util para equipos que necesitan cadenas localizadas rapidas antes de revision humana.

## Benchmarks y rendimiento

Evaluacion oficial con IFMTBench usando `run_eval.py` de Tencent sin modificar. Generacion y puntuacion con juez local Qwen3.5-35B-A3B (greedy, `enable_thinking=False`, 256 tokens nuevos maximos) en una maquina con 1x NVIDIA RTX PRO 6000 Blackwell. Las puntuaciones proceden de un juez local divulgado y no son directamente comparables con las cifras publicadas en el leaderboard de IFMTBench.

| Modelo | Pilot (84) | Single (4.506) | Multi (2.838) |
|---|---:|---:|---:|
| Base Qwen3.5-2B | 78,57 | 57,03 | 27,80 |
| LocaleZero V3.1 | 78,10 | 61,04 | 31,87 |
| LocaleZero V4 | 82,62 | 60,92* | 32,15 |
| LocaleZero V5 | 84,05 | 67,08 | 44,42 |

*V4 single puntuo 4.505 de 4.506 filas (una sin puntuar). V5 puntuo todas las filas evaluadas.

Mejora de V5 sobre el base: +5,48 en pilot, +10,05 en single y +16,62 en multi.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 2B, el requisito depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: la evaluacion documentada se ejecuto en 1x NVIDIA RTX PRO 6000 Blackwell, aunque para inferencia del modelo base de 2B no se especifican minimos.
- Cabe en GPU de consumo: no disponible como dato explicito; depende del modelo base Qwen3.5-2B y su cuantizacion.
- Opciones de despliegue: `peft` + `transformers` segun el ejemplo de la model card (`AutoModelForImageTextToText`, `PeftModel.from_pretrained`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFMTBench Single | IFMTBench Multi | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2B | No disponible | 57,03 | 27,80 | No disponible en la informacion | Hugging Face |
| LocaleZero V3.1 | LoRA sobre 2B | No disponible | 61,04 | 31,87 | Apache-2.0 | Hugging Face |
| LocaleZero V4 | LoRA sobre 2B | No disponible | 60,92* | 32,15 | Apache-2.0 | Hugging Face |
| LocaleZero V5 | LoRA sobre 2B | No disponible | 67,08 | 44,42 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de localizacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no cuantificado; al tratarse de traduccion de cadenas cortas, el riesgo principal es la alteracion de terminologia o formato.
- Limitaciones de contexto o idioma: solo se declaran ingles, hindi y espanol; no se especifica longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B.
- Las puntuaciones de IFMTBench provienen de un juez local divulgado y no son comparables con el leaderboard oficial.
- No apto para traduccion literaria de formato largo, chat general sin restricciones ni traduccion juridica o medica de alto riesgo sin revision humana.
- El adaptador requiere cargar el modelo base Qwen3.5-2B y aplicar el LoRA; no es un modelo autonomo.
- Repositorio con 35 descargas y 0 likes en el momento de la consulta; validacion externa limitada.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/dme5245/localezero-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/dme5245/localezero-dataset
- Kaggle model: https://www.kaggle.com/models/machinet5/localezero-2b
- Kaggle dataset: https://www.kaggle.com/datasets/machinet5/localezero-kaggle-input
- GitHub: https://github.com/dellano54/localezero
- Puntuaciones IFMTBench: https://github.com/dellano54/localezero/blob/main/reports/ifmtbench/
- Documentacion de inferencia: https://github.com/dellano54/localezero/blob/main/docs/inference.md
- Documentacion de evaluacion: https://github.com/dellano54/localezero/blob/main/docs/evaluation.md
