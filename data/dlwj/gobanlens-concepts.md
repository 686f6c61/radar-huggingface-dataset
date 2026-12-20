# dlwj/gobanlens-concepts

## Resumen

GobanLens v5 Neural Concept Manifold es un modelo compacto de sonda espacial estratégica para el juego del Go (weiqi), desarrollado por el usuario dlwj y publicado en Hugging Face bajo licencia MIT. El modelo predice seis mapas de calor de conceptos estratégicos de Go fundamentados en KataGo, directamente a partir de las entradas estándar de KataGo V7 (`bin_inputs` de forma `[B,22,H,W]` y `global_inputs` de forma `[B,19]`), generando una salida `[B,6,H,W]`.

Su relevancia radica en que funciona con dimensiones dinámicas `(B, H, W)`, lo que permite aplicarlo a tableros de 9×9, 13×13 y 19×19 sin reentrenamiento, y se distribuye en formato ONNX (FP16 e INT8) pensado para ejecución en navegador mediante ONNX Runtime Web. El modelo es extremadamente ligero: el artefacto FP16 ocupa 3,278 MB y el INT8 apenas 1,676 MB, lo que lo hace adecuado para aplicaciones web interactivas de análisis e interpretabilidad de partidas.

No se trata de un modelo de lenguaje, sino de una red neuronal de visión espacial especializada en interpretabilidad de conceptos de Go, con métricas publicadas sobre 900 posiciones no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal espacial compacta (sonda de conceptos) con entradas binarias y globales de KataGo V7; dimensiones dinámicas `(B, H, W)` |
| Parametros totales | no disponible (el nombre del artefacto sugiere configuración `b10c96`, no confirmado como recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo espacial sobre tablero, no secuencial) |
| Tipos de cuantizacion | FP16 (por defecto) e INT8 (compacto) |
| Idiomas soportados | no aplica (modelo de visión espacial para Go) |
| Licencia | MIT |
| Formato de pesos | ONNX (`ir_version=9`) |

## Arquitectura y entrenamiento

El modelo es una sonda espacial de conceptos que toma las entradas de KataGo V7 —`bin_inputs [B,22,H,W]` y `global_inputs [B,19]`— y produce seis mapas de calor `[B,6,H,W]` correspondientes a los conceptos `aji_hotspot`, `thickness_influence`, `overconcentration`, `sabaki_vital`, `cutting_weakness` y `moyo_boundary`. La arquitectura soporta dimensiones dinámicas de tablero `(B, H, W)`, lo que le permite operar sobre 9×9, 13×13 y 19×19 con el mismo artefacto.

El nombre del archivo (`concept_manifold_b10c96`) sugiere una configuración interna de bloques y canales, aunque no se detalla en la información disponible. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Los conceptos están "fundamentados en KataGo", lo que implica que las etiquetas de supervisión derivan del análisis de KataGo. Se ofrecen dos artefactos con verificación de fidelidad frente al modelo original: el FP16 con coseno de logits ORT de 1,0 y el INT8 con coseno de 0,999897.

## Capacidades

- Predicción de seis mapas de calor de conceptos estratégicos de Go: `aji_hotspot`, `thickness_influence`, `overconcentration`, `sabaki_vital`, `cutting_weakness` y `moyo_boundary`.
- Soporte de tableros de 9×9, 13×13 y 19×19 mediante dimensiones dinámicas `(B, H, W)`.
- Procesamiento por lotes (`B`) de posiciones simultáneas.
- Consumo directo de las entradas de KataGo V7 (`bin_inputs` de 22 canales y `global_inputs` de 19 valores).
- Ejecución en navegador mediante ONNX Runtime Web.
- Cuantización INT8 con fidelidad casi idéntica al FP16 (coseno de logits de 0,999897).
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Análisis interactivo en navegador: integrar el artefacto ONNX con ONNX Runtime Web para mostrar al usuario mapas de calor de conceptos estratégicos sobre el tablero en tiempo real, aprovechando su tamaño reducido (1,676 MB en INT8) y las dimensiones dinámicas.
- Herramientas de interpretabilidad para entrenadores de Go: visualizar dónde se concentran puntos calientes de aji, debilidades de corte o influencia de grosor para explicar decisiones estratégicas a estudiantes.
- Revisión de partidas en plataformas web: superponer los seis mapas de conceptos sobre posiciones concretas de una partida para señalar errores de sobreconcentración o zonas vitales de sabaki.
- Investigación sobre conceptos en Go: usar las salidas como variables cuantitativas para estudiar la evolución de conceptos estratégicos a lo largo de una partida o comparar estilos de juego.
- Detección de debilidades tácticas: emplear `cutting_weakness` y `sabaki_vital` para señalar grupos vulnerables antes de que se materialice la táctica, como apoyo a un motor de análisis.
- Aplicaciones educativas ligeras: desplegar la sonda en entornos con recursos limitados (móvil o web) donde no es viable ejecutar un motor completo de análisis.
- Generación de etiquetas de conceptos a escala: procesar lotes de posiciones (`B`) para anotar datasets de Go con mapas de conceptos derivados de KataGo.

## Benchmarks y rendimiento

Métricas sobre 900 posiciones no vistas en tableros de 9×9, 13×13 y 19×19:

| Concepto | AUROC (held-out) | Spearman global | MAE | Coseno |
|---|---:|---:|---:|---:|
| `aji_hotspot` | 0,9158 | 0,7939 | 0,1033 | 0,8362 |
| `thickness_influence` | 0,9586 | 0,8341 | 0,1041 | 0,9234 |
| `overconcentration` | 0,9931 | 0,2968 | 0,0062 | 0,7238 |
| `sabaki_vital` | 0,9868 | 0,2002 | 0,0084 | 0,6521 |
| `cutting_weakness` | 0,9952 | 0,1959 | 0,0070 | 0,7339 |
| `moyo_boundary` | 0,9612 | 0,6295 | 0,0260 | 0,7444 |

Agregados: AUROC medio de 0,9684 (AUROC mínimo de 0,9158), Spearman medio de 0,4917 y MAE medio de 0,0425.

Fidelidad de cuantización frente al modelo original (coseno de logits ORT): FP16 = 1,0; INT8 = 0,999897.

## Requisitos de hardware

- VRAM estimada: mínima; los artefactos ocupan 3,278 MB (FP16) y 1,676 MB (INT8), por lo que la inferencia cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU, GPU integrada o cualquier acelerador compatible con ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (por ejemplo, RTX 4090 o modelos inferiores) y también en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Este artefacto es una sonda de conceptos específica para Go basada en KataGo, por lo que no existen alternativas directas documentadas en la ficha.

## Limitaciones y advertencias

- Modelo especializado en Go: no es un modelo de lenguaje ni tiene capacidades de generación de texto, razonamiento general o multilingüismo.
- La calidad de las salidas depende de la fidelidad de las entradas de KataGo V7; se requiere preprocesar correctamente `bin_inputs` y `global_inputs`.
- El Spearman global es bajo en varios conceptos (`sabaki_vital` 0,2002, `cutting_weakness` 0,1959, `overconcentration` 0,2968), lo que indica que la correlación de orden global es débil aunque el AUROC sea alto.
- El MAE es mayor en `aji_hotspot` (0,1033) y `thickness_influence` (0,1041) que en el resto de conceptos.
- La cuantización INT8 introduce una pérdida mínima de fidelidad (coseno 0,999897), pero conviene validarla en el caso de uso concreto.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia.
- No se documentan sesgos del modelo ni el proceso de entrenamiento (datos, tokens, ajuste), por lo que no es posible evaluar riesgos de sesgo en las etiquetas derivadas de KataGo.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-concepts
- Artefacto FP16: `concept_manifold_b10c96_fp16.onnx` (SHA-256 `aa036722e89bf9fbd82cc0a100014b820c60177540263cbf9da02731b110b14f`)
- Artefacto INT8: `concept_manifold_b10c96_int8.onnx` (SHA-256 `cb688539c2b50aea00f5250b800e08dc94db6c97ed6dbdcd4cb1b04fbb1976dc`)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
