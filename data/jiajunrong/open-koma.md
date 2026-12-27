# JiajunRong/open-koma

## Resumen

open-koma es un harness de código abierto para generación de vídeo local orientado a anime, publicado por JiajunRong en Hugging Face y desarrollado en el repositorio GitHub `jjjjjjjjnnjnn/open-koma`. No se distribuye como un modelo de pesos tradicional: el repositorio de Hugging Face contiene 0 bytes de pesos y únicamente incluye código fuente, esquemas, plantillas originales CC0 y pruebas offline. Su propuesta es un flujo "wish-to-video" y "video design" que orquesta modelos externos de generación de vídeo en GPUs de 8 GB de VRAM.

El proyecto se organiza alrededor de un grafo de planos en Python puro (stdlib), contratos de Video Design en 6 etapas, un servidor MCP con 8 herramientas y críticos "fail-closed" que validan la salida antes de aceptarla. La versión documentada es la v0.6.0-alpha (etiqueta v0.6.0a0), con 711 pruebas de CPU en verde y una puntuación de critico AWE de 0.0 según la model card.

Es relevante porque aborda un hueco concreto: la generación de vídeo estilizado (anime) en hardware de consumo, con control de calidad automatizado y sin coste de API. La licencia Apache-2.0 y la ausencia de pesos empaquetados facilitan la auditoría y la integración en pipelines propios, aunque el usuario debe aportar los modelos de difusión subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal único: harness de orquestación (grafo de planos en Python puro, contratos de Video Design en 6 etapas, servidor MCP de 8 herramientas) sobre modelos externos de text-to-video |
| Parametros totales | No disponible (0 bytes de pesos en el repositorio) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de los modelos externos que se conecten) |
| Idiomas soportados | English, Chinese, German, Japanese (en, zh, de, ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: el repositorio contiene código, esquemas, plantillas CC0 y pruebas; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

open-koma no es un transformer entrenado, sino un harness de ingeniería. Su núcleo es un grafo de planos ("shot graph") implementado solo con la biblioteca estándar de Python, sobre el que se aplican contratos declarativos de Video Design divididos en 6 etapas. Los módulos de la versión v3 (`koma_h3/v3/`) mantienen cero importaciones pesadas a nivel superior (numpy, torch, cv2, PIL, scipy, onnxruntime, insightface), de modo que las validaciones y el preflight pueden ejecutarse en entornos sin GPU ni dependencias de visión.

La v0.6.0a0 retira las 30 fachadas de compatibilidad heredadas y reconecta `koma_h3/`, `scripts/` y `tests/` a módulos canónicos, reduciendo el código heredado de 51.180 a 49.645 líneas. El script `scripts/wish.py` se unifica por defecto en la ruta v3 (`ModeAFunnelRunner` y `rehearse_shot_graph_pacing`), con la opción `--legacy` para el comportamiento anterior y un modo `--apache-only` que restringe la ejecución a modelos compatibles con Apache-2.0. No se documenta entrenamiento propio, número de tokens, ni etapas de RLHF o DPO.

Las innovaciones técnicas destacadas son los críticos anti-slop y de consistencia (`anti_slop_gates.py`, `consistency_gates.py`, `cadence_and_seam.py`), que detectan defectos como el frenado de cola (`last_1s / peak_1s < 0.55`), el desbordamiento de rejilla `17k+5`, la ratio de contorno negro puro (`<= 0.035`), la cadencia "on twos" y el salto de nitidez en las uniones entre planos. El pack de regresión `koma-bench` valida 6 clases de defecto con 6 controles limpios, con resultado `caught=6/6`, `false_rejects=0` y `AWE=0.0`.

## Capacidades

- Generación de vídeo a partir de texto en estilo anime mediante orquestación de modelos externos ("wish-to-video") y diseño de vídeo por planos.
- Grafo de planos declarativo en Python puro, ejecutable sin dependencias pesadas para el preflight y la validación.
- Contratos de Video Design en 6 etapas con presets declarativos (`yofukashi_night_v1` y `daily_comedy_cel_v1`), cargables mediante `VideoDesignCapsule.from_dict()` sin pesos, fotogramas ni fuentes.
- Servidor MCP con 8 herramientas, lo que permite conectar el harness a agentes y clientes compatibles con Model Context Protocol.
- Críticos fail-closed que rechazan resultados defectuosos en lugar de devolverlos con aviso.
- Validación de cadencia "on twos", coherencia de eje (regla de los 180 grados), segmentación de morphs compuestos y auditoría de anclaje de keyframes.
- Utilidades de ensamblaje y acabado: recorte de clips con `trim_frames_numpy()`, escalas de tiempo `lcm(48000, fps)`, constructores FFmpeg en modo dry-run por defecto (`-protocol_whitelist file,pipe`, `-bf 0`, concatenación numérica con `-c copy`) y filtros de nitidez sin halo.
- Compilación a ComfyUI como opción de despliegue documentada.
- Soporte multilingüe declarado: inglés, chino, alemán y japonés.

## Casos de uso

- Generación de cortos anime en hardware de consumo: el preset `yofukashi_night_v1` y las tablas de VRAM verificadas para una RTX 5060 (sm_120, 8 GB) permiten producir clips de 1280x720 a 12 fps con cadencia "on twos" partiendo de menos de 8 GB de VRAM.
- Control de calidad automatizado en pipelines de vídeo: los críticos fail-closed detectan frenado de cola, halos de contorno o saltos de nitidez en las uniones, y pueden bloquear la publicación de un plano defectuoso antes de llegar al render final.
- Integración en CI/CD: `scripts/open_koma_qa.py` con las opciones `--graph`, `--capsule`, `--preset`, `--apache-only` y `--json` devuelve código 0 o 1, lo que permite usarlo como puerta de calidad en repositorios que versionen guiones gráficos o presets.
- Dirección de arte asistida por agentes: el servidor MCP de 8 herramientas expone el grafo de planos y los contratos de diseño a un agente que planifica secuencias por etapas, reutilizando los presets de comedia cel y escena nocturna.
- Auditoría de licencias en producción: el modo `--apache-only` restringe el pipeline a modelos con licencia Apache-2.0, útil para equipos que necesitan trazabilidad legal del stack de generación.
- Ensamblaje con NLE: el módulo `nle_jianying.py` respeta `trim_in_frames` y `trim_out_frames` con fallbacks de recorte de cabeza y cola, lo que facilita preparar clips listos para edición en Jianying/CapCut.
- Validación sin GPU: con 711 pruebas de CPU y cero importaciones pesadas en los módulos v3, el equipo puede ejecutar validaciones de contrato y preflight en máquinas sin aceleradora antes de consumir tiempo de GPU.
- Reproducción de estilos concretos: los dos presets declarativos incluyen metadatos de ensayo de ritmo a coste cero y opciones del compilador de ComfyUI, lo que permite comparar configuraciones sin renderizar.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Pruebas de CPU (`CPU tests`) | 711/711 PASS | Indicado en la model card |
| Critico AWE | 0.0 | Valor declarado en la model card |
| Pack de regresión `koma-bench` (defectos) | caught=6/6 | 6 clases: `360_rim_halo`, `sleeve_bleed`, `on_2s_vs_stutter`, `axis_180_flip`, `tail_braking_freeze`, `critic_s07_hallucination` |
| `koma-bench` falsos rechazos | false_rejects=0 | Sobre 6 controles limpios |
| Dependencia de InsightFace | Cero | Indicado como "Zero InsightFace" |

No se han publicado resultados de benchmarks cuantitativos de generación de vídeo (FVD, CLIP score u otros) en la información disponible.

## Requisitos de hardware

- VRAM objetivo declarada por el proyecto: 8 GB, con tablas verificadas para una RTX 5060 (arquitectura `sm_120`, 8 GB) y para una L4 de Google Colab (22 GB).
- Ejemplo de salida documentado: 4 planos a 1280x720 y 12 fps en cadencia "on twos", sobremuestreados desde Real-CUGAN 4K.
- El harness en sí (grafo de planos, críticos, preflight) requiere únicamente Python y la biblioteca estándar; numpy, torch, cv2, PIL, scipy, onnxruntime e insightface no se importan a nivel superior en los módulos v3.
- El consumo real de VRAM depende de los modelos de text-to-video y de superresolución que se conecten, no del repositorio de open-koma.
- Opciones de despliegue: scripts de línea de comandos (`scripts/wish.py`), compilador de opciones para ComfyUI, servidor MCP de 8 herramientas y validadores JSON para CI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Pesos incluidos | Contexto | Licencia | Despliegue en 8 GB |
|---|---|---|---|---|---|
| open-koma | Harness de orquestación text-to-video | No (0 bytes) | No aplica | Apache-2.0 | Sí, objetivo declarado |
| Modelos text-to-video open weight de alta capacidad | Modelo de difusión | Sí | No aplica | Variable | Requiere cuantización o GPU de mayor VRAM |
| Otros harnesses de generación de vídeo | Orquestación | Habitualmente no | No aplica | Variable | Depende del backend |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa frente a alternativas concretas; los modelos comparables no están identificados en la model card.

## Limitaciones y advertencias

- El repositorio no incluye pesos: no es un modelo autónomo y no produce vídeo por sí mismo sin modelos de generación externos.
- Las etiquetas de la model card incluyen una referencia a `wan22*` bajo el control `--apache-only`; conviene verificar la licencia exacta de cualquier modelo de vídeo acoplado antes de usarlo en producción.
- La versión publicada es v0.6.0-alpha (etiqueta v0.6.0a0): es software en fase temprana, con cambios de API y retirada reciente de 30 fachadas de compatibilidad.
- El proyecto tiene 0 descargas y 2 likes en Hugging Face en el momento de la consulta, lo que indica una validación comunitaria muy escasa.
- Los críticos son heurísticos (umbrales como `last_1s / peak_1s < 0.55`, ratio de contorno negro `<= 0.035`, desviación de escala `|fg-bg| >= 0.045`) y pueden no cubrir defectos fuera de las 6 clases probadas.
- El límite de 8 GB de VRAM aplica al flujo documentado con presets concretos; otros estilos, resoluciones o modelos base pueden excederlo.
- No hay benchmark objetivo de calidad visual publicado, por lo que las afirmaciones de calidad se basan en pruebas de regresión y críticos propios del autor.
- La model card cita expresamente la ausencia de InsightFace; cualquier flujo que dependa de ese paquete queda fuera del alcance documentado.

## Enlaces

- Hugging Face: https://huggingface.co/JiajunRong/open-koma
- Repositorio de código: https://github.com/jjjjjjjjnnjnn/open-koma
- Release v0.6.0-alpha: https://github.com/jjjjjjjjnnjnn/open-koma/releases/tag/v0.6.0-alpha
- Licencia: https://github.com/jjjjjjjjnnjnn/open-koma/blob/main/LICENSE
- Licencias de terceros: https://github.com/jjjjjjjjnnjnn/open-koma/blob/main/THIRD_PARTY_LICENSES.md
