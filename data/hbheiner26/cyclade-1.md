# hbheiner26/cyclade-1

## Resumen

Cyclade-1 es un modelo de percepción web tri-modal y espacio-temporal de tamaño compacto (28,4 M de pesos aprendidos, 29,7 MiB en ONNX INT8) desarrollado por hbheiner26 y publicado bajo licencia Apache 2.0. Su propósito no es generar texto libre, sino traducir el estado en vivo de un viewport de navegador (Light DOM, Shadow DOM abierto y cerrado, iframes del mismo origen y OOPIF de distinto origen) a representaciones estructuradas denominadas Cyclade-1D, pensadas para ser estables en la caché de prompts de un LLM orquestador.

El modelo se ejecuta íntegramente en CPU mediante `onnxruntime` / `onnxruntime-node`, sin GPU y sin enviar capturas de pantalla a API en la nube. Alimenta el SDK TypeScript `@cyclade/engine` y el servidor `@cyclade/mcp` (Model Context Protocol), y aporta señales de riesgo previas a la acción para una compuerta de commit aplicada por el host, además de embeddings estructurales de 128 dimensiones (`anchor128`) para reproducción declarativa de flujos `.webmcp` sin consumir tokens de LLM.

Su relevancia actual radica en el auge de los agentes de navegador y de los agentes de uso de ordenador: Cyclade-1 ocupa la capa de percepción determinista y local, reduciendo el coste por paso y la superficie de exposición a inyección de prompts, y funciona como alternativa cuantizada en INT8 para entornos de borde y equipos de sobremesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX opset 17 sin operadores Scatter; fusión tri-modal con backbone de 8 capas alternando Edge-GAT local (K=12) y transformer espacial global, más 2 capas CrossTimeMagno |
| Parametros totales | 28,4 M de pesos aprendidos (28.441.753 en PyTorch; 28.399.769 en ONNX más 88.436 de metadatos de cuantización INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre N nodos del DOM, con vecindad K=12 y hasta 16 tokens por nodo) |
| Tipos de cuantizacion | INT8 (cuantización con metadatos `*_scale` / `*_zero_point`; `QATLinear` en el encoder de layout) |
| Idiomas soportados | Multilingüe: en, fr, de, es, ja, zh, ko, pt, it, nl |
| Licencia | Apache 2.0 (tokenizador `potion101_32k` derivado de `minishlab/potion-multilingual-128M`, MIT) |
| Formato de pesos | ONNX (INT8, opset 17); paquete completo de 57,3 MiB con `potion101_32k` |

## Arquitectura y entrenamiento

Cyclade-1 unifica percepción estática (`t=0`) y espacio-temporal (`t−1 → t`) en un único grafo ONNX de 18 entradas y 13 salidas. Consta de tres encoders: (1) estado de LayoutNG y DOM en vivo, con nodos de 192 dimensiones y aristas de 32 dimensiones, procesados con `QATLinear`, `RMSNorm` y SwiGLU sobre `d_model = 384`, con vecindades espaciales densas de `K = 12` y aristas relacionales explícitas; (2) micro-visión foveal `RepFoveal-32`, una CNN RepVGG de una sola rama con canales 32/64/128/256 sobre hasta 96 recortes RGB de 32×32×3 de elementos interactivos o ambiguos, recogidos mediante `node_to_crop_slot`; y (3) texto subword multilingüe con `potion101_32k` (vocabulario de 32.768, embeddings estáticos de 256 dimensiones, 5 ranuras semánticas y hasta 16 tokens por nodo), más 8 tokens estructurales de ruta y consulta de URL sin dominio para evitar memorizar hostnames.

El backbone fusiona las tres modalidades y aplica 8 capas que alternan Edge-GAT local (`K=12`) y transformer espacial global (`n_heads = 8`, `head_dim = 48`, RoPE 2D continuo sobre `(cx, logDocY)`, sesgo relativo Gestalt/Z-Plane de 6 términos, QK-Norm y `ffn_hidden = 1024`). Sobre él, 2 capas `CrossTimeMagno` (`ffn_hidden = 512`) atienden los latentes del fotograma actual contra los latentes espaciales del anterior, condicionadas por `has_prev`, `prev_action_kind` y `prev_target_idx`. Las 13 salidas incluyen 10 cabezas nativas: `role40_logits` (40 roles de UI), `scene12_logits` (12 arquetipos de página), `region8_logits` (8 regiones de layout), `parent2d_logits` (puntero jerárquico 2D), `reading_score` (saliencia de orden de lectura), entre otras, más representaciones como `h_temporal`.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El dataset asociado es `Cyclade-AI/cyclade-realwebbench-v1`.

## Capacidades

- Percepción de páginas web en vivo: proyección de Light DOM, Shadow DOM abierto y cerrado, iframes del mismo origen y OOPIF de distinto origen a representaciones Cyclade-1D estables en caché de prompts.
- Clasificación de 40 roles finos de elementos de interfaz (`PRIMARY_CTA`, `COMMIT_CTA`, `SEARCH_INPUT`, `ALERT_ERROR`, `OBSTACLE_EXIT`, `PRICE_VALUE`, `FILE_UPLOAD`, `FILTER_GROUP`, entre otros).
- Clasificación de 12 arquetipos de página (`SEARCH_RESULTS`, `PRODUCT_DETAIL`, `FORM_WIZARD`, `ARTICLE_DOC`, `DASHBOARD_TABLE`, `HOME_PORTAL`, `LOGIN_WALL`, `MEDIA_GALLERY`, `CHECKOUT_PAYMENT`, `SETTINGS_ACCOUNT`, `CALENDAR_BOOKING`, `INBOX_FEED`).
- Segmentación en 8 regiones de layout (`OVERLAY`, `POPOVER`, `TOP_BAR`, `LEFT_RAIL`, `MAIN_STAGE`, `RIGHT_RAIL`, `BOTTOM_BAR`, `PANEL`).
- Reconstrucción de jerarquía 2D mediante puntero de padre (`parent2d_logits`) para ensamblado de tarjetas y grupos.
- Estimación de orden de lectura humano (`reading_score`).
- Percepción temporal entre fotogramas consecutivos con `CrossTimeMagno`, condicionada por la acción previa.
- Señales de riesgo previas a la acción para la Hardware Commit Gate del host, orientadas a mitigar inyección de prompts.
- Embeddings estructurales de 128 dimensiones (`anchor128`) para reproducción declarativa de flujos `.webmcp` sin tokens de LLM.
- Integración con Model Context Protocol mediante `@cyclade/mcp` y con el SDK TypeScript `@cyclade/engine`.
- Soporte multilingüe de texto en 10 idiomas (en, fr, de, es, ja, zh, ko, pt, it, nl) a través del tokenizador `potion101_32k`.
- No es un modelo generativo de texto: no produce respuestas en lenguaje natural ni ejecuta razonamiento de múltiples pasos por sí mismo.

## Casos de uso

- Automatización de agentes de navegador en local: Cyclade-1 se ejecuta en CPU vía `onnxruntime-node` y entrega a un LLM orquestador una representación Cyclade-1D compacta y estable en caché, reduciendo el coste por paso frente a enviar capturas de pantalla a una API en la nube.
- Agentes de uso de ordenador con presupuesto de cómputo reducido: al no requerir GPU y ocupar 29,7 MiB en INT8, puede desplegarse en portátiles, equipos de borde o contenedores sin acelerador, manteniendo latencias de 10,86 ms por inferencia (`N=128`, Apple M5 Pro, 4 hilos).
- Automatización de formularios y flujos de compra: la cabeza `role40_logits` identifica campos de búsqueda, CTAs de confirmación, alertas de error y grupos de filtros, y `scene12_logits` reconoce arquetipos como `CHECKOUT_PAYMENT` o `FORM_WIZARD`, lo que permite seleccionar plantillas de interacción adecuadas al contexto de la página.
- Mitigación de inyección de prompts en agentes web: las señales de riesgo previas a la acción alimentan la Hardware Commit Gate del host, de modo que el sistema puede bloquear o requerir confirmación antes de ejecutar acciones sobre elementos marcados como sospechosos.
- Reproducción determinista de flujos web sin LLM: los embeddings `anchor128` permiten reproducir secuencias declaradas en `.webmcp` localizando de nuevo elementos estructuralmente equivalentes tras cambios de layout, sin gastar tokens de modelo.
- Extracción de estructura de páginas complejas: la combinación de `parent2d_logits`, `region8_logits` y `reading_score` sirve para reconstruir la jerarquía de tarjetas, paneles y overlays y para ordenar el contenido según la lectura humana en tareas de scraping estructurado.
- Monitorización de cambios en interfaces: la comparación espacio-temporal entre fotogramas (`CrossTimeMagno`) permite detectar aparición de overlays, popovers o cambios de estado tras una acción, útil en pruebas de regresión de UI.
- Asistentes de accesibilidad: la identificación de roles y regiones y la estimación de orden de lectura pueden alimentar resúmenes navegables de la página para usuarios con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de latencia de inferencia: 10,86 ms en ONNX con 4 hilos y 13,14 ms con 2 hilos (`N=128`, Apple M5 Pro), y aproximadamente 95–250 ms de extremo a extremo para la operación `observe()`.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse íntegramente en CPU.
- Tamaño en disco: 29,7 MiB para el ONNX INT8 (`cyclade-1-int8.onnx`) y 57,3 MiB para el paquete completo con `potion101_32k`.
- GPU recomendadas: no aplica; no requiere GPU. El runtime declarado es CPU local con `onnxruntime-node` / `onnxruntime`, con soporte para NEON en Apple Silicon y AVX2/AVX-512 en x86.
- Cabe en cualquier equipo de sobremesa o portátil, incluidos equipos sin GPU dedicada y entornos de borde.
- Opciones de despliegue: `onnxruntime-node` (Node.js) y `onnxruntime` (Python), a través del SDK `@cyclade/engine` y del servidor `@cyclade/mcp`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 10,86 ms por inferencia con 4 hilos y 13,14 ms con 2 hilos en Apple M5 Pro (`N=128`); 95–250 ms de extremo a extremo en `observe()`. El throughput no está publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de contexto cualitativo:

| Modelo | Enfoque | Parametros | Ejecucion | Licencia |
|---|---|---|---|---|
| Cyclade-1 | Percepcion web tri-modal espacio-temporal para agentes | 28,4 M | CPU local (ONNX INT8) | Apache 2.0 |
| Alternativas de agentes web basadas en VLM | Percepcion visual de capturas mediante modelos de vision-lenguaje | No disponible | GPU o API en la nube | Variable |
| Alternativas de parsing DOM heuristico | Extraccion de estructura mediante reglas y selectores | No aplica | CPU | Variable |

La diferencia principal frente a los enfoques basados en VLM es el coste por paso y la ausencia de envio de capturas a servicios externos; frente a los parsers heuristicos, la incorporación de micro-visión foveal, clasificación de roles y modelado temporal.

## Limitaciones y advertencias

- El modelo no genera texto ni mantiene conversaciones: cualquier tarea de razonamiento o diálogo debe delegarse en un LLM orquestador que consuma sus representaciones.
- No se han publicado métricas de precisión, sesgo ni evaluación de robustez en la información disponible; la validación en producción requiere pruebas propias sobre el dominio objetivo.
- El alcance se limita a la percepción de páginas web y a las 40 clases de rol, 12 arquetipos de página y 8 regiones definidas; elementos fuera de ese vocabulario se clasificarán de forma aproximada.
- La ventana de contexto no es una longitud de tokens de lenguaje: la cobertura depende del número de nodos `N` procesados y de la vecindad `K=12`, con hasta 16 tokens de texto por nodo y hasta 96 recortes foveales; páginas muy densas pueden requerir muestreo.
- El soporte multilingüe se refiere al texto de la interfaz en 10 idiomas; no hay evaluación publicada de calidad por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el tokenizador `potion101_32k` procede de `minishlab/potion-multilingual-128M` bajo licencia MIT, cuyos términos deben respetarse (ver NOTICE).
- El dataset de benchmark tiene licencia CC-BY-4.0 para datos y resultados y Apache 2.0 para el código.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y la versión es v1.0.0 (diciembre de 2026), por lo que se trata de un modelo reciente con escasa validación comunitaria.
- La cuantización INT8 puede degradar ligeramente la precisión respecto a los pesos originales en PyTorch; no se publican comparativas de precisión entre ambas versiones.
- Las señales de riesgo para la Hardware Commit Gate son orientativas y no sustituyen controles de seguridad en el host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hbheiner26/cyclade-1
- Model card de referencia (Cyclade-AI): https://huggingface.co/Cyclade-AI/cyclade-1
- Repositorio GitHub: https://github.com/Cyclade-ai/cyclade
- Licencia de benchmarks: https://github.com/Cyclade-ai/cyclade/blob/main/benchmarks/LICENSE
- Tokenizador base `potion-multilingual-128M`: https://huggingface.co/minishlab/potion-multilingual-128M
- Dataset de benchmark: https://huggingface.co/datasets/Cyclade-AI/cyclade-realwebbench-v1
