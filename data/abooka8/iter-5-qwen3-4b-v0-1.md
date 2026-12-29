# abooka8/ITER-5-Qwen3-4B-v0.1

## Resumen

ITER-5 × Qwen3-4B v0.1 es un prototipo de investigación publicado en Hugging Face por el usuario abooka8. Se trata de un checkpoint inicial de una arquitectura "looped transformer" denominada ITER-5, en la que un núcleo compartido de 24 capas se aplica entre K = 1 y K = 4 veces dentro de un presupuesto de parámetros de aproximadamente 5.000 millones (estructura pre 8 / core 24×K / post 4, con adaptadores de rango 32 por bucle, vectores de condicionamiento, puertas de mezcla y mezcla de anclas).

El modelo parte de Qwen/Qwen3-4B: sus pesos se han mapeado 1:1 al diseño de ITER-5, incluyendo la permutación de RoPE de rotate-half a pares adyacentes. Esta versión v0.1 es un "donor-embedding checkpoint": la maquinaria de bucles no está entrenada todavía, de modo que en modo loops=1 reproduce exactamente los logits del modelo donante (diferencia máxima de 2,3e-5 en fp32 y coincidencia top-1 del 100%) y en modos loops=2..4 la salida es indefinida.

Su relevancia actual es puramente metodológica: sirve como base para validar el mapeo de pesos entre una arquitectura transformer estándar y una arquitectura de profundidad recurrente antes de abordar el entrenamiento de los parámetros específicos de los bucles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped con núcleo compartido (pre 8 / core 24×K / post 4, K=1..4) |
| Parametros totales | 4.045.897.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (definida por el modelo donante Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors (bf16, 3 shards) + index JSON |

Detalles adicionales de arquitectura: anchura 2560, atención con 32 cabezas Q × 128 y 8 cabezas KV, FFN SwiGLU de dimensión 9728, vocabulario de 151.936 tokens con embeddings atados, RMSNorm eps 1e-6 con q/k RMSNorm, RoPE en pares adyacentes con θ=1e6 (filas permutadas para compensar el rotate-half de Qwen3).

## Arquitectura y entrenamiento

ITER-5 es una arquitectura de profundidad recurrente: un núcleo ("core") de 24 bloques compartidos se aplica K veces (K entre 1 y 4) entre un prefijo de 8 capas y un sufijo de 4 capas. Sobre esa estructura se añaden parámetros específicos del bucle: adaptadores de rango 32 por bucle (20,45M de parámetros), vectores de condicionamiento (cond, 10×2560), puertas de mezcla (blend, 3×2560), una puerta de atención (2,95M, desactivada) y mezcla de anclas. El total asciende a 4.045.897.728 parámetros, frente a los 4.022.468.096 de Qwen3-4B; los ~23,4M extra corresponden a esas piezas de bucle aún sin entrenar.

En esta versión v0.1 los 36 bloques de Qwen3-4B se han reasignado uno a uno a las capas pre 0-7, core 0-23 y post 0-3. Las operaciones de fusión de los tensores qkv se han convertido a la disposición interna (q_proj | k_proj | v_proj) y las filas q/k se han permutado por cabeza según P = [0, 64, 1, 65, …, 63, 127] para pasar de RoPE rotate-half a RoPE en pares adyacentes; la misma permutación se aplica a q_norm y k_norm. Los parámetros propios de ITER-5 permanecen en valores neutros (cond = 0, blend = 0, segunda matriz lineal de los adaptadores = 0, puerta de atención desactivada). No hay datos publicados sobre un entrenamiento adicional: la model card indica explícitamente que el entrenamiento de los bucles (K = 2..4) es el siguiente paso previsto.

## Capacidades

- Generación de texto en modo loops=1 equivalente a Qwen3-4B (top-1 agreement del 100% en las pruebas del autor).
- Capacidad funcional de v0.1 = capacidad de Qwen3-4B, según la propia model card.
- Razonamiento, código, matemáticas y multilingüismo: las del modelo donante Qwen3-4B (esto es, no verificadas específicamente para este checkpoint en la información disponible).
- Recurrencia de profundidad (K = 2..4) prevista por diseño, pero **no operativa** en v0.1: las salidas en esos modos son indefinidas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de pensamiento específicas de este checkpoint (dependerían íntegramente del donante y no están verificadas aquí).

## Casos de uso

- Investigación sobre profundidad recurrente: punto de partida reproducible para entrenar los adaptadores, puertas de mezcla y vectores de condicionamiento de ITER-5 sin partir de una inicialización aleatoria, ya que el núcleo arranca del conocimiento de Qwen3-4B.
- Validación de mapeos de pesos entre arquitecturas: serviría para comprobar pipelines de exportación/importación (qwen3_embed.py, qwen3_verify.py) entre Qwen3 y diseños looped con RoPE en pares adyacentes.
- Estudios de eficiencia de parámetros: el diseño busca obtener el efecto de K aplicaciones del núcleo sin multiplicar el número de pesos, lo que permite experimentar con presupuestos ≤5B y comparar calidad frente a modelos de profundidad fija.
- Baseline de verificación numérica: los scripts de equivalencia (verification.json, gpu_fp16_check en V100) permiten usar v0.1 como oráculo de referencia en tests de integración de código de inferencia propio.
- Experimentación académica con bucles y condicionamiento: los vectores cond y las puertas blend, inicializados a cero, ofrecen palancas de control para explorar cómo varía la representación con el número de iteraciones.
- Reproducibilidad de artefactos de investigación: el repositorio incluye adaptadores, configuración y números crudos de verificación, útil para replicar el checkpoint y publicar comparativas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única medida numérica aportada es la equivalencia K=1 con Qwen3-4B: máxima diferencia absoluta de logit 2,3e-5, diferencia media 2,9e-6, coincidencia top-1 del 100% (fp32, CPU; 3 prompts / 30 tokens) y coincidencia top-1 del 100% con continuación greedy de 32 tokens idéntica al donante en fp16 sobre V100.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 suman ~8,1 GB, por lo que la inferencia en bf16 requiere en torno a 10-12 GB de VRAM incluyendo caché KV y activaciones; no se han publicado variantes cuantizadas ni cifras oficiales de consumo.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cabría en una RTX 4090 (24 GB) en bf16, además de A100, H100, L40S y similares. En GPU de consumo con 16 GB (RTX 4080/5080) el bf16 estaría muy justo para secuencias largas.
- El autor reporta una comprobación en V100 con fp16 (coincidencia top-1 del 100% frente al donante).
- Opciones de despliegue: el repositorio se carga con PyTorch y safetensors usando model.py y budget.py (no es un formato directamente consumible por vLLM, llama.cpp, Ollama o TGI sin conversión adicional; no se documentan adaptaciones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITER-5 × Qwen3-4B v0.1 | 4,046M | no disponible | Solo equivalencia K=1 con Qwen3-4B | Apache-2.0 | Hugging Face (abooka8) |
| Qwen/Qwen3-4B (donante) | 4,022M | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen) |
| Otros modelos de profundidad recurrente tipo Universal Transformer / RDM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- v0.1 no ha sido entrenado en modo bucle: en loops=2..4 las salidas son indefinidas y no deben usarse, tal como advierte la model card.
- Los ~23,4M de parámetros propios de ITER-5 están inicializados a valores neutros (cond = 0, blend = 0, adaptadores con segunda matriz lineal a cero, puerta de atención desactivada): no aportan capacidad real en esta versión.
- Si se carga con los valores por defecto de model.py (gate_on=True), la equivalencia con Qwen3-4B se rompe; hay que desactivar la puerta por bloque para reproducir el donante.
- Riesgo de alucinación: heredado de Qwen3-4B; no hay evaluación específica para este checkpoint.
- Sesgos e idiomas: no documentados en la información disponible.
- Licencia Apache-2.0 heredada del donante; no se especifican restricciones adicionales, pero conviene revisar los términos de Qwen/Qwen3-4B para uso comercial en producción.
- Es un prototipo de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay soporte ni mantenimiento garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-v0.1
- Modelo donante: https://huggingface.co/Qwen/Qwen3-4B
