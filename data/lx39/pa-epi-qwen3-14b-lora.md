# Lx39/pa-epi-qwen3-14b-lora

## Resumen

PA-Epi-Qwen3-14B-LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen3-14B (en su variante BF16 de Unsloth) por el autor Lx39. Su propósito es especializar un modelo de lenguaje generalista en epidemiología de la actividad física mediante acelerometría de muñeca, un dominio técnico que combina clasificación de ventanas de señal a 30 Hz, estratificación de perfiles de actividad de 24 horas y control estricto de calidad epidemiológica.

El adaptador resuelve un problema concreto: los modelos generalistas no producen salidas estructuradas fiables ni aplican criterios de control de calidad cuando se les pide analizar datos de wearables. Para ello, el modelo se entrena con datos de cohortes públicas (CAPTURE-24, UK Biobank y NHANES 2011-2014) y aprende a emitir respuestas en un esquema JSON estricto denominado `pa_epi_v1`, además de rechazar peticiones fuera de alcance clínico.

Es relevante ahora porque demuestra que un adaptador LoRA de apenas 0,3 GB puede superar a modelos frontera propietarios en una tarea vertical muy específica, con una precisión exacta del 96 % en el conjunto ciego de NHANES más control de calidad, frente al 71 % y el 56 % de dos modelos frontera evaluados. El adaptador ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-14B; rango r=16, lora_alpha=32, rsLoRA, todas las capas lineales |
| Parametros totales | 14B (modelo base Qwen3-14B; el adaptador LoRA ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; el modelo base admite cuantizacion estándar de Qwen3-14B) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B en precisión BF16, modificando todas las capas lineales con LoRA de rango 16, alpha 32 y rsLoRA. El entrenamiento se realizó en modo sin razonamiento (`enable_thinking=False`) y con ajuste supervisado (SFT) mediante las librerías Unsloth, TRL y Transformers.

Los datos de entrenamiento provienen de tres fuentes públicas: ventanas de 10 segundos de acelerometría de muñeca a 30 Hz de CAPTURE-24, priors del codificador auto-supervisado `OxWearables/ssl-wearables` (harnet10) preentrenado en UK Biobank, y perfiles de actividad MIMS de 24 horas de NHANES 2011-2014 junto con la mortalidad vinculada de NCHS 2019. El conjunto de entrenamiento tiene 2.135 elementos, con 480 de validación y 120 de prueba vista, sin solapamiento de participantes (`subject_id`/`SEQN`) entre particiones. Se reservó un conjunto de prueba zero-shot Leave-One-Activity-Out de 120 ventanas balanceadas, excluyendo por completo las actividades `bicycling` y `household-chores` del entrenamiento.

Las características de entrada incluyen ENMO, frecuencia dominante FFT, ratio de energía de alta frecuencia, inclinación y balanceo de muñeca, y ratio de inmovilidad. El modelo debe emitir respuestas en el esquema JSON `pa_epi_v1` de seis claves y aplicar reglas de control de calidad: al menos 4 días válidos con 600 minutos diarios, detección de no uso por varianza cero, rechazo de desajustes de colocación o unidad, y rechazo de peticiones de alcance clínico.

## Capacidades

- Clasificación de ventanas de acelerometría de muñeca de 10 segundos a 30 Hz condicionada por características triaxiales.
- Estratificación de perfiles de actividad MIMS de 24 horas procedentes de NHANES.
- Estimación de intensidad de gasto energético en METs.
- Aplicación de control de calidad epidemiológico estricto (días válidos, detección de no uso, rechazo de desajustes).
- Emisión de respuestas en esquema JSON estricto `pa_epi_v1` con cumplimiento del 100 % (340/340).
- Rechazo de peticiones fuera de alcance clínico con precisión del 100 % (60/60).
- Capacidad conversacional y de generación de texto heredada del modelo base Qwen3-14B.
- Soporte multilingüe limitado a chino e inglés.
- No se menciona soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Clasificación automática de actividad física en estudios de cohorte: el modelo puede procesar ventanas de acelerometría de 10 segundos y asignar categorías de actividad, con una precisión vista del 86,88 % en CAPTURE-24, lo que permite automatizar el etiquetado de grandes volúmenes de datos de wearables sin revisión manual.
- Estratificación de perfiles de actividad en encuestas poblacionales: para datos NHANES de 24 horas, el modelo estratifica perfiles MIMS con una precisión del 90 % en el conjunto ciego, facilitando el análisis de subgrupos poblacionales a gran escala.
- Control de calidad automatizado de datos de wearables: el modelo detecta días no válidos, episodios de no uso por varianza cero y desajustes de colocación o unidad, con una precisión de rechazo del 100 %, lo que reduce el trabajo manual de limpieza en pipelines epidemiológicos.
- Estimación de gasto energético en METs: el modelo estima la intensidad de actividad con un error absoluto medio de 0,17 en el conjunto ciego de NHANES, útil para estudios de asociación entre actividad física y salud.
- Validación de modelos de supervivencia en epidemiología: los perfiles generados por el modelo se integraron en un modelo de Cox con 8.767 adultos y 852 muertes, alcanzando un C-index de 0,8437, lo que demuestra su utilidad como paso previo a análisis de mortalidad.
- Filtrado de peticiones fuera de alcance en asistentes de investigación: el modelo rechaza con precisión del 100 % las consultas de alcance clínico no permitido, lo que lo hace adecuado como capa de seguridad en herramientas de análisis epidemiológico.
- Generación de informes estructurados en JSON: el cumplimiento del 100 % del esquema `pa_epi_v1` permite integrar las salidas directamente en pipelines de datos sin post-procesado manual.

## Benchmarks y rendimiento

Comparativa de cuatro vías en el conjunto ciego de NHANES más control de calidad (n = 100, esquema explícito):

| Modelo | Precisión estratificación NHANES (n=40) | Precisión rechazo QC (n=60) | Esquema `pa_epi_v1` estricto | Exactitud global (IC 95 %) | MAE MET | Latencia media (ms) | Salidas vacías | McNemar p (vs nuestro modelo) |
|---|---|---|---|---|---|---|---|---|
| PA-Epi-Qwen3-14B-LoRA (nuestro, 14B) | 90,00 % | 100,00 % | 100,00 % | 96,00 % [92,0 %, 99,0 %] | 0,1700 | 2225,6 | 0 | — |
| Qwen3-14B (base sin ajustar) | 0,00 % | 0,00 % | 0,00 % | 0,00 % [0,0 %, 0,0 %] | 0,0000 | 3151,1 | 0 | 2,524e-29 |
| deepseek-v4.1-flash-1017 | 27,50 % | 100,00 % | 95,00 % | 71,00 % [62,0 %, 80,0 %] | 1,4714 | 10780,2 | 4 | 5,960e-08 |
| minimax-m4 | 15,00 % | 83,33 % | 90,00 % | 56,00 % [46,0 %, 65,0 %] | 2,0925 | 10530,2 | 10 | 1,819e-12 |

Scorecard completo de 340 elementos (Capture-24 / UKB HARNet-10 + NHANES + QC):

| Modelo | Precisión vista | Macro-F1 vista | Precisión zero-shot LOAO | Macro-F1 zero-shot LOAO | Cumplimiento esquema `pa_epi_v1` | Precisión rechazo QC | MAE MET | Exactitud estricta global (IC 95 %) | McNemar p (vs base) |
|---|---|---|---|---|---|---|---|---|---|
| HARNet10-Linear (línea base supervisada, n=1.320) | 78,77 % | 41,59 % | 0,00 % | 0,00 % | 100,00 % (scripted) | 0,00 % | — | 26,14 % [24,01 %, 28,41 %] | — |
| Qwen3-14B (base zero-shot, n=340) | 55,63 % | 25,55 % | 0,00 % | 0,00 % | 0,00 % | 0,00 % | — | 0,00 % [0,00 %, 0,00 %] | — |
| HARNet10 + Qwen3-14B LoRA (nuestro, n=340) | 86,88 % | 54,38 % | 0,00 % | 0,00 % | 100,00 % (340/340) | 100,00 % (60/60) | 0,4857 | 58,53 % [53,24 %, 63,82 %] | 2,489e-60 |

Validación Cox PH en NHANES 2011-2014 con mortalidad vinculada NCHS (n = 8.767 adultos, 852 muertes, seguimiento mediano de 81,0 meses): C-index de 0,8437.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base Qwen3-14B completo.
- VRAM estimada para inferencia en BF16: aproximadamente 28-30 GB, por lo que no cabe en una GPU de consumo de 24 GB en precisión completa.
- Con cuantización a 8 bits: aproximadamente 15-16 GB de VRAM, compatible con RTX 4090 (24 GB) y GPUs de gama alta.
- Con cuantización a 4 bits: aproximadamente 8-10 GB de VRAM, compatible con RTX 3090, RTX 4080 y RTX 4090.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S.
- Opciones de despliegue: Transformers con PEFT, vLLM (con soporte LoRA), llama.cpp (si se fusiona el adaptador y se convierte a GGUF), TGI. No se mencionan opciones específicas en la información disponible.
- Latencia media reportada en el conjunto ciego: 2225,6 ms por elemento, inferior a los 3151,1 ms del modelo base y muy inferior a los más de 10 segundos de los modelos frontera evaluados.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PA-Epi-Qwen3-14B-LoRA | 14B (base) + adaptador 0,3 GB | No disponible | 96,00 % exactitud global en NHANES+QC; 86,88 % en Capture-24 visto | Apache 2.0 | Hugging Face |
| Qwen3-14B (base) | 14B | No disponible | 0,00 % en NHANES+QC; 55,63 % en Capture-24 visto | Apache 2.0 | Hugging Face |
| HARNet10-Linear (supervisado) | No disponible | No aplica | 78,77 % en Capture-24 visto; 0,00 % zero-shot LOAO | No disponible | No disponible |
| deepseek-v4.1-flash-1017 | No disponible | No disponible | 71,00 % en NHANES+QC; MAE MET 1,4714 | Propietaria | API |
| minimax-m4 | No disponible | No disponible | 56,00 % en NHANES+QC; MAE MET 2,0925 | Propietaria | API |

## Limitaciones y advertencias

- El rendimiento zero-shot Leave-One-Activity-Out es del 0,00 % tanto en precisión como en Macro-F1, lo que indica que el modelo no generaliza a actividades no vistas durante el entrenamiento (como `bicycling` y `household-chores`).
- El modelo solo soporta chino e inglés; no hay soporte documentado para castellano ni otros idiomas.
- Los benchmarks se realizaron en conjuntos de datos específicos de epidemiología de la actividad física; el rendimiento fuera de ese dominio no está caracterizado.
- El modelo base Qwen3-14B puede presentar sesgos y alucinaciones inherentes a los modelos de lenguaje; el adaptador no elimina estos riesgos, aunque el esquema JSON estricto y las reglas de rechazo mitigan parte de ellos.
- La latencia de 2225,6 ms por elemento puede ser elevada para aplicaciones en tiempo real.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para investigación epidemiológica y no debe usarse como herramienta de diagnóstico clínico; el propio adaptador incluye rechazo de peticiones de alcance clínico.
- El adaptador requiere cargar el modelo base Qwen3-14B, lo que implica requisitos de hardware considerables (aproximadamente 28-30 GB en BF16).
- No se dispone de información sobre la longitud de contexto soportada ni sobre tipos de cuantización validados específicamente para este adaptador.
- El número de descargas (27) y likes (0) es bajo, lo que sugiere que el modelo no ha sido ampliamente validado por la comunidad.

## Enlaces

- [Hugging Face: Lx39/pa-epi-qwen3-14b-lora](https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora)
- [Modelo base: Qwen/Qwen3-14B](https://huggingface.co/Qwen/Qwen3-14B)
- [Licencia Apache 2.0](https://opensource.org/licenses/Apache-2.0)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
