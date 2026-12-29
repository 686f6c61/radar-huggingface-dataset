# Derekshiii/PocketRUA-2B

## Resumen

PocketRUA-2B es un checkpoint de un agente robotico (Robot-Use Agent, RUA) de 2.213.241.664 parametros, obtenido por ajuste fino de `Qwen/Qwen3.5-2B` mediande un pipeline en dos etapas (SFT de razonamiento-accion y RL con GRPO). Lo desarrolla Derekshiii y resuelve el problema de controlar un robot manipulador mediante un bucle de "codigo como accion" y percepcion 3D (`rua_harness`, derivado de Fast-RUA), en lugar de generar directamente comandos continuos.

Es relevante porque demuestra que un VLM pequeno de 2B puede alcanzar resultados competitivos en tareas de manipulacion estandarizadas (LIBERO) entrenandose en hardware de consumo (2 x RTX 4090 de 48 GiB) y publicando trazas y estados de replay completos para auditoria. El modelo es de tipo imagen-texto-a-texto (`Qwen3_5ForConditionalGeneration`), se distribuye en bf16 con formato safetensors y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), vision-language model |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa subconjuntos de hasta 32.768 tokens y un tope de 65.536 tokens totales en RL |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` en bf16 y conserva su arquitectura de VLM condicional (`Qwen3_5ForConditionalGeneration`) con el codificador de vision congelado durante el ajuste fino. El entrenamiento sigue un pipeline de dos etapas con el framework PocketRUA:

- **Etapa 1 (SFT de accion-razonamiento):** ajuste sobre el subconjunto de hasta 32.768 tokens de `Fast-RUA-SFT-Action-Reasoning`, con un esquema de optimizador fresco en dos fases (LR de 1e-5 a 4e-6), `enable_thinking=False` y entropia cruzada solo sobre turnos del asistente.
- **Etapa 2 (RL anti-olvido con balanceo por suite):** RL con GRPO sobre los estados de entrenamiento `trial_id 0-39`, con contexto estrictamente `append_only`, `suite_min_share=0.15`, KL de baja varianza con beta=0.001 y LR coseno de 2.5e-6 a 5e-7. La segunda mitad del entrenamiento (pasos 30-50) impone un tope duro de 65.536 tokens totales.

El agente opera en un bucle de herramienta nativa sin modo de razonamiento explicito (`enable_thinking=false`), emitiendo llamadas a herramientas para percibir la escena (SAM3 y representacion 3D) y ejecutar acciones como codigo.

## Capacidades

- Comprension de imagen y texto para escenas de manipulacion robotica (entrada `image-text-to-text`).
- Generacion de codigo como accion dentro de un bucle de agente multi-paso (hasta una media de 10,61 turnos por episodio en evaluacion).
- Llamada a herramientas nativa (tool calling / function calling) sin fallos de parseo en la evaluacion reportada (0 fallos de parseo en 780 episodios).
- Razonamiento multi-paso con historial estrictamente acumulativo (`append_only`).
- Percepcion 3D integrada mediante el arnes `rua_harness` (SAM3 para segmentacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: resolver tareas de las suites Spatial, Object, Goal y Long usando el bucle `rua_harness`; el modelo esta disenado y validado especificamente para este entorno.
- Agente de "codigo como accion" en entornos MuJoCo: generar y ejecutar acciones codificadas, con estados de replay publicados para reproducir cada episodio y auditar fallos.
- Evaluacion reproducible de agentes robot: el dataset de evaluacion incluye 2.000 episodios con trazas, imagenes y estados de MuJoCo, util para comparar variantes o configuraciones de arnes.
- Prototipado de robtica de bajo coste: al caber en 2 x RTX 4090 (48 GiB) y con 2,2B parametros, permite iterar en I+D sin clústeres grandes.
- Investigacion en RL para agentes: la receta GRPO con KL de baja varianza y balanceo por suite sirve como linea base reproducible para estudiar olvido catastrofico y estabilidad del entrenamiento.
- Integracion en pipelines de evaluacion automatica de percepcion + accion: el modelo consume observaciones y emite llamadas a herramientas dentro de un bucle nativo, apto para arneses de prueba de extremo a extremo.

## Benchmarks y rendimiento

Resultados publicados por el autor en LIBERO (4 suites x 10 tareas x 50 estados iniciales, 2.000 episodios):

| Split | Media | Spatial | Object | Goal | Long |
|---|---:|---:|---:|---:|---:|
| Completo 2.000 (trials 0-49) | 77,0% (1540/2000) | 90,4% (452/500) | 88,0% (440/500) | 81,8% (409/500) | 47,8% (239/500) |
| Held-out 400 (trials 40-49) | 76,0% (304/400) | 89,0% (89/100) | 86,0% (86/100) | 82,0% (82/100) | 47,0% (47/100) |

Resultados en LIBERO-PRO (16 suites, 780 episodios, `trial_id 45-49`, sin fuga de datos):

| Overall (780) | Swap (200) | Object (195) | Lan (200) | Task (185) | Tok. gen. medios/ep. | Turnos medios/ep. | Fallos de parseo |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 73,08% (570/780) | 67,50% (135/200) | 71,28% (139/195) | 80,00% (160/200) | 73,51% (136/185) | 1.183,16 | 10,61 | 0 |

La validacion se realizo con el `check.py` de `Littleor/RUA-Leaderboards` y una auditoria completa de replay en MuJoCo sobre CPU (2.000/2.000 inicios correctos, 0 fallos espurios, 0 discrepancias sin explicar).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 4,4 GB solo para pesos, mas activaciones y contexto; en cuantizacion de 8 bits o 4 bits (no publicada por el autor) cabria holgadamente en GPUs de consumo de 8-12 GB.
- GPU recomendadas: el entrenamiento se realizo en 2 x RTX 4090 (48 GiB en total), lo que indica que el ajuste fino cabe en GPUs de consumo de gama alta; para inferencia con el arnes completo (SAM3 + MuJoCo) se recomienda al menos una RTX 4090 o A100/H100 para lotes grandes.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090/4090 en bf16 y en RTX 3060/4060 con cuantizacion.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo de `transformers` con `Qwen3_5ForConditionalGeneration` puede servirse con vLLM o TGI y convertirse a GGUF via llama.cpp/Ollama, aunque el bucle de herramientas del arnes requiere integracion propia.
- Latencia y throughput: no disponibles; solo se reporta una media de 1.183,16 tokens generados y 10,61 turnos por episodio en LIBERO-PRO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketRUA-2B | 2,21B | no disponible | 77,0% (2.000 ep.) / 73,08% (LIBERO-PRO, 780 ep.) | Apache-2.0 | HF + ModelScope |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no evaluado en LIBERO (es modelo base general) | no disponible | HF |
| Fast-RUA (referencia) | no disponible | no disponible | no disponible en la informacion | no disponible | GitHub robterax/Fast-RUA |

La comparacion directa con Fast-RUA u otros agentes roboticos no esta disponible en la informacion proporcionada; la model card lo cita como origen del arnes, no como resultado comparable publicado aqui.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en la suite Long de LIBERO (47,8% completo, 47,0% held-out) frente al resto de suites (81-90%).
- Entrenado especificamente en entornos LIBERO; la transferencia a robots fisicos o escenarios fuera de estas suites no esta verificada.
- El modelo requiere el arnes `rua_harness` con SAM3 y MuJoCo; no es usable como VLM generico sin esa integracion.
- Contexto maximo no especificado en la model card; el probado en RL esta limitado a 65.536 tokens totales.
- Sesgos idiomaticos y multilingues no documentados; los datos de entrenamiento son mayoritariamente de razonamiento-accion en entornos simulados.
- Riesgo de alucinacion en la planificacion cuando el historial crece mas alla de lo visto en entrenamiento (ya que el contexto se mantiene `append_only` sin resumen).
- Licencia Apache-2.0 permite uso comercial, pero las dependencias del arnes (SAM3 de Meta y modelos base de Qwen) tienen sus propias condiciones que deben revisarse.
- El modelo usa etiquetas think de forma desactivada (`enable_thinking=false`); forzar su activacion cambia el comportamiento respecto al entrenamiento.
- Repositorio con solo 25 descargas y 0 likes en el momento de la consulta; comunidad limitada y sin soporte mas alla del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Derekshiii/PocketRUA-2B
- Modelo en ModelScope: https://www.modelscope.cn/models/derekShi/PocketRUA-2B
- Repositorio de codigo: https://github.com/derekshiii/PocketRUA
- Dataset de evaluacion LIBERO (2.000 episodios): https://huggingface.co/datasets/Derekshiii/pocketrua-2b-libero-eval-results
- Paper Fast-RUA: https://arxiv.org/abs/2612.06021
- Repositorio Fast-RUA: https://github.com/roboterax/Fast-RUA
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
