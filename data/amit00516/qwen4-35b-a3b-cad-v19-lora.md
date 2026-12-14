# amit00516/qwen4-35b-a3b-cad-v19-lora

## Resumen

`amit00516/qwen4-35b-a3b-cad-v19-lora` es un adaptador LoRA de 6,89 MB entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B` (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos) por Amit Mishra y Kinan Mahdi. Su especialidad es la generación de piezas paramétricas en CadQuery, la edición de geometría STEP y las preguntas y respuestas sobre diseño para fabricación (DFM). Todos los scripts de entrenamiento se ejecutaron en OpenCASCADE y se filtraron contra comprobaciones de B-Rep estanca y malla fina antes de incorporarse al conjunto de datos.

El adaptador se publica en formato GGUF y está pensado para inferencia completamente offline mediante `llama.cpp`, tanto en Apple Silicon (64 GB de memoria unificada con cuantización `UD-Q4_K_XL`) como en GPU de escritorio o portátil con 8 GB o más de VRAM y descarga de los expertos MoE a CPU. La relevancia actual reside en que demuestra que un adaptador de menos de 7 MB puede llevar a un modelo generalista de 35B a competir con modelos cerrados de frontera en tareas de CAD programático, con resultados publicados en cinco benchmarks específicos del dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base MoE (Qwen/Qwen4-35B-A3B); la arquitectura interna del base no se detalla en la información disponible |
| Parametros totales | 35B en el modelo base; el adaptador LoRA ocupa 6,89 MB (6,6 MiB) |
| Parametros activos | 3B (MoE del modelo base) |
| Longitud de contexto | No disponible en la model card; el ejemplo de lanzamiento usa `--ctx-size 24576` |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; el base se recomienda en `UD-Q4_K_XL` o `UD-IQ2_XXS` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); pesos base GGUF desde `unsloth/Qwen4-35B-A3B-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo acoplado al modelo base `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos. El adaptador se entrenó específicamente para tres tareas: generación de piezas paramétricas en CadQuery, edición de geometría STEP y respuesta a preguntas sobre DFM (diseño para fabricación). Cada script de entrenamiento se ejecutó en OpenCASCADE y se filtró con comprobaciones de B-Rep estanca y de malla fina antes de incluirlo, lo que garantiza que los datos de entrenamiento corresponden a geometría válida y ejecutable.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del conjunto de datos ni si se aplicaron técnicas de RLHF o DPO. El adaptador se distribuye como un único fichero GGUF de 6,89 MB y requiere el modelo base cuantizado más el fichero `mmproj-BF16.gguf` para el soporte multimodal del base.

## Capacidades

- Generación de código CadQuery para piezas paramétricas a partir de descripciones en lenguaje natural.
- Edición de geometría STEP existente (benchmark STEP-Edit-20).
- Preguntas y respuestas sobre diseño para fabricación (DFM), incluidas tolerancias y comprobaciones de características.
- Razonamiento multi-paso con reparación de trazas de error (`+1-REP`) en tareas de CAD.
- Ejecución de scripts en OpenCASCADE con validación de B-Rep estanca y malla fina.
- Soporte multimodal heredado del modelo base mediante `mmproj-BF16.gguf` (no se detallan las capacidades concretas del adaptador en visión).
- Inferencia completamente offline con `llama.cpp` (`llama-server`).
- Modo de razonamiento configurable (`reasoning_effort=low` recomendado en los ejemplos).

## Casos de uso

- Generación automática de piezas paramétricas: el adaptador produce scripts CadQuery ejecutables a partir de una descripción textual; en `drwahl/cadqueryeval` alcanza un 72,0% de aprobados estrictos con un 96,0% de scripts ejecutables, lo que lo hace adecuado para prototipado rápido de componentes.
- Edición de geometría STEP en pipelines de ingeniería: con un 70,0% de acierto a `k=1` y un 90,0% con reparación `+1-REP` en STEP-Edit-20, puede integrarse en flujos de modificación de piezas existentes sin intervención manual.
- Asistencia en diseño para fabricación: el benchmark DFM-10 lo evalúa con 10/10 aciertos en comprobaciones de tolerancias y características, por lo que sirve como copiloto para revisar si una pieza cumple requisitos de fabricación.
- Automatización de pruebas de CAD en CI: al ejecutarse offline con `llama.cpp` y generar scripts validados contra B-Rep estanca, puede incorporarse a pipelines que verifiquen la validez geométrica de piezas generadas.
- Agente CAD multi-paso: el harness `cadgenbench-multiagent-v4-harness` y la reparación de trazas (`+1-REP`) permiten construir agentes que iteran sobre errores de ejecución hasta obtener geometría válida.
- Despliegue en estaciones de trabajo sin conexión: con 8 GB o más de VRAM y descarga de expertos MoE a CPU, o en Apple Silicon con 64 GB de memoria unificada, es viable en entornos con requisitos de confidencialidad que impiden usar servicios en la nube.
- Evaluación comparativa de modelos CAD: los resultados publicados en CADGenBench (0,2917 global, 91,4% válidos) permiten usarlo como referencia local frente a modelos cerrados como Claude Sonnet 4.6 (0,2830) o Claude Opus 4.6 (0,3092).

## Benchmarks y rendimiento

| Benchmark | Split / ajuste | Resultado clave | Notas |
|---|---|---|---|
| CADGenBench (n=81, evaluación en servidor) | Modelo local offline + `cad_tool.py` (0% nube) | 0,2917 global (91,4% válidos, 74/81) | Edición 0,3948, generación 0,2244. Por delante de Claude Sonnet 4.6 (0,2830, 84,0% válidos) y Qwen3-VL 235B (0,1677); 0,0175 por detrás de Claude Opus 4.6 (0,3092, 88,9% válidos) |
| drwahl/cadqueryeval (n=25) | k=1 greedy, `--reasoning-effort low` | 72,0% (18/25) aprobados estrictos | 96,0% ejecutables, 92,0% estancos, latencia mediana 6,76 s |
| STEP-Edit-20 (n=20) | Comprobación de malla de 0,015625 mm | 70,0% (14/20) a k=1 / 90,0% (18/20) con `+1-REP` | 100,0% estancos, 0/20 salidas dispersas en stdout |
| CADTestBench (n=200, 3.037 tests) | Reparación de trazas `+1-REP` | 53,5% (107/200) pieza completa / 84,2% tests unitarios | 96,5% ejecutables, latencia mediana 5,39 s |
| DFM-10 (n=10) | `max_tokens=4096` | 10/10 | Comprobaciones de tolerancias y características de diseño para fabricación |

Todas las tareas de evaluación se excluyeron del conjunto de entrenamiento mediante filtrado automático de fugas.

## Requisitos de hardware

- VRAM estimada para el modelo base cuantizado en `UD-Q4_K_XL` con descarga de expertos MoE a CPU: 8 GB o más de VRAM en GPU de escritorio o portátil.
- Apple Silicon: 64 GB de memoria unificada con `UD-Q4_K_XL` para inferencia completamente offline.
- Configuraciones con RAM limitada: cuantización `UD-IQ2_XXS` del modelo base.
- El adaptador LoRA en sí ocupa solo 6,89 MB, por lo que el requisito dominante es el modelo base y el fichero `mmproj-BF16.gguf`.
- Despliegue: `llama.cpp` mediante `llama-server` con `--lora`, `--mmproj`, `-ngl 99`, `--ctx-size 24576` y `--jinja`; se recomienda `reasoning_effort=low`.
- Latencia mediana observada: 6,76 s en `drwahl/cadqueryeval` y 5,39 s en CADTestBench.
- No se detallan GPU concretas recomendadas (A100, H100, RTX 4090) ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CADGenBench (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-cad-v19-lora (este) | 35B totales / 3B activos (base MoE) + LoRA 6,89 MB | No disponible (ejemplo con 24.576) | 0,2917 (91,4% válidos) | Apache 2.0 | Hugging Face, GGUF |
| Claude Sonnet 4.6 | No disponible | No disponible | 0,2830 (84,0% válidos) | Propietaria | Servicio en la nube |
| Claude Opus 4.6 | No disponible | No disponible | 0,3092 (88,9% válidos) | Propietaria | Servicio en la nube |
| Qwen3-VL 235B | 235B (según denominación) | No disponible | 0,1677 | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador está especializado en CAD (CadQuery, STEP, DFM); su rendimiento fuera de ese dominio no está evaluado y probablemente sea inferior al del modelo base sin adaptar.
- Riesgo de alucinación en la generación de scripts CadQuery: aunque el 96,0% son ejecutables en `drwahl/cadqueryeval`, solo el 72,0% aprueban estrictamente contra la verdad de referencia.
- En CADTestBench, solo el 53,5% de las piezas completas se generan correctamente, aunque el 84,2% de los tests unitarios pasan; conviene validar la geometría resultante en producción.
- El adaptador requiere descargar el modelo base cuantizado y `mmproj-BF16.gguf` por separado; no es un modelo autocontenido.
- No se especifican los idiomas soportados ni sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `Qwen/Qwen4-35B-A3B` y de los pesos cuantizados de `unsloth/Qwen4-35B-A3B-GGUF`.
- El contexto máximo real del adaptador no está documentado; el ejemplo de lanzamiento usa 24.576 tokens, pero no se confirma que sea el límite.
- El recuento de parámetros del adaptador no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amit00516/qwen4-35b-a3b-cad-v19-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos cuantizados del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Harness de verificación: https://huggingface.co/amit00516/cadgenbench-multiagent-v4-harness
