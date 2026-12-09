# master-is-six/Web-Qwen3.5-9B-Uncensored

## Resumen

Web-Qwen3.5-9B-Uncensored es un ajuste fino del modelo Qwen/Qwen3.5-9B desarrollado por el usuario master-is-six. Se presenta como un modelo multimodal (image-text-to-text) de aproximadamente 9.400 millones de parámetros, especializado en generación de frontend web (HTML/CSS/JS/SVG), gráficos WebGL con Three.js y juegos interactivos, además de estar "abliterado" (sin mecanismos de rechazo) y post-entrenado en varias etapas.

El modelo parte de la base Qwen3.5-9B y aplica una combinación de técnicas que el autor denomina "abliteración de baja distorsión" junto con post-entrenamiento especializado en dominio frontend (SFT verificable más alineamiento). Según la model card, incorpora técnicas como NSP-MoE (con 176 subespacios activos), SimPO con Split-Graph y "Whitened Rank-3 Oblique Spectral-HC", manteniendo el módulo visual intacto.

Es relevante para desarrolladores que necesitan un modelo compacto capaz de generar páginas web completas y autocontenidas, con capacidad de ejecutarse en GPUs de consumo (el autor afirma que corre en aproximadamente 5 GB de VRAM con su cuantización GGUF DP-5GB) y con licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5, con post-entrenamiento NSP-MoE |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (NSP-MoE se aplica como técnica de post-entrenamiento, no como arquitectura MoE de inferencia) |
| Longitud de contexto | no disponible (la evaluación se realizó con max_model_len=8192) |
| Tipos de cuantizacion | GGUF en 6 niveles (repo companion), además de BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (repo separado), mmproj-F16 para el proyector visual |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer multimodal con capacidad de procesamiento de imagen y texto. El autor aplica un post-entrenamiento en varias etapas que combina SFT verificable sobre HTML/CSS/JS/SVG con alineamiento mediante SimPO (Split-Graph, tau=0.02). La técnica NSP-MoE activa 176 subespacios core tanto en SFT como en SimPO. Adicionalmente se aplica una "abliteración de baja distorsión" mediante Whitened Rank-3 Oblique Spectral-HC (s=0.85), que según el autor elimina los mecanismos de rechazo con mínima pérdida de capacidades, dejando el módulo `model.visual` completamente intacto.

El entrenamiento se realizó con AdamW completo. La model card menciona que el modelo fue entrenado durante 1 época con NSP-MoE, lo que el autor reconoce como un compromiso frente a LoRA vanilla de 2 épocas en algunas suites (por ejemplo, en viral_showstopper_24). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la especialización en frontend.

## Capacidades

- Generación de texto y razonamiento general, heredadas de Qwen3.5-9B.
- Generación de código frontend: HTML, CSS, JavaScript y SVG en archivos únicos autocontenidos.
- Gráficos 3D y WebGL con Three.js (100% en las suites 3d_webgl según la model card).
- Generación de visualizaciones de datos (dataviz) e imágenes externas zero-shot.
- Creación de juegos interactivos y experiencias web con movimiento y SDF (craft_motion_sdf).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector visual incluido.
- Capacidades multilingües limitadas a inglés y chino.
- Modelo "abliterado": no presenta rechazos ante peticiones que otros modelos alineados rechazarían.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no confirmadas explícitamente.

## Casos de uso

- Generación de landing pages y sitios de una sola página: el modelo produce HTML/CSS/JS autocontenidos en una sola pasada, adecuado para prototipado rápido de frontend sin dependencias externas.
- Prototipado de escenas 3D con Three.js: dado su rendimiento del 100% en las suites 3d_webgl, es útil para generar demos interactivas de WebGL directamente desde una descripción textual.
- Creación de visualizaciones de datos interactivas: la suite dataviz (90%) indica que puede generar gráficos y dashboards con código listo para ejecutar en navegador.
- Desarrollo de juegos interactivos web: la suite interactive_game (90-100%) respalda su uso para generar mecánicas de juego simples en HTML/JS.
- Maquetación responsive: con mobile_ok en torno al 86,7-100% en las suites evaluadas, puede emplearse para generar layouts que funcionen en dispositivos móviles.
- Iteración de UI asistida por imagen: al ser multimodal, puede recibir capturas o mockups y generar código que los reproduzca (zero_ext_img 100%).
- Entornos de desarrollo con requisitos de contenido sin filtros: al estar abliterado, encaja en flujos donde se necesita generación sin rechazos, siempre bajo responsabilidad del operador.
- Despliegue en hardware de consumo: con la cuantización DP-5GB del repo GGUF, puede ejecutarse en GPUs de gama media para herramientas de generación de código en local.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks oficiales (100% del test split) comparando con el modelo base Qwen/Qwen3.5-9B, pero los valores numéricos de esa tabla no están presentes en la información proporcionada (la tabla aparece con cabecera pero sin filas de datos). Los benchmarks propios del autor (suites internas, no estándar) sí están disponibles:

| Suite (interna del autor) | Resultado | Notas |
|---|---|---|
| frontend_50 (4096 tok) | 86,0% (avg L1 0,9098) | 3d_webgl 100% (10/10), dataviz 90%, interactive_game 90%, zero_ext_img 100% |
| web_hard_30 (4096 tok) | 83,33% (avg L1 0,9107) | +13,3 pp frente a Base Qwen4-35B (70,0%), 3d_webgl 100% (6/6), mobile_ok 86,7% |
| craft_motion_sdf_20 | 75,0% (avg L1 0,8700) | 3d_webgl 100% (8/8), interactive_game 100%, mobile_ok 100% |
| viral_showstopper_24 | 62,5% (avg L1 0,7625) | procedural_svg 100% |

Los benchmarks estándar (IFEval, GSM8K, ARC-Challenge, HumanEval+) fueron ejecutados según la model card con vLLM 0.34.0, lm-evaluation-harness 0.4.13 y EvalPlus 0.3.1, pero sus resultados numéricos no se incluyen en la información disponible. No se deben asumir valores concretos para esos benchmarks.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB (según la propia model card), lo que requiere una GPU de 24 GB o más (RTX 3090/4090, A10G, L4 no suficiente).
- VRAM estimada con cuantización DP-5GB (GGUF): aproximadamente 5 GB, apta para GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 o superiores.
- El repo safetensors completo ocupa 38,2 GB, por lo que se recomienda el repo GGUF para inferencia local.
- Opciones de despliegue: vLLM (usado en la evaluación oficial), llama.cpp, Ollama y LM Studio mediante los GGUF del repo companion; transformers para fine-tuning y merging.
- Proyector visual: requiere mmproj-F16 para las capacidades multimodales en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored | 9,4B | no disponible (evaluado a 8192) | Frontend/WebGL + abliterado | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Multimodal generalista | Apache-2.0 (según base) | Hugging Face |
| Qwen4-35B-A3B (referenciado por el autor) | 35B (MoE, 3B activos) | no disponible | Generalista MoE | no disponible | Hugging Face (repo del mismo autor) |

La comparación directa con el base Qwen3.5-9B en benchmarks estándar no puede completarse porque los valores numéricos de la tabla oficial no están en la información disponible. El autor afirma una ventaja de +13,3 pp sobre Qwen4-35B-A3B en su suite web_hard_30, pero se trata de una métrica propia no verificable de forma independiente.

## Limitaciones y advertencias

- Modelo abliterado: elimina los mecanismos de rechazo, por lo que puede generar contenido inapropiado, ofensivo o inseguro. El despliegue en producción requiere filtros externos y políticas de uso claras.
- Riesgo de alucinación: como todo modelo de 9B, puede inventar APIs, propiedades CSS o funciones de Three.js inexistentes; el código generado debe validarse.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Los benchmarks propios del autor (frontend_50, web_hard_30, etc.) no son estándar ni han sido verificados de forma independiente; los resultados de benchmarks estándar no están disponibles en la información proporcionada.
- Entrenado con 1 época de NSP-MoE, lo que el propio autor reconoce como un compromiso en algunas suites frente a configuraciones LoRA de 2 épocas.
- El contexto máximo no está documentado; la evaluación se realizó a 8192 tokens, por lo que no se debe asumir una ventana mayor.
- Aunque la licencia es Apache-2.0, el uso comercial del modelo abliterado puede conllevar riesgos reputacionales y legales según la jurisdicción y el contenido generado.
- Repo con solo 161 descargas y 0 likes en el momento de la ficha: ecosistema pequeño, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Repo GGUF companion: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Artefactos de evaluación: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Suite del autor (referencia en model card): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
