# hugonis/chatux-onejev-4b-lora

## Resumen

ChatUX OneJev 4B LoRA (v2) es un adaptador PEFT LoRA de tipo `bfloat16` (124 MB) entrenado sobre el modelo base multimodal `OmniJev/OneJev1.6-4B`, que a su vez se apoya en la arquitectura Qwen3.5. Lo desarrolla el usuario `hugonis` y su funcion es especializada: puntuar capturas de pantalla de interfaces de chat con IA (UI/UX) en una sola pasada forward, emitiendo juicios calibrados sobre calidad de diseno, legibilidad, contraste, ergonomia tactil y disposicion limpia, ademas de una etiqueta binaria de "listo para produccion" (`ship_ready`).

El problema que resuelve es el de la evaluacion automatica y objetiva de interfaces conversacionales: en lugar de revision manual, el modelo recibe una captura y un conjunto de preguntas estructuradas (tipo `noul`, `choice` o `score`) y devuelve probabilidades calibradas. La version 2 corrige los sesgos de la v1 (dataset desbalanceado 69% FAIL y curva ordinal comprimida) mediante un split 50/50 PASS/FAIL y calibracion gaussiana de las etiquetas, mejorando la separacion pass/fail en 3,1x y reduciendo el MAE de `design_quality` un 30,8%.

Es relevante ahora porque demuestra un caso de uso muy concreto de modelos multimodales pequenos (4B) ajustados con LoRA para tareas de evaluacion visual con calibracion probabilistica (Brier score, ECE), desplegables en una unica GPU de 8 GB con cuantizacion INT8 y latencia de 260 ms por captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5) con adaptador PEFT LoRA |
| Parametros totales | 4B (modelo base); adaptador LoRA: 64,9M entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (usado en benchmarks); bfloat16 en pesos base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `OmniJev/OneJev1.6-4B`, un modelo multimodal image-text-to-text construido sobre la arquitectura Qwen3.5 con torre de vision congelada y `lm_head` tambien congelado durante el ajuste. El LoRA usa `r=32`, `alpha=64` y `dropout=0.05` sobre 248 proyecciones del bloque de lenguaje, con 64,9M parametros entrenables exportados en `bfloat16` (124 MB). La funcion de perdida es la readout loss oficial de OneJev (Cross-Entropy + 1,0 * Brier) calculada en el token final sobre los slots de `qev-labels-v2`.

El entrenamiento uso 1.344 filas de decision balanceadas al 50% PASS / 50% FAIL, construidas a partir de 177 capturas reales de aplicaciones de chat con IA publicas, combinando pantallas limpias y hilos multi-turno activos con defectos CSS introducidos en el DOM en vivo. Se aplico aumentacion por permutacion aleatoria del orden de opciones por fila y epoca para eliminar sesgo de slot, junto con formato JSON compacto e indentado mezclado. El schedule fue de 3 epocas en A100 con `lr=8e-5`, decaimiento coseno y batch size 16; la epoca 3 dio el mejor Brier INT8 en vivo (0,1898), MAE de `design_quality` (0,5858) y separacion pass/fail (+0,6957).

## Capacidades

- Evaluacion visual de capturas de pantalla de interfaces de chat con IA en una sola pasada forward.
- Puntuacion calibrada de calidad de diseno en escala ordinal 0-4 (`design_quality`).
- Juicio binario de preparacion para produccion (`ship_ready`) con probabilidad calibrada.
- Deteccion de defecto primario en cinco categorias (`primary_defect`, tipo `choice`).
- Evaluacion de legibilidad y contraste (`legible_contrast`).
- Evaluacion de disposicion limpia (`clean_layout`).
- Evaluacion de ergonomia tactil (`touch_ergonomics`).
- Evaluacion de tipografia legible (`readable_typography`).
- Soporte de multiples preguntas en una sola peticion con prefijo compartido (`/v1/systemone`).
- Procesamiento de imagenes en base64 mediante `media` con tipo `image`.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking o razonamiento explicito: no disponible.

## Casos de uso

- Auditoria automatica de UI en CI/CD: integrar el adaptador en un pipeline que capture pantallas de la aplicacion de chat en cada build y consulte los gates `ship_ready`, `primary_defect` y `design_quality` para bloquear despliegues con defectos visuales bloqueantes.
- Control de calidad de releases de producto: ejecutar el modelo sobre un conjunto de capturas de referencia antes de publicar una version, comparando la media de `ship_ready` con la linea base historica para detectar regresiones de diseno.
- Revision de contraste y accesibilidad: usar el gate `legible_contrast` (que alcanza 100% de accuracy y Brier 0,0000 en el holdout) como verificacion automatica de cumplimiento de contraste en textos y elementos interactivos.
- Evaluacion comparativa de variantes de diseno: generar multiples propuestas de una misma pantalla y puntuar cada una con `design_quality` y `clean_layout` para seleccionar la de mayor calidad antes de tests con usuarios.
- Deteccion de defectos en hilos multi-turno: analizar capturas de conversaciones activas con markdown, bloques de codigo y paneles de razonamiento, donde la v2 fue entrenada especificamente para reconocer defectos en ese contexto.
- Monitorizacion de calidad en produccion: desplegar el modelo en una GPU de 8 GB con INT8 y 260 ms de latencia por captura para auditar periodicamente capturas reales de la aplicacion y detectar degradaciones visuales.
- Generacion de informes de auditoria UX: combinar las respuestas de los distintos gates en un informe estructurado con probabilidades calibradas, apto para equipos de diseno que necesitan priorizar correcciones.
- Filtrado previo en datasets de entrenamiento: usar el modelo para etiquetar automaticamente capturas de interfaces y descartar aquellas con defectos severos antes de incorporarlas a otros pipelines.

## Benchmarks y rendimiento

Resultados medidos en vivo a traves de Flide en una unica GPU de 8 GB con cuantizacion INT8, latencia mediana de 260 ms por captura de 7 preguntas. El holdout cubre 18 pantallas de produccion no vistas y 126 filas de decision de T3 Chat y la replica de Claude de `assistant-ui`.

| Metrica | Zero-shot OneJev1.6-4B | LoRA v1 | LoRA v2 | v2 vs v1 |
|---|---:|---:|---:|---:|
| Accuracy global | 68,25% | 87,30% | 86,51% | -0,79 pts |
| Brier global | 0,4177 | 0,2071 | 0,1898 | -8,4% |
| ECE global | 0,1139 | 0,1188 | 0,0870 | -26,8% |
| MAE `design_quality` (0-4) | no disponible | 0,8463 | 0,5858 | -30,8% |
| Media `ship_ready` en limpias | no disponible | 0,4085 | 0,9889 | +0,5804 |
| Separacion `ship_ready` limpias vs fallos | no disponible | +0,2277 | +0,6957 | 3,1x |
| `ship_ready` (`noul`) | 50,0% acc / 0,6226 Brier | 72,2% acc / 0,3143 Brier | 77,8% acc / 0,3383 Brier | +5,6 pts acc |
| `legible_contrast` (`noul`) | 100,0% acc / 0,1278 Brier | 100,0% acc / 0,0005 Brier | 100,0% acc / 0,0000 Brier | -100% Brier |
| `clean_layout` (`noul`) | 83,3% acc / 0,3084 Brier | 88,9% acc / 0,1777 Brier | 88,9% acc / 0,1432 Brier | -19,4% Brier |
| `touch_ergonomics` (`noul`) | 83,3% acc / 0,3787 Brier | 88,9% acc / 0,2358 Brier | 88,9% acc / 0,2113 Brier | -10,4% Brier |
| `readable_typography` (`noul`) | 88,9% acc / 0,2318 Brier | 100,0% acc / 0,0290 Brier | 100,0% acc / 0,0024 Brier | -91,7% Brier |
| `primary_defect` (5-way `choice`) | 61,1% acc / 0,5806 Brier | 88,9% acc / 0,3248 Brier | 77,8% acc / 0,3575 Brier | -11,1 pts |
| `design_quality` (0-4 `score`) | 11,1% acc / 0,6740 Brier | 72,2% acc / 0,3674 Brier | 72,2% acc / 0,2761 Brier | -24,9% Brier |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB con cuantizacion INT8, segun la configuracion usada en los benchmarks del autor.
- GPU recomendadas: A100 (usada para entrenamiento); para inferencia, cualquier GPU con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: Flide (`flide serve --model hugonis/chatux-onejev-4b-lora`); fusion local del adaptador con `peft` y `transformers` para servir con pesos pre-fusionados (`hugonis/chatux-onejev-4b`); soporte de `--tp 2` para serving multi-GPU con los pesos fusionados.
- Latencia y throughput: 260 ms de mediana por captura de 7 preguntas en INT8 sobre una GPU de 8 GB; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatUX OneJev 4B LoRA v2 | 4B base + 64,9M LoRA | no disponible | Evaluacion visual de UI/UX de chat | apache-2.0 | Hugging Face |
| OneJev1.6-4B (zero-shot) | 4B | no disponible | Multimodal image-text-to-text generico | no disponible | Hugging Face |
| ChatUX OneJev 4B LoRA v1 | 4B base + LoRA | no disponible | Version previa, mismo enfoque | apache-2.0 | Hugging Face |
| Modelos de VQA genericos (p. ej. Qwen3.5 base) | 4B | no disponible | VQA generico sin calibracion especifica | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo y su base.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador solo evalua capturas de interfaces de chat con IA; no es un modelo generalista.
- Sesgo de dominio: entrenado sobre 177 capturas de aplicaciones publicas de chat con IA; el rendimiento puede degradarse en dominios visuales distintos.
- Holdout pequeno: 18 pantallas y 126 filas de decision, lo que limita la significancia estadistica de las metricas reportadas.
- Regresion en `primary_defect`: la v2 baja de 88,9% a 77,8% de accuracy en la clasificacion de defecto primario respecto a la v1.
- Regresion leve en `ship_ready` (`noul`): Brier empeora de 0,3143 a 0,3383 aunque la accuracy sube.
- Riesgo de alucinacion: como modelo multimodal, puede emitir juicios sobre elementos no presentes en la captura o malinterpretar estados dinamicos.
- Limitaciones de idioma: no se especifican idiomas soportados; el prompt de sistema esta en ingles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base `OmniJev/OneJev1.6-4B` tiene licencia no disponible en la informacion proporcionada, lo que puede condicionar el uso comercial combinado.
- Dependencia de Flide: el formato de readout (`readout.json`) y el endpoint `/v1/systemone` requieren el servidor Flide o una integracion equivalente.
- Calibracion sensible al formato: la augmentacion por permutacion de opciones sugiere que el orden de las preguntas y el formato JSON afectan a la salida.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/hugonis/chatux-onejev-4b-lora
- Pesos pre-fusionados: https://huggingface.co/hugonis/chatux-onejev-4b
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-4B
- Paquete Flide en PyPI: https://pypi.org/project/flide/
