# larsbackup/WA-JEPA_ckpts_and_exp

## Resumen

WA-JEPA_ckpts_and_exp es un repositorio de artefactos de entrenamiento y evaluación del proyecto WA-JEPA, un modelo de mundo (world model) para conducción autónoma construido sobre V-JEPA 2.1 ViT-L/16. No se trata de un modelo listo para inferencia directa, sino de un contenedor de checkpoints intermedios, configuraciones de ejecución y resultados de evaluaciones en bucle cerrado generados durante la fase 1 de preentrenamiento sobre vídeo de nuPlan.

El repositorio lo publica el usuario larsbackup y ocupa 19,2 GB. Contiene los pesos del paso de preentrenamiento en cuatro cámaras con 4 fotogramas de historial y 8 de futuro, además de los resultados textuales de las evaluaciones HUGSIM. La arquitectura subyacente es un JEPA (Joint Embedding Predictive Architecture) multivista con predicción causal del futuro, derivado de V-JEPA 2.1 ViT-L/16 destilado de ViT-G a 384 píxeles.

Su relevancia es acotada pero específica: sirve como referencia reproducible para investigadores que trabajen en modelos de mundo para conducción autónoma y quieran inspeccionar configuraciones, estados de optimizador y métricas de evaluación en bucle cerrado. No es un modelo para uso en producción ni para tareas de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA multivista con predicción causal del futuro, basada en V-JEPA 2.1 ViT-L/16 (destilado de ViT-G, 384 px) |
| Parametros totales | no disponible (el checkpoint base V-JEPA 2.1 ViT-L/16 pesa 5.151.198.524 B; el checkpoint de fase 2 de WA-JEPA, 1.575.763.741 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de 4 fotogramas de historial y 8 de futuro en 4 cámaras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión/vídeo, no lingüístico) |
| Licencia | other (el autor remite a las licencias de nuPlan, V-JEPA 2.1 y HUGSIM; el checkpoint WA-JEPA público es Apache-2.0) |
| Formato de pesos | PyTorch (`model_state_dict.pt`, `state.pt`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

WA-JEPA es un modelo de mundo basado en JEPA que predice representaciones latentes del futuro en lugar de píxeles. La variante aquí publicada, `causal_future_jepa_mv_nuplan_video`, es multivista (4 cámaras) y causal, y se apoya en el backbone V-JEPA 2.1 ViT-L/16 destilado de ViT-G a resolución 384. La configuración de la fase 1 usa escenas de 512 y flujo de 512, con 12 capas y 4 fotogramas de historial más 8 de futuro.

El entrenamiento se realizó sobre vídeo de nuPlan. Se lanzaron siete ejecuciones el 13 de septiembre de 2026, pero solo la identificada como `2026_09_13_07_08_54` llegó a guardar checkpoints (pasos 225, 450, 675, 900, 1575 y último). Cada checkpoint incluye `model_state_dict.pt` (2,7 GiB) y `state.pt` (0,86 GiB con optimizador, planificador, paso y configuración). No se documentan en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO, algo esperable al no ser un modelo lingüístico.

## Capacidades

- Predicción causal del futuro en representación latente a partir de observaciones multivista (4 cámaras).
- Modelado de mundo para entornos de conducción: dinámica de escena, movimiento de agentes y evolución temporal a corto plazo (8 fotogramas de futuro).
- Evaluación en bucle cerrado mediante HUGSIM, con resultados por escena en json, txt, log, csv y md.
- No soporta generación de texto, código, matemáticas ni tool calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingües.
- No dispone de modo thinking, visión estática, audio ni funciones de asistente.

## Casos de uso

- Investigación en modelos de mundo para conducción autónoma: el repositorio permite reproducir la fase 1 de preentrenamiento sobre nuPlan y comparar configuraciones entre las siete ejecuciones registradas.
- Análisis de dinámica multivista: útil para estudiar cómo un JEPA causal integra información de cuatro cámaras y predice 8 fotogramas futuros en espacio latente.
- Reproducción de evaluaciones en bucle cerrado: los resultados de HUGSIM en `hugsim_outputs_small/` permiten contrastar métricas por escena sin necesidad de re-renderizar los 77 GiB de escenas originales.
- Desarrollo de planificadores basados en representaciones latentes: el checkpoint de fase 1 puede servir como inicialización para etapas posteriores (la fase 2 pública de WA-JEPA está en AFARI-Research/WA-JEPA).
- Auditoría de configuraciones de entrenamiento: los `state.pt` conservan optimizador, planificador, paso y configuración, lo que facilita estudiar recetas de entrenamiento a gran escala en A100.
- Docencia y formación en arquitecturas JEPA: el paquete incluye logs, manifiesto con sha256 y estructura clara para explicar pipelines de preentrenamiento en visión.
- Verificación de integridad de artefactos: `MANIFEST.tsv` con tamaños y sha256 permite validar descargas y comparar con los checkpoints base públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye únicamente resultados textuales de evaluaciones HUGSIM por escena, sin tabla agregada de métricas ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el `model_state_dict.pt` de cada paso pesa 2,7 GiB y el `state.pt` 0,86 GiB, por lo que la inferencia en fp32 requeriría del orden de 6-8 GB de VRAM solo para pesos, más activaciones de vídeo multivista.
- GPU recomendadas: el log de entrenamiento corresponde a nodos A100; para evaluación en bucle cerrado con HUGSIM se recomienda A100 o H100 por el coste de renderizado.
- Cabe en GPU de consumo: probablemente sí para inferencia del checkpoint aislado en una RTX 4090 (24 GB), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato es PyTorch puro y requiere cargar `model_state_dict.pt` con código del proyecto WA-JEPA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WA-JEPA_ckpts_and_exp | no disponible (checkpoint 2,7 GiB) | 4 cámaras, 4 hist. + 8 futuro | Modelo de mundo para conducción | other | Hugging Face (larsbackup) |
| AFARI-Research/WA-JEPA | no disponible (checkpoint 1,57 GB) | no disponible | Modelo de mundo para conducción (fase 2) | Apache-2.0 | Hugging Face |
| facebookresearch/vjepa2 (V-JEPA 2.1 ViT-L/16) | ~5,15 GB de pesos | no disponible | Modelo de visión autosupervisado | no disponible en la información | Hugging Face / Meta |

## Limitaciones y advertencias

- No es un modelo listo para producción: son checkpoints de una fase de preentrenamiento, sin pipeline de inferencia empaquetado.
- Requiere datos de nuPlan y el checkpoint V-JEPA 2.1 para poder ejecutarse; las rutas en las configuraciones apuntan a la máquina original y deben editarse.
- La licencia es "other" y el autor remite explícitamente a las licencias de nuPlan (términos no comerciales), V-JEPA 2.1 y HUGSIM; el uso comercial queda sujeto a verificar cada una.
- Solo una de las siete ejecuciones guardó checkpoints, por lo que la cobertura experimental es parcial.
- Los archivos de texto fueron anonimizados con marcadores (`<WS>`, `<path>`, `<host>`, `<user>`, `<group>`, `<ip>`); las rutas originales no están disponibles públicamente.
- No se incluyen las escenas renderizadas de HUGSIM (unos 77 GiB en .ply, .pkl, .mp4, .jpg, .npz), solo los resultados textuales.
- No hay información sobre sesgos, alucinación o comportamiento en dominios distintos de nuPlan; al ser un modelo de mundo visual, estos riesgos se traducen en predicciones de dinámica inexactas fuera de la distribución de entrenamiento.
- No se documentan limitaciones idiomáticas porque el modelo no procesa lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/WA-JEPA_ckpts_and_exp
- Modelo WA-JEPA público (fase 2, Apache-2.0): https://huggingface.co/AFARI-Research/WA-JEPA
- V-JEPA 2.1 de Meta: https://github.com/facebookresearch/vjepa2
- Checkpoint base V-JEPA 2.1 ViT-L/16 (nombre en hub `vjepa2_1_vit_large_384`): disponible en el repositorio de Meta indicado arriba
- nuPlan (dataset de conducción autónoma): no se proporciona URL en la información disponible
- HUGSIM (evaluación en bucle cerrado): no se proporciona URL en la información disponible
