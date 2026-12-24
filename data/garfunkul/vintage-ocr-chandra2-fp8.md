# garfunkul/vintage-ocr-chandra2-fp8

## Resumen

Chandra 2 FP8 es una adaptación del modelo OCR Chandra 2 de Datalab, preparada por el usuario garfunkul para el re-OCR masivo de libros antiguos (ediciones anteriores a 1930). El paquete incluye el verificador en cuantización FP8 dinámica (mirror de `dangvansam/chandra-ocr-2-FP8-dynamic`), un cabeza borrador EAGLE-3 entrenada sobre las propias salidas de Chandra en 19.600 páginas de libros pre-1930 (experimento E12) y un borrador DFlash de difusión por bloques (experimento E13) que se midió pero no se adoptó en producción.

El verificador se basa en un lector Qwen3.5-4B con 24 capas GDN y 8 capas de atención, cuantizado a FP8 dinámico. Su valor principal está en el pipeline de decodificación especulativa: con el cabeza EAGLE-3 y k=5 tokens, el modelo procesa una página en 0,1785–0,1815 s (RTX PRO 6000) frente a 0,247–0,264 s en decodificación plano, con una tasa de aceptación del 73 % y 4,65 tokens confirmados por paso. Este es el recetario de servicio real empleado en la pasada de matemáticas de diciembre de 2026.

Es relevante ahora porque documenta no solo un modelo OCR cuantizado, sino un flujo completo de decodificación especulativa listo para producción (flags de vLLM 0.35.0, backend Triton, caché KV en FP8, formato exacto de petición), con métricas medidas en siete RTX 5090 y RTX PRO 6000, una tarea habitualmente huérfana de recetas reproducibles en modelos de visión-lenguaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (base Qwen3.5-4B: 24 capas GDN lineales + 8 capas de atención) |
| Parametros totales | Aproximadamente 4B (derivado de Qwen3.5-4B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 10.000 tokens (`--max-model-len 10000` en el recetario) |
| Tipos de cuantizacion | FP8 dinámico (verificador); caché KV opcional en FP8; borrador EAGLE-3 en formato speculators |
| Idiomas soportados | en, de, fr, la |
| Licencia | openrail (OpenRAIL-M heredada de Datalab) |
| Formato de pesos | safetensors (vLLM) |
| Libreria | vllm 0.35.0 |
| Tamaño del repositorio | 12,0 GB |
| Modelo base | datalab-to/chandra-ocr-2 |
| Metodo de decodificacion especulativa | EAGLE-3 (k=5) y DFlash (borrador bloque 16, no adoptado) |

## Arquitectura y entrenamiento

El verificador es un lector Qwen3.5-4B con 24 capas GDN (gated delta network) lineales seguidas de 8 capas de atención completa, cuantizado en FP8 dinámico. La cabeza EAGLE-3 se entrenó durante 5 épocas en una H100 con el entrenador `vllm-project/speculators`, learning rate 1e-4 y vocabulario de borrador de 32k tokens. El conjunto de entrenamiento fueron 2.800 volúmenes de Internet Archive × 8 hojas a 1.540 px (marco de mapa de errores), con objetivos equivalentes a las salidas greedy propias de Chandra bajo la receta de producción. DFlash se entrenó con 2 épocas, learning rate 1e-4, bloque de 16 y capas auxiliares 2, 6, …, 30, con arranque en caliente desde `z-lab/Qwen3.5-4B-DFlash`.

La innovación técnica clave es la cadena de decodificación especulativa sobre OCR: el cabeza EAGLE-3 acepta el 73 % de los borradores y produce 4,65 tokens confirmados por paso, reduciendo el tiempo por página de 0,247–0,264 s a 0,1785–0,1815 s en RTX PRO 6000 (factor 1,31–1,45×). Se añade `--attention-backend TRITON_ATTN`, que aceleró el paso de verificación multi-token 1,12–1,13× sobre FLASH_ATTN (0,1593 vs 0,1789 s), y `--kv-cache-dtype fp8`, que permite almacenar los 64 slots completos en una RTX 5090 (en bf16 solo caben ≈49) con mejora de 1,13–1,15× en 5090 y 1,065× en PRO 6000. Para DFlash se documenta una corrección de causalidad: vLLM 0.35 sirve capas de borrador causales mientras el entrenamiento usa la capa de atención completa bidireccional; `e13_native_config.py` genera un directorio con el `config.json` nativo que restaura la máscara de entrenamiento (+4 % tokens aceptados por borrador en Chandra, +14 % en el 0.8B).

## Capacidades

- OCR de libros antiguos con salida estructurada de layout (`ocr_layout` prompt del paquete `chandra.prompts`).
- Reconocimiento en inglés, alemán, francés y latín.
- Decodificación especulativa con EAGLE-3 (k=5) y DFlash (hasta 7 borradores) mediante `--speculative-config` en vLLM.
- Soporte de imágenes de hasta 6.291.456 píxeles (`max_pixels`), con preescalado mediante `chandra.model.util.scale_to_fit` y envío como PNG.
- Inferencia por lotes: 64 páginas en vuelo con batching continuo y `--max-num-seqs 64`.
- Modo determinista: temperatura 0, top_p 0,1, `max_tokens` 2.500–4.000 según el runbook.
- Caché de prefijos activada (`--enable-prefix-caching`) para reutilizar contexto en peticiones repetidas.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: el alcance es exclusivamente OCR.

## Casos de uso

- Re-OCR masivo de archivos bibliográficos: el paquete está calibrado para procesar 2.800 volúmenes de Internet Archive a 8 hojas cada uno con el prompt y el formato exactos del entrenamiento; la cuantización FP8 y la decodificación especulativa permiten reconstruir lotes completos de libros pre-1930 en una sola GPU.
- Digitalización de fondo antiguo en bibliotecas: el soporte de latín, alemán, francés e inglés cubre ediciones europeas tempranas; el modelo emite layout estructurado, apto para generar XML/JSON de páginas para catálogos.
- Pasada de matemáticas sobre libros antiguos (el escenario de producción descrito): con temperatura 0 y la receta exacta, la mediana de distancia de contenido frente a gold de frontera es del 1,2 % en páginas limpias y del 4,2–7,3 % en celdas difíciles.
- Servicio de OCR en tiempo real con GPU de consumo: en RTX 5090 se obtienen 0,223–0,235 s/página con el recetario Triton + FP8 KV; apto para interfaces de consulta interactiva sobre digitalizaciones.
- Evaluación comparativa de cabezas especulativas: el repositorio incluye los checkpoints EAGLE-3, DFlash y sus archivos de gate para reproducir los experimentos de aceptación (4,65 y 5,74 tokens/paso respectivamente).
- Benchmarking de pipelines vLLM: las métricas de backend de atención (FLASH_ATTN vs TRITON_ATTN) y de caché KV (bf16 vs FP8) sirven como caso de prueba reproducible para versiones de vLLM 0.35.0 en despliegues de visión-lenguaje.
- Investigación sobre OCR multilingüe con requisitos de determinismo: el recetario fija temperatura 0 y top_p 0,1, lo que hace reproducible la salida entre máquinas y facilita estudios de estabilidad.

## Benchmarks y rendimiento

| Decodificador | RTX PRO 6000 (s/página) | Factor vs plano | Tokens confirmados/paso | Notas |
|---|---:|---:|---:|---|
| Plano | 0,247–0,264 | 1,0 | 1 | 0,312 s/página en RTX 5090 en la pasada de matemáticas |
| EAGLE-3, k=5 | 0,1785–0,1815 | 1,31–1,45 | 4,65 | 73 % de borradores aceptados; 1,51× en H100 con k=3 |
| EAGLE-3, k=5, TRITON_ATTN | 0,1593 vs 0,1789 con FLASH_ATTN | 1,12–1,13× sobre el backend por defecto | 4,6 | Decodificación plano sin cambios (0,259 vs 0,263) |
| EAGLE-3 + TRITON_ATTN + FP8 KV | 5090: 1,13–1,15×; PRO 6000: 1,065× | Sobre receta Triton | 4,6 | En 5090 bf16 KV cabe en ≈49 de 64 slots; base 0,223–0,235 s/página |
| DFlash, 7 borradores | 0,1778 | 1,48 | 5,74 | Empata con la cabeza EAGLE-3 (1,02×); con 15 borradores baja a 0,201 s |

Fidelidad de texto: ambos borradores se mantienen dentro de la banda de ruido por batching de la decodificación plano (distancia normalizada mediana 0,004, ≈6 % de páginas por encima de 0,10 frente a un control plano-vs-plano del 6,0 %). Calidad de Chandra en esos libros: distancia mediana de contenido frente a gold de frontera de 1,2 % en páginas limpias y 4,2–7,3 % en celdas difíciles (REVIEW2_HARD). No hay tablas de benchmarks estándar (MMLU, HumanEval, GSM8K): el modelo es un lector OCR y las métricas publicadas son de tiempo por página y distancia de contenido.

## Requisitos de hardware

- GPU objetivo: RTX PRO 6000 y RTX 5090 en el recetario de producción (12 GB de pesos FP8 más caché KV; VRAM exacta no disponible).
- Compatibilidad con GPU de consumo: sí, en RTX 5090 (32 GB); con bf16 la caché solo admite ≈49 de 64 slots, mientras que FP8 KV restaura los 64.
- H100: empleada para entrenar la cabeza EAGLE-3 (5 épocas); en inferencia se reporta 1,51× con k=3 sobre plano.
- Software: vLLM 0.35.0 con `--attention-backend TRITON_ATTN`, `--kv-cache-dtype fp8`, `--mamba-ssm-cache-dtype float16`, `--enable-prefix-caching`, `--no-enforce-eager` y `--gpu-memory-utilization 0.90`.
- Concurrencia: `--max-num-seqs 64` y `--max-num-batched-tokens 4096`, con lotes de 64 páginas en vuelo.
- Throughput y latencia medidos: 0,1593–0,1815 s/página en RTX PRO 6000 y 0,223–0,235 s/página en RTX 5090 con la receta Triton + FP8 KV.
- Opciones de despliegue adicionales (llama.cpp, Ollama, TGI): no disponibles en la información proporcionada; el paquete está orientado a vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion especulativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garfunkul/vintage-ocr-chandra2-fp8 | ≈4B (Qwen3.5-4B) | 10.000 | EAGLE-3 k=5 y DFlash; 1,31–1,48× | openrail | Repositorio privado; pesos de 12 GB |
| dangvansam/chandra-ocr-2-FP8-dynamic | ≈4B | No disponible | No incluida | OpenRAIL-M | Hugging Face (fuente del mirror) |
| datalab-to/chandra-ocr-2 | ≈4B | No disponible | No incluida | OpenRAIL-M | Hugging Face (modelo base) |
| z-lab/Qwen3.5-4B-DFlash | ≈4B + borrador | No disponible | Arranque en caliente de DFlash | No disponible | Hugging Face (base del borrador) |

## Limitaciones y advertencias

- El cabeza EAGLE-3 se entrenó exactamente con el prompt `ocr_layout`, temperatura 0, top_p 0,1, PNG y preescalado mediante `scale_to_fit`; cualquier otro prompt o entrada JPEG reduce la aceptación y el rendimiento.
- El repositorio se declara privado en la propia model card; el acceso a los pesos no está garantizado.
- La cabeza EAGLE-3 y el borrador DFlash se entrenaron para investigación no comercial sobre salidas de Chandra y se liberan bajo OpenRAIL-M; las restricciones de uso de OpenRAIL-M se aplican al verificador FP8 y a los borradores.
- vLLM 0.35 sirve los checkpoints DFlash en formato speculators con causalidad en todas las capas del borrador, lo que discrepa del entrenamiento bidireccional; sin `e13_native_config.py` la aceptación cae aproximadamente un 4 % por borrador en Chandra.
- El uso de `--kv-cache-dtype fp8` introduce una ligera degradación de fidelidad de texto, dentro de la banda de ruido del batching plano según las mediciones, pero no idéntica bit a bit a bf16.
- No hay resultados de benchmarks estándar de razonamiento o código: no debe usarse como modelo generalista.
- Sesgos y alucinación: la model card no documenta análisis de sesgos; en OCR, los errores se manifiestan como transcripciones incorrectas y la métrica de contenido reporta hasta un 7,3 % de distancia en celdas difíciles.
- Cobertura lingüística limitada a inglés, alemán, francés y latín; otros idiomas no están soportados.
- No se documenta la política de tool calling, agentes ni seguridad de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/garfunkul/vintage-ocr-chandra2-fp8
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Fuente del verificador FP8: https://huggingface.co/dangvansam/chandra-ocr-2-FP8-dynamic
- Base del borrador DFlash: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Entrenador de decodificación especulativa: https://github.com/vllm-project/speculators
