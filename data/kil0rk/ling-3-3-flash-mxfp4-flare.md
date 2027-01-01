# kil0rk/Ling-3.3-flash-mxfp4-FLARE

## Resumen

Ling-3.3-flash-mxfp4-FLARE es un empaquetado de núcleos de ejecución ("runtime cores") firmados para la librería FLARE que permiten servir el modelo multimodal `inclusionAI/Ling-3.3-flash-mxfp4` (revisión `c2e02f51c399ed6bca641dc784f7b7ea19f12217`) con decodificación especulativa DSpark y entrada de imagen y vídeo. El ID corresponde a un perfil de despliegue publicado por el usuario `kil0rk`, no a un modelo entrenado desde cero: los pesos base son los de `inclusionAI/Ling-3.3-flash-mxfp4` y la aportación del repositorio es la configuración de ejecución firmada y verificable (`publisher.json`, MIT) para una topología concreta.

La única variante publicada por el momento es `gb10-tp4`, pensada para cuatro aceleradores NVIDIA GB10 (DGX Spark, arquitectura `SM121`) con tensor-parallel de grado 4 y red dual-rail CX7 RoCEv2. El servidor expone el modelo con identificador `Ling-3.3-Flash`, modalidades `text+image+video -> text` y una ventana de contexto de 1.048.576 tokens.

Su relevancia es acotada pero concreta: cubre un nicho de despliegue (clústeres DGX Spark) para el que no suele haber perfiles firmados de ejecución, cuantización MXFP4 y decodificación especulativa preconfigurados. Como el repositorio tiene 0 descargas y 0 likes y la model card remite a la rama `gb10-tp4` para el perfil de compilación y resultados de calidad, debe tratarse como una publicación recién creada y sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capacidades de visión (`bailing_moe_v3_vl` como tag; modelo multimodal `image-text-to-text`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero la card no publica el reparto) |
| Longitud de contexto | 1.048.576 tokens (según informa el servidor) |
| Tipos de cuantizacion | MXFP4 (cuantización heredada del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` en la rama `gb10-tp4`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia `bailing_moe_v3_vl`, un transformer de mezcla de expertos con torre de visión, según las etiquetas del repositorio y la modalidad `image-text-to-text` de la pipeline. El repositorio no describe el tamaño total de parámetros, el número de expertos ni el detalle de la torre de visión, más allá de que acepta imagen y vídeo como entrada.

En cuanto al entrenamiento, no hay datos publicados en la información disponible: ni volumen de tokens, ni composición del dataset, ni metodología de ajuste (RLHF, DPO u otra) del modelo base. La contribución técnica destacable de este ID es de despliegue: cuantización MXFP4, decodificación especulativa DSpark (revisión `75169994ab632375fed7c84011b090390ab04abc`) y ejecución multi-nodo en 4× GB10 con `tp4`. Los núcleos están firmados con la clave del editor (`kil0rk`, huella `a2eb5de80c6502ad49927544c6949c8aefa50f9dccbe87c1d93c2bf1e5d2fd72`), de modo que FLARE comprueba la firma antes de aceptar el perfil desde la rama `main`.

## Capacidades

- Generación de texto condicionada a entradas multimodales de imagen y vídeo (`text+image+video -> text`).
- Contexto muy largo: 1.048.576 tokens declarados por el servidor.
- Decodificación especulativa mediante DSpark para reducir la latencia de generación.
- Razonamiento y generación de código: no documentado en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüismo: no documentado.
- Modo de razonamiento explícito ("thinking") o salida de audio: no disponible.

## Casos de uso

- Análisis de vídeo de larga duración: el servidor admite vídeo como entrada con 1.048.576 tokens de contexto, lo que permite resumir o indexar grabaciones extensas en una sola pasada sin troceado agresivo. Aplicable a revisión de material de vigilancia o archivado de contenido audiovisual.
- Descripción y etiquetado de imágenes a escala: para pipelines de curación de datasets que necesitan captions o metadatos detallados; la cuantización MXFP4 reduce el coste de memoria por instancia DESPLEGADA en un clúster GB10.
- Atención al cliente con soporte de capturas: el modelo puede recibir pantallazos o capturas de error junto con el texto del ticket y responder con el contexto completo del historial, dentro de la ventana de un millón de tokens.
- Servicio de chat multimodal en intranet: el despliegue FLARE publica un endpoint HTTP (`--host 0.0.0.0 --port 30000`) con `--max-concurrency 32`, adecuado para uso interno con decenas de usuarios simultáneos.
- RAG multimodal: ingestión de PDF con gráficos, figuras y tablas escaneadas en un mismo contexto, útil para asistentes de documentación técnica donde las figuras contienen información crítica.
- Inferencia de alta concurrencia con decodificación especulativa: DSpark + `tp4` sobre 4× GB10 está orientado a reducir la latencia percibida cuando el throughput por usuario importa, por ejemplo en asistentes interactivos embebidos en herramientas internas.
- Auditoría de contenido audiovisual: combinar imagen y vídeo con contexto largo permite revisar lotes completos de material por moderación o cumplimiento normativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la rama `gb10-tp4` para los resultados de `lil-bench` y de calidad, pero esos datos no están incluidos en la información proporcionada y no se reproducen aquí.

## Requisitos de hardware

- Variante publicada: `gb10-tp4`, para 4× NVIDIA GB10 / DGX Spark con arquitectura `SM121`, 4 nodos (`gx10-dgx1` a `gx10-dgx4`), tensor-parallel 4 y dual-rail CX7 RoCEv2.
- VRAM estimada: no disponible; el peso en MXFP4 y el número de parámetros del modelo base no se publican en la card.
- GPU recomendadas: exclusivamente la familia GB10 / DGX Spark para esta variante. No hay soporte documentado para A100, H100 ni GeForce.
- Consumer GPU: no es compatible con GPUs de consumo, ya que el perfil está atado a `SM121` y a una topología de cuatro nodos.
- Opciones de despliegue: la librería `flare` mediante `flare orbit run` con `--revision gb10-tp4`, `--nodes` (cuatro nodos), `--max-concurrency 32` y `--detach`. No hay instrucciones ni binarios publicados para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; no se publican cifras de tokens por segundo ni de tiempo por petición.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `kil0rk/Ling-3.3-flash-mxfp4-FLARE` | Perfil de ejecución FLARE sobre base multimodal MoE | no disponible | 1.048.576 | MIT | Rama `gb10-tp4`, 0 descargas | Solo 4× GB10, decodificación DSpark |
| `inclusionAI/Ling-3.3-flash-mxfp4` | Modelo base cuantizado MXFP4 | no disponible | no disponible en la info | no disponible en la info | Referenciado como modelo base | Origen de los pesos y de la cuantización |
| Quants GGUF de modelos MoE equivalentes | Cuantización para llama.cpp/Ollama | no disponible | no disponible | variable | Amplia | Alternativa habitual, pero sin perfil firmado ni especulación integrada; datos concretos no disponibles |

No se dispone de datos de rendimiento para comparar de forma cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Es un perfil de despliegue firmado, no un modelo nuevo: la calidad depende íntegramente del modelo base `inclusionAI/Ling-3.3-flash-mxfp4` y del entorno de ejecución, no evaluada en esta publicación.
- Ausencia total de benchmarks o evaluaciones publicadas en la información disponible; riesgo alto de alucinación no cuantificado.
- Compatibilidad de hardware extremadamente restringida: `SM121` (GB10/DGX Spark), 4 nodos y tensor-parallel 4. No se debe asumir viabilidad en GPUs estándar.
- La primera ejecución exige aceptar el espacio de nombres del editor `kil0rk` y la licencia MIT, además de verificar la firma desde la rama `main`.
- Sesgos, idiomas soportados y comportamientos seguros del modelo base no están documentados aquí y deben consultarse en la card de `inclusionAI`.
- Licencia MIT heredada: permisiva y sin restricciones de uso comercial conocidas, pero sin cláusulas de seguridad ni garantías sobre los pesos cuantizados.
- Repositorio recién creado (2027-01-01), 0 descargas y 0 likes: no hay señal de uso en producción ni de mantenimiento continuado.
- Riesgo operativo por dependencia de la librería `flare` y de las revisiones exactas de pesos y del módulo DSpark citadas en la card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kil0rk/Ling-3.3-flash-mxfp4-FLARE
- Rama de ejecución `gb10-tp4`: https://huggingface.co/kil0rk/Ling-3.3-flash-mxfp4-FLARE/tree/gb10-tp4
- Model card de la rama `gb10-tp4`: https://huggingface.co/kil0rk/Ling-3.3-flash-mxfp4-FLARE/blob/gb10-tp4/README.md
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash-mxfp4
- Perfil del editor: https://huggingface.co/kil0rk/Ling-3.3-flash-mxfp4-FLARE/blob/main/publisher.json
