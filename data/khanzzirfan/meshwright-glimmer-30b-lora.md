# khanzzirfan/meshwright-glimmer-30b-lora

## Resumen

Meshwright es un proyecto de generación de assets 3D low-poly para videojuegos a partir de una descripción en lenguaje natural. Lo publica el usuario independiente khanzzirfan y se construye sobre el modelo base Muse Glimmer 30B (licencia Apache 2.0), del que no se dispone de información adicional en la documentación proporcionada. El repositorio combina dos artefactos: la configuración de despliegue de la versión v1 (un Modelfile de Ollama y un system prompt ajustado) y un adaptador LoRA experimental denominado glimmer-v4 que aborda la generación de mallas como texto.

La aportación principal de la v1 no son pesos nuevos, sino un system prompt congelado tras tres rondas de evaluación y unos ajustes de muestreo (temperatura 0,7, top_p 0,95) empaquetados como modelo de Ollama. El modelo produce una página HTML autocontenida con Three.js que construye el asset a partir de piezas nombradas, lo previsualiza y ofrece un botón de exportación a GLB compatible con Godot, Unity y Blender. Un script generador opcional añade muestreo adaptativo, validación en Chromium headless, reparación de errores y anclaje al suelo.

El interés actual del proyecto reside en su enfoque práctico de text-to-3D orientado a prototipado rápido de assets para game jams y pipelines de preproducción, con métricas de validez medidas sobre un conjunto de 48 briefs. El adaptador LoRA incluido (glimmer-v4) es una vía anterior, experimental y no recomendada por el propio autor frente a la pista de código GLB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only (Muse Glimmer 30B); la pista v1 no añade pesos y se apoya en el prompt del sistema |
| Parametros totales | 30B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX en el tag de Ollama `muse-glimmer:30b-mlx` (unos 19 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); Modelfile de Ollama para la pista v1 |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA (librería PEFT) sobre Muse Glimmer 30B, un modelo base del que la documentación proporcionada no detalla arquitectura interna, número de tokens de entrenamiento ni composición del dataset. El adaptador glimmer-v4 se entrenó para escribir mallas como texto, una aproximación que el autor califica de experimental y que queda por detrás de la pista principal basada en código GLB. El repositorio incluye `adapter_config.json`, `adapter_model.safetensors` y `loss.json`, pero no se publican cifras de pérdida ni detalles del proceso de ajuste.

La pista recomendada, Meshwright v1, no entrena pesos: fija un system prompt (versión "v3", congelada tras tres rondas de benchmarking) y unos parámetros de muestreo, y se empaqueta como modelo de Ollama sobre la variante 4-bit MLX del modelo base. El autor menciona un LoRA para la pista GLB, entrenado sobre las salidas filtradas del propio modelo (el dataset compañero `meshwright-glimmer-30b-lora-distill`), planificado para una futura v2. No se especifican innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de código Three.js: produce una página HTML autocontenida que construye un asset 3D a partir de piezas nombradas y lo previsualiza.
- Exportación a GLB: el HTML incluye un botón de exportación que genera un archivo `asset.glb` importable en Godot, Unity y Blender.
- Assets animados: las peticiones con animación transportan la animación dentro del propio GLB.
- Generación de conjuntos y props: cubre props estáticos, assets animados y pequeños sets de objetos.
- Reparación guiada: el generador puede pedir al modelo que corrija errores de validación o que reconecte piezas flotantes.
- Modo thinking: el modelo base lo soporta, pero todas las mediciones publicadas se hicieron con thinking desactivado (`--think=false`); con thinking activado el autor lo describe como más lento y no probado.
- Idiomas: únicamente inglés.

## Casos de uso

- Prototipado rápido de assets para game jams: una descripción de una línea produce un GLB importable en Godot o Unity en torno a 60-70 segundos en un M3 Max, suficiente para iterar sobre la marcha sin modelador.
- Preproducción de props para escenarios: briefs con piezas concretas (por ejemplo, "un pozo de piedra con tejado de madera y un cubo atado a una cuerda") generan geometría reconocible que sirve como bloqueo de escala y composición antes de la producción final.
- Generación de dioramas y escenas pequeñas: el autor documenta un diorama de aldea construido a partir de 26 assets generados, útil para maquetas de escenarios o pruebas de iluminación.
- Integración en pipelines de Blender: los GLB exportados importan en Blender (verificado en la versión 5.2) con una pieza por color, lo que facilita la separación y el retocado posterior.
- Generación por lotes con validación automática: el script `scripts/glb_generate.py` permite lanzar briefs en lote con muestreo best-of-3, validación en Chromium headless y anclaje al suelo, adecuado para poblar catálogos de assets de baja poligonización.
- Docencia y demostraciones de text-to-3D: el flujo completo (prompt, HTML, exportación GLB) es autocontenido y reproducible en un portátil Apple Silicon con Ollama 0.32.7 o superior.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre un conjunto de 48 briefs retenidos, con validador Chromium headless que carga la página, pulsa Export GLB y verifica el archivo. "Assembled" es una comprobación geométrica propia: las piezas se tocan formando un objeto y este descansa sobre el suelo.

| Configuracion | GLB valido | Assembled (de todos los briefs) | Muestras por brief | Segundos por brief (M3 Max) |
|---|---|---|---|---|
| Muestra unica (`ollama run`), 4 semillas | 87,5-97,9 % | 56-75 % | 1 | ~60-70 |
| Generador: best-of-3 adaptativo + reparacion + anclaje al suelo | 47/48 (97,9 %) | 44/48 (91,7 %) | 1,38 | 84,5 |

El autor advierte que el 91,7 % de "assembled" del generador se selecciona por construcción y no constituye una puntuación de calidad visual. Una primera pasada no ciega calificó como "buena" aproximadamente una cuarta parte de las muestras únicas válidas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tag de Ollama usa la variante 4-bit MLX del modelo base, de unos 19 GB, por lo que requiere memoria unificada o VRAM de al menos esa magnitud.
- GPU recomendadas: Apple Silicon; el autor reporta ejecución en un M3 Max con 96 GB a 60-70 segundos por asset en muestra única y 84,5 segundos de media con el generador.
- GPU de consumo: no se documenta soporte para GPUs NVIDIA de consumo; el empaquetado publicado es MLX para Apple Silicon.
- Opciones de despliegue: Ollama 0.32.7 o superior con el tag `khanzz_irfan/meshwright-glimmer-30b-lora:v1`; para otros runtimes, usar `system_prompt.txt` como mensaje de sistema con temperatura 0,7 y top_p 0,95.
- Latencia y throughput: aproximadamente 60-70 segundos por brief en muestra única y 84,5 segundos con el generador en un M3 Max; no se publican cifras para otras plataformas.
- Red: la página generada carga Three.js 0.160.0 desde jsDelivr, por lo que el navegador necesita acceso a internet.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. El propio autor sitúa la pista v1 como un ajuste de prompt sobre Muse Glimmer 30B, sin pesos nuevos, lo que dificulta una comparación directa con otros sistemas text-to-3D. No disponible.

## Limitaciones y advertencias

- La calidad visual no está evaluada a ciegas: en una primera pasada no ciega, solo alrededor de una cuarta parte de las muestras únicas válidas se consideraron "buenas"; el resto son reconocibles pero simples.
- Predominan las formas simples; por ejemplo, el casco de un barco puede salir como una losa plana. Los briefs que enumeran piezas concretas obtienen mejores resultados.
- El conjunto de evaluación de 48 briefs es pequeño; el intervalo de confianza de la tasa de acierto en muestra única ronda ±6-10 puntos.
- Corrección del 22 de noviembre de 2026: los resultados se publicaron inicialmente como 48/48 válidos y 45/48 assembled; una selección (un puesto de mercado) tenía posiciones de pieza NaN que el validador no detectó y que Blender rechaza. El validador ahora falla esos archivos (`nan_transform`) y el generador los reintenta.
- El adaptador LoRA glimmer-v4 es experimental y el propio autor recomienda la pista de código GLB frente a él.
- Todas las mediciones se hicieron con thinking desactivado; el comportamiento con thinking activado no está probado y es más lento.
- El modelo solo soporta inglés.
- La licencia es Apache 2.0, pero el proyecto es independiente y no está afiliado ni respaldado por Meta; conviene verificar las condiciones del modelo base para uso comercial.
- La página generada depende de un CDN externo (jsDelivr) para cargar Three.js, lo que introduce una dependencia de red en tiempo de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khanzzirfan/meshwright-glimmer-30b-lora
- Repositorio del proyecto y script generador: https://github.com/khanzzirfan/meshwright-glimmer-30b-lora
- Dataset compañero para la v2: https://huggingface.co/datasets/khanzzirfan/meshwright-glimmer-30b-lora-distill
- Vídeo de demostración: https://huggingface.co/khanzzirfan/meshwright-glimmer-30b-lora/resolve/main/assets/meshwright_v1_film.mp4
- Modelo base: meta-models/Muse-Glimmer-30B (sin enlace público en la información disponible)
