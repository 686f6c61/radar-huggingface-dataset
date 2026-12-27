# HCedric/IMPACTSeg

## Resumen

IMPACT-Seg es un conjunto de modelos de segmentación 3D de imagen médica desarrollado por HCedric (repositorio HemonCedric) orientado a radioterapia. Su propuesta central es un único modelo capaz de segmentar 126 estructuras anatómicas sobre TC de planificación, CBCT (tomografía de haz cónico) y resonancia magnética sin indicador de modalidad ni ajuste fino por modalidad, algo relevante porque en radioterapia un mismo paciente se imagen en TC de planificación, CBCT diarios y MRI.

Se distribuye en tres variantes: `fine-2.5d` (U-Net residual 2.5D, 5 pliegues, 206 MB por pliegue), `fine-3d` (U-Net residual 3D, 5 pliegues, 608 MB por pliegue) y `coarse-3d` (U-Net 3D ligera de 7 M de parámetros, 29 MB) que segmenta 11 regiones corporales y clases de tejido. La variante 2.5D y la 3D predicen 126 de las 131 etiquetas del `mask_fine` del dataset; las cinco restantes (cócleas, quiasma óptico y nervios ópticos) no fueron aprendidas por su tamaño de pocas decenas de vóxeles.

Su relevancia práctica es doble: por un lado, obtiene Dice de 0.842 en CBCT real frente a 0.671 del mejor comparador; por otro, las características de la última capa del decodificador del modelo 3D, usadas como similitud para registro multimodal, encabezan las tablas de Learn2Reg en AbdomenMRCT y ThoraxCBCT. El repositorio ocupa 12.4 GB y acumula 1677 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con codificador residual; variante 2.5D (5 cortes axiales adyacentes) y variante 3D volumétrica |
| Parámetros totales | No disponible para `fine-2.5d` ni `fine-3d`; 7 M para `coarse-3d` |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantización | No disponible (artefactos de 206 MB, 608 MB y 29 MB por pliegue/modelo) |
| Idiomas soportados | No disponible (salida: etiquetas multilingües en `labels.json`) |
| Licencia | Apache 2.0 (uso indicado como solo investigación, no dispositivo clínicamente validado) |
| Formato de pesos | Pesos nativos de la librería Konfai; entradas y salidas en formato NIfTI |

Otras especificaciones de entrenamiento mencionadas en la model card:

| Variante | Entrada / parche | Normalización | Peso | TC cuerpo completo (RTX A6000) |
|---|---|---|---|---|
| `fine-2.5d` | 5 cortes axiales, 288 × 288 | BatchNorm | 206 MB / pliegue | 8.0 s · 5.7 GB |
| `fine-3d` | 128 × 128 × 128 | InstanceNorm | 608 MB / pliegue | 14.8 s · 4.4 GB |
| `coarse-3d` | 128 × 128 × 128 a 3 mm | InstanceNorm | 29 MB | < 3 s · < 1 GB |

## Arquitectura y entrenamiento

IMPACT-Seg emplea U-Nets con codificador residual. La variante 2.5D toma cinco cortes axiales adyacentes de 288 × 288 con normalización BatchNorm, y la variante 3D procesa volúmenes de 128 × 128 × 128 con InstanceNorm; la 3D es más precisa gracias a un contexto mayor, necesario para asignar nivel a vértebras y costillas, mientras que la 2.5D es más rápida. La red `coarse-3d` es una U-Net 3D ligera de 7 M de parámetros que opera a 3 mm y clasifica 11 regiones corporales y tejidos (tejido subcutáneo, músculo, cavidades abdominal y torácica, huesos, estructura glandular, pericardio, implante mamario, mediastino, médula espinal y cerebro).

Los modelos finos se entrenaron durante 2 M de iteraciones sobre TC, CBCT reales y simulados y MRI, en cinco pliegues con particiones distintas de pacientes; cada pliegue es un modelo completo y el ensamble de cinco pliegues es la opción más precisa sobre datos nuevos. La red gruesa se entrenó sobre una sola partición (2661 volúmenes de entrenamiento, 100 de validación y 64 de prueba). No se detalla en la información disponible la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no procede en un modelo de segmentación). Como innovación destacable, las características de la última capa del decodificador del modelo 3D se reutilizan como métrica de similitud en registro multimodal, lo que llevó a esa representación al primer puesto en los tableros Learn2Reg AbdomenMRCT y ThoraxCBCT.

## Capacidades

- Segmentación 3D de 126 estructuras anatómicas: órganos abdominales y torácicos, los cinco lóbulos pulmonares, cámaras cardíacas y grandes vasos, todas las vértebras y costillas por nivel, huesos pélvicos y de extremidades, musculatura del tronco y órganos de riesgo de cabeza y cuello.
- Segmentación gruesa en 11 clases de región corporal y tejido mediante `coarse-3d`.
- Funcionamiento con los mismos pesos sobre TC, CBCT (real y simulado) y MRI, sin indicador de modalidad ni ajuste fino por modalidad.
- Generación de representaciones internas (última capa del decodificador 3D) utilizables como similitud para registro multimodal de imágenes.
- Procesamiento de volúmenes NIfTI completos de cuerpo entero.
- Inferencia rápida: 8.0 s (2.5D) o 14.8 s (3D) por TC de cuerpo completo en una RTX A6000 con menos de 6 GB de memoria.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo exclusivamente de imagen.

## Casos de uso

- Delineado automático de órganos de riesgo en planificación de radioterapia: el modelo 3D genera contornos de hasta 126 estructuras sobre el TC de planificación en 14.8 s, lo que permite reducir el tiempo de delineado manual antes de optimizar el plan de tratamiento.
- Segmentación en CBCT diarios de verificación de posición: con Dice 0.842 en CBCT real y 0.735 en Dice gastrointestinal sobre CBCT de radioterapia pancreática independiente, el modelo es adecuado para delinear en imagen de guiado diario, donde los métodos entrenados solo en TC degradan su precisión.
- Planificación adaptativa guiada por MRI: la misma red segmenta MRI sin reentrenamiento (Dice 0.822 en MRI de SynthRAD), lo que permite trasladar un flujo de delineado a entornos de IRM-linac donde no hay TC de planificación disponible.
- Registro multimodal de imágenes: usando las características de la última capa del decodificador 3D como métrica de similitud, se puede implementar registro TC-CBCT y TC-MRI; la representación ocupa el primer puesto en Learn2Reg AbdomenMRCT y ThoraxCBCT.
- Control de calidad y auditoría de contornos: la red gruesa `coarse-3d` (menos de 3 s y menos de 1 GB de memoria) sirve para verificar que un contorno clínico cae dentro de la región anatómica esperada antes de aprobar un plan.
- Segmentación de cuerpo completo en estudios de composición corporal o investigación poblacional: la variante 2.5D procesa un TC de cuerpo completo en 8.0 s con 5.7 GB, lo que hace viable el procesado por lotes de cientos de volúmenes en una sola GPU.
- Generación de datos sintéticos y aumento de datos: las predicciones del modelo sobre TC, CBCT simulado y MRI pueden emplearse como pseudoetiquetas para entrenar modelos más ligeros o para construir conjuntos de entrenamiento multimodal.
- Preprocesado para pipelines de análisis de imagen: las 126 etiquetas por nivel vertebral y costal permiten indexar automáticamente regiones anatómicas en estudios de TC para tareas posteriores (dosimetría, cuantificación de músculo, etc.).

## Benchmarks y rendimiento

Dice medio sobre las estructuras compartidas con los métodos comparados; predicciones out-of-fold para benchmarks internos y ensamble de cinco pliegues para externos, con los mismos casos y etiquetas para todos los métodos.

| Benchmark | 2.5D | 3D | Mejor otro método |
|---|---:|---:|---:|
| CBCT real (SynthRAD, 139 casos) | 0.819 | 0.842 | 0.671 (NV-Segment-CTMR) |
| CBCT simulado (497 casos) | 0.833 | 0.855 | 0.741 (TotalSegmentator) |
| TC (VISCERAL, 58 casos) | 0.833 | 0.850 | 0.853 (TotalSegmentator) |
| MRI (SynthRAD, 52 casos) | 0.817 | 0.822 | 0.820 (TotalSegmentator) |
| TC externo, TotalSegmentator v3 (247 casos, ensamble de 5 pliegues) | 0.816 | 0.846 | 0.932 (TotalSegmentator) |
| MRI externo, TotalSegmentator v3 (253 casos, ensamble de 5 pliegues) | 0.780 | 0.795 | 0.843 (TotalSegmentator) |
| CBCT clínico externo | No disponible (dato truncado en la model card) | No disponible | No disponible |

Resultados adicionales citados en la model card:

| Métrica | Valor |
|---|---|
| Dice gastrointestinal en CBCT de radioterapia pancreática independiente | 0.735 (frente a 0.634 de TotalSegmentator) |
| Concordancia de predicciones en pares TC-CBCT registrados | 0.881 |
| Concordancia de predicciones en pares TC-MRI registrados | 0.790 |
| Dice a nivel de caso de `coarse-3d` en prueba: TC / CBCT / MRI | 0.888 / 0.859 / 0.812 |
| Dice a nivel de caso de `coarse-3d` en validación MRI (100 volúmenes) | 0.768 (indicativo; parte de las referencias gruesas son pseudoetiquetas auditadas) |
| Posición en Learn2Reg AbdomenMRCT y ThoraxCBCT (representación del decodificador 3D) | Primero |
| Tiempo y memoria en TC de cuerpo completo (RTX A6000) | 8.0 s · 5.7 GB (2.5D); 14.8 s · 4.4 GB (3D); < 3 s · < 1 GB (coarse-3d) |

## Requisitos de hardware

- VRAM estimada: menos de 6 GB para un TC de cuerpo completo, según las mediciones del autor (5.7 GB en 2.5D, 4.4 GB en 3D y menos de 1 GB en `coarse-3d`).
- GPU recomendadas: RTX A6000 es la referencia medida por el autor; por el consumo de memoria, cualquier GPU con 6 GB o más de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6 GB de VRAM (por ejemplo RTX 20/30/40 de gama media en adelante), dado que la medición máxima es de 5.7 GB.
- Opciones de despliegue: la librería oficial es Konfai, que carga el repositorio directamente; no se mencionan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de segmentación). La documentación indica un «Quick start» y código en el repositorio de GitHub.
- Latencia y throughput estimados: 8.0 s (2.5D) y 14.8 s (3D) por TC de cuerpo completo en RTX A6000; menos de 3 s para `coarse-3d`. No se publican cifras de throughput por lotes.
- Almacenamiento: el repositorio completo ocupa 12.4 GB, aunque un solo pliegue requiere entre 206 MB (2.5D) y 608 MB (3D); `coarse-3d` ocupa 29 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | Contexto / parche | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMPACT-Seg (`fine-3d`) | No disponible (608 MB por pliegue) | TC, CBCT real y simulado, MRI | 128 × 128 × 128 | Apache 2.0 | Hugging Face (HCedric/IMPACTSeg), Konfai |
| IMPACT-Seg (`fine-2.5d`) | No disponible (206 MB por pliegue) | TC, CBCT real y simulado, MRI | 5 cortes, 288 × 288 | Apache 2.0 | Hugging Face (HCedric/IMPACTSeg), Konfai |
| TotalSegmentator v3 | No disponible en la información proporcionada | TC (referencia en los benchmarks citados) | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada |
| NV-Segment-CTMR | No disponible en la información proporcionada | TC y MRI (según el nombre de la variante) | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada |

Comparación por rendimiento (Dice medio sobre estructuras compartidas, según la model card): IMPACT-Seg 3D supera claramente a sus comparadores en CBCT real (0.842 frente a 0.671) y en CBCT simulado (0.855 frente a 0.741), y empata en MRI de SynthRAD (0.822 frente a 0.820); en cambio, TotalSegmentator v3 obtiene mejores resultados en TC externo (0.932 frente a 0.846), TC de VISCERAL (0.853 frente a 0.850) y MRI externo (0.843 frente a 0.795). No hay datos de número de parámetros ni de licencia para los comparadores en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica «research use only, not a clinically validated device»; no es un dispositivo clínico validado y no debe emplearse para decisiones clínicas sin la validación regulatoria correspondiente.
- Cinco etiquetas del conjunto `mask_fine` (cócleas, quiasma óptico y nervios ópticos) no se aprenden y nunca se emiten, por su tamaño de pocas decenas de vóxeles a la resolución de entrenamiento; están marcadas como `not_output_by_the_models` en `labels.json`.
- Inferioridad en TC y MRI externos frente a TotalSegmentator v3 (0.846 frente a 0.932 en TC externo; 0.795 frente a 0.843 en MRI externo), por lo que en estudios de TC puro el comparador es más preciso.
- Sesgos no evaluados: no se publican análisis de sesgo por sexo, edad, grupo étnico o sistema de escáner; la precisión puede variar según el protocolo de adquisición.
- Riesgo de alucinación anatómica: como todo modelo de segmentación, puede generar estructuras en niveles vertebrales o costales incorrectos; la variante 2.5D, con menos contexto, es especialmente sensible en la asignación de niveles.
- Las referencias gruesas de la red `coarse-3d` incluyen pseudoetiquetas auditadas, por lo que sus cifras de validación en MRI (0.768) son solo indicativas.
- Carga computacional y de almacenamiento: el repositorio completo ocupa 12.4 GB y el uso recomendado es el ensamble de cinco pliegues, que multiplica el tiempo y la memoria por cinco respecto a un solo pliegue.
- Dependencia de la librería Konfai: no se documentan exportaciones a formatos alternativos (ONNX, TorchScript, GGUF), lo que limita despliegues fuera de ese ecosistema.
- Idiomas no aplicables (modelo de imagen); la información sobre la licencia de los datos y de los benchmarks asociados debe revisarse por separado.
- El resultado de la fila «External clinical CBCT» aparece truncado en la model card, por lo que no se dispone del dato.

## Enlaces

- Hugging Face: https://huggingface.co/HCedric/IMPACTSeg
- Dataset: https://huggingface.co/datasets/HCedric/IMPACTSeg
- Paper (arXiv): https://arxiv.org/abs/2611.32903
- Código en GitHub: https://github.com/HEMONCedric/IMPACTSeg
- Tablero Learn2Reg AbdomenMRCT: https://learn2reg.grand-challenge.org/evaluation/test/leaderboard/
- Tablero Learn2Reg ThoraxCBCT: https://learn2reg.grand-challenge.org/evaluation/thoraxcbct/leaderboard/
- Vídeo de demostración: https://huggingface.co/HCedric/IMPACTSeg/resolve/main/impactseg.mp4
