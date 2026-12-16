# Cyclade-AI/cyclade-1

## Resumen

Cyclade-1 es un modelo compacto de percepción web desarrollado por Cyclade-AI, diseñado para ejecutarse íntegramente en CPU local mediante ONNX Runtime sin necesidad de GPU ni de enviar capturas de pantalla a API en la nube. Con 28,4 millones de pesos aprendidos y un paquete INT8 de 29,7 MiB (57,3 MiB con el tokenizador `potion101_32k`), el modelo proyecta viewports 2D del navegador (Light DOM, Shadow DOM abierto y cerrado, iframes del mismo origen y OOPIF de distinto origen) en representaciones compactas `Cyclade-1D` estables para caché de prompts.

El modelo combina tres modalidades de entrada —estado del DOM y física de LayoutNG, micro-visión foveal sobre recortes RGB de 32×32 píxeles y texto subword multilingüe— junto con un módulo temporal `CrossTimeMagno` que atiende el fotograma actual frente al anterior. Su salida son diez cabezas nativas (roles de elementos UI, arquetipos de página, regiones de layout, puntero de padre 2D, orden de lectura, entre otras) más representaciones estructurales de 128 dimensiones para autorreparación de selectores.

Su relevancia actual radica en que aborda la automatización de navegador con agentes de IA en local, con señales de riesgo previas a la acción para el Hardware Commit Gate y soporte de replay declarativo `.webmcp` sin consumo de tokens de LLM. La latencia declarada es de 10,86 ms en ONNX con 4 hilos sobre Apple M5 Pro (N=128), y entre 95 y 250 ms de extremo a extremo en `observe()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido tri-modal con Graph Attention local (Edge-GAT, K=12) alternado con Transformer espacial global, más módulo temporal `CrossTimeMagno` de 2 capas; encoder foveal RepVGG `RepFoveal-32`; `d_model=384`, 8 cabezas, `head_dim=48`, `ffn_hidden=1024` |
| Parametros totales | 28,4 M pesos aprendidos (28.441.753 en PyTorch; 28.399.769 en ONNX + 88.436 de metadatos de cuantización INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre grafos de hasta N nodos y M≤96 recortes foveales; no se especifica ventana de tokens) |
| Tipos de cuantizacion | INT8 (QATLinear, con escalas y puntos cero por tensor) |
| Idiomas soportados | Multilingüe: en, fr, de, es, ja, zh, ko, pt, it, nl |
| Licencia | Apache 2.0 (tokenizador `potion101_32k` bajo MIT; dataset de benchmark CC-BY-4.0) |
| Formato de pesos | ONNX (opset 17, sin operadores Scatter), 29,7 MiB INT8; paquete completo 57,3 MiB |

## Arquitectura y entrenamiento

Cyclade-1 unifica percepción estática (t=0) y espacio-temporal (t−1 → t) en un único grafo ONNX de opset 17 con 18 entradas y 13 salidas. Las entradas se organizan en tres encoders: (1) estado del DOM y física de LayoutNG con nodos de 192 dimensiones y aristas de 32 dimensiones, procesados con `QATLinear` + `RMSNorm` + `SwiGLU` sobre vecindades espaciales densas de K=12 y aristas relacionales explícitas; (2) micro-visión foveal `RepFoveal-32`, una CNN RepVGG de una sola rama con canales 32/64/128/256 sobre hasta 96 recortes RGB de 32×32×3; y (3) texto subword multilingüe con el tokenizador `potion101_32k` (vocabulario de 32.768, hasta 16 tokens por nodo en 5 ranuras semánticas) más 8 tokens de ruta URL sin dominio para evitar memorizar hostnames.

El backbone fusiona las tres modalidades con `d_model=384` y aplica 8 capas alternando Edge-GAT local y Transformer espacial global con RoPE 2D continuo `(cx, logDocY)`, sesgo relativo Gestalt/Z-Plane de 6 términos, QK-Norm y `ffn_hidden=1024`. El módulo temporal `CrossTimeMagno` (2 capas, `ffn_hidden=512`) atiende los latentes del fotograma actual contra los latentes espaciales del anterior, condicionado por `has_prev`, `prev_action_kind` y `prev_target_idx`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El dataset asociado es `Cyclade-AI/cyclade-realwebbench-v1`, pero no se describen sus estadísticas.

## Capacidades

- Percepción de interfaz web: clasificación de 40 roles finos de elementos UI (CTA primario, CTA de confirmación, campo de búsqueda, alerta de error, obstáculo de salida, valor de precio, subida de ficheros, grupo de filtros, etc.).
- Clasificación de 12 arquetipos de página (resultados de búsqueda, detalle de producto, asistente de formularios, artículo, tabla de dashboard, portal de inicio, muro de login, galería multimedia, pago, ajustes de cuenta, reserva de calendario, bandeja de entrada).
- Segmentación en 8 regiones espaciales de layout (overlay, popover, barra superior, rail izquierdo, escenario principal, rail derecho, barra inferior, panel).
- Predicción de puntero de padre jerárquico 2D para ensamblado de tarjetas y grupos.
- Puntuación de orden de lectura humana.
- Percepción espacio-temporal con seguimiento entre fotogramas consecutivos.
- Señales de riesgo previas a la acción para el Hardware Commit Gate del host.
- Embeddings estructurales de 128 dimensiones (`anchor128`) para autorreparación de selectores y replay declarativo `.webmcp`.
- Soporte de MCP (Model Context Protocol) mediante el servidor `@cyclade/mcp`.
- Detección de prompt injection y señales de seguridad de IA.
- Multilingüe en 10 idiomas.
- Ejecución 100% local en CPU, sin GPU y sin envío de capturas a la nube.

## Casos de uso

- Automatización de navegador en local para agentes de IA: el modelo proyecta el viewport en representaciones `Cyclade-1D` que el agente consume sin enviar capturas a servicios externos, lo que permite desplegar automatización de flujos web en entornos con requisitos de privacidad estrictos o sin conectividad a API de terceros.
- Replay declarativo de flujos web con `.webmcp`: una vez grabada una secuencia de interacción, los embeddings `anchor128` permiten reproducirla sin consumir tokens de LLM, útil para pruebas de regresión de flujos críticos (checkout, alta de usuario) a coste cero de inferencia de lenguaje.
- Detección de prompt injection en contenido web: las cabezas de seguridad y el etiquetado de roles permiten señalar elementos sospechosos antes de que el agente ejecute una acción, integrándose en pipelines de agentes que navegan sitios no confiables.
- Rellenado de formularios multi-paso: la clasificación en 12 arquetipos de página y 40 roles de elemento permite identificar campos, botones de confirmación y alertas de error en asistentes de formularios, reduciendo la necesidad de selectores CSS frágiles.
- Accesibilidad y orden de lectura: la cabeza `reading_score` y la segmentación en regiones permiten generar descripciones de layout y orden de lectura para herramientas de accesibilidad o para resúmenes de página.
- Monitorización de cambios en interfaces: al ejecutarse en CPU con latencias de decenas de milisegundos, el modelo puede ejecutarse periódicamente sobre páginas de interés para detectar cambios de layout o de elementos interactivos sin coste de GPU.
- Automatización de QA visual en CI/CD: integrado en `@cyclade/engine`, permite validar que los flujos de la aplicación siguen siendo navegables tras un despliegue, detectando regresiones de layout o de roles de elementos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un dataset de benchmark (`Cyclade-AI/cyclade-realwebbench-v1`) y métricas de latencia (10,86 ms en ONNX con 4 hilos sobre Apple M5 Pro, 13,14 ms con 2 hilos, 95–250 ms de extremo a extremo en `observe()`), pero no se incluyen tablas comparativas de precisión frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU. El paquete INT8 ocupa 29,7 MiB (57,3 MiB con el tokenizador `potion101_32k`).
- GPU recomendadas: no requeridas. El runtime declarado es `onnxruntime-node` / `onnxruntime` sobre CPU con aceleración NEON en Apple Silicon y AVX2/AVX-512 en x86.
- Cabe en cualquier equipo consumer: el tamaño de 29,7 MiB INT8 permite ejecutarlo en portátiles, equipos de escritorio y dispositivos edge sin GPU dedicada.
- Opciones de despliegue: `onnxruntime-node` (Node.js), `onnxruntime` (Python), SDK `@cyclade/engine` en TypeScript y servidor `@cyclade/mcp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 10,86 ms por inferencia ONNX con N=128 y 4 hilos en Apple M5 Pro; 13,14 ms con 2 hilos; 95–250 ms de extremo a extremo en `observe()`. No se proporciona throughput en tokens por segundo porque el modelo no es un generador de texto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Cyclade-1 no es un LLM generativo sino un modelo de percepción web especializado, por lo que las alternativas habituales (modelos de visión-lenguaje para agentes de navegador como los basados en GPT-4V, Claude o Gemini) no son directamente comparables en parámetros, contexto ni licencia. Los datos disponibles no permiten establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el riesgo de alucinación textual es bajo; sin embargo, las clasificaciones de roles, arquetipos y regiones pueden ser incorrectas en interfaces atípicas o mal renderizadas.
- Limitaciones de contexto e idioma: aunque soporta 10 idiomas, no se detalla el rendimiento por idioma ni la cobertura de dominios web; el diseño evita memorizar hostnames mediante tokens de ruta URL sin dominio, lo que puede limitar la precisión en sitios con estructuras muy específicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el tokenizador `potion101_32k` es MIT y el dataset de benchmark CC-BY-4.0, por lo que hay que respetar la atribución en publicaciones derivadas.
- Caveats para producción: el modelo depende de la representación del DOM y de la física de LayoutNG del navegador; cambios en el motor de renderizado o en la estructura del DOM pueden degradar el rendimiento. La latencia de extremo a extremo en `observe()` (95–250 ms) puede ser insuficiente para interacciones de tiempo real muy estrictas. No se han publicado métricas de precisión en benchmarks, por lo que la validación en el dominio de destino es imprescindible antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Cyclade-AI/cyclade-1
- Dataset de benchmark: https://huggingface.co/datasets/Cyclade-AI/cyclade-realwebbench-v1
- Tokenizador base: https://huggingface.co/minishlab/potion-multilingual-128M
- Repositorio de benchmarks: https://github.com/Cyclade-ai/cyclade/blob/main/benchmarks/LICENSE
- Manifest del modelo: https://huggingface.co/Cyclade-AI/cyclade-1/resolve/main/manifest.json
- Demo en vídeo: https://huggingface.co/Cyclade-AI/cyclade-1/resolve/main/assets/cyclade-demo.mp4
