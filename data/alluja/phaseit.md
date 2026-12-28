# alluja/PhaseIt

## Resumen

PhaseIt v1.0 es un modelo neuronal de análisis de rejilla rítmica (beat-grid) para DJ desarrollado por Alluja LLC, con 20,51 millones de parámetros. No predice impulsos binarios de beat fotograma a fotograma, sino osciladores de fase continuos sobre el círculo unidad (beat, compás y frase de 4 compases), el metro musical por fotograma, el tempo instantáneo y la elasticidad de la rejilla, todo en una única pasada hacia delante de coste O(T) sobre la canción completa.

Su relevancia radica en que resuelve de forma unificada problemas que las herramientas de referencia (Rekordbox, Beat This!) abordan con modos separados o con degradación severa: transiciones de tempo, empalmes (splices) de bootlegs, pasajes largos sin percusión y métricas distintas de 4/4. El modelo procesa pistas completas de 4 a 8 minutos a 50 FPS mediante un codificador ConvNeXt-1D dilatado y un transformer con RoPE y SwiGLU, con decodificación U-Net + FiLM de vuelta a 50 FPS exactos.

Se distribuye con pesos fp32 en safetensors (82 MB) y un ONNX de longitud dinámica verificado numéricamente, lo que habilita despliegue en PyTorch, Rust (ort) y CoreML. La licencia es Apache 2.0 y el repositorio ocupa 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador ConvNeXt-1D dilatado (8 capas) + transformer de 8 capas con RoPE y SwiGLU (stride 16, 3,125 FPS), con decodificación U-Net + FiLM a 50 FPS; decodificador posterior basado en PLL de Kalman RTS con compuerta de elasticidad y HMM de Viterbi multi-metro de 27 estados |
| Parámetros totales | 20.514.979 (20,51 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; procesa canciones completas de 4-8+ minutos en una sola pasada O(T) |
| Tipos de cuantización | No disponible (se publican fp32 en safetensors y ONNX dinámico; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de audio); no disponible en metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 82 MB) y ONNX de longitud dinámica |

## Arquitectura y entrenamiento

PhaseIt combina dos representaciones de audio a 50 FPS: un tallo harmónico con `n_fft=2048` y un tallo percusivo log-mel con `n_fft=256`. Sobre ellos aplica un codificador ConvNeXt-1D de 8 capas dilatadas, seguido de un transformer de 8 capas con RoPE y SwiGLU a stride 16 (3,125 FPS) y una etapa de decodificación U-Net con modulación FiLM que devuelve la resolución de 50 FPS. La salida son osciladores de fase continuos en el círculo unidad (z1, z_bar, z_phrase), una cabeza de metro de 7 clases (2, 3, 4, 5, 6, 7 y "otro"), tempo instantáneo, anclas de empalme o cambio de tempo y elasticidad de la rejilla.

El entrenamiento emplea un acoplamiento harmónico generalizado normalizado por par (factor 4/M) que iguala el gradiente de fase en métricas de 2 a 7, evitando trampas de cuadrante o sextante en métricas impares. Además, una alineación circular adaptativa acotada mantiene las pistas verificadas y alineadas a onsets bloqueadas a 0 ms, mientras que las pistas sin auditar absorben pequeñas desviaciones de colocación dentro de ±12 ms. La decodificación se realiza con un PLL de Kalman RTS con compuerta de elasticidad y un HMM de Viterbi de 27 estados multi-metro. No se detalla en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Seguimiento de beats, downbeats y frases de 4 compases mediante osciladores de fase continuos sobre el círculo unidad, con precisión de cruce sub-milisegundo.
- Seguimiento de metro musical en 7 clases: 2/4, 3/4, 4/4, 5/4, 6/8, 7/8 y "otro", incluyendo cambios de metro a mitad de canción y pickups de 2 beats en drops de EDM.
- Estimación de tempo instantáneo y detección de cambios de tempo y empalmes (anclas de splice).
- Modo `auto` único que produce rejillas de BPM constante sin deriva en pistas cuantizadas a DAW, rejillas por tramos constantes en transiciones de tempo y empalmes, y rejillas suavizadas con compuerta de elasticidad en bateristas en directo y pistas acústicas.
- Análisis de canciones completas de 4-8+ minutos en una sola pasada O(T), con contexto global de toda la pista.
- Inferencia multiplataforma: PyTorch, Rust (ort) y CoreML mediante el ONNX de longitud dinámica.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo específico de music information retrieval.

## Casos de uso

- Generación automática de beat-grids para software DJ: el modelo produce la rejilla de beats y downbeats de una pista completa en una pasada, con un error mediano de 22,8 ms en el conjunto de 107 pistas de evaluación, lo que permite exportar rejillas listas para Rekordbox o motores de mezcla.
- Análisis de pistas con cambios de tempo o empalmes: en el estrés de empalme a 1,5 b, PhaseIt obtiene F1@70 de 0,856 frente a 0,446 de Rekordbox Normal y 0,638 de Rekordbox Dynamic, por lo que es adecuado para bootlegs, mashups y sets con transiciones.
- Detección de downbeats en música no 4/4: la cabeza de metro de 7 clases y el acoplamiento harmónico permiten rejillas correctas en 3/4, 5/4, 6/8 y 7/8, casos donde las herramientas centradas en 4/4 fallan.
- Procesado de pasajes sin percusión (breakdowns): en el estrés de breakdown de 32 compases mantiene F1@70 de 0,863 y DB@70 de 0,756, útil para temas progresivos con secciones largas sin batería.
- Mezcla en directo con bateristas humanos: la compuerta de elasticidad genera rejillas suavizadas en pistas acústicas y orgánicas sin necesidad de cambiar a un modo "dinámico" separado.
- Integración en herramientas nativas de escritorio o móvil: el ONNX de longitud dinámica y los bindings para Rust (`ort`) y CoreML permiten incrustar el análisis en aplicaciones de escritorio o iOS sin depender de Python.
- Investigación en MIR: el modelo sirve como referencia reproducible (Apache 2.0) para comparar seguimiento de beat, downbeat y metro con Beat This! o Rekordbox en conjuntos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de 107 pistas de música de club/electrónica reservadas, agrupadas por artista, con rejillas verificadas manualmente en Rekordbox:

| Slice | Modelo | F1@70 | F1@25 | F1@15 | DB@70 | DB@25 | CMLt | MedErr (ms) | BPM Err | OctErr% |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| All (107) | Rekordbox 7 (Normal) | 0,855 | 0,689 | 0,624 | 0,749 | 0,624 | 0,809 | 29,1 | 8,77 | 7,5% |
| All (107) | Rekordbox 7 (Dynamic) | 0,754 | 0,591 | 0,497 | 0,496 | 0,379 | 0,694 | 50,2 | 7,84 | 6,5% |
| All (107) | Beat This! + DJ Grid | 0,822 | 0,579 | 0,408 | 0,697 | 0,498 | 0,689 | 74,7 | 14,62 | 11,2% |
| All (107) | MD Beat This! (2026) | 0,898 | 0,693 | 0,508 | 0,806 | 0,622 | 0,839 | 29,0 | 7,65 | 6,5% |
| All (107) | PhaseIt v1.0 (20,5 M) | 0,862 | 0,668 | 0,575 | 0,759 | 0,593 | 0,815 | 22,8 | 4,77 | 3,7% |
| Clean Aligned (80) | Rekordbox 7 (Normal) | 0,868 | 0,814 | 0,787 | 0,757 | 0,728 | 0,810 | 22,5 | 8,50 | 6,3% |
| Clean Aligned (80) | MD Beat This! (2026) | 0,917 | 0,835 | 0,636 | 0,813 | 0,746 | 0,871 | 20,3 | 5,44 | 3,8% |
| Clean Aligned (80) | PhaseIt v1.0 (20,5 M) | 0,868 | 0,816 | 0,753 | 0,756 | 0,727 | 0,818 | 15,0 | 4,78 | 3,8% |
| Real Dynamic (6) | Rekordbox 7 (Normal) | 0,725 | 0,510 | 0,456 | 0,655 | 0,482 | 0,627 | 63,5 | 19,08 | 0,0% |
| Real Dynamic (6) | Rekordbox 7 (Dynamic) | 0,712 | 0,523 | 0,467 | 0,651 | 0,475 | 0,632 | 67,1 | 13,06 | 16,7% |
| Real Dynamic (6) | MD Beat This! (2026) | 0,736 | 0,524 | 0,457 | 0,619 | 0,444 | 0,597 | 42,8 | 17,16 | 16,7% |
| Real Dynamic (6) | PhaseIt v1.0 (20,5 M) | 0,762 | 0,548 | 0,470 | 0,663 | 0,491 | 0,700 | 43,3 | 2,02 | 0,0% |
| Stress: 32b Breakdown | Rekordbox 7 (Normal) | 0,765 | 0,691 | 0,661 | 0,649 | 0,605 | 0,698 | 50,4 | 7,87 | 4,0% |
| Stress: 32b Breakdown | Rekordbox 7 (Dynamic) | 0,782 | 0,666 | 0,581 | 0,421 | 0,351 | 0,718 | 39,2 | 8,40 | 4,0% |
| Stress: 32b Breakdown | PhaseIt v1.0 (20,5 M) | 0,863 | 0,668 | 0,569 | 0,756 | 0,593 | 0,828 | 22,0 | 3,08 | 2,0% |
| Stress: 1,5b Splice | Rekordbox 7 (Normal) | 0,446 | 0,386 | 0,333 | 0,328 | 0,273 | 0,420 | 68,6 | 6,67 | 4,0% |
| Stress: 1,5b Splice | Rekordbox 7 (Dynamic) | 0,638 | 0,543 | 0,474 | 0,339 | 0,271 | 0,523 | 64,3 | 10,94 | 8,0% |
| Stress: 1,5b Splice | PhaseIt v1.0 (20,5 M) | 0,856 | 0,660 | 0,560 | 0,721 | 0,593 | 0,828 | no disponible | no disponible | no disponible |

Nota: la model card no incluye valores completos para la fila de estrés de empalme de PhaseIt en todas las columnas; los datos no recogidos se marcan como no disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con 20,51 M de parámetros en fp32, los pesos ocupan unos 82 MB, por lo que el requisito dominante es la activación sobre canciones completas de 4-8 minutos a 50 FPS, no el tamaño de los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible como dato explícito; por tamaño de pesos (82 MB en fp32) es previsible que quepa en cualquier GPU de consumo moderna, pero el autor no publica mediciones de VRAM.
- Opciones de despliegue: PyTorch (library_name: pytorch), ONNX Runtime con bindings de Rust (ort), CoreML y safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | F1@70 (All, 107) | DB@70 (All, 107) | MedErr (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PhaseIt v1.0 | 20,51 M | Beat, downbeat, metro, tempo | 0,862 | 0,759 | 22,8 | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| Rekordbox 7 (Normal) | Propietario | Beat-grid DJ | 0,855 | 0,749 | 29,1 | Propietaria | Producto comercial |
| MD Beat This! (2026) | No disponible | Beat/downbeat | 0,898 | 0,806 | 29,0 | No disponible | No disponible en la información |
| Beat This! (ISMIR 2024) + DJ Grid | No disponible | Beat/downbeat | 0,822 | 0,697 | 74,7 | No disponible | No disponible en la información |

PhaseIt no lidera en F1@70 global frente a MD Beat This! (0,862 frente a 0,898), pero obtiene el mejor error mediano (22,8 ms frente a 29,0-29,1 ms), el menor error de BPM (4,77 frente a 7,65-8,77) y el menor porcentaje de error de octava (3,7% frente a 6,5-7,5%) en el conjunto completo. En el estrés de empalme de 1,5 b la ventaja es mayor: F1@70 de 0,856 frente a 0,446 de Rekordbox Normal y 0,638 de Rekordbox Dynamic.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta la composición del dataset de entrenamiento ni su cobertura geográfica o de géneros.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir rejillas incorrectas en pistas fuera de la distribución de entrenamiento; el estrés de empalme de 1,5 b y los cambios de tempo son los escenarios con mayor degradación.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingües; su dominio es el audio musical y, según los benchmarks, está orientado a música de club/electrónica con rejillas verificadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para producción: no se publican mediciones de VRAM, latencia ni throughput; el modelo requiere audio a 50 FPS con dos representaciones (n_fft=2048 y n_fft=256) y el pipeline de decodificación PLL + HMM de Viterbi de 27 estados debe implementarse fuera del grafo ONNX. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se dispone de variantes cuantizadas oficiales (GGUF, int8, etc.), lo que limita el despliegue en CPU o dispositivos con poca memoria.

## Enlaces

- Hugging Face: https://huggingface.co/alluja/PhaseIt
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
