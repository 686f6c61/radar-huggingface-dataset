# lovetech-ai/schema-matcher-small

## Resumen

`lovetech-ai/schema-matcher-small` es un modelo neuronal de emparejamiento de esquemas (schema matching) para datos tabulares, desarrollado por lovetech-ai y publicado el 23 de diciembre de 2026. Resuelve un problema clásico de integración de datos: dado un conjunto de columnas de origen (por ejemplo, las cabeceras de un CSV subido por un usuario) y un esquema destino de cualquier naturaleza, asignar a cada columna la correspondencia correcta en un único paso. Está afinado a partir de `intfloat/multilingual-e5-small` y se presenta como el punto de la familia optimizado para equilibrio entre rendimiento y coste de cómputo, con 119,35 millones de parámetros totales y 456 MB en `safetensors`.

Su relevancia radica en que combina cobertura multilingüe en 18 idiomas con una cabeza de atención axial bidimensional entrenada específicamente para el problema, lo que le permite superar a los emparejadores clásicos de Valentine (COMA, Similarity Flooding, Jaccard-Levenshtein, Distribution-Based) por entre 8,6 y 41,8 puntos porcentuales, y ejecutarse 4,6 veces más rápido en CPU y entre 2 y 3 veces más rápido en GPU que el modelo insignia `schema-matcher-base` de la misma familia. Además, funciona con cabeceras ausentes o corruptas (84,50 % de F1 en modo values-only) y ofrece probabilidades calibradas mediante log-Sinkhorn que permiten aplicar automáticamente correspondencias con un 99,25 % de precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de atención axial 2D (axial-attention) sobre encoder tipo E5; asignación óptima log-Sinkhorn |
| Parámetros totales | 119.351.265 (96 M en tabla de vocabulario multilingüe, 22 M de cuerpo transformer, 1,70 M de cabeza axial 2D) |
| Parámetros activos | No es MoE; se ejecutan 22 M de cuerpo transformer + 1,70 M de cabeza por columna |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; la model card menciona autocast BF16/FP16) |
| Idiomas soportados | Multilingüe: en, de, fr, es, pt, it, nl, sv, da, nb, pl, tr, ru, ar, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (456 MB), librería PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder multilingüe de 118 millones de parámetros, y añade una cabeza de atención axial bidimensional de 1,70 millones de parámetros que modela conjuntamente las columnas de origen y de destino como una matriz 2D. La salida se convierte en una matriz de correspondencias mediante transporte óptimo regularizado con log-Sinkhorn, lo que produce probabilidades calibradas y permite fijar un umbral `tau` que va desde el equilibrio F1 (`tau=0,01`) hasta la aplicación automática con precisión del 99,25 % (`tau=0,90`).

El entrenamiento emplea exclusivamente corpus tabulares con licencias permisivas (MIT, Apache-2.0, BSD, CC0, CC-BY y datos de gobierno abierto), junto con pares sintéticos, con un firewall de contaminación estricto que garantiza cero solapamiento con Valentine, Magneto GDC y Magellan. La model card indica que es 4,6 veces más rápido en CPU con 4 hilos (167,5 ms por esquema de 10×10) y entre 2 y 3 veces más rápido en GPU que `schema-matcher-base`. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se recurrió a RLHF o DPO.

## Capacidades

- Emparejamiento de esquemas en un solo paso: asigna columnas de origen a un esquema destino arbitrario, con o sin nombres de cabecera.
- Salidas probabilísticas calibradas mediante log-Sinkhorn, ajustables por umbral para maximizar F1 o precisión.
- Funciona en modo values-only: mantiene 84,50 % de F1 aunque las cabeceras de origen falten o sean basura.
- Multilingüe en 18 idiomas y capacidad demostrada de generalización cero-shot a idiomas no vistos (92,63 % F1 en pares sueco-inglés).
- Razonamiento sobre roles de columna: 73,30 % de acierto en sondas de definiciones intercambiadas.
- Cobertura de dominios biomédicos (Magneto GDC), empresariales y cívicos (OpenData) y científicos (ChEMBL, Wikidata).
- Ejecución automática en CUDA con BF16/FP16 y en Apple MPS; modo CPU opcional.

## Casos de uso

- Ingesta de CSV de usuarios en plataformas de datos: el modelo mapea automáticamente las columnas de cualquier archivo subido contra el esquema canónico del destino, con precisión del 99,25 % en el umbral alto, lo que permite aplicar la carga sin revisión manual en los casos fiables.
- Armonización de datos biomédicos: con 0,6722 de MRR y 77,6 % de Recall@5 sobre 736 objetivos GDC, sirve para alinear columnas de estudios de cáncer con un esquema clínico común.
- Integración de catálogos públicos multilingües (estadísticas de gobierno, PxWeb): el 92,63 % de F1 en sueco-inglés permite unir tablas de distintos idiomas sin traducción previa.
- Enriquecimiento de pipelines ETL heredados: cuando las cabeceras se han degradado o se han perdido, el modo values-only (84,50 % de F1) permite seguir infiriendo correspondencias.
- Detección de cambios semánticos en esquemas: las sondas de rol (73,30 %) permiten señalar columnas cuyo significado ha cambiado aunque mantengan el nombre.
- Deduplicación y fusión de fuentes empresariales: aplicando el umbral `tau=0,90` se obtiene alta precisión para fusiones automáticas y se reserva la revisión humana solo para las correspondencias dudosas.
- Despliegue en CPU perimetral: con 167,5 ms por esquema 10×10 en 4 hilos, puede ejecutarse en servidores sin GPU o en dispositivos Apple MPS para ingestas de bajo volumen.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Valentine Schema Matching (551 tareas) | Valentine Benchmark (ChEMBL, TPC-DI, OpenData, Wikidata, Magellan) | Hard 1:1 F1 (tau=0,01) | 0,8172 |
| Valentine Schema Matching (551 tareas) | Valentine Benchmark | Recall@GT (Sinkhorn P) | 0,7636 |
| Valentine Schema Matching (551 tareas) | Valentine Benchmark | Auto-Apply Precision (tau=0,90) | 0,9925 |
| Magneto GDC Biomedical Harmonization | Magneto GDC (10 estudios, 165 columnas origen) | MRR | 0,6722 |
| Magneto GDC Biomedical Harmonization | Magneto GDC | Recall@1 | 0,5818 |
| Magneto GDC Biomedical Harmonization | Magneto GDC | Recall@5 | 0,7758 |
| Zero-Shot Unseen Language (sv↔en) | PxWeb CC-BY-4.0 (508 pares) | Hard 1:1 F1 (tau=0,01) | 0,9263 |
| Real OOD Holdout (792 pares) | Held-Out Permissive Real OOD | Hard 1:1 F1 (tau=0,50) | 0,9430 |
| Synthetic Holdout: in-distribution (13.244 pares) | SchemaMatchingEval Permissive | F1 | 0,9998 |
| Synthetic Holdout: dominios OOD (20.000 pares) | SchemaMatchingEval Permissive | F1 | 0,9876 |
| Synthetic Holdout: idiomas y personas OOD (20.000 pares) | SchemaMatchingEval Permissive | F1 | 0,9364 |
| Values-Only (sin cabeceras de origen) | SchemaMatchingEval Permissive | F1 | 0,8450 |

Los resultados proceden del model-index declarado por el autor y aparecen con `verified: false`. La model card indica además mejoras frente a COMA (Schema+Instances) de 8,6 puntos en Recall@GT y 24,3 en F1, frente a COMA (Schema-Only) de 10,9 y 11,2 puntos, y frente a `multilingual-e5-small` en cero-shot de 31,8 puntos en Recall@GT.

## Requisitos de hardware

- VRAM estimada: los pesos en `safetensors` ocupan 456 MB, de modo que la inferencia en FP32 requiere del orden de 1 GB de VRAM y en BF16/FP16 aproximadamente la mitad, más el espacio de activaciones (no cuantificado en la model card).
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB libres; el modelo cabe holgadamente en RTX 4090, A100 y H100, aunque está orientado a GPUs de gama media y a CPU por su tamaño reducido.
- Cabe en GPU de consumo: sí, en cualquier tarjeta CUDA moderna (RTX 3060 o superior) y en Apple Silicon vía MPS.
- Despliegue: ejecución en PyTorch con CUDA y autocast BF16/FP16, o en Apple MPS; el modo CPU consume 167,5 ms por esquema 10×10 con 4 hilos. La model card no detalla soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 167,5 ms por esquema 10×10 en CPU de 4 hilos; 4,6 veces más rápido en CPU y 2-3 veces más rápido en GPU que `schema-matcher-base`. No se proporcionan cifras absolutas de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| `lovetech-ai/schema-matcher-small` | 119,35 M (22 M cuerpo + 1,7 M cabeza) | No disponible | 81,72 % F1 en Valentine (551 tareas); 92,63 % F1 sv↔en; 0,6722 MRR en Magneto GDC | Apache-2.0 |
| `lovetech-ai/schema-matcher-base` | No disponible (modelo insignia de la familia) | No disponible | Mejor rendimiento global según la model card, pero 4,6× más lento en CPU y 2-3× más lento en GPU | No disponible |
| `intfloat/multilingual-e5-small` | 118 M | No disponible | Referencia cero-shot; `schema-matcher-small` le supera en 31,8 puntos de Recall@GT en Valentine y 18,4 puntos de F1 en el holdout OOD real | MIT (no confirmado en la información disponible) |
| COMA (Schema+Instances), TU Delft | No disponible | No disponible | Inferior en 8,6 puntos de Recall@GT y 24,3 puntos de F1 en Valentine | No disponible |
| COMA (Schema-Only), TU Delft | No disponible | No disponible | Inferior en 10,9 puntos de Recall@GT y 11,2 puntos de F1 en Valentine | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks del model-index están marcados como `verified: false`: proceden del propio autor y no constan verificaciones independientes.
- No se detallan sesgos conocidos ni evaluaciones de robustez frente a adversarios o datos sesgados.
- La longitud de contexto y las opciones de cuantización no están documentadas; puede haber límites prácticos en el número de columnas por esquema que la model card no explicita.
- La generalización a idiomas no incluidos en los 18 soportados no está demostrada, aunque la prueba sueco-inglés apunta a cierta capacidad cero-shot.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base (`multilingual-e5-small`) deberían verificarse antes de producción.
- El umbral `tau` debe calibrarse en producción: los valores reportados (0,01 para F1, 0,90 para auto-aplicación) proceden de los conjuntos del autor y podrían no transferirse sin ajuste.
- El caso values-only (84,50 % F1) es notablemente inferior al escenario con cabeceras, por lo que conviene no aplicar automáticamente correspondencias con ese modo sin umbral alto.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/schema-matcher-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo insignia de la familia: https://huggingface.co/lovetech-ai/schema-matcher-base
