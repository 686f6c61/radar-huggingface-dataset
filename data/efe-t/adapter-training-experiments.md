# efe-T/adapter-training-experiments

## Resumen

`efe-T/adapter-training-experiments` no es un modelo generativo en sentido estricto, sino un archivo de experimentos de investigacion sobre adaptadores PEFT aplicados a la ruta de texto de Qwen3.5 en sus variantes de 4B y 9B parametros. El repositorio lo mantiene el usuario efe-T y contiene documentacion teorica, scripts reproducibles y resultados numericos, pero no incluye pesos del modelo base ni del adaptador entrenado. Su interes es metodologico: analiza si un adaptador de bajo rango colocado en la ultima capa `MLP down_proj` puede preservar las decisiones de clasificacion del modelo original con un coste de parametros reducido.

El trabajo se organiza en varias fases etiquetadas P1 a P9. La fase P1 establece un resultado teorico: para preservar el orden completo de las etiquetas con K clases fijas y etiqueta de un solo token, basta con un rango maximo de K-1 en la actualizacion lineal situada antes de la ultima RMSNorm. Las fases posteriores (P4, P5-P9) contrastan ese resultado con entrenamientos reales de CPT y SFT, comparandolo con LoRA estandar y con variantes como LoRA+ y actualizaciones directas.

Es relevante ahora porque aborda un problema practico de la comunidad PEFT: cuanto rango necesita realmente un adaptador para no degradar las decisiones del modelo base, y como medir esa degradacion de forma controlada. Los resultados son preliminares, no han pasado revision por pares y el propio autor advierte que no sostiene equivalencia en produccion ni superioridad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA y variantes) sobre la ruta de texto de Qwen3.5-4B y Qwen3.5-9B; capa objetivo `MLP down_proj` final |
| Parametros totales | No disponible (el repositorio no publica pesos; los modelos base son de 4B y 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona control de redondeo BF16 en los experimentos, no cuantizacion de despliegue) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no contiene pesos; solo scripts Python y resultados JSON/PDF) |

## Arquitectura y entrenamiento

El objeto de estudio es la ultima capa `MLP down_proj` de la ruta de texto de Qwen3.5. Sobre ella se aplican adaptadores de bajo rango con rango r=8 y r=5 en distintas fases, comparados contra LoRA estandar, LoRA+ y una actualizacion directa del multiplicador de salida. El marco teorico de P1 demuestra que, bajo supuestos de capa comun, posicion comun y normalizacion positiva comun, actualizar con U(CD) en lugar de D preserva todas las decisiones de clasificacion en aritmetica exacta, siendo CU la matriz identidad y C la matriz de salida centrada de las etiquetas.

Los entrenamientos cubren CPT (continued pre-training) y SFT con mascara en las respuestas del asistente, sobre tareas de clasificacion AG News (4 clases) y Emotion (6 clases), con 32 ejemplos de entrenamiento por clase y 3 semillas. En P5-P9 se estudia el cambio de direccion durante el entrenamiento: calcular nuevas direcciones en el paso 16 a partir de los gradientes actuales redujo la perdida en 0,01072 nat de media frente a reutilizar direcciones antiguas en muestras de test separadas, aunque el criterio principal de mejora en las cuatro condiciones no se cumplio en SFT de 4B. El control de conflictos por paso solo modifico 1 de 384 actualizaciones. Los experimentos principales se ejecutaron en NVIDIA L4 via Google Colab CLI.

## Capacidades

- No es un modelo desplegable: el repositorio no contiene pesos ni pipeline de inferencia.
- Aporta un marco teorico para calcular el rango minimo necesario en adaptadores de la capa final para preservar decisiones de clasificacion.
- Incluye scripts ejecutables de geometria, extraccion de caracteristicas, entrenamiento, SVD y permutacion, control de BF16, verificacion numerica y auditoria de datos.
- Proporciona resultados de clasificacion y de divergencia KL frente al modelo base en dos tareas y dos tamanos.
- Documenta metodos de comparacion de compresiones de adaptadores (Euclidea, Fisher media, Fisher condicional).
- No soporta tool calling, agentes, vision ni audio: el alcance es exclusivamente investigacion PEFT sobre texto.

## Casos de uso

- Investigacion en PEFT: usar el marco de P1 para dimensionar el rango de un adaptador en la capa final y evitar degradar la distribucion de salida del modelo base.
- Validacion de compresiones de adaptadores: emplear los scripts de SVD y permutacion para medir cuantas decisiones de clasificacion cambian al comprimir un adaptador entrenado.
- Reproduccion de experimentos: seguir `reproduce.md`, `p4-reproduce.md` y `p9-replay.md` para replicar los entrenamientos en L4 o hardware equivalente.
- Auditoria de metodologia: reutilizar `audit.py` y los registros de `results/` como plantilla para documentar experimentos con protocolo preregistrado.
- Estudio de olvido catastrofico: usar las metricas KL sobre WikiText para evaluar cuanto se desvia un adaptador del modelo base tras el ajuste.
- Docencia y formacion: los PDF y los ficheros `theory.md`, `literature.md` y `causal_theory.md` sirven como material para explicar algebra de adaptadores de bajo rango.

## Benchmarks y rendimiento

Resultados de clasificacion (precision de test en porcentaje, media de 3 semillas, 32 ejemplos por clase):

| Modelo y tarea | r8 % | LoRA+ % | Directo % | KL Euclidea | KL Fisher media | KL Fisher condicional |
|---|---:|---:|---:|---:|---:|---:|
| 4B AG News | 81,42 | 80,56 | 81,25 | 1,274 | 0,346 | 0,343 |
| 4B Emotion | 45,00 | 47,69 | 49,17 | 0,112 | 0,0469 | 0,0485 |
| 9B AG News | 83,07 | 83,42 | 82,99 | 0,406 | 0,298 | 0,317 |
| 9B Emotion | 46,39 | 49,35 | 51,02 | 0,0127 | 0,0104 | 0,0103 |

Otros datos reportados: en 12 entrenamientos cortos de P4 el menor error de test correspondio a LoRA estandar en las cuatro combinaciones. La compresion previa de rango 5 cambio la primera preferencia en el vocabulario completo en 1.387 de 6.164 posiciones. En la comparacion FP32 con 8.928 repeticiones no hubo cambios de decision; en el control BF16 mas estrecho aparecieron 7 diferencias en 1.488 comparaciones. La diferencia media entre Fisher condicional y Euclidea fue de -0,2715 nat, con intervalo del 95 % de [-0,3380, -0,2095].

## Requisitos de hardware

- No hay pesos publicados, por lo que no procede estimacion de VRAM para inferencia del adaptador.
- Los entrenamientos principales se ejecutaron en una NVIDIA L4 mediante Google Colab CLI; una L4 dispone de 24 GB de VRAM.
- Los modelos base Qwen3.5-4B y Qwen3.5-9B requeririan, en BF16, aproximadamente 8 GB y 18 GB de VRAM respectivamente solo para pesos, sin contar estados de optimizador ni activaciones.
- Para reproducir los scripts de analisis (SVD, verificacion numerica, auditoria) basta CPU; los entrenamientos requieren GPU.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, al no existir artefacto de inferencia.

## Comparativa con modelos similares

| Repositorio | Tipo | Pesos incluidos | Licencia | Enfoque |
|---|---|---|---|---|
| efe-T/adapter-training-experiments | Archivo de experimentos PEFT sobre Qwen3.5 | No | No disponible | Teoria y medicion de rango en la capa final |
| Adaptadores LoRA publicados en Hugging Face | Adaptadores entrenados | Si (safetensors) | Variable | Ajuste de tarea sobre un modelo base |
| Repositorios de investigacion PEFT (por ejemplo, implementaciones de referencia de LoRA) | Codigo y scripts | No | Variable | Implementacion de metodos de bajo rango |

No se dispone de datos comparativos de rendimiento con alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, datos de texto ni credenciales; no puede usarse para inferencia directa.
- Los resultados no han pasado revision por pares y el autor no reclama equivalencia en produccion ni superioridad general.
- El resultado teorico de P1 depende de supuestos estrictos: capa comun, posicion comun y normalizacion positiva comun.
- Los entrenamientos son de una sola semilla en P4 y de tres semillas en P1, con volumen de datos reducido (32 ejemplos por clase), lo que limita la generalizacion.
- La metrica KL no mide directamente olvido general ni perdida de conocimiento.
- El criterio principal de mejora en P5-P9 no se cumplio en SFT de 4B; el efecto observado en CPT requiere nueva verificacion.
- No se especifican licencia ni condiciones de uso comercial; debe consultarse al autor antes de cualquier reutilizacion.
- El idioma de la documentacion es turco, lo que puede dificultar la revision a lectores no familiarizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/efe-T/adapter-training-experiments
- Informe cientifico P1-P3 (PDF): https://huggingface.co/efe-T/adapter-training-experiments/resolve/main/output/pdf/adapter-training-p1-p3.pdf
- Articulo P5-P9 (PDF): https://huggingface.co/efe-T/adapter-training-experiments/resolve/main/output/pdf/adapter-training-p5-p9.pdf
- Demostraciones teoricas: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/theory.md
- Revision de literatura y codigo: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/literature.md
- Guia de reproduccion: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/reproduce.md
- Registro de cambios: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/log.md
- Resultados P5-P9: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/P5-P9-results.md
- Teoria P5: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/p5-theory.md
- Repeticion P9: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/p9-replay.md
- Manifiesto de direcciones: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/directions-manifest.json
- Resultados P4: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/P4-results.md
- Teoria causal: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/causal_theory.md
- Guia de ejecucion P4: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/p4-reproduce.md
- Resumen P4 (JSON): https://huggingface.co/efe-T/adapter-training-experiments/blob/main/results/p4-summary.json
- Protocolo principal: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/protocol.md
- P2: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/p2.md
- P3: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/p3.md
- Directorio de resultados: https://huggingface.co/efe-T/adapter-training-experiments/tree/main/results
- Analisis principal: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/results/summary.json
- Comparaciones secundarias: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/results/secondary.json
- Medidas de recursos: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/results/resources.json
- Pruebas algebraicas: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/results/algebra.json
- Codigo de geometria: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/geometry.py
- Extraccion de caracteristicas: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/extract.py
- Entrenamiento: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/fit.py
- Controles SVD y permutacion: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/controls.py
- Seguimiento: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/follow.py
- Precision BF16: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/precision.py
- Verificacion numerica: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/verify.py
- Auditoria de datos: https://huggingface.co/efe-T/adapter-training-experiments/blob/main/audit.py
