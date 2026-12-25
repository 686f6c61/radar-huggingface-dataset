# Jsisushhdjs/BLOXBRAIN

## Resumen

BLOXBRAIN es un modelo de lenguaje de 0,5B parámetros derivado de Qwen/Qwen2.5-Coder-0.5B-Instruct mediante fine-tuning con QLoRA, especializado exclusivamente en la generación de juegos de Roblox en Luau. Lo publica el usuario Jsisushhdjs en Hugging Face y su propósito es muy acotado: dada una idea de juego, el modelo produce primero un plan compacto en JSON y a continuación un script completo de Luau. Esta especialización radical, junto con su tamaño reducido, permite ejecutarlo en dispositivos móviles Android con cuantización Q4_K_M (unos 380 MB).

El modelo se distribuye únicamente en formato GGUF cuantizado y está pensado para integrarse en la aplicación Android del autor, que lee un `catalog.json` del repositorio y descarga los pesos con verificación SHA-256. También puede cargarse con runners GGUF estándar como llama.cpp, LM Studio u Ollama. La versión recomendada es v0.3, que según la model card acierta el 5/5 de los planes JSON en un conjunto fijo de pruebas y genera scripts completos para simuladores de mascotas, tiendas con validación en servidor, obbies con checkpoints, tower defense y recompensas diarias.

Es relevante porque ilustra un patrón de especialización extrema sobre modelos base pequeños: en lugar de competir en capacidades generales, el modelo se restringe a un DSL y un dominio (Luau/Roblox) para maximizar la coherencia de la salida dentro de sus escasos recursos. El proyecto no tiene descargas ni likes en el momento de redactar esta ficha y su licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-0.5B-Instruct); no se detalla configuración interna |
| Parámetros totales | 494.032.768 (metadatos del Hub) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); no se listan otras en la información disponible |
| Idiomas soportados | no disponibles (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivos `bloxbrain-v03-q4.gguf`, `bloxbrain-v02-q4.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros orientado a generación de código, y se ha ajustado mediante QLoRA. La model card indica que el fine-tuning se realizó únicamente sobre datos de Lua/Roblox: corpus e instrucciones de Luau con licencia MIT, más ejemplos sintéticos del tipo «plan a script». El autor declara explícitamente que no se emplearon juegos con licencia libre de Roblox (uncopylocked), ni código minificado ni código de exploits.

No consta información sobre el número de tokens de entrenamiento, la composición exacta del dataset, si hubo etapas de RLHF o DPO, ni detalles arquitectónicos adicionales (posición del RoPE, tamaño de capas, heads, etc.). Tampoco se documenta el proceso de cuantización, por lo que la ficha no puede cuantificar pérdidas por cuantización. La única innovación técnica documentada es el formato de salida en dos fases: un plan JSON compacto seguido del script Luau, que el autor recomienda generar con decodificación greedy (temperatura 0) porque a 0,2 un modelo de 0,5B «se desvía e inventa APIs».

## Capacidades

- Generación de código Luau para Roblox a partir de una idea de juego.
- Producción de un plan estructurado en JSON antes del script (dos fases encadenadas).
- Generación de scripts completos para patrones concretos documentados: pet simulator, tienda con validación en servidor, obby con checkpoints, tower defense y recompensas diarias.
- Formato conversacional (`conversational` en los tags).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento de múltiples pasos, visión o audio.
- El dominio de salida está restringido a Luau/Roblox: el modelo «solo hace juegos de Roblox», según la propia model card.

## Casos de uso

- Generación de prototipos de minijuegos de Roblox: dado un enunciado como «simulador de mascotas con compra de huevos», el modelo emite el plan JSON y el script Luau base; su tamaño permite iterar rápidamente en local antes de llevar el código a Roblox Studio.
- Integración en aplicaciones Android: la propia app del autor descarga los GGUF desde el `catalog.json` del repo con verificación SHA-256 y ejecuta el modelo en el dispositivo, de modo que cualquier usuario puede generar scripts sin conexión.
- Asistente embebido en flujos de creación de contenido para creadores principiantes: con 0,5B parámetros y decodificación greedy, el modelo produce código dentro de un dominio muy limitado y evita la dispersión que aparecería en un modelo generalista mal alineado a Luau.
- Pruebas de concepto de infraestructura para modelos GGUF cuantizados: sirve como modelo de referencia de 0,5B para validar pipelines de despliegue (llama.cpp, LM Studio, Ollama) con un peso de 380 MB.
- Evaluación de especialización por dominio: permite comparar, en un caso controlado, cómo un modelo base de 0,5B se especializa mediante QLoRA en un DSL concreto y qué pierde en generalidad.
- Automatización de plantillas de scripting: para sistemas repetitivos en Roblox (por ejemplo, compras y recompensas diarias con validación en servidor), el modelo puede generar la estructura repetitiva que después se adapta manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

La única métrica declarada por el autor es del tipo «plan JSON correcto 5/5 sobre un conjunto fijo de prompts de prueba» para la versión v0.3, sin especificación del conjunto ni de los criterios de corrección. Se trata de una evaluación interna, no reproducible con los datos disponibles.

## Requisitos de hardware

- VRAM estimada: aproximadamente 380 MB con cuantización Q4_K_M (tamaño indicado en la model card); el repo completo ocupa 0,8 GB, lo que incluye las dos versiones (v0.2 y v0.3).
- Cabe en cualquier GPU consumer actual (incluso con 4 GB de VRAM) y en móviles Android, que es el objetivo declarado del autor.
- GPU recomendadas: no se publican recomendaciones; por tamaño, cualquier GPU con 2-4 GB de VRAM es sobrada.
- Opciones de despliegue: llama.cpp, LM Studio, loaders estilo Ollama y la aplicación Android propia del autor, que instala mediante `catalog.json` con verificación SHA-256.
- Configuración de inferencia recomendada por el autor: prompt de sistema específico, decodificación greedy (temperatura 0) y máximo de 800-1000 tokens para permitir que los scripts terminen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLOXBRAIN (Jsisushhdjs) | 0,494B | no disponible | Luau / Roblox | Apache-2.0 | GGUF, repo HF |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | no disponible en esta ficha | Código general (multilenguaje) | Apache-2.0 | Safetensors y GGUF en HF |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en esta ficha | Código general | Apache-2.0 | HF |

La comparación relevante es con su propio modelo base. El modelo base ofrece cobertura general de lenguajes de programación pero no está alineado al formato «plan JSON + script Luau»; BLOXBRAIN sacrifica generalidad y capacidad fuera del dominio para producir salidas más predecibles en Luau con decodificación greedy. No se conocen otros modelos públicos específicamente afinados para Luau/Roblox en el rango de 0,5B a partir de la información disponible.

## Limitaciones y advertencias

- El modelo no está diseñado para usos fuera de la generación de código Luau para Roblox; se desconoce su comportamiento en otras tareas.
- La model card advierte de que con temperatura 0,2 el modelo «se desvía e inventa APIs»; se recomienda explícitamente temperatura 0. En producción conviene validar cualquier API de Roblox que aparezca en la salida.
- Riesgo de alucinación de APIs de Roblox inherente a un modelo de 0,5B; no se han publicado evaluaciones sistemáticas que lo cuantifiquen.
- El conjunto de validación es de 5 prompts fijos, lo que no permite extrapolar fiabilidad a entradas arbitrarias.
- No hay datos de sesgos, idiomas soportados ni contexto máximo, por lo que no puede garantizarse calidad multilingüe.
- La cuantización Q4_K_M introduce pérdidas no documentadas respecto al modelo sin cuantizar.
- El repo no tiene descargas ni likes en el momento de esta ficha y la versión v0.4 está anunciada pero no publicada; la madurez del proyecto es baja.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base; los datasets declarados son MIT y sintéticos propios, sin datos de juegos uncopylocked, según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jsisushhdjs/BLOXBRAIN
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
