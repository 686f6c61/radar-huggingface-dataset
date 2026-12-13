# Cyclade-AI/cyclade-1

## Resumen

Cyclade-1 es un modelo compacto de percepción web desarrollado por Cyclade-AI, diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime. Con aproximadamente 31,4 millones de parámetros en FP32 y un artefacto INT8 de 29,68 MB, no es un modelo generativo de propósito general, sino un codificador tri-modal y espacio-temporal que proyecta el estado de un navegador en vivo (DOM claro y sombreado, iframes, geometría de layout) en representaciones compactas y estables para caché de prompts, denominadas Cyclade-1D. Su función es alimentar el SDK `@cyclade/engine` y el servidor `@cyclade/mcp` para automatización de navegador y agentes web.

El modelo aborda un problema específico: los agentes web basados en LLM suelen requerir capturas de pantalla enviadas a APIs en la nube, con coste elevado en tokens y latencia. Cyclade-1 elimina esa dependencia al ejecutarse localmente en CPU con latencias declaradas de 10,86 ms (4 hilos) y 13,14 ms (2 hilos) sobre Apple M5 Pro para N=128. Combina geometría LayoutNG, micro-visión foveal y embeddings de texto multilingüe en un único grafo ONNX opset 17 sin operadores Scatter.

La relevancia actual reside en su enfoque de privacidad y coste cero en tokens LLM para tareas de percepción y replay declarativo mediante archivos `.webmcp`. Es un componente de infraestructura para agentes web, no un modelo de chat, y su licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX tri-modal con encoders de layout/DOM, micro-CNN foveal y texto; backbone con Edge-GAT local alternado y transformer espacial global, más CrossTimeMagno temporal |
| Parametros totales | ~31,4 M (FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre N nodos y M recortes foveales, no sobre tokens de contexto generativo) |
| Tipos de cuantizacion | INT8 (artefacto publicado); FP32 en origen |
| Idiomas soportados | Multilingüe: en, fr, de, es, ja, zh, ko, pt, it, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, sin operadores Scatter) |

## Arquitectura y entrenamiento

Cyclade-1 unifica percepción estática (t=0) y espacio-temporal (t-1 a t) en un único grafo ONNX con 18 entradas y 13 salidas. Los encoders son: (1) estado de layout y DOM con 192 dimensiones por nodo y 32 por arista, usando QATLinear, RMSNorm y SwiGLU con d_model=384 sobre vecindades espaciales K=12; (2) micro-visión foveal RepFoveal-32, una CNN RepVGG de una sola rama con canales 32/64/128/256 sobre hasta 96 recortes RGB de 32x32; y (3) texto multilingüe con tokenizador potion101_32k (vocabulario 32.768, embeddings estáticos de 256 dimensiones, hasta 16 tokens por nodo) más 8 tokens de ruta URL sin dominio para evitar memorizar hosts.

El backbone aplica fusión tri-modal con puertas (d_model=384), seguida de 8 capas que alternan Edge-GAT local (K=12) y transformer espacial global (8 cabezas, head_dim=48, RoPE 2D continuo sobre (cx, logDocY), sesgo relativo Gestalt/Z-Plane de 6 términos, QK-Norm, ffn_hidden=1024). Dos capas CrossTimeMagno (ffn_hidden=512) atienden los latentes del fotograma actual contra los del anterior, condicionadas por has_prev, prev_action_kind y prev_target_idx. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación de 40 roles finos de elementos UI (CTA primario, CTA de confirmación, campo de búsqueda, alerta de error, precio, subida de archivo, grupo de filtros, etc.).
- Detección de 12 arquetipos de página (resultados de búsqueda, ficha de producto, asistente de formulario, artículo, tabla de panel, portal, muro de login, galería, pago, ajustes, reserva de calendario, bandeja de entrada).
- Segmentación en 8 regiones espaciales de layout (overlay, popover, barra superior, rail izquierdo, escenario principal, rail derecho, barra inferior, panel).
- Inferencia de jerarquía 2D mediante parent2d_logits para ensamblado de tarjetas y grupos.
- Puntuación de orden de lectura humano (reading_score) para ordenar Cyclade-1D y clasificar landmarks.
- Detección de 12 estados DOM y visuales (rellenado, sucio, válido, inválido, deshabilitado DOM/visual, seleccionado, marcado, expandido, enfocado, requerido, cargando).
- Predicción de 10 aristas dirigidas entre nodos (agrupación de encabezados, etiqueta-control, error de control, misma entidad, medio de tarjeta, etc.).
- Predicción de 8 resultados causales previos a la acción para señales de riesgo en la Hardware Commit Gate.
- Clasificación de 8 transiciones temporales t-1 a t (sin cambio, campo rellenado, valor reformateado, cambio de estado, etc.).
- Embeddings estructurales autorreparables de 128 dimensiones (anchor128) para replay declarativo `.webmcp` sin coste de tokens LLM.
- Soporte multilingüe en diez idiomas para el campo de texto.

## Casos de uso

- Automatización de navegador con agentes: Cyclade-1 proyecta el viewport en Cyclade-1D y proporciona señales de riesgo antes de cada acción, lo que permite a un agente decidir clics y envíos sin enviar capturas a la nube.
- Replay determinista de flujos web: los embeddings anchor128 permiten reproducir interacciones grabadas mediante archivos `.webmcp` sin invocar un LLM, útil para pruebas de regresión de interfaces.
- Extracción estructurada de páginas: la combinación de roles, regiones y jerarquía parent2d permite reconstruir tarjetas, grupos y secciones para pipelines de scraping semántico.
- Relleno de formularios con validación previa: la detección de estados (inválido, requerido, cargando) y de aristas error-de-control permite validar entradas antes de enviar un formulario.
- Monitorización de cambios en paneles: la cabeza delta8 detecta transiciones como campo rellenado o valor reformateado entre fotogramas, útil para alertas sobre aplicaciones web dinámicas.
- Asistentes de accesibilidad: reading_score y region8 aportan orden de lectura y estructura espacial para describir la página a usuarios con lectores de pantalla.
- Ejecución en entornos sin GPU: al correr en CPU con onnxruntime-node, puede desplegarse en portátiles, contenedores ligeros o dispositivos de borde para tareas de percepción web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara latencias de inferencia en CPU (Apple M5 Pro): 10,86 ms con 4 hilos y 13,14 ms con 2 hilos para N=128.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y el artefacto INT8 ocupa 29,68 MB.
- GPU recomendadas: no aplica; no se declara soporte GPU.
- Cabe en cualquier CPU consumer moderna con soporte NEON (Apple Silicon) o AVX2/AVX-512 (x86); el requisito de memoria es mínimo.
- Opciones de despliegue: onnxruntime-node y onnxruntime, integrado en el SDK `@cyclade/engine` y el servidor `@cyclade/mcp`.
- Latencia declarada: 10,86 ms (4 hilos) y 13,14 ms (2 hilos) en Apple M5 Pro para N=128. Throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni modelos comparables de la misma categoría (percepción web en CPU) en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; su salida son logits y representaciones estructuradas.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre tasas de error por clase.
- El rendimiento depende de la fidelidad del grafo de layout y del DOM extraído por el SDK anfitrión; entradas mal formadas degradan las predicciones.
- La ventana de percepción está acotada por N nodos, K=12 vecinos, M≤96 recortes foveales y 16 tokens por nodo; páginas muy grandes pueden requerir muestreo.
- El soporte multilingüe se limita a los diez idiomas declarados y al campo de texto; no cubre generación multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el tokenizador potion101_32k deriva de un componente MIT que debe atribuirse según el NOTICE.
- El modelo se publicó en diciembre de 2026 y cuenta con cero descargas y cero likes en Hugging Face; no hay evidencia independiente de su rendimiento en producción.
- Los enlaces de la búsqueda web encontrados corresponden a portales administrativos ajenos al proyecto y no aportan información técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Cyclade-AI/cyclade-1
- Tokenizador base: https://huggingface.co/minishlab/potion-multilingual-128M
- Repositorio de benchmarks: https://github.com/cyclade-ai/cyclade/blob/main/benchmarks/LICENSE
