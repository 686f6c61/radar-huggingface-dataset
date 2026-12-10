# Counfield/Pieridae1.5-Max

## Resumen

Pieridae1.5-Max es una release de inferencia comprimida del modelo Mixture-of-Experts Qwen/Qwen3.8-Flash-Next, desarrollada por Counfield. El modelo base cuenta con 180.000 millones de parámetros, 48 capas y 512 expertos enrutados con top-10 activo. Pieridae1.5-Max lo comprime mediante la técnica propietaria CSQ v2 (Randomized Hadamard Transform combinada con cuantización E8P de 2 bits y CSQ-3 de 3 bits) hasta un artefacto de 52,07 GB, lo que equivale a una tasa efectiva de 2,1577 bits por peso MoE.

La propuesta del autor no es solo la compresión de pesos, sino un paquete completo de ejecución: incluye un runtime propio en PyTorch y Triton que escala automáticamente desde GPUs de 8 GB hasta más de 80 GB, atención de recuperación de contexto largo (QSA) con archivo de KV de 16K a 128K, un servidor HTTP compatible con la API de OpenAI con tool calling nativo en XML y JSON, y un solver de restricciones discretas (MTZ + Ω v2.2) accesible vía API.

Es relevante para desarrolladores que quieran ejecutar un modelo de escala 180B en hardware de consumo mediante streaming de expertos desde NVMe, a costa de una latencia muy elevada en los tiers bajos de VRAM. La licencia Apache 2.0 facilita su integración comercial, aunque el rendimiento real en GPUs pequeñas limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.8-Flash-Next), 48 capas, 512 expertos enrutados, top-10 activo |
| Parametros totales | 180.000 millones (modelo base) |
| Parametros activos | top-10 de 512 expertos por capa (número exacto no disponible) |
| Longitud de contexto | 16K / 32K / 128K mediante archivo QSA de KV, dimensionado automáticamente según RAM del host |
| Tipos de cuantizacion | CSQ v2: RHT + E8P 2-bit + CSQ-3 3-bit; 483 expertos a 2 bits y 29 a 3 bits por capa; 0 expertos a 1 bit; embeddings en bfloat16 exacto; lm_head en INT8 |
| Idiomas soportados | Inglés, turco y multilingüe (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.csq` propietarios (53 ficheros) + 128 shards PLE n-gram; runtime propio en PyTorch/Triton |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con 512 expertos enrutados y enrutamiento top-10. Pieridae1.5-Max no reentrena el modelo: aplica una compresión post-entrenamiento sobre los pesos MoE. La cuantización CSQ v2 combina una Randomized Hadamard Transform para reducir los valores atípicos, cuantización E8P de 2 bits (basada en retículos E8) y CSQ-3 de 3 bits, con una asignación por experto que garantiza que ningún experto quede a 1 bit. La calibración se realizó con 4.096 tokens de texto multilingüe real (inglés, turco, código y matemáticas). Los embeddings se conservan en bfloat16 exacto y la cabeza LM en INT8.

El paquete incorpora además una atención de recuperación de contexto largo denominada QSA (Query-Sparse Attention), preentrenada, que mantiene un archivo de KV expulsado de 16K a 128K tokens activado por defecto. El runtime `pieridae_engine.py` usa matemáticas FP16/FP32 y kernels Triton, sin dependencia de BF16 ni FP8, y aplica streaming de expertos fríos desde SSD NVMe cuando no caben en VRAM. Opcionalmente se incluye una sonda de incertidumbre epistémica calibrada que no altera los logits base, y un solver de restricciones discretas (MTZ + Ω v2.2) con verificación exacta en enteros de Python.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del modelo base Qwen3.8-Flash-Next.
- Tool calling nativo en formatos XML y JSON, integrado en el servidor compatible con OpenAI.
- Servidor HTTP/SSE compatible con la API de OpenAI (`/v1/chat/completions`), utilizable con el SDK oficial de OpenAI.
- Recuperación de contexto largo mediante QSA, con ventanas de 2K a 32K según el tier de VRAM detectado.
- Resolución de restricciones discretas vía `POST /v1/mtz/solve` y la herramienta `mtz_solve_constraints`: SAT booleano, restricciones lineales enteras/booleanas, 3-coloring de grafos, subset-sum entero exacto y vidrios de spin de Ising, con verificación exacta de testigos.
- Sonda opcional de incertidumbre epistémica calibrada, sin impacto en el texto generado (desplazamiento de logits de 0,0).
- Capacidades multilingües en inglés, turco y otros idiomas (composición exacta no disponible).
- CLI interactivo de terminal (`pieridae_chat_cli.py`) con soporte opcional de MTZ.

## Casos de uso

- Investigación en cuantización extrema: el paquete permite reproducir y evaluar la técnica CSQ v2 sobre un MoE de 180B, comparando la calidad frente al modelo base en bfloat16, con la ventaja de que todo el pipeline de inferencia está incluido.
- Despliegue de un modelo de gran escala en hardware de consumo: en GPUs de 22-24 GB (RTX 3090, RTX 4090) el runtime mantiene las 48 capas no-MoE residentes con una caché de expertos de 12.288 MB y ventana KV de 8.192 tokens, lo que permite experimentación local sin clúster.
- Servicio compatible con OpenAI en entornos controlados: el servidor HTTP/SSE permite sustituir un endpoint de OpenAI por el modelo local en aplicaciones existentes que usen el SDK oficial, útil para pruebas de integración y entornos con requisitos de privacidad.
- Automatización con tool calling: pipelines de agentes que necesiten invocar herramientas vía XML/JSON pueden apuntar al servidor local, aunque el throughput en GPUs pequeñas limita el uso a flujos de baja concurrencia.
- Resolución de problemas combinatorios: el endpoint `/v1/mtz/solve` resuelve SAT, programación lineal entera, 3-coloring y subset-sum con verificación exacta, adecuado para validación de soluciones en investigación operativa o verificación formal ligera.
- Evaluación de incertidumbre en producción: la sonda epistémica opcional permite registrar puntuaciones de confianza sin modificar las respuestas, útil en sistemas de enrutamiento a revisión humana.
- Experimentación con contexto largo: QSA con archivo de hasta 128K tokens en GPUs de 72 GB o más permite probar tareas de recuperación documental extensa en un modelo comprimido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de velocidad: en GPUs de 8 GB, los expertos fríos se transmiten desde SSD NVMe a aproximadamente 0,6-1,0 tokens por segundo con un pico de VRAM de 5,5-5,9 GB. En GPUs de 48-80 GB los expertos permanecen total o mayoritariamente residentes en VRAM, sin streaming desde disco, aunque no se especifica el throughput en esos tiers.

## Requisitos de hardware

- GPU NVIDIA con Compute Capability >= 7.0 (Volta, Turing, Ampere, Ada, Hopper, Blackwell) y al menos 8 GB de VRAM.
- Almacenamiento: unos 55 GB libres en SSD NVMe, obligatorio para el streaming de expertos fríos en GPUs de 8-24 GB.
- RAM del sistema: 16 GB mínimo; 64 GB o más recomendado para el page caching del sistema operativo.
- Sistema operativo: Linux x86_64 o Windows mediante WSL2.
- Escalado automático por tier de VRAM:
  - >= 72 GB (A100 80GB, H100, H200): caché de expertos de 40.960 MB, ventana KV de 32.768, 48/48 capas residentes.
  - >= 44 GB (A6000, L40S, RTX 6000 Ada): caché de 36.864 MB, ventana de 16.384, 48/48 capas.
  - >= 22 GB (RTX 3090, RTX 4090, L4): caché de 12.288 MB, ventana de 8.192, 48/48 capas.
  - >= 14 GB (RTX 4060 Ti 16GB, RTX 4080, T4): caché de 4.096 MB, ventana de 4.096.
  - >= 10 GB (RTX 3060 12GB, RTX 4070): caché de 2.048 MB, ventana de 4.096.
  - < 10 GB (mínimo 8 GB; RTX 2060 SUPER, RTX 3060 Ti, RTX 4060): caché de 768 MB, ventana de 2.048.
- Despliegue: runtime propio (`src/pieridae_engine.py`), servidor OpenAI-compatible (`src/pieridae_openai_server.py`) y CLI (`src/pieridae_chat_cli.py`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,6-1,0 tok/s en el tier de 8 GB; sin datos para el resto de tiers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Pieridae1.5-Max | 180B MoE (top-10 de 512), comprimido a 52 GB | 16K-128K (QSA) | `.csq` propietario, Apache 2.0 | Hugging Face, runtime propio |
| Qwen/Qwen3.8-Flash-Next | 180B MoE (top-10 de 512) | no disponible en la información | pesos originales, licencia no disponible | Hugging Face (modelo base) |
| Alternativas de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La cuantización a 2,1577 bits por peso MoE introduce degradación de calidad respecto al modelo base; no se publican evaluaciones que cuantifiquen esa pérdida.
- En GPUs de 8 GB el rendimiento de 0,6-1,0 tok/s hace inviable el uso interactivo o en producción; el streaming desde NVMe es el cuello de botella.
- El formato de pesos `.csq` es propietario y requiere el runtime incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni otros motores estándar, lo que limita la portabilidad.
- La model card solo declara inglés, turco y multilingüe sin detallar la cobertura real por idioma; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos específicos de evaluación publicados para esta release.
- Sesgos conocidos: no disponible.
- El solver MTZ y la sonda de incertidumbre son componentes opcionales del autor; su corrección y calibración no están avaladas por evaluaciones independientes.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next antes de un uso comercial, ya que la información disponible no detalla su licencia.
- Requiere SSD NVMe y al menos 55 GB de espacio libre; en discos mecánicos el streaming de expertos sería inviable.
- El repositorio tiene 79 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Counfield/Pieridae1.5-Max
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
