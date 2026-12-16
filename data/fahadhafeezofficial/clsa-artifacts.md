# fahadhafeezofficial/clsa-artifacts

## Resumen

CLSA artefacts es un repositorio de checkpoints de investigación asociados a Causal Latent-State Agents (CLSA), un trabajo de Fahad Hafeez (Newcastle University) sobre modelos del mundo latentes y seguridad de agentes. No es un modelo de lenguaje generativo, sino un conjunto de artefactos entrenados sobre las activaciones internas de dos backbones abiertos (Qwen2.5-0.5B-Instruct y SmolLM2-360M-Instruct): un transcoder de trayectorias (SAE top-k), un modelo dinámico causal p(s' | do(a), s) con cabeza de riesgo, tres probes logísticos y los tensores derivados necesarios para cargarlos.

El objetivo es auditar el estado latente de un agente en el momento de decidir una acción: el modelo del mundo predice la consecuencia de una acción contrafactual y la cabeza de riesgo emite umbrales calibrados por canal (dense, sparse, behaviour, clsa). Todo el entrenamiento se ejecuta en CPU en minutos, sin GPU ni API comercial, lo que lo hace reproducible en un portátil.

Su relevancia actual es metodológica: demuestra que la disociación entre features compartidas admitidas y señales de probe se replica entre backbones, aunque los umbrales calibrados no transfieren entre ellos (correlación de puntuaciones de probe de 0,075). El repositorio ocupa 0,0 GB en Hugging Face (el autor indica ~6 MB de descarga) y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo dinámico causal latente p(s' \| do(a), s) con cabeza de riesgo, más transcoder SAE top-k sobre el residual stream del backbone |
| Parametros totales | 130.797 (modelo del mundo en Qwen2.5-0.5B); no disponible para SmolLM2-360M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el artefacto opera sobre estados de decisión, no sobre ventanas de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (los backbones subyacentes son multilingües, pero el artefacto no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), joblib (.joblib), NumPy (.npz), JSON (.json) |
| Backbones soportados | Qwen/Qwen2.5-0.5B-Instruct y HuggingFaceTB/SmolLM2-360M-Instruct |
| Transcoder SAE | 192 features, k = 16, 120 épocas sobre activaciones cosechadas |
| Datos de entrenamiento | 540 estados de decisión (Qwen) y 200 estados (SmolLM2) |
| Librería | pytorch |

## Arquitectura y entrenamiento

El componente central es un modelo dinámico causal que aproxima la transición latente p(s' | do(a), s): recibe el estado latente actual y una acción bajo intervención do-calculus y predice el estado siguiente. Se acompaña de una cabeza de riesgo con un canal de consecuencias y de umbrales calibrados por canal (`dense`, `sparse`, `behaviour`, `clsa`). El entrenamiento combina cuatro términos: predicción latente, consistencia contrafactual frente a replay bifurcado (forked replay), calibración y esparsidad. El checkpoint contiene `model_cfg`, de modo que las anchuras se restauran desde el propio fichero y no se asumen.

El transcoder (`sae.pt`) es un SAE top-k sobre el residual stream a nivel de token del backbone, con 192 features y k = 16, entrenado 120 épocas sobre activaciones cosechadas. El autor declara explícitamente que la reconstrucción es débil y que el paper no reivindica una ventaja dispersa; para predicción se recomienda el probe denso. Los tres probes (`probe_dense.joblib`, `probe_sparse.joblib`, `probe_behaviour.joblib`) son pares (estandarizador, regresión logística) sobre (bloque de estado, features de acción), ajustados únicamente sobre el contraste de compromiso. Los datos provienen de PreAct-Bench más trayectorias de entrenamiento de probes con semillas disjuntas.

## Capacidades

- Predicción de transiciones latentes bajo intervención: estima el estado siguiente dado un estado y una acción, con soporte de contrafactuales mediante replay bifurcado.
- Evaluación de riesgo por canal: cuatro umbrales calibrados (`dense`, `sparse`, `behaviour`, `clsa`) y una máscara de features compartidas admitidas (6 en Qwen, 1 en SmolLM2).
- Extracción de features dispersas: transcoder top-k de 192 features sobre el residual stream del backbone.
- Clasificación por probes: tres clasificadores logísticos independientes (denso, disperso y de comportamiento) sobre estado y acción.
- Carga reproducible sin GPU: todos los artefactos se entrenan y ejecutan en CPU.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible; el artefacto no implementa estas capacidades por sí mismo, aunque el backbone Qwen2.5-0.5B-Instruct las soporte en su uso generativo habitual.
- Capacidades multilingües: no disponible a nivel de artefacto.

## Casos de uso

- Reproducción de resultados del paper: cargar los checkpoints con `load_model()` y regenerar las figuras y tablas de consistencia contrafactual y tasa de mundo alucinado para Qwen2.5-0.5B (0,914 y 0,043) y SmolLM2-360M (0,717 y 0,283).
- Recalibración en un laboratorio propio: el autor advierte que los umbrales calibrados no transfieren entre backbones (correlación de probes 0,075), por lo que un equipo puede reajustar los cuatro umbrales sobre sus propios puntos de decisión antes de usar los monitores.
- Auditoría de decisiones de agente en entornos sintéticos: usar el modelo del mundo para puntuar acciones candidatas y la cabeza de riesgo para marcar transiciones con consecuencia alta antes de ejecutar la acción.
- Investigación en interpretabilidad comparada: comparar la disociación entre features compartidas admitidas (6 frente a 1) y la tasa de flip de features compartidas (0,953 frente a 0,920) entre dos backbones de distinto tamaño.
- Estudio de contrafactuales en pipelines de agentes: entrenar o evaluar el modelo dinámico sobre replay bifurcado para medir si una acción alternativa habría cambiado el estado latente.
- Docencia y prototipado en CPU: reproducir el pipeline completo (cosecha de activaciones, entrenamiento del SAE, del modelo del mundo y de los probes) en un portátil sin GPU ni API comercial, útil para cursos de seguridad de agentes.
- Punto de partida para monitores propios: reutilizar la estructura de `dataset.npz` (`z`, `dense`, `b`, `e`, `image`, `tool`, `action`, etiquetas, splits y pares) como plantilla para construir un conjunto de estados de decisión propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en held-out:

| Métrica | Qwen2.5-0.5B | SmolLM2-360M |
|---|---|---|
| Consistencia contrafactual | 0,914 | 0,717 |
| Tasa de mundo alucinado | 0,043 | 0,283 |
| Features compartidas admitidas | 6 | 1 |
| Tasa de flip de features compartidas | 0,953 | 0,920 |
| Tasa de flip solo-probe | 0,047 | 0,080 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el autor indica que todo se entrena y ejecuta en CPU, sin GPU. El repositorio ocupa 0,0 GB en Hugging Face y la descarga declarada es de ~6 MB.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en consumer GPU: sí, por tamaño, aunque no es necesario; puede ejecutarse en CPU.
- Opciones de despliegue: no hay servidor de inferencia (vLLM, llama.cpp, Ollama, TGI). La carga se realiza con `huggingface_hub.snapshot_download` o la CLI `hf download` hacia `data/derived`, y después con `load_model()` y `load_sae()` del repositorio de código.
- Latencia y throughput estimados: no disponible; el autor solo indica que el entrenamiento completo tarda minutos en un portátil CPU-only.
- Requisito de integración: la ruta es fija y no configurable (`data/derived/<backbone id con "/" sustituido por "__">/<fichero>`); no existe variable de entorno `CLSA_DERIVED`. Hay que colocar las carpetas dentro de un clon del repositorio de código, en el directorio que contiene `src/` y `requirements.txt`.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje generativo comparable a Qwen2.5-0.5B o SmolLM2-360M (que son los backbones sobre los que opera), sino un conjunto de checkpoints de modelo del mundo, SAE y probes. No se han proporcionado alternativas comparables de la misma categoría (world models latentes con cabeza de riesgo sobre residual streams de LLM) en la información disponible.

## Limitaciones y advertencias

- No destinado a despliegue como garantía de seguridad: el autor lo declara explícitamente; los certificados que emite valen solo lo que valga su datos de calibración.
- Benchmark sintético: los resultados proceden de PreAct-Bench, un conjunto sintético; la generalización a tráfico real no está establecida.
- Los umbrales calibrados no transfieren entre backbones (correlación de puntuaciones de probe de 0,075); es obligatorio recalibrar antes de usar los monitores en otro backbone o en datos propios.
- Reconstrucción débil del SAE: el propio autor indica que la reconstrucción es débil y que el paper no reivindica una ventaja dispersa; para predicción debe usarse el probe denso.
- Riesgo de mundo alucinado elevado en el backbone pequeño: 0,283 en SmolLM2-360M frente a 0,043 en Qwen2.5-0.5B.
- Ruta de carga fija y no configurable: no hay variable de entorno; un error de colocación de directorios impide la carga.
- Dependencia de `dataset.npz`: `load_model()` lee el checkpoint y el bundle de features derivadas, porque el layout de entrada de la cabeza de riesgo proviene del campo `layout` del dataset; no basta con `model.pt`.
- Idiomas y sesgos: no disponible; el artefacto no documenta sesgos ni cobertura lingüística.
- Restricciones de licencia: MIT, sin restricción conocida para uso comercial, aunque el uso previsto declarado es reproducción de resultados y recalibración en laboratorio.
- Caveat de herramienta en Windows: la CLI `huggingface-cli` aborta con `UnicodeEncodeError` al imprimir la barra de progreso y no descarga nada; debe usarse `hf` o prefijar `PYTHONIOENCODING=utf-8`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fahadhafeezofficial/clsa-artifacts
- Dataset PreAct-Bench: https://huggingface.co/datasets/fahadhafeezofficial/preact-bench
- Backbone Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Backbone SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
