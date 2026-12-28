# mintucode/pokemon-image-recognition

## Resumen

`mintucode/pokemon-image-recognition` es un paquete de inferencia en ONNX y safetensors para clasificación de imágenes de Pokémon, desarrollado por el usuario mintucode. Reconoce 1.351 formas que cubren las 1.025 especies de las generaciones 1 a 9 (#1–#1025), incluyendo formas regionales, Mega Evoluciones, Gigantamax, Cap, Cosplay y otras variantes, sobre arte 2D, cartas coleccionables, capturas de anime, peluches, figuras y fotos de cámara real. La versión publicada es la 2.0.0.

La arquitectura combina la torre visual de `google/siglip-base-patch16-224` con una cabeza de prototipos por similitud coseno normalizada, con embeddings L2-normalizados de dimensión 768. Los prototipos se construyen con pesos multimodales (0,55 visual SigLIP + 0,45 ensamblado de texto multi-prompt), lo que permite robustez ante cambio de dominio sin reentrenar la torre visual.

Su relevancia inmediata es práctica: el repositorio pesa 0,8 GB en total y exporta un ONNX INT8 de unos 97,6 MB que incluye una compuerta `IsPokemonGate` para rechazar imágenes que no son Pokémon. No requiere PyTorch, `transformers`, FAISS, SQLite ni llamadas a PokéAPI en tiempo de ejecución, y funciona tanto en servidor como en navegador con `onnxruntime-web`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre visual `google/siglip-base-patch16-224` (ViT) + cabeza de prototipos coseno normalizada; dimensión de embedding 768 |
| Parametros totales | No disponible el total exacto; la cabeza de clasificación tiene 1.351 × 768. El ONNX INT8 ocupa 97,6 MB y el FP32 358,5 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224×224 en patch 16) |
| Tipos de cuantizacion | FP32, FP16 e INT8 (QUInt8 en MatMul/Gemm); INT8 es el formato por defecto |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (dinámico de archivo único, con `IsPokemonGate`), `pokemon_head.safetensors` y `pokemon_head.pt` para la cabeza (1351 × 768) |

## Arquitectura y entrenamiento

El modelo reutiliza la torre de visión de `google/siglip-base-patch16-224` y la transforma en un clasificador de 1.351 formas mediante prototipos en el espacio de embeddings de 768 dimensiones. Cada prototipo se obtiene mezclando pesos de dos fuentes: un 0,55 de características visuales SigLIP sobre arte oficial y un 0,45 de un ensamblado de prompt de texto multimodales (foto real, peluche o figura, arte oficial o carta, nombre y tipo). La inferencia calcula el embedding L2-normalizado de la imagen y lo compara por similitud coseno contra las 1.351 prototipos.

No se especifican en la información disponible ni el número de tokens ni la composición del dataset de entrenamiento, ni si hubo RLHF o DPO (no procede en un clasificador de visión). La innovación destacable es la construcción de prototipos multimodales para mitigar el cambio de dominio: los clasificadores convencionales fine-tuneados con arte 2D rinden peor sobre peluches, figuras o fotos con cámara, mientras que este esquema mantiene buenas métricas en ambos dominios. Además, el paquete integra `IsPokemonGate` en el propio ONNX para detección fuera de distribución (rechazo de imágenes no Pokémon) y exporta cabezas alternativas en safetensors y PyTorch.

## Capacidades

- Clasificación de imágenes de Pokémon en 1.351 formas, cubriendo formas por defecto, regionales, Mega Evolución, Gigantamax, Cap y Cosplay de las generaciones 1 a 9.
- Reconocimiento cruzado de dominio: arte 2D, cartas, capturas de anime, peluches, figuras y fotos de cámara real.
- Detección fuera de distribución integrada (`IsPokemonGate`) que devuelve "Not recognized as a Pokémon" en lugar de una predicción falsa.
- Salida con hasta top-5 más metadatos estructurados (tipos, estadísticas, descripción de tres líneas, familia evolutiva) mediante `labels.json`.
- Ejecución en navegador con `onnxruntime-web`, privacidad total sin subida a servidor.
- Ejecución en dispositivos de borde y backends con solo `onnxruntime`, `pillow` y `numpy`.
- No aplica tool calling, agentes, razonamiento multi-paso ni capacidades de visión generativa; el modelo es un clasificador.

## Casos de uso

- Bots de Discord (Pokétwo y similares): el modelo resuelve la identificación de la imagen del juego en milisegundos y puede devolver tipos, estadísticas y familia evolutiva desde `labels.json` sin consultas externas.
- Aplicación web de Pokédex privada: con `onnxruntime-web` y el modelo INT8 de 97,6 MB, la inferencia se ejecuta dentro del navegador sin enviar imágenes al servidor, mostrando top-5 y metadatos de la ficha.
- Sistema de galería o inventario personal: clasificación por lotes de fotos de cartas y figuras para etiquetar automáticamente colecciones; el INT8 mantiene 96,67 % top-1 y 100 % top-5 en la muestra estratificada de 120 formas.
- Reconocimiento de variantes regionales y Mega Evoluciones en trading: detección de formas como `raichu-alola` (99,95 % de confianza) o `charizard-mega-x` (99,83 %) en fotos de cartas.
- Control de contenido en foros y chats: la compuerta `IsPokemonGate` filtra imágenes que no son Pokémon y evita confusiones del clasificador en mensajes no relacionados.
- Integración en apps móviles de cámara en tiempo real: el formato ONNX INT8 (37,9 ms de latencia media en CPU) permite streaming a baja latencia en dispositivos con CPU moderadas.
- Herramienta de accesibilidad o asistencia: identificación rápida de personajes para usuarios con baja visión mediante descripción de tipos y descripción en tres líneas.

## Benchmarks y rendimiento

Evaluación local sobre CPU (`CPUExecutionProvider`, lote 1, un hilo) con una muestra estratificada determinista de 120 formas de generaciones 1 a 9, más una foto fuera de dominio de un peluche 3D de Pikachu.

| Formato | Tamano | Reduccion | Top-1 (120 formas) | Top-5 (120 formas) | Peluche 3D de Pikachu | Latencia CPU media |
|---|---|---|---|---|---|---|
| FP32 (baseline) | 358,5 MB | — | 95,83 % (115/120) | 100,00 % (120/120) | 86,44 % | 37,0 ms |
| FP16 | 179,5 MB | -49,9 % | 95,83 % (115/120) | 100,00 % (120/120) | 86,53 % | 81,7 ms |
| INT8 (por defecto) | 97,6 MB | -72,8 % (3,7× menor) | 96,67 % (116/120) | 100,00 % (120/120) | 82,60 % | 37,9 ms |

Predicciones representativas del modelo INT8:

| Dominio | Entrada | Prediccion #1 | Confianza | Latencia |
|---|---|---|---|---|
| Peluche 3D | Pikachu plush | Pikachu | 82,60 % | 36,4 ms |
| Arte 2D | pikachu | Pikachu | 99,19 % | 36,4 ms |
| Variante regional | raichu-alola | Raichu Alola | 99,95 % | 36,4 ms |
| Mega Evolucion | charizard-mega-x | Charizard Mega X | 99,83 % | 36,4 ms |
| Arte 2D | charizard | Charizard | 99,13 % | 36,4 ms |

No se han publicado resultados de benchmarks en la información disponible más allá de esta evaluación interna; no hay datos de MMLU, HumanEval, GSM8K ni comparaciones externas.

## Requisitos de hardware

- VRAM estimada: el ONNX INT8 (97,6 MB) cabe en prácticamente cualquier GPU o incluso en CPU; el FP16 (179,5 MB) y el FP32 (358,5 MB) requieren menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime; para servidor, A100, H100 o L4 sobran para este tamaño, y una RTX 4090 o incluso RTX 3050 son suficientes.
- Cabe en GPU de consumo: sí, ampliamente, en cualquier GPU consumer actual; incluso funciona sin GPU en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, Android, iOS), `onnxruntime-web` en navegador, servidor de inferencia propio con FastAPI o similar; no es necesario vLLM, llama.cpp ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: 37,9 ms de latencia media por imagen en CPU con INT8, lote 1 y un hilo; FP32 queda en 37,0 ms y FP16 en 81,7 ms en las mismas condiciones. El throughput en GPU no está publicado.

## Comparativa con modelos similares

No hay una comparativa publicada en la información disponible frente a otros clasificadores de Pokémon. Como referencia estructural, la torre visual parte de `google/siglip-base-patch16-224`:

| Modelo | Parametros | Contexto / entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mintucode/pokemon-image-recognition` | Torre SigLIP-base + cabeza 1.351×768 (ONNX INT8 97,6 MB) | Imagen 224×224, patch 16 | 1.351 formas / 1.025 especies | MIT | Hugging Face, ONNX y safetensors |
| `google/siglip-base-patch16-224` | ~200 M (torre base) | Imagen 224×224, patch 16 | Zero-shot abierto | Apache 2.0 | Hugging Face, transformers |
| Clasificadores Pokémon fine-tuneados genéricos | No disponible | No disponible | Variable | Variable | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de un clasificador cerrado sobre el catálogo Pokémon, los errores se concentran en formas visualmente muy similares.
- Riesgo de alucinación: no aplica como generación, pero sí existe riesgo de falsos positivos en imágenes ambiguas; la compuerta `IsPokemonGate` mitiga parte del problema fuera de dominio, aunque no es infalible.
- Limitaciones de contexto e idioma: los metadatos y prompts están en inglés (en); el modelo es de clasificación de imagen y no procesa texto de usuario.
- Calidad en dominios difíciles: en la evaluación interna el peluche 3D de Pikachu obtiene 82,60 % de confianza en INT8, frente a más del 99 % en arte 2D; el rendimiento en fotos reales de cámara no está cuantificado más allá de este caso.
- Licencia MIT: permite uso comercial y modificación siempre que se conserve el aviso de licencia; el autor declara que no se incluyen imágenes con derechos de autor en el paquete, solo pesos y metadatos.
- Caveats para producción: el paquete está pensado para no depender de PokéAPI en tiempo de ejecución; si se requiere información actualizada del Pokédex más allá de `labels.json`, habrá que gestionarla fuera del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mintucode/pokemon-image-recognition
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mintucode/pokemon-image-recognition-demo
- Torre visual base: https://huggingface.co/google/siglip-base-patch16-224
- Paper de SigLIP: https://arxiv.org/abs/2303.15343
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- PokéAPI (referencia de datos, no requerida en inferencia): https://pokeapi.co/
