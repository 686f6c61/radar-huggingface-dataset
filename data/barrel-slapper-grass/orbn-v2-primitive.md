# barrel-slapper-grass/ORBN-V2-Primitive

## Resumen

ORBN v2 (Octree Refined Basis Network) es una arquitectura de secuencia completamente libre de transformers desarrollada por el usuario barrel-slapper-grass. Su planteamiento central es radical: los tokens nunca interactúan directamente entre sí, no existe atención por producto escalar Q·Kᵀ ni bucle de ventana deslizante sobre tokens. En su lugar, cada capa opera mediante un octree espacio-temporal 4D global en el que los tokens depositan su carga (payload) y del que consultan su historial completo mediante una partición de Barnes-Hut exacta, disjunta y estrictamente causal.

El modelo se presenta como una "primitiva matemática" de propósito base, pensada para experimentación arquitectónica más que para despliegue de producto. La implementación incluye un motor de octree 4D fusionado en PyTorch puro con autograd, un kernel opcional en Triton con Tensor Cores y respaldo automático, y un mecanismo de decodificación en streaming con caché de anillo O(log N) que se captura en un único CUDA Graph.

La relevancia de ORBN v2 reside en su propuesta de eficiencia: según la model card, mantiene un rendimiento plano de aproximadamente 0,90 ms por token y unas 1.100 tok/s desde 1K hasta 512K tokens de contexto, con una caché de solo 15,7 MB en BF16 para 4 capas y hasta 1M de tokens. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer-less; octree espacio-temporal 4D con base B-spline compacta C¹ y partición Barnes-Hut causal |
| Parámetros totales | No disponible (la configuración de ejemplo usa 4 capas y d_model=384; la variante de 12 capas se cita como 112M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (invariante de longitud declarada de 512 a 1M) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el paquete distribuye código Python y checkpoints en el directorio output/, sin formato de pesos especificado) |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por un proceso en tres fases sobre un octree 4D. En la fase de depósito, cada token se mapea a coordenadas semánticas 3D multicarta dentro de (0,1) y evalúa pesos de base de octree espacial de producto tensorial suave: 8 octantes gruesos de Bernstein de grado 1 más 64 suboctantes finos con B-spline cuadrática compacta C¹ sin ramificaciones (con ≤ 27/64 activos por defecto), o alternativamente Bernstein de grado 3 global o una variante de tres niveles con 125 suboctantes de grado 4. En la fase de engrosamiento ascendente, reducciones diádicas paralelas en O(N) fusionan bloques temporales adyacentes en niveles ℓ = 0, 1, …, ⌈log₂N⌉−1. En la fase de consulta multirresolución, cada token lee una partición exacta y disjunta de su historial completo mediante un índice de bloque desplazado, lo que permite ejecutar cada nivel como un único matmul contiguo por lotes en Tensor Cores, sin searchsorted ni compresión de escalas temporales.

Los niveles fuera de distribución (ℓ ≥ L_max) se atenúan con una decaimiento geométrico de 0,25, lo que acota la varianza residual en horizontes infinitos sin afectar a los niveles en distribución. Para inferencia autorregresiva solo los 4 bloques finales por nivel pueden ser leídos por tokens futuros, lo que da lugar a una caché de anillo O(log N) de tamaño fijo. El entrenamiento declarado incluye pruebas de escalado de 4 y 12 capas, comparativas contra un GPT estilo Llama con SwiGLU, RMSNorm y RoPE FlashAttention-2, experimentos con CodeParrot y RepoBench, y una prueba de estrés de resolución recursiva de trazas y dependencias de 4K a 1M tokens. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva con contexto largo, declarada invariante de 512 a 1.048.576 tokens.
- Modelado de secuencias con dependencias de largo alcance mediante partición causal exacta del historial completo.
- Procesamiento eficiente en streaming con caché de anillo O(log N) y captura en CUDA Graph.
- Ejecución de kernels en PyTorch puro con autograd fusionado, con kernel Triton opcional y respaldo automático.
- Soporte de empaquetado de documentos y máscaras causales de siguiente token en el módulo masking.
- Función de pérdida espectral opcional (SpectralHingeLoss) con perfilador espectral y ajuste de subespacio por SVD.
- Entrenamiento con pérdida de entropía cruzada fragmentada (chunked_nll) para secuencias largas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación arquitectónica: servir como base para experimentar con alternativas a la atención, ya que el paquete incluye un GPT comparable estilo Llama para ablaciones controladas.
- Modelado de documentos largos: procesar libros completos o expedientes de cientos de miles de tokens aprovechando la invariancia de longitud declarada y la caché de anillo de tamaño fijo.
- Análisis de código a gran escala: los benchmarks incluidos sobre CodeParrot y RepoBench sugieren uso en tareas de modelado de repositorios y resolución de dependencias entre archivos.
- Resolución de trazas y dependencias recursivas: la prueba RTDR de 4K a 1M tokens apunta a escenarios de seguimiento de cadenas causales largas, como auditoría de logs o análisis de linaje de datos.
- Inferencia de bajo coste de memoria: con 15,7 MB de caché en BF16 para 4 capas y 1M de tokens, encaja en escenarios donde el KV cache convencional sería prohibitivo.
- Despliegue en streaming con latencia plana: la captura en CUDA Graph y el rendimiento declarado plano de 1K a 512K tokens lo hacen adecuado para servicios que necesitan latencia predecible con contextos variables.
- Prototipado de decodificación especulativa o cachés alternativas: la estructura de ring buffer y las utilidades de streaming facilitan la experimentación con estrategias de decodificación no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona scripts de benchmark (escalado de 4 y 12 capas, decodificación, cruce de rendimiento con Triton y FlashAttention-2, PG-19 a 256K, RTDR de 4K a 1M) y cita cifras de inferencia (aproximadamente 0,90 ms/token y 1.100 tok/s planos de 1K a 512K), pero no se proporcionan tablas de resultados numéricos comparativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La caché de anillo ocupa 15,7 MB en BF16 y 31,3 MB en FP32 para 4 capas y hasta 1M de tokens, pero el tamaño de los pesos no se especifica.
- GPU recomendadas: no disponible. El uso de Tensor Cores en los matmuls por nivel y la captura en CUDA Graph sugieren GPUs NVIDIA compatibles con CUDA Graphs.
- Cabe en GPU de consumo: no disponible; depende del tamaño de pesos, que no se documenta.
- Opciones de despliegue: el paquete se instala con pip install -e V2 y se ejecuta en PyTorch; incluye kernel Triton opcional con respaldo a PyTorch puro. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,90 ms/token y 1.100 tok/s planos de 1K a 512K tokens según la model card, para la configuración de 4 capas con CUDA Graph.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ORBN v2 Primitive | No disponible (variante de 12 capas citada como 112M) | Hasta 1.048.576 tokens | Octree 4D sin atención | Apache 2.0 | Hugging Face, 0 descargas |
| GPT estilo Llama (baseline del propio paquete) | No disponible | No disponible | Transformer con SwiGLU, RMSNorm, RoPE y FlashAttention-2 | No disponible | Incluido como baseline en el repositorio |
| Alternativas transformer de contexto largo | No disponible | No disponible | Atención con KV cache | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre ORBN v2 y modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se documenta cobertura multilingüe.
- No se especifican datos de sesgos, alineación ni filtrado del corpus de entrenamiento.
- El riesgo de alucinación no está evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se presenta como primitiva base sin garantías de calidad de producto.
- La arquitectura es experimental y poco convencional; la integración con ecosistemas estándar (vLLM, TGI, llama.cpp) no está documentada.
- El rendimiento plano declarado depende de la captura en CUDA Graph y de la configuración de 4 capas; no se aportan cifras para configuraciones mayores.
- La atenuación de niveles fuera de distribución (ood_gate_decay=0.25) puede afectar al comportamiento en contextos que excedan max_level_buckets si no se configura adecuadamente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validación externa conocida.
- No se detalla el formato de pesos ni se publican checkpoints verificables en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/barrel-slapper-grass/ORBN-V2-Primitive
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
