# kfrancesco1/dual-clock-transformers

## Resumen

Dual-Clock-D4H-30M es un modelo de investigación de 29,91 millones de parámetros desarrollado por Kai Cianflone (cuenta de Hugging Face `kfrancesco1`), publicado como preprint independiente en diciembre de 2026. Se trata de un transformer decoder de 8 capas estilo Llama entrenado desde cero sobre 600 millones de tokens (85 % FineWeb-Edu y 15 % aritmética de sumas de 4 a 7 dígitos en orden LSD) para estudiar generalización de longitud en aritmética y representaciones de acarreo (*carry*) causalmente abstraíbles.

Su aportación principal es una variante de codificación posicional que desacopla un "reloj lingüístico" congelado por dígito de un "reloj numérico" por operando (`Dual-Clock D4H`), con solo un +0,04 % de parámetros adicionales respecto a `Full-RoPE`. Con ello consigue casi duplicar la controlabilidad causal del acarreo a través de capas (83,3 %–84,2 % frente a 39,4 %–40,8 % en `Full-RoPE`) y transferir zero-shot un subespacio de acarreo de 8 dimensiones en la capa 4 desde sumas de 6 dígitos a sumas de 9–16 dígitos, manteniendo la perplejidad en inglés dentro de un +0,84 % de la línea base.

Es relevante ahora porque conecta dos áreas activas: la interpretabilidad mecanicista (bases DAS, *distributed alignment search*) y el diseño de codificaciones posicionales que generalicen fuera de la longitud de entrenamiento. No obstante, es un artefacto de laboratorio de 30M parámetros, no un modelo de propósito general.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama, 8 capas, con codificación posicional Dual-Clock D4H (reloj lingüístico congelado por dígito + reloj numérico por operando) y Log-SSMax |
| Parámetros totales | 29,91 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usa sumas de 4–7 dígitos y la evaluación llega a 16 dígitos |
| Tipos de cuantizacion | No disponible; los checkpoints se publican en FP32 sin pérdida |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (recomendado) y `.pt`; 136,4 MB por checkpoint |

Otras especificaciones de la model card: `d_model=512`, `H=8` cabezas, `d_ff=1408`, vocabulario `V=8.192` con tokenizador BPE propio forzado a un dígito por token. Tamaño del repositorio: 0,8 GB.

## Arquitectura y entrenamiento

El modelo es un decoder de 8 capas con atención estándar y FFN de 1408 dimensiones, entrenado desde cero sobre 600 millones de tokens mezclados: 85 % de FineWeb-Edu y 15 % de sumas aritméticas de 4 a 7 dígitos procesadas en orden de dígito menos significativo (LSD). La innovación central es la codificación posicional Dual-Clock D4H: un reloj lingüístico congelado por dígito y un reloj numérico independiente por operando, que sustituye a `Full-RoPE` con un coste de solo +0,04 % de parámetros. El factorial 2×2 compara `Full-RoPE` frente a `Dual-Clock D4H`, con y sin `Log-SSMax` (una variante de softmax logarítmico), sobre tres semillas emparejadas (`s4201`, `s4208`, `s4209`) y una replicación no sesgada de 10 semillas.

El entrenamiento no menciona RLHF ni DPO: es preentrenamiento supervisado puro sobre texto y tareas aritméticas. El interés técnico está en la interpretabilidad: se extraen bases ortonormales DAS (ranks 1, 2, 4 y 8) en las capas 1–8 para los 12 modelos del factorial, y se demuestra que un subespacio de acarreo de 8 dimensiones en la capa 4, entrenado con sumas de 6 dígitos, transfiere zero-shot a sumas de 9–16 dígitos. La intervención local condicional sobre un dígito predicho (5 → 6, p = 0,9998) con controles de mismo acarreo y ortogonal aleatorio que permanecen en 5 (p = 0,9999) es la evidencia principal de que el acarreo está causalmente abstraído.

## Capacidades

- Generación de texto en inglés con perplejidad competitiva para su escala (23,12 en FineWeb-Edu, 33,22 en WikiText-2 de media en 10 semillas).
- Aritmética de suma en orden LSD: 99,93 % de exactitud en 4–7 dígitos dentro de distribución; 91,3 % en 8 dígitos y 78,9 % en 9 dígitos fuera de distribución (checkpoint `s4209`).
- Generalización de longitud zero-shot hasta 9 dígitos en modo autorregresivo, con transferencia de representación de acarreo hasta 16 dígitos en evaluación teacher-forced.
- Controlabilidad causal del acarreo mediante intervenciones DAS en la capa 4 (83,3 %–84,2 % de controlabilidad frente a 39,4 %–40,8 % en `Full-RoPE`).
- Interpretabilidad mecanicista: bases DAS congeladas por capa y rango para los 12 modelos del factorial.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (no hay etiquetas think).

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar las bases DAS congeladas y los checkpoints para replicar o extender experimentos de abstracción causal del acarreo, comparando geometrías de lectura en capas 3, 4 y 5.
- Estudio de codificaciones posicionales: banco de pruebas controlado de 30M parámetros para comparar `Dual-Clock D4H` frente a `Full-RoPE` con y sin `Log-SSMax` en un factorial equilibrado.
- Análisis de generalización de longitud: evaluar cómo distintas codificaciones posicionales extrapolan de sumas de 6 dígitos a 9–16 dígitos con métricas de exactitud autorregresiva y teacher-forced.
- Docencia y formación en mecanística: el modelo es lo bastante pequeño (136,4 MB por checkpoint) para ejecutar demos de intervención en CPU en unos 3 segundos con el script `examples/inference_and_carry_intervention.py`.
- Validación de metodologías DAS: usar los 12 modelos y las bases por rango (1, 2, 4, 8) como referencia para calibrar técnicas de *distributed alignment search* y controles anti-copia.
- Reproducción de preprints: el repositorio de GitHub incluye código sin dependencias externas, tokenizador, configuraciones y sumas SHA256 para replicar las tablas del preprint de 26 páginas.

## Benchmarks y rendimiento

Resultados del factorial 2×2 con semillas emparejadas (`30M`, `Proc-FC`):

| Configuración | FW PPL ↓ | 4–7d ID | 8d AR | 9d AR | Mejor L6d DAS | Cascada 9d `m=2` | DAS+ClnKV |
|---|---:|---:|---:|---:|---:|---|---|
| `Full-RoPE − Log-SSMax` | 23,52 | 99,93 % | 2,1 % | 0,2 % | 39,4 % | 20,5 % (55,4 %) | 0/1.326 |
| `Full-RoPE + Log-SSMax` | 22,93 | 99,99 % | 2,3 % | 0,1 % | 40,8 % | 29,0 % (54,1 %) | 0/1.296 |
| `Dual-Clock D4H − Log-SSMax` | 23,34 | 99,96 % | 75,2 % | 52,6 % | 84,2 % | 64,3 % (97,1 %) | 0/1.929 |
| `Dual-Clock D4H + Log-SSMax` (publicado) | 23,12 | 99,93 % | 91,3 % | 78,9 % | 83,3 % | 81,5 % (99,3 %) | 0/2.039 |

Replicación no sesgada de 10 semillas (`Dual-Clock D4H`, `s4201..s4210`):

| n = 10 semillas | 8d AR | 9d AR | 12d AR (TF-Dig) | 16d AR (TF-Dig) | L4 r=8 9d DAS (Copy / Rand) | FW / WT2 PPL |
|---|---:|---:|---|---|---|---|
| Media (± SD) | 88,6 % (±11,2) | 74,0 % (±18,0) | 16,7 % (32,3 %) | 4,1 % (16,1 %) | 81,6 % (0,1 % / 0,2 %) | 23,19 / 33,22 |
| Mediana | 92,5 % | 80,4 % | 13,3 % (34,0 %) | 0,5 % (14,0 %) | 84,8 % (0,0 % / 0,0 %) | 23,19 / 33,14 |

La model card indica que la tabla completa de 13 columnas (incluyendo WikiText-2 PPL, 12d/16d AR y TF-Dig, y transferencia L4 9d `j ≥ 6` del 80,6 %–85,6 %) está en la Tabla 2 del preprint en GitHub. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 120 MB de pesos (29,91 M × 4 bytes) más activaciones y KV cache; el checkpoint en disco ocupa 136,4 MB. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; el demo de inferencia e intervención se ejecuta en CPU o GPU en unos 3 segundos según la model card. Cualquier RTX, A100 o H100 es sobrada para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: el proyecto es un codebase PyTorch independiente con `requirements.txt`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. El formato `.safetensors` es compatible con `safetensors` de Hugging Face.
- Latencia y throughput estimados: no disponibles de forma sistemática; el único dato es que el script de demo de inferencia e intervención zero-shot tarda aproximadamente 3 segundos en CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento aritmético | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dual-Clock-D4H-30M | 29,91 M | No disponible | 99,93 % 4–7d ID; 91,3 % 8d AR; 78,9 % 9d AR | Apache 2.0 | Hugging Face + GitHub |
| Full-RoPE 30M (línea base del mismo estudio) | ~29,90 M | No disponible | 99,93–99,99 % 4–7d ID; 2,1–2,3 % 8d AR; 0,1–0,2 % 9d AR | Apache 2.0 (mismo repo) | Incluido en el mismo repositorio |
| Dual-Clock D4H − Log-SSMax 30M | ~29,91 M | No disponible | 99,96 % 4–7d ID; 75,2 % 8d AR; 52,6 % 9d AR | Apache 2.0 (mismo repo) | Incluido en el mismo repositorio |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada; las alternativas más cercanas son las tres variantes del propio factorial. Cualquier comparación con modelos de propósito general de 30M parámetros no está documentada en la model card.

## Limitaciones y advertencias

- Preprint independiente no revisado por pares ni reproducido de forma independiente; los resultados deben tratarse como provisionales.
- Prompt wrappers no vistos: 0,0 % de exactitud con formulaciones en lenguaje natural completamente nuevas, incluso con plantillas procedurales o sufijo `[CALC]`.
- Muro duro a partir de 24 dígitos: 0,0 % de coincidencia exacta incondicional en sumas de 24–100 dígitos, atribuido a fallos de parada en el dígito final y a aliasing del anillo de Fourier Z24.
- Alcance muy estrecho: 30M parámetros, tokenización BPE forzada a un dígito, orden LSD y evaluación exclusiva de suma; no está pensado para producción ni para uso general.
- Idiomas: solo inglés; no hay capacidades multilingües documentadas.
- Sesgos: no se documentan sesgos específicos más allá de los inherentes a FineWeb-Edu; el modelo no está alineado con RLHF ni DPO.
- Riesgo de alucinación: alto fuera del dominio aritmético entrenado, dado que el 85 % del entrenamiento es texto web filtrado y no hay ajuste de instrucciones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por su alcance de investigación.
- Caveat de evaluación: la transferencia local condicional DAS no equivale a coincidencia exacta end-to-end incondicional; la model card distingue explícitamente ambos tipos de métrica.
- Los tres checkpoints publicados (`s4201`, `s4208`, `s4209`) fueron elegidos a propósito de una cohorte de 10 semillas para cubrir geometrías de lectura distintas, lo que introduce un sesgo de selección en los resultados de la tabla principal.

## Enlaces

- Hugging Face: https://huggingface.co/kfrancesco1/dual-clock-transformers
- Repositorio de código y preprint (GitHub): https://github.com/kaicianflone/dual-clock-transformers
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
