# codepawl/planish

## Resumen

`codepawl/planish` es un repositorio de Hugging Face que aloja dos checkpoints de un modelo de recompensa (reward model) orientado a la evaluacion estetica de interfaces de usuario, desarrollado por el autor `codepawl` bajo el paraguas del proyecto `planish` (v0.2.0). No es un modelo generativo de lenguaje: es un sistema de puntuacion que combina representaciones visuales y estructurales de una pagina web para predecir dos dimensiones separadas, la calidad tecnica de la construccion (craft) y el gusto humano pluralista (human taste), ademas de detectar patrones de diseno de baja calidad ("slop").

Cada checkpoint pesa 3,80 MB en formato `safetensors` y comparte la arquitectura `PlanishUIEnsemble` con un vector de salida de 32 dimensiones. La propuesta relevante es la separacion deliberada de objetivos en dos cabezas independientes: segun las ablaciones del autor, forzar craft y gusto personal en un unico vector L2-normalizado degrada ambas tareas (ratio de desacoplamiento de 3,71 frente a 12,74 en la cabeza principal). El modelo se integra en un servidor MCP y en la libreria Python `planish`, y esta publicado con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PlanishUIEnsemble` (ensemble de cabezas sobre backbones visuales congelados; no es un transformer generativo) |
| Parametros totales | no disponible (peso de cada checkpoint: 3,80 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen y HTML/DOM) |
| Tipos de cuantizacion | no disponible (pesos `safetensors` de 3,80 MB; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (la evaluacion es visual y estructural, no linguistica) |
| Licencia | MIT (checkpoints compatibles con Apache-2.0 / MIT / CC-BY-4.0) |
| Formato de pesos | `safetensors` (`planish_ui_permissive.safetensors`, `planish_ui_human_taste.safetensors`) |
| Dimension de embedding | 32 dimensiones, L2-normalizado |
| Backbones congelados | `facebook/dinov2-small` (vista estructural), `google/siglip-base-patch16-224` (vista de superficie), `Qwen/Qwen3-Embedding-0.6B` (rama de texto, fase 1A) |
| Libreria | `planish` |
| Tamano del repositorio | 0,0 GB segun la ficha de Hugging Face |

## Arquitectura y entrenamiento

El sistema es un ensemble de puntuacion multimodal con dos vistas de la interfaz: una vista estructural (`phi_struct`) que usa `facebook/dinov2-small` sobre renders de wireframe mas estadisticas del arbol de cajas del DOM, y una vista de superficie (`phi_surf`) que usa `google/siglip-base-patch16-224` sobre renders RGB mas momentos de paleta. Existe ademas una rama de investigacion textual (fase 1A) basada en `Qwen/Qwen3-Embedding-0.6B` con puntuacion residual anclada a prototipos. Todas las cabezas proyectan a un vector de 32 dimensiones.

El checkpoint `planish_ui_permissive.safetensors` (fase 2A v2) se entreno con `AesCode-358K` (120 paginas), 12 plantillas de calibracion limpias y contra factuales programaticos del DOM (145 pares de ruptura de craft y 150 pares de desplazamiento de estilo). El checkpoint `planish_ui_human_taste.safetensors` (fase 2D) parte de los datos de la fase 2A v2 y anade `lmarena-ai/arena-webdev-preferences` (204 pares de entrenamiento) y `purvanshi/TASTE` (15.240 pares, 10 evaluadores). Cada cabeza congela `taste_proj` sobre una base pluralista CB-whitened de 20 dimensiones mas 12 dimensiones de vectores de Fisher generalizados SS/CB, y entrena un residual compacto `taste_refine`. No se documenta RLHF ni DPO; el entrenamiento es supervisado sobre preferencias y contra factuales.

## Capacidades

- Evaluacion de calidad tecnica (craft) de una interfaz a partir de una imagen y opcionalmente del HTML asociado (`score_image(..., html_path=...)`).
- Deteccion de "slop": prediccion de probabilidad de que un diseno presente patrones de baja calidad.
- Separacion contra factual de estilo y craft: la cabeza permissive mide cuanto cambia el craft al alterar el estilo y viceversa.
- Modelado de gusto humano pluralista con 10 evaluadores representados en el embedding de 32 dimensiones del checkpoint `human_taste`.
- Puntuacion determinista de craft (`taste_score_render` con `loupe`) como fallback cuando no hay PyTorch disponible.
- Integracion mediante servidor MCP y libreria Python `planish` (`PlanishUIScorer`, `resolve_checkpoint`).
- Salida estructurada con campos como `craft_pred`, `slop_prob` y `human_taste_loaded`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling generativo ni modo de razonamiento.

## Casos de uso

- Revision automatica de calidad en pipelines de CI/CD de frontend: el modelo puntua cada captura de la aplicacion en cada build y marca regresiones de craft o aparicion de slop antes del despliegue, con 0,022 ms por pagina en RTX 3060.
- Filtrado de candidatos en generacion de UI asistida por IA: dado un conjunto de propuestas de interfaz generadas por un LLM, el modelo ordena por craft y detecta slop para descartar salidas degeneradas antes de mostrarlas al usuario.
- Sistemas de recomendacion de diseno: el embedding de gusto de 32 dimensiones permite comparar preferencias de usuario con las de 10 evaluadores de referencia y personalizar el orden de propuestas.
- Evaluacion comparativa de proveedores de generacion de interfaces: el score de preferencia por pares (formato Bradley-Terry) sirve para construir rankings entre modelos generativos de UI con un criterio separado de craft y gusto.
- Auditoria de accesibilidad visual y consistencia de diseno: la vista estructural sobre el arbol de cajas del DOM detecta desalineaciones y rupturas de layout que la vista RGB no captura.
- Investigacion en alineamiento pluralista: el checkpoint `human_taste` permite estudiar desacuerdo entre evaluadores y separar gusto privado de ruido intra-evaluador en experimentos de preferencias.
- Servidor MCP para agentes de codigo: un agente que edita HTML/CSS puede invocar la herramienta de puntuacion para verificar que sus cambios no degradan el craft de la pagina.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3060.

Checkpoint `planish_ui_permissive.safetensors` (fase 2A v2), test held-out con CB=33 y SS=34:

| Metrica | Valor | Referencia / ablacion |
|---|---|---|
| Craft AUROC (V_det >= 0,75) | 0,982 (MAE 0,081) | no disponible |
| Deriva de gusto en ruptura de craft | 0,045 | 0,336 (ablacion), Wilcoxon p = 8,64e-8 |
| Diferencia de craft en desplazamiento de estilo | 0,041 | 0,049 (ablacion), Wilcoxon p = 0,009 |
| Ratio de desacoplamiento | 12,74 | 3,55 (ablacion) |
| Slop AUROC (within_aes) | 0,964 | 0,905 (SigLIP solo RGB) |
| Dispersion de incertidumbre (aes vs cal) | 0,0093 vs 0,0032 (2,96x) | no disponible |
| Latencia de inferencia | 0,022 ms/pagina | no disponible |

Sobre `lmarena-ai/arena-webdev-preferences` (293 pares utiles, 112 craft-matched, test=89 agrupado por `session_id`):

| Modelo | Preferencia global | Craft-matched |
|---|---|---|
| `phase2a_v2_frozen_bt` | 58,43 % | no disponible |
| `craft_only_vdet` | 44,94 % | no disponible |
| `raw_siglip_bt` (768-d) | 60,67 % | 55,88 % |

Checkpoint `planish_ui_human_taste.safetensors` (fase 2D), test estricto image-disjoint de `purvanshi/TASTE` (0 % solapamiento, 196 imagenes no vistas, 6.570 pares, 5.400 disputados):

| Modelo | Consenso | proto | proto (disputados) | bt_probe | bt_probe (disputados) |
|---|---|---|---|---|---|
| `raw_siglip` (768-d) | 54,14 % | 57,40 % | 56,35 % | 57,43 % | 55,96 % |
| `phase2a_v2_frozen` (32-d) | 51,55 % | 49,47 % | no disponible | 51,42 % | no disponible |
| `v04_single_vec_ablation` (32-d) | 55,28 % | 55,80 % | 53,44 % | 56,91 % | 54,69 % |
| `planish_ui_human_taste` (32-d) | 56,29 % | 59,13 % | 56,81 % | 58,46 % | 56,06 % |

Diferencias significativas: `human_taste` frente a `raw_siglip`, +1,73 % en `proto` (McNemar p = 0,0018) y +1,03 % en `bt_probe` (p = 0,0527); frente a la ablacion de vector unico, +3,33 % en `proto` (p = 7,97e-13) y +1,55 % en `bt_probe` (p = 0,0044). En `arena-webdev-preferences` (test=89), `human_taste` obtiene 57,30 % global frente a 44,94 % de `craft_only_vdet` (p = 0,0096).

## Requisitos de hardware

- Inferencia en CPU: no se documenta, pero los checkpoints de 3,80 MB y los backbones congelados (`dinov2-small`, `siglip-base-patch16-224`) son compatibles con CPU sin cuantizacion adicional.
- VRAM estimada: no disponible de forma explicita; los backbones congelados de tamano base implican un consumo moderado, compatible con GPUs consumer.
- GPU medidas por el autor: RTX 3060 (0,022 ms por pagina en la cabeza permissive).
- GPU recomendadas: cualquier GPU consumer con soporte PyTorch (RTX 3060 o superior); no se documentan pruebas en A100 ni H100.
- Despliegue: libreria Python `planish` y servidor MCP del repositorio `github.com/codepawl/planish`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica, al no ser un modelo generativo).
- Fallback sin PyTorch: `taste_score_render` usa la puntuacion determinista `loupe`.
- Latencia y throughput: 0,022 ms/pagina en RTX 3060 para el checkpoint permissive; no se documenta throughput para `human_taste`.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de embedding | Licencia | Rendimiento en TASTE (proto) |
|---|---|---|---|---|
| `codepawl/planish` (`human_taste`) | Reward model de estetica de UI | 32-d | MIT | 59,13 % |
| `raw_siglip` (`google/siglip-base-patch16-224`) | Backbone visual generico | 768-d | Apache-2.0 | 57,40 % |
| `v04_single_vec_ablation` | Ablacion de vector unico del propio proyecto | 32-d | no disponible | 55,80 % |
| `phase2a_v2_frozen` | Cabeza solo de craft | 32-d | MIT | 49,47 % |

No se dispone de datos de modelos de terceros especializados en evaluacion estetica de UI en la informacion proporcionada; las alternativas documentadas son backbones genericos o ablaciones internas del propio proyecto.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y la fecha de actualizacion es 2026-12-23: no hay evidencia de uso en produccion por terceros.
- Fuga de datos en el benchmark heredado: la particion por `prompt_id` de `purvanshi/TASTE` filtraba 488 de 496 imagenes de test (98,39 %) entre dimensiones, porque 644 imagenes forman 160 componentes conexos disjuntos. Solo los numeros con particion estricta por `image_group_id` (0 % solapamiento) son validos.
- `purvanshi/TASTE` tiene 10 evaluadores sin repeticiones test-retest, por lo que el desacuerdo medido mezcla gusto privado con ruido intra-evaluador.
- La cabeza `human_taste` solo alcanza un ratio de desacoplamiento de 3,71 por si sola, frente a 12,74 del checkpoint permissive: no debe usarse aislada para medir craft.
- En `arena-webdev-preferences`, el modelo queda por debajo de la linea base `raw_siglip_bt` de 768 dimensiones (58,43 % frente a 60,67 % en la cabeza permissive), por lo que la compresion a 32 dimensiones no es gratuita en esa metrica.
- La significacion estadistica de `human_taste` frente a `raw_siglip` en `bt_probe` es marginal (p = 0,0527).
- No es un modelo generativo: no produce texto, codigo ni imagenes, y no admite prompts en lenguaje natural.
- No hay informacion sobre sesgos por tipo de interfaz, idioma, cultura visual ni dominio de aplicacion fuera de paginas web.
- No se documenta el comportamiento con paginas que requieran JavaScript para renderizarse ni con capturas de baja resolucion.
- La licencia MIT del repositorio permite uso comercial, pero los backbones congelados (`dinov2-small`, `siglip-base-patch16-224`, `Qwen3-Embedding-0.6B`) tienen sus propias licencias que deben revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/codepawl/planish
- Codigo fuente y servidor MCP: https://github.com/codepawl/planish
- Backbone estructural: https://huggingface.co/facebook/dinov2-small
- Backbone de superficie: https://huggingface.co/google/siglip-base-patch16-224
- Backbone de texto (fase 1A): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de preferencias web: https://huggingface.co/datasets/lmarena-ai/arena-webdev-preferences
- Dataset de gusto pluralista: https://huggingface.co/datasets/purvanshi/TASTE
